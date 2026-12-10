"""Mobile view: one scrolling page, three questions. Shown instead of the page menu on phones.

    1. Is a storm coming?    -> status card, storm probability, and where the aurora may be seen
    2. What is driving it?   -> Kp of the last 24 h with forecasts, southward Bz of the last 6 h
    3. Can I trust it?       -> the strongest test storm replayed + four headline numbers

Everything else (what-if lab, explanations, downloads, method, team) stays on the desktop pages.
Models, data and figures come unchanged from core/; streamlit_app.py has already verified the files.
"""
import numpy as np
import pandas as pd
import requests
import streamlit as st

from core import assets, aurora, charts, forecast, live, theme

PLOT = {"displayModeBar": False, "scrollZoom": False, "responsive": True}
GERMANY = ["Hamburg", "Berlin"]   # northernmost German cities of aurora.CITIES: the first to see an aurora

st.html(f"""<style>
.block-container {{max-width: 520px; padding: 1rem .9rem 3rem;}}
.m-head {{display:flex; align-items:center; gap:10px; margin-bottom:.4rem}}
.m-head b {{font-size:1.25rem}} .m-head span {{font-size:.8rem; opacity:.7}}
.m-step {{font-size:.75rem; font-weight:700; letter-spacing:.08em; color:{theme.SUN_DEEP}; margin:1.6rem 0 0}}
.m-q {{font-size:1.2rem; font-weight:750; margin:.1rem 0 .5rem}}
.m-card {{border-radius:16px; padding:16px 18px; color:white;
          background:linear-gradient(135deg,{theme.NAVY},{theme.NAVY_LIGHT}); border-left:10px solid var(--c)}}
.m-card .big {{font-size:3rem; font-weight:800; line-height:1}} .m-card .t {{font-size:.85rem; opacity:.85}}
.m-card .verdict {{font-size:1.15rem; font-weight:700; margin:.3rem 0}}
.m-grid {{display:grid; grid-template-columns:1fr 1fr; gap:8px; margin-top:8px}}
.m-tile {{border:1px solid rgba(128,128,128,.35); border-radius:12px; padding:10px}}
.m-tile .v {{font-size:1.3rem; font-weight:750}} .m-tile .l {{font-size:.75rem; opacity:.7}}
.m-note {{font-size:.85rem; opacity:.85; margin:.4rem 0}}
/* text colour comes from the Streamlit theme, so light and dark mode both work */
</style>""")
st.html(f'<div class="m-head">{theme.logo_img(40)}<div><b>SolarSentinel</b><br>'
        '<span>Geomagnetic storm forecast, about 1 hour ahead</span></div></div>')


def mobile(fig, height):
    """Desktop figure made phone-sized: no title, legend below, no zoom by touch."""
    fig.update_layout(title=None, height=height + 70, margin=dict(l=40, r=10, t=10, b=90), hovermode="x unified",
                      legend=dict(orientation="h", yref="container", yanchor="bottom", y=0, x=0, font=dict(size=11)),
                      dragmode=False, paper_bgcolor=theme.SURFACE)
    fig.update_xaxes(fixedrange=True, title=None, tickfont=dict(size=11))
    fig.update_yaxes(fixedrange=True, tickfont=dict(size=11))
    st.plotly_chart(fig, width="stretch", config=PLOT, theme=None)   # the app's light chart template, also in dark mode


def tiles(items):
    st.html('<div class="m-grid">' + "".join(f'<div class="m-tile"><div class="v">{v}</div><div class="l">{l}</div>'
                                             f'</div>' for v, l in items) + "</div>")


def step(n, question):
    st.html(f'<div class="m-step">STEP {n} OF 3</div><div class="m-q">{question}</div>')


