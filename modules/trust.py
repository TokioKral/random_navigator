"""Track record: can I trust the forecast?"""
import pandas as pd
import streamlit as st

from core import assets, charts, findings, storms, verification
from core import ui as core_ui
from kit import ui

SOURCES = ("Test years 2021–2025 (14,606 forecasts), never seen in training or tuning; protocol fixed before "
           "scoring. Kp: GFZ Potsdam (doi:10.5880/Kp.0001). Comparison: NOAA SWPC 3-day forecast, 2022–2025.")
BEST, PERS = "GRU, seed ensemble", "Persistence"

scores = assets.finding("scores_test_2021_2025_ci95")
events = assets.finding("storm_event_summary").rename(columns={"Unnamed: 0": "forecast"}).set_index("forecast")
swpc = assets.finding("swpc_comparison")
swpc = swpc[swpc["period"] == "test 2021-2025"].set_index("forecast")
rmse = scores[scores["metric"] == "RMSE of Kp, all forecasts"].set_index("forecast")["value"]

data = verification.subset(core_ui.evaluation(), "test_2021_2025")
keys = core_ui.forecast_keys()
names = list(keys)


@st.cache_data(show_spinner="Finding the storm events...")
def event_tables():
    ev = storms.storm_events(data, keys)
    return ev, storms.event_summary(ev, data, keys)


n_events = len(event_tables()[0])
smaller = 1 - rmse[BEST] / rmse[PERS]
detected, pers_detected = events.loc[BEST, "events detected"], events.loc[PERS, "events detected"]
hss, noaa_hss = swpc.loc[BEST, "HSS"], swpc.loc["NOAA SWPC 3-day forecast", "HSS"]

ui.hero("Evidence", "Can I trust the forecast?",
        f"It is clearly better than the simple guess that Kp stays the same, and better than NOAA's 3-day forecast "
        f"for the next block. It finds about {detected:.0%} of the storms, and it is weakest in the strongest ones.",
        number="Track record")

ui.kpis([
    ("Error vs. \"Kp stays the same\"", f"{smaller:.0%}", "smaller",
     f"RMSE {rmse[BEST]:.2f} against {rmse[PERS]:.2f} Kp units"),
    ("Storms detected", f"{detected:.0%}", "", f"of {n_events} "
     f"storm events 2021–2025; \"Kp stays the same\" finds {pers_detected:.0%}"),
    ("Storm warning skill vs. NOAA", f"{hss:.2f}", f"vs {noaa_hss:.2f}", "HSS, 1 is perfect, 0 is no better than chance"),
])

ui.guide("calculate", "The score is RMSE: for every 3-hour block we take the gap between forecast Kp and the Kp that "
                      "was measured, square it, average over all 14,606 blocks and take the root. Lower is better.")

ui.figure("ranking", "All 13 forecasts, ordered by error", charts.ranking(scores),
                    f"The best forecast has an RMSE of {rmse[BEST]:.2f}; the simple guess has {rmse[PERS]:.2f}. "
                    "Whiskers are 95% intervals.",
                    "Test 2021–2025, paired moving-block bootstrap. GRU seed ensemble, LightGBM and 11 others.")

level = assets.finding("rmse_by_kp_level").set_index("Unnamed: 0").loc[BEST]
ui.figure("level", "Error by how strong the storm was", findings.rmse_by_level(assets.finding("rmse_by_kp_level")),
          f"The error grows from {level.iloc[0]:.2f} in quiet hours to {level.iloc[-1]:.2f} in storm blocks (Kp 5− "
          "and more): the strongest storms are underestimated.",
          "RMSE of Kp by observed Kp level, test 2021–2025.")

ui.figure("lead", "Against NOAA's forecast by lead time",
          findings.swpc_by_lead(assets.finding("swpc_by_lead_time"), "RMSE"),
          f"On common blocks the error is {swpc.loc[BEST, 'RMSE']:.2f} against {swpc.loc['NOAA SWPC 3-day forecast', 'RMSE']:.2f} "
          "for NOAA, at every lead time.",
          "NOAA SWPC 3-day forecast (issued by forecasters from images of the Sun) against a 1-hour forecast "
          "from the solar wind at L1.")

@st.cache_data(show_spinner="Computing the verification diagrams...")
def diagrams():
    t, murphy = verification.murphy_kp(data, keys)
    curves, decomposition = verification.corp(data, keys)
    return {"t": t, "murphy": murphy, "taylor": verification.taylor_statistics(data, keys), "curves": curves,
            "decomposition": decomposition, "warnings": verification.warning_scores(data, keys)}


chosen = ["GRU, seed ensemble", "LightGBM", "Persistence", "NOAA SWPC 3-day forecast"]
chosen = [c for c in chosen if c in names][:3]
with st.expander("Go deeper: is it better for every kind of user? (Murphy diagram)"):
    d = diagrams()
    st.caption("A forecast that is lower at every threshold is better for every user, whatever Kp they care about.")
    ui.chart(verification.murphy_figure(d["t"], d["murphy"], chosen, "", "threshold θ (Kp)", storm_line=True),
             "trust-murphy")

with st.expander("Go deeper: does it keep the right spread? (Taylor diagram)"):
    st.caption("Correlation, standard deviation and centred error of Kp in one picture; the observation sits at 1.")
    ui.chart(verification.taylor_figure(diagrams()["taylor"], chosen), "trust-taylor")

with st.expander("Go deeper: when it says 30%, does it happen 30% of the time? (reliability)"):
    d = diagrams()
    colour = verification.colours(names, [BEST])[BEST]
    ui.chart(verification.reliability_figure(d["curves"], d["decomposition"], BEST, colour), "trust-reliability")

with st.expander("Go deeper: which storms were caught?"):
    ev, summary = event_tables()
    st.caption("A storm event is a run of 3-hour blocks with Kp of 5− or more; it counts as detected if a "
               "forecast warned in any of its blocks.")
    ui.chart(storms.detection_upset(ev, ["GRU, seed ensemble", "LightGBM", "Persistence"]), "trust-upset")
    st.dataframe(summary[["events detected", "onsets detected", "false-alarm episodes"]].round(2))

with st.expander("Go deeper: downloads"):
    d = diagrams()
    core_ui.download_table(scores, "Scores with 95% intervals (CSV)", "solarsentinel_scores_test_2021_2025.csv",
                           "trust_dl_scores")
    core_ui.download_table(d["warnings"], "Warning scores POD, FAR, CSI, HSS (CSV)",
                           "solarsentinel_warning_scores.csv", "trust_dl_warnings")
    core_ui.download_table(event_tables()[0], "Every storm event with its detection (CSV)",
                           "solarsentinel_storm_events.csv", "trust_dl_events")

ui.note("the strongest storms are underestimated, and the 80% interval is too narrow in storms.", limit=True)
st.page_link("modules/replay.py", label="Would it have warned in May 2024? →")
ui.footer(SOURCES)
