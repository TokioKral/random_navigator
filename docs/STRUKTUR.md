# Solar Sentinel – page plan and storyline

> Phase 2 of `ROADMAP.md`. Audience: bootcamp jury and public (~50 people, ~20 new to the topic), projector and phones.
> Language of the app: English. Only Karl's name may appear; Nooshin and Alex appear only as source credits.

## The red thread

Five questions in this order:
1. **Is a storm coming?**
2. **What is a storm, and why care?**
3. **Can I trust the forecast?**
4. **How was it built?**
5. **Play with it.**

Every page answers **one** of them.

| Navigation group | Page (module) | Question | Focal element |
|---|---|---|---|
| **Forecast** | 1 · **Now** (home) | Is a storm coming in the next 3 hours? | Answer card: verdict + Kp + likely range |
| | 2 · **Aurora** | Can I see the aurora tonight, and where? | Aurora map |
| | 3 · **Why** | What drives this forecast right now? | Driver bar (which input pushes Kp up/down) |
| **Story** | 4 · **Sun to Earth** | What happens between the Sun and us? | 4 clips in sequence, one sentence each |
| | 10 · **Storm history** | How often does this happen, and what did it do? | Timeline 1859 → 2024 + storms 2021–2026 |
| **Evidence** | 7 · **Track record** | Can I trust it? | 3 numbers vs NOAA and "Kp stays the same" + honest limit |
| | 5 · **Replay** | Would it have warned in May 2024? | Animated forecast vs observed Kp |
| | 6 · **What-if lab** | When does solar wind become a storm? | Kp response to Bz and speed |
| **Behind it** | 8 · **Method** | How was it built? | One pipeline picture, 6 steps |
| | 9 · **Data** | What data went in? | Sources + coverage + Kp distribution |

Not in the navigation: **Team** (reserve page, URL `/team`, all three with the characters) and **Mobile** (phones get it automatically).

## Rules for every page (anatomy)

1. **Hero:** kicker (navigation group) + title as a question + **the answer in one sentence**, computed live where possible.
2. **Focal element:** one chart or one card, large.
3. **Two to four supporting blocks.** Each is a figure card with a title, a one-line takeaway and a source line.
4. **"Go deeper"** expanders: expert detail, tables, downloads. Nothing is hidden, only placed further down.
5. **Footer:** the data sources of this page, plus "research prototype, not an official forecast".
6. **Wording:** every technical term is explained the first time it appears (Kp, Bz, L1, G-scale, CME), via a short inline gloss.

## Module specs (for the builders)

The data and figure functions already exist in `core/`. The old pages in `views/` show how they are used; reuse them and do not rewrite the computations.

### 1 · Now (home)
- **Data:** live state as in `views/live.py`, function `live_state` (NOAA RTSW + GFZ nowcast → `forecast.run`), refreshed every 5 min via `st.fragment`.
- **Hero answer:** "No storm expected in the next 3 hours" or "Storm warning: …".
- **Answer card:** time block, verdict, Kp, likely range (80 % interval), G-class. Next to it: storm probability and data freshness ("solar wind measured 4 min ago, arrives at Earth in ~45 min").
- **Supporting blocks:**
  - Kp of the last 24 h with our forecasts (`charts.kp_timeline`).
  - "What it means" (impact ladder, `theme.impact_ladder` / `aurora.impacts_text`).
  - NOAA 3-day forecast next to ours (`swpc.comparison_figure`), as a "go deeper" block.
- **Live data unavailable:** a clear message and links to Replay and Track record. The page must never break.
- **Teaser row:** three cards linking to Aurora, Sun to Earth and Track record.

### 2 · Aurora
- `aurora.aurora_map` (view Europe, with the option to switch views), `aurora.city_table` (chance per city, darkness). Hero answer: the best place tonight and the chance for Hamburg/Berlin.
- Go deeper: how it is computed (geomagnetic latitude, Kp needed per city).

### 3 · Why
- Explanation of the current forecast: `explain.attribution` + `explain.waterfall` (inputs pushing up/down), `explain.occlusion_in_time` + `time_heatmap` (which minutes mattered).
- Solar wind of the input window: `charts.solar_wind_figures` (Bz, speed, density), with a plain-language reading of each panel.
- Glossary block: Bz south, speed, density.

### 4 · Sun to Earth (story)
- Scroll story in four chapters, each with a clip (MP4, loop) and two or three sentences:
  1. **The knot snaps:** flare + CME.
  2. **Bz south opens the door:** reconnection.
  3. **Path of least resistance:** ground currents.
  4. **Faster than expected:** history and the ~1 h warning.
- The clips live in `assets/clips/` (copied from `SolarSentinel/_visuals/animation`).
- Between chapters: the three messengers (light 8 min, particles, CME 1–3 days) as a small static timeline; the L1 travel time.
- End: "This last hour is what Solar Sentinel forecasts" → link to Now.

### 5 · Replay
- `replay.kp_animation`, `replay.solar_wind_animation`, featured storms (`assets.featured_storms`, `assets.replay_forecasts`, `assets.replay_solar_wind`) and the historic period selector (`assets.history_*`), as in `views/replay.py`.
- Hero answer for May 2024: "warned X of Y storm blocks".

### 6 · What-if lab
- A simplified version of `views/whatif.py` and `views/scenarios.py`: presets + 3 sliders (Bz, speed, density). Output: big Kp + G-class + storm yes/no. Also the sensitivity map (`charts.sensitivity_map`).
- Go deeper: modify a real storm, the 3D surface.

### 7 · Track record
- Three numbers:
  - smaller error than persistence (RMSE);
  - storms detected (`storm_event_summary`);
  - HSS ours vs NOAA (`swpc_comparison`).
- "How often was it right at this level?" (`trackrecord`).
- Honest limits: strongest storms about 1 Kp too low; interval too narrow in storms (`rmse_by_kp_level`, `coverage_by_kp_level`).
- Go deeper: ranking with 95 % CI (`charts.ranking`), Murphy, Taylor, reliability (`verification`), storm detection (`storms`), downloads.

### 8 · Method
- Pipeline picture: data → cleaning → targets/baselines → 13 models → pre-registered test → live app. Each step gets one sentence and one number.
- Why GRU (vs LightGBM, foundation models), how the uncertainty is made (seed ensemble + quantiles + rules), honest limits.
- Content source: `views/method.py`, `views/findings.py` (hypotheses), `views/team.py` ("What we did").

### 9 · Data
- Sources (NASA OMNI 1995–2026, GFZ Kp, NOAA RTSW, NOAA SWPC 3-day), what each measures, cadence, coverage.
- Storm calendar 2021–2026 (`storms.storm_calendar`), Kp distribution of the test period (from `ui.evaluation()`).
- Credits: models, evaluation and original app by Nooshin; real-time data pipeline by Alex.

### 10 · Storm history
- Timeline 1859 · 1921 · 1972 · 1989 · 2003 · 2012 (near miss) · May 2024.
  - Facts kept to what is well documented (`assets.historic_storms` holds the project's own list); no unverified numbers.
- Below: the storms in the data, 2021–2026 (`storms.storm_ridgeline`, strongest 12).

## Two app proposals (if time allows)

- **A · Guided pages** (favourite, deployed): the multi-page app above.
- **B · One scroll:** the same modules in one long page, `streamlit_app_story.py`. It costs little because every module is a `render()` function.