@st.cache_data(ttl=300, show_spinner="Fetching the solar wind...")
def live_state(bucket):
    """Same data path as views/live.py, without explanation and aux pages."""
    session = requests.Session()
    l1, position = live.fetch_l1(session)
    kp_nowcast = live.fetch_kp_nowcast(session)
    bow_shock, delay = live.propagate_to_bow_shock(l1, position["x_gse_km"])
    windows = [live.build_window(bow_shock, kp_nowcast, b) for b in live.recent_target_blocks(bow_shock, 24)]
    ready = [w for w in windows if w["can_forecast"]]
    results = {}
    if ready:
        out = forecast.run(assets.models(), np.concatenate([w["raw"] for w in ready]),
                           np.concatenate([w["filled"] for w in ready]), [w["last_kp"] for w in ready],
                           [w["target_block_utc"] for w in ready])
        results = {w["target_block_utc"]: {k: v[i] for k, v in out.items()} for i, w in enumerate(ready)}
    return {"kp_nowcast": kp_nowcast, "bow_shock": bow_shock, "windows": windows, "results": results,
            "fetched": pd.Timestamp.now(tz="UTC").floor("s")}


def aurora_map(kp, lo, hi, q, when):
    """The desktop aurora map, phone-sized: map over the full width, legend and notes as text below it."""
    fig = aurora.aurora_map(kp, lo, hi, q, when, view="Europe")
    fig.update_geos(domain=dict(x=[0, 1], y=[0, 1]), projection_scale=1.8,
                    projection_rotation_lat=58, center_lat=58)                   # zoomed out: Scandinavia fits
    for t in fig.select_traces(selector=dict(mode="markers+text")):              # label only cities worth a look
        t.text = [s if not s.endswith(" 0%") or s.split()[0] in GERMANY else "" for s in t.text]
    fig.update_layout(title=None, width=None, height=420, margin=dict(l=0, r=0, t=0, b=0), showlegend=False,
                      paper_bgcolor=theme.SURFACE)
    fig.layout.annotations = ()                                                    # side notes: as text below
    fig.update_traces(marker_showscale=False, selector=dict(mode="markers"))       # the colour bar
    fig.update_traces(textfont_size=10, selector=dict(mode="markers+text"))        # city labels
    fig.update_traces(textfont_size=10, selector=dict(mode="text"))                # G-scale labels
    st.plotly_chart(fig, width="stretch", config={**PLOT, "staticPlot": True}, theme=None)  # no globe spinning by thumb
    st.html(f'<div class="m-note"><b style="color:{aurora.AURORA}">Green</b>: chance of seeing the aurora. '
            '<b>Thick line</b>: how far south it may reach for this forecast, dashed: its likely range. '
            '<b>Grey</b>: daylight, sky too bright. Labels: chance per city.</div>')


# ---- 1 · Is a storm coming? -------------------------------------------------------------------------------
@st.fragment(run_every="5min")
def now_and_why():
    step(1, "Is a storm coming?")
    try:
        s = live_state(pd.Timestamp.now(tz="UTC").floor("5min"))
    except live.LiveDataError as error:
        st.error(f"Real-time data are not available right now: {error}")
        st.caption("Step 3 below works without live data.")
        return
    shown = next((w for w in reversed(s["windows"]) if w["can_forecast"]), None)
    if shown is None:
        st.warning("Not enough real-time solar wind for a forecast in the last 24 hours.")
        return
    r = s["results"][shown["target_block_utc"]]
    start = shown["target_block_utc"]
    kp, lo, hi = float(r["gru_kp"]), float(r["gru_interval_lo"]), float(r["gru_interval_hi"])
    q = (float(r["gru_q10"]), float(r["gru_q50"]), float(r["gru_q90"]))
    g, words = theme.g_class(kp)
    verdict = "⚠️ Storm warning" if r["gru_warning"] else "No storm expected"
    st.html(f"""<div class="m-card" style="--c:{theme.kp_colour(kp)}">
        <div class="t">{start:%a %d %b · %H:%M}–{start + pd.Timedelta(hours=3):%H:%M} UTC</div>
        <div class="verdict">{verdict}</div>
        <div class="big">Kp {kp:.1f}</div>
        <div class="t">{(g + ' · ') if g else ''}{words} · likely range {lo:.1f}–{hi:.1f}</div></div>""")

    cities = aurora.city_table(kp, lo, hi, q, start + pd.Timedelta(minutes=90))
    de = cities[cities["city"].isin(GERMANY)]
    city = (de if not de.empty else cities).iloc[0]
    tiles([(f"{r['gru_storm_probability']:.0%}", "chance of a storm (Kp ≥ 5−)"),
           (f"{city['chance (%)']:.0f}%", f"aurora in {city['city']}"
                                          + ("" if city["dark sky"] else " (sky not dark)"))])
    st.html(f'<div class="m-note">{aurora.impacts_text(kp)}</div>')
    st.html('<div class="m-q" style="font-size:1rem;margin-top:1rem">Where can the aurora be seen?</div>')
    aurora_map(kp, lo, hi, q, start + pd.Timedelta(minutes=90))

    # ---- 2 · What is driving it? ------------------------------------------------------------------------
    step(2, "What is driving it?")
    st.html('<div class="m-note">Bars: measured Kp. Blue: our forecast with its range. Above the red line is a storm.</div>')
    rows = [{"target_block_utc": w["target_block_utc"],
             "observed_kp": s["kp_nowcast"].get(w["target_block_utc"], np.nan),
             **{k: s["results"][w["target_block_utc"]][k] for k in ["gru_kp", "gru_interval_lo", "gru_interval_hi",
                                                                    "gru_warning"]}}
            for w in s["windows"] if w["target_block_utc"] in s["results"]]
    mobile(charts.kp_timeline(pd.DataFrame(rows), None, selected=start, show_lgbm=False, now=s["fetched"]), 280)

    st.html('<div class="m-note">The main driver: when the magnetic field of the solar wind points south '
            '(<b>Bz below 0</b>, red area), energy flows into Earth\'s field. Last 6 hours, as it reaches Earth.</div>')
    sw = s["bow_shock"].reset_index(names="time_utc")
    sw = sw[sw["time_utc"] >= sw["time_utc"].max() - pd.Timedelta(hours=6)]
    window = [(shown["issue_minute_utc"] - pd.Timedelta(minutes=179), shown["issue_minute_utc"])]
    mobile(charts.solar_wind_figures(sw, shade=window)["field"], 240)


now_and_why()

# ---- 3 · Can I trust it? -------------------------------------------------------------------------------------
step(3, "Can I trust it?")
data = assets.replay_forecasts()
storms = []
for s in assets.featured_storms():
    b = data[(data["target_block_utc"] >= pd.Timestamp(s["window_start_utc"]))
             & (data["target_block_utc"] < pd.Timestamp(s["window_end_utc"]))]
    storms.append((b["observed_kp"].max(), s["name"], b))
_, name, blocks = max(storms, key=lambda t: t[0])          # the strongest storm of the test years
storm = blocks["storm"].astype(bool)
warned = blocks["gru_warning"].astype(bool)
st.html(f'<div class="m-note">Never seen in training: <b>{name}</b>. Each forecast was made 1 hour before its '
        f'block. Red triangles: our storm warnings.</div>')
mobile(charts.kp_timeline(blocks, None, show_lgbm=False), 280)
st.html(f'<div class="m-note">{int((storm & warned).sum())} of {int(storm.sum())} storm blocks were warned. '
        'The strongest peaks come out about one Kp too low.</div>')

scores = assets.finding("scores_test_2021_2025_ci95")
rmse = scores[scores["metric"] == "RMSE of Kp, all forecasts"].set_index("forecast")["value"]
events = assets.finding("storm_event_summary").rename(columns={"Unnamed: 0": "forecast"}).set_index("forecast")
swpc = assets.finding("swpc_comparison")
swpc = swpc[swpc["period"] == "test 2021-2025"].set_index("forecast")
best = "GRU, seed ensemble"
tiles([(f"{events.loc[best, 'events detected']:.0%}", f"of {len(assets.storm_events())} storms detected (2021–2025)"),
       (f"{1 - rmse[best] / rmse['Persistence']:.0%}", "smaller error than \"Kp stays as it is\""),
       (f"{swpc.loc[best, 'HSS']:.2f} vs {swpc.loc['NOAA SWPC 3-day forecast', 'HSS']:.2f}",
        "warning skill: ours vs NOAA"),
       ("≈ 1 h", "warning time: the solar wind is measured 1.5 million km ahead")])

st.divider()
st.caption("Research prototype of the SolarSentinel capstone team, not an official forecast. Official: "
           "[NOAA SWPC](https://www.swpc.noaa.gov) · [GFZ](https://kp.gfz.de).")
st.link_button("Full desktop version: what-if lab, explanations, all scores", "/?view=desktop",
               icon=":material/desktop_windows:", width="stretch")
