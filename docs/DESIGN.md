# Solar Sentinel – Design system

Status: proposal for the rebuild, 2026-12-10. Prototype: `SunAmp_work/prototype/index.html` (Now) and `story.html` (one story chapter). Prototype `ss.css` = the CSS block below, byte for byte.

The look comes from the team deck: navy night sky, cream letter-spaced labels, bold white titles, one amber accent, light chart panels. The app is quieter than the deck: smaller labels, more air, one focal element per page.

## 1. Principles

1. **One answer per page.** Every page opens with a question as title and its answer in one sentence. The answer card (or the one chart) is the focal point; everything else is smaller and below.
2. **Navy for words, light panels for data.** Text lives on navy; every Plotly chart lives on a `#fbfaf8` panel with its existing light template. Never a dark chart.
3. **One accent.** Amber `#ffb547` marks "where you are / what matters" (kicker number, rule, active nav, current step, primary button). Red `#c8382c` means storm and only storm.
4. **Depth on demand.** Detail goes into "Go deeper" expanders below the takeaway, never above it. A newcomer reads hero + answer + takeaway and has the story.
5. **Projector first.** Body 18 px, labels at least 13 px, all text ≥ 4.5:1, marks ≥ 3:1. No hairlines under 1 px, no grey-on-grey.
6. **Every number has a source and a limit.** Figure cards end in a source line; each page has at most one limit note.

## 2. Colour tokens

Contrast measured against page `#3a4560` / card `#2b3349`.

| Token | Hex | Role | Contrast |
|---|---|---|---|
| `--ss-bg` | `#3a4560` | page background (deck navy) | – |
| `--ss-bg-deep` | `#2c3550` | sidebar | – |
| `--ss-card` | `#2b3349` | answer card, guide bubble (deck card on navy, flattened) | – |
| `--ss-line` | `rgba(216,199,187,.22)` | card borders, rules | decorative |
| `--ss-text` | `#fbfaf8` | titles, big numbers | 9.2 / 12.0 |
| `--ss-soft` | `#e9e6e2` | body text | 7.7 / 10.1 |
| `--ss-muted` | `#c9c2bb` | captions, units, ticks | 5.4 / 7.1 |
| `--ss-beige` | `#d8c7bb` | H3, expander titles, emphasis | 5.8 / 7.7 |
| `--ss-chrome` | `#f1e7dc` | kicker labels, footer brand | 7.8 / 10.3 |
| `--ss-accent` | `#ffb547` | the one accent | 5.4 / 7.2 |
| `--ss-red` | `#c8382c` | storm. **Only as a fill** with white text (5.0:1); as text on navy it fails (1.8) | – |
| `--ss-panel` | `#fbfaf8` | figure card (deck chart panel) | – |
| `--ss-ink` / `--ss-ink-muted` | `#1f2430` / `#5f6573` | text on the panel (= `theme.INK`, `theme.MUTED`) | 14.9 / 5.6 |

**Kp / G ramp on navy** (for marks on navy: timeline dots, the scale bar, map legend). All ≥ 3:1 on `#3a4560`, so they work as marks; use them as text only at ≥ 24 px bold. Charts on light panels keep `theme.KP_SCALE`.

| Kp | Level | Token | Hex | vs bg |
|---|---|---|---|---|
| 0–2 | quiet | `--ss-quiet` | `#9fd3b0` | 5.6 |
| 3 | unsettled | `--ss-unsettled` | `#f6d77a` | 6.8 |
| 4 | active | `--ss-active` | `#ffb547` | 5.4 |
| 5 | G1 minor | `--ss-g1` | `#ff9f5a` | 4.7 |
| 6 | G2 moderate | `--ss-g2` | `#ff7f50` | 3.8 |
| 7 | G3 strong | `--ss-g3` | `#ff6b5b` | 3.4 |
| 8 | G4 severe | `--ss-g4` | `#f07ab0` | 3.7 |
| 9 | G5 extreme | `--ss-g5` | `#c39bf0` | 4.2 |

Above red the ramp turns magenta/violet instead of darker red, because dark reds vanish on navy (aurora colours, too). Always pair colour with a word (G1, "storm").

**Status colours** (answer card left border, `.ss-chip`): quiet = `--ss-quiet` (Kp < 4), active = `--ss-active` (Kp 4 to 4.67), storm = `--ss-red` fill (Kp ≥ 5−, i.e. ≥ 4.667, same rule as `theme.g_class`).

## 3. Type

Fira Sans (text) + Poppins (labels only), Google Fonts via `@import`; fallback Segoe UI / Arial.

| Style | Font | Size desktop / phone | Weight | Spacing | Colour |
|---|---|---|---|---|---|
| Kicker | Poppins, UPPERCASE | 13 / 13 px | 500 (number 600 amber) | .28em | chrome |
| H1 `.ss-title` | Fira Sans | 44 / 32 px, lh 1.1 | 700 | −.01em | text |
| Lede `.ss-lede` | Fira Sans | 20 / 18 px, lh 1.5, max 60ch | 400 | 0 | soft |
| H2 `.ss-h2` | Fira Sans | 26 / 22 px | 700 | 0 | text |
| H3 / card title | Fira Sans | 20 px | 600 | 0 | text or beige |
| Body | Fira Sans | 18 / 17 px, lh 1.55 | 400 | 0 | soft |
| Caption / source | Fira Sans | 13–14 px | 400 | 0 | muted |
| Big number | Fira Sans, tabular | 72 / 56 px, lh 1 | 700 | 0 | text |
| KPI number | Fira Sans, tabular | 34 / 26 px | 600 | 0 | text |

## 4. Space, radius, borders

- Spacing scale: **4 · 8 · 12 · 16 · 24 · 32 · 48 · 72 px**. Between page blocks always 32 px; before an H2 48 px; content max width 1120 px.
- Radius: **6** chips, buttons-small · **12** KPI tiles, expanders, bubbles · **16** answer card, figure card, media. No pills (no 999px radius anywhere).
- Borders: 1 px `--ss-line`. Accent borders: 3–4 px left edge only (answer card status, active nav, notes).
- Shadow: only the answer card (`0 24px 48px rgba(10,14,26,.28)`), to lift the focal point. Nothing else casts a shadow.

## 5. Components

Every class below is in the CSS block (section 9). Streamlit snippets assume `st.html(...)` for HTML blocks.

**Page hero** `.ss-hero` > `.ss-kicker` (with `<span class="n">` for the chapter/number in amber) + `h1.ss-title` (a question or a claim) + `.ss-rule` + `p.ss-lede` (the one-sentence answer). Replaces `ui.page_header`.

**Answer card** `section.ss-answer.is-quiet|is-active|is-storm` > `p.ss-answer__label.ss-kicker` (time block) + `div` (`p.ss-answer__verdict` "No storm expected", `p.ss-answer__meta` with `.ss-chip` + range + update time) + `p.ss-answer__kp` (`<b>2+</b><span>Kp forecast (2.3)</span>`) + optional `.ss-scale` (`.ss-scale__bar` with `.ss-scale__mark style="left:{kp/9*100}%"`, `.ss-scale__ticks`). One per page at most; only on Now, Replay and What-if.

**Status chip** `span.ss-chip.is-quiet|is-active|is-storm`: square corners (6 px), outline; storm is the only filled one.

**KPI tile row** `div.ss-kpis` > `div.ss-kpi` > `p.ss-kpi__label`, `p.ss-kpi__value` (with `span.ss-kpi__unit`), `p.ss-kpi__note` (what is normal). Build the whole row as **one** `st.html` block, not `st.columns`, so it stays 2-up on phones. Max 4 tiles.

**Figure card** = `st.container(key="ss-fig-NAME")` (Streamlit adds the class `st-key-ss-fig-<name>`; the CSS matches `[class*="st-key-ss-fig"]`):
```python
with st.container(key="ss-fig-kp24"):
    st.html('<p class="ss-fig__title">Kp over the last 24 hours and the next block</p>')
    st.plotly_chart(fig, width="stretch", config=PLOT_CONFIG, theme=None)
    st.html('<p class="ss-fig__take"><b>Takeaway:</b> …</p><p class="ss-fig__source">Source: …</p>')
```
`theme=None` is **required** on every `st.plotly_chart` (today `ui.show` and `views/live.py:85` omit it): with `base="dark"` Streamlit's chart theme would otherwise repaint the light template. The chart's own `title` should be empty; the card title replaces it.

**Go deeper** = plain `st.expander("Go deeper: <question>")`. Styled globally (`[data-testid="stExpander"]`): no fill, thin border, amber +/−, beige title. Title always starts with "Go deeper:" and is a question. Collapsed by default.

**Callout / limit note** `p.ss-note` (beige edge; for "why it matters") or `p.ss-note.is-limit` (muted edge; for honest limits). Starts with `<b>Limit:</b>` or `<b>Why it matters:</b>`. One per page.

**Step / timeline** `ol.ss-steps` > `li.ss-step` (`.is-now` for the highlighted step) > `p.ss-step__n` (small label "Step 2 · our model"), `p.ss-step__title`, `p.ss-step__text`. Used for story steps, method pipeline and the storm-history timeline (then `.ss-step__n` holds the date and a `.ss-chip` the G level).

**Guide bubble** `div.ss-guide` > `img.ss-guide__img` (base64 data URI, 88 px light tile, cropped to the upper body) + `p.ss-guide__text`. Karl's figure only, **max one per page, only on three pages**, always saying something a newcomer needs (an analogy), never decoration:
- Story pages → *explaining* (finger up): the analogy of the chapter.
- Why this forecast → *searching* (magnifier): "what the model looked at".
- Track record → *calculating*: how the score is computed in one sentence.
Not on Now, Map, Data, Method: the answer is the hero there. Crops (from `chars/sheet.png`, 2× upscaled) are in `SunAmp_work/prototype/img/karl_{explain,search,calc}.png`; the sheet is only 720 px wide, so never show them larger than ~120 px.

**Media** `.ss-media` (16:9 frame for the 4 story clips, `st.video` or an `<img>`/`<video>` inside `st.html`) + `p.ss-media__cap`.

**Pager** `nav.ss-pager` > `a` (previous) + `a.is-next` (next chapter, amber edge). Build it with `st.html` links to the page URL paths (`st.page_link` cannot take these classes). Such links reload the page and start a new session, which is fine for story chapters; use `st.page_link` where state must survive.

**Footer** `footer.ss-footer` > `p.ss-kicker` "Solar Sentinels" + `p` with data sources. Thin amber rule above (deck footer).

**Navigation** `st.navigation(pages, position="sidebar")` with three sections, max 4 pages each:
- **Forecast**: Now · Aurora map · Why this forecast
- **Understand**: Sun → L1 → Earth · Storm history · Storm replay · What-if lab
- **Trust**: Track record · Method · Data

Sidebar `#2c3550`; section headers as kickers; active page = amber left edge + 10 % amber tint. No icons (they add noise on a projector), no emoji.

## 6. Page anatomy (every page, this order)

1. Hero: kicker (section · page) → H1 question → rule → one-sentence answer.
2. Focal element: answer card **or** the single most important figure card.
3. Supporting facts: KPI row (optional, ≤ 4) or steps.
4. Further figure cards (each: title, chart, takeaway, source). Max 3 per page; more goes into tabs or another page.
5. "Go deeper" expanders (0–3).
6. One limit note.
7. Footer with sources.

Guide bubble, if any, goes directly under the hero. Controls (sliders, date pickers) go directly above the figure they change, never in the sidebar.

## 7. Mobile rules (≤ 640 px)

- Streamlit stacks `st.columns`; design for that: never put two charts side by side on purpose.
- H1 32 px, big number 56 px, answer card one column (number under the verdict).
- KPIs stay 2-up (one `st.html` grid). Max 4 tiles, so 2 rows.
- Charts: `height=320`, legend below, `margin=dict(l=40, r=12, t=16, b=60)`; `staticPlot` for maps (no accidental pan by thumb).
- Guide image 56 px. Expanders full width. Main padding 16 px.
- The sidebar becomes Streamlit's menu button; the Now page must make sense without opening it.

## 8. `.streamlit/config.toml`

```toml
[theme]
base = "dark"
primaryColor = "#ffb547"
backgroundColor = "#3a4560"
secondaryBackgroundColor = "#2b3349"
textColor = "#fbfaf8"
font = "sans-serif"
# available since Streamlit 1.44; drop a line if Streamlit warns
borderColor = "#5a5f70"
linkColor = "#ffb547"
baseRadius = "12px"
showWidgetBorder = true

[theme.sidebar]
backgroundColor = "#2c3550"
secondaryBackgroundColor = "#3a4560"

[browser]
gatherUsageStats = false
```
Fonts come from the CSS `@import` (Fira Sans overrides `font = "sans-serif"`). `primaryColor` amber drives sliders, focus rings and primary buttons; text on amber must be navy (7.2:1). Check the primary button once; if its text is white, add `button[kind="primary"] { color: #2b3349; }` to the CSS.

## 9. CSS (inject once in `streamlit_app.py`: `st.html("<style>" + CSS + "</style>")` before `pg.run()`)

```css
/* Solar Sentinel design system. Source of truth: SunAmp/docs/DESIGN.md (this file is a copy of its CSS block). */
@import url("https://fonts.googleapis.com/css2?family=Fira+Sans:wght@400;500;600;700&family=Poppins:wght@500;600&display=swap");

:root {
  --ss-bg: #3a4560; --ss-bg-deep: #2c3550; --ss-card: #2b3349; --ss-line: rgba(216, 199, 187, .22);
  --ss-text: #fbfaf8; --ss-soft: #e9e6e2; --ss-muted: #c9c2bb; --ss-beige: #d8c7bb; --ss-chrome: #f1e7dc;
  --ss-accent: #ffb547; --ss-red: #c8382c; --ss-panel: #fbfaf8; --ss-ink: #1f2430; --ss-ink-muted: #5f6573;
  --ss-quiet: #9fd3b0; --ss-unsettled: #f6d77a; --ss-active: #ffb547;
  --ss-g1: #ff9f5a; --ss-g2: #ff7f50; --ss-g3: #ff6b5b; --ss-g4: #f07ab0; --ss-g5: #c39bf0;
  --ss-r-sm: 6px; --ss-r: 12px; --ss-r-lg: 16px;
  --ss-sans: "Fira Sans", "Segoe UI", Arial, sans-serif; --ss-label: "Poppins", "Segoe UI", Arial, sans-serif;
}

/* ---------- Streamlit shell ---------- */
.stApp, [data-testid="stAppViewContainer"] {
  background-color: var(--ss-bg);
  /* quiet starfield: a few fixed points, no image request */
  background-image:
    radial-gradient(1px 1px at 12% 18%, rgba(255,255,255,.35) 50%, transparent 51%),
    radial-gradient(1px 1px at 78% 9%, rgba(255,255,255,.28) 50%, transparent 51%),
    radial-gradient(1.5px 1.5px at 64% 72%, rgba(255,255,255,.22) 50%, transparent 51%),
    radial-gradient(1px 1px at 33% 88%, rgba(255,255,255,.25) 50%, transparent 51%),
    radial-gradient(1px 1px at 90% 55%, rgba(255,255,255,.3) 50%, transparent 51%),
    radial-gradient(1200px 600px at 85% -10%, rgba(255,181,71,.07), transparent 60%);
  background-attachment: fixed;
  color: var(--ss-soft); font-family: var(--ss-sans);
}
[data-testid="stHeader"] { background: transparent; }
[data-testid="stMainBlockContainer"] { max-width: 1120px; padding: 48px 48px 72px; }
.stApp { font-size: 18px; line-height: 1.55; }
[data-testid="stMarkdownContainer"] p, [data-testid="stMarkdownContainer"] li { font-size: 18px; line-height: 1.55; }
.stApp h1, .stApp h2, .stApp h3 { font-family: var(--ss-sans); color: var(--ss-text); }
[data-testid="stPlotlyChart"] { background: transparent; }

/* navigation (st.navigation, position="sidebar") */
[data-testid="stSidebar"] { background: var(--ss-bg-deep); border-right: 1px solid var(--ss-line); }
[data-testid="stSidebarNav"] { padding-top: 8px; }
[data-testid="stNavSectionHeader"] {
  font-family: var(--ss-label); font-size: 12px; font-weight: 500; letter-spacing: .28em; text-transform: uppercase;
  color: var(--ss-muted); margin: 24px 0 6px; padding-left: 12px;
}
[data-testid="stSidebarNavLink"] {
  display: block; border-radius: var(--ss-r-sm); padding: 8px 12px; border-left: 3px solid transparent;
  color: var(--ss-soft); text-decoration: none; font-size: 16px;
}
[data-testid="stSidebarNavLink"] span { color: inherit; }
[data-testid="stSidebarNavLink"]:hover { background: rgba(255,255,255,.05); color: var(--ss-text); }
[data-testid="stSidebarNavLink"][aria-current="page"] {
  background: rgba(255,181,71,.10); border-left-color: var(--ss-accent); color: var(--ss-text); font-weight: 600;
}

/* "go deeper": every st.expander */
[data-testid="stExpander"] details {
  background: transparent; border: 1px solid var(--ss-line); border-radius: var(--ss-r); margin: 8px 0 24px;
}
[data-testid="stExpander"] summary {
  padding: 14px 20px; font-size: 16px; font-weight: 600; color: var(--ss-beige); cursor: pointer; list-style: none;
}
[data-testid="stExpander"] summary::-webkit-details-marker { display: none; }
[data-testid="stExpander"] summary::before { content: "+"; display: inline-block; width: 20px; color: var(--ss-accent); font-weight: 700; }
[data-testid="stExpander"] details[open] summary::before { content: "\2212"; }
[data-testid="stExpander"] summary:hover { color: var(--ss-text); }
[data-testid="stExpanderDetails"] { padding: 0 20px 18px 40px; color: var(--ss-soft); }

/* keyboard focus, everywhere */
.stApp a:focus-visible, .stApp summary:focus-visible, .stApp button:focus-visible {
  outline: 2px solid var(--ss-accent); outline-offset: 2px;
}

/* ---------- page hero ---------- */
.ss-hero { margin: 0 0 32px; }
.ss-kicker {
  font-family: var(--ss-label); font-size: 13px; font-weight: 500; letter-spacing: .28em; text-transform: uppercase;
  color: var(--ss-chrome); margin: 0;
}
.ss-kicker .n { color: var(--ss-accent); font-weight: 600; }
.ss-title { font-size: 44px; line-height: 1.1; font-weight: 700; color: var(--ss-text); margin: 12px 0 0; letter-spacing: -.01em; }
.ss-rule { width: 56px; height: 3px; background: var(--ss-accent); margin: 20px 0 0; }
.ss-lede { font-size: 20px; line-height: 1.5; color: var(--ss-soft); margin: 20px 0 0; max-width: 60ch; }

/* ---------- answer card: the one focal element ---------- */
.ss-answer {
  background: var(--ss-card); border: 1px solid var(--ss-line); border-left: 4px solid var(--ss-quiet);
  border-radius: var(--ss-r-lg); padding: 32px 36px; margin: 0 0 32px;
  box-shadow: 0 24px 48px rgba(10, 14, 26, .28);
  display: grid; grid-template-columns: 1fr auto; gap: 8px 40px; align-items: end;
}
.ss-answer.is-active { border-left-color: var(--ss-active); }
.ss-answer.is-storm { border-left-color: var(--ss-red); }
.ss-answer__label { grid-column: 1 / -1; margin: 0; }
.ss-answer__verdict { font-size: 36px; line-height: 1.15; font-weight: 700; color: var(--ss-text); margin: 4px 0 0; }
.ss-answer__meta { font-size: 16px; color: var(--ss-muted); margin: 10px 0 0; }
.ss-answer__kp { text-align: right; margin: 0; }
.ss-answer__kp b { display: block; font-size: 72px; line-height: 1; font-weight: 700; color: var(--ss-text); font-variant-numeric: tabular-nums; }
.ss-answer__kp span { font-size: 14px; color: var(--ss-muted); }
.ss-scale { grid-column: 1 / -1; margin-top: 20px; }
.ss-scale__bar {
  position: relative; height: 8px; border-radius: 4px;
  background: linear-gradient(90deg, var(--ss-quiet) 0 33%, var(--ss-unsettled) 33% 44%, var(--ss-active) 44% 52%,
    var(--ss-g1) 52% 63%, var(--ss-g2) 63% 74%, var(--ss-g3) 74% 85%, var(--ss-g4) 85% 96%, var(--ss-g5) 96% 100%);
}
.ss-scale__mark {
  position: absolute; top: -6px; width: 4px; height: 20px; margin-left: -2px; border-radius: 2px;
  background: var(--ss-text); box-shadow: 0 0 0 2px var(--ss-card);
}
.ss-scale__ticks { display: flex; justify-content: space-between; font-size: 13px; color: var(--ss-muted); margin-top: 8px; }

/* status chip: square-cornered, never a pill */
.ss-chip {
  display: inline-block; font-size: 13px; font-weight: 600; letter-spacing: .04em; padding: 3px 8px;
  border-radius: var(--ss-r-sm); border: 1px solid currentColor; vertical-align: middle;
}
.ss-chip.is-quiet { color: var(--ss-quiet); }
.ss-chip.is-active { color: var(--ss-active); }
.ss-chip.is-storm { color: #fff; background: var(--ss-red); border-color: var(--ss-red); }

/* ---------- KPI tile row (one st.html block, not st.columns, so it stays 2-up on phones) ---------- */
.ss-kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 16px; margin: 0 0 32px; }
.ss-kpi { border: 1px solid var(--ss-line); border-radius: var(--ss-r); padding: 16px 20px; background: rgba(43, 51, 73, .55); }
.ss-kpi__label { font-size: 14px; color: var(--ss-muted); margin: 0; }
.ss-kpi__value { font-size: 34px; line-height: 1.15; font-weight: 600; color: var(--ss-text); margin: 6px 0 0; font-variant-numeric: tabular-nums; }
.ss-kpi__unit { font-size: 16px; font-weight: 400; color: var(--ss-muted); margin-left: 4px; }
.ss-kpi__note { font-size: 14px; color: var(--ss-muted); margin: 4px 0 0; }

/* ---------- figure card: st.container(key="ss-fig-NAME") holding title, Plotly chart, takeaway, source ---------- */
[class*="st-key-ss-fig"] {
  background: var(--ss-panel); border-radius: var(--ss-r-lg); padding: 24px 24px 18px; margin: 0 0 32px; gap: 8px;
}
[class*="st-key-ss-fig"] [data-testid="stMarkdownContainer"] p, [class*="st-key-ss-fig"] [data-testid="stMarkdownContainer"] li { color: var(--ss-ink); }
.ss-fig__title { font-size: 20px; font-weight: 700; color: var(--ss-ink); margin: 0; }
.ss-fig__take { font-size: 17px; color: var(--ss-ink); margin: 4px 0 0; }
.ss-fig__take b { color: var(--ss-ink); }
.ss-fig__source { font-size: 13px; color: var(--ss-ink-muted); margin: 8px 0 0; border-top: 1px solid #e3e6ec; padding-top: 10px; }

/* ---------- section heading inside a page ---------- */
.ss-h2 { font-size: 26px; line-height: 1.2; font-weight: 700; color: var(--ss-text); margin: 48px 0 16px; }

/* ---------- callout / limit note ---------- */
.ss-note {
  border-left: 3px solid var(--ss-beige); padding: 4px 0 4px 18px; margin: 0 0 32px; max-width: 70ch;
  font-size: 16px; line-height: 1.5; color: var(--ss-soft);
}
.ss-note b { color: var(--ss-beige); font-weight: 600; }
.ss-note.is-limit { border-left-color: var(--ss-muted); }
.ss-note.is-limit b { color: var(--ss-chrome); }

/* ---------- step / timeline ---------- */
.ss-steps { list-style: none; margin: 0 0 32px; padding: 0; border-left: 2px solid var(--ss-line); }
.ss-step { position: relative; padding: 0 0 24px 28px; }
.ss-step::before {
  content: ""; position: absolute; left: -7px; top: 6px; width: 12px; height: 12px; border-radius: 3px;
  background: var(--ss-bg); border: 2px solid var(--ss-beige);
}
.ss-step.is-now::before { background: var(--ss-accent); border-color: var(--ss-accent); }
.ss-step__n { font-family: var(--ss-label); font-size: 12px; letter-spacing: .24em; text-transform: uppercase; color: var(--ss-muted); margin: 0; }
.ss-step.is-now .ss-step__n { color: var(--ss-accent); }
.ss-step__title { font-size: 20px; font-weight: 600; color: var(--ss-text); margin: 2px 0 0; }
.ss-step__text { font-size: 17px; color: var(--ss-soft); margin: 4px 0 0; max-width: 62ch; }

/* ---------- guide bubble: Karl's figure + one or two sentences ---------- */
.ss-guide { display: grid; grid-template-columns: 88px 1fr; gap: 20px; align-items: center; margin: 0 0 32px; }
.ss-guide__img {
  width: 88px; height: 88px; border-radius: var(--ss-r); background: var(--ss-panel);
  object-fit: cover; object-position: 50% 8%;
}
.ss-guide__text {
  position: relative; background: var(--ss-card); border: 1px solid var(--ss-line); border-radius: var(--ss-r);
  padding: 14px 18px; margin: 0; font-size: 17px; line-height: 1.5; color: var(--ss-soft);
}
.ss-guide__text::before {
  content: ""; position: absolute; left: -7px; top: calc(50% - 6px); width: 12px; height: 12px; transform: rotate(45deg);
  background: var(--ss-card); border-left: 1px solid var(--ss-line); border-bottom: 1px solid var(--ss-line);
}
.ss-guide__text b { color: var(--ss-beige); }

/* ---------- media (story clips) ---------- */
.ss-media { width: 100%; aspect-ratio: 16 / 9; display: block; border-radius: var(--ss-r-lg); border: 1px solid var(--ss-line); background: #141822; margin: 0 0 12px; }
.ss-media__cap { font-size: 14px; color: var(--ss-muted); margin: 0 0 32px; }

/* ---------- prev / next between story chapters ---------- */
.ss-pager { display: flex; justify-content: space-between; gap: 16px; margin: 40px 0 0; }
.ss-pager a { color: var(--ss-beige); text-decoration: none; font-size: 16px; border: 1px solid var(--ss-line); border-radius: var(--ss-r); padding: 12px 18px; }
.ss-pager a:hover { color: var(--ss-text); border-color: var(--ss-beige); }
.ss-pager a.is-next { margin-left: auto; color: var(--ss-text); border-color: var(--ss-accent); }

/* ---------- footer with sources ---------- */
.ss-footer {
  margin: 56px 0 0; padding-top: 16px; border-top: 1px solid rgba(255, 181, 71, .45);
  display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px 24px;
}
.ss-footer p { margin: 0; font-size: 13px; line-height: 1.5; color: var(--ss-muted); }
.ss-footer .ss-kicker { font-size: 12px; }
.ss-footer a { color: var(--ss-beige); }

/* ---------- phones ---------- */
@media (max-width: 640px) {
  [data-testid="stMainBlockContainer"] { padding: 24px 16px 48px; }
  [data-testid="stMarkdownContainer"] p, [data-testid="stMarkdownContainer"] li { font-size: 17px; }
  .ss-title { font-size: 32px; }
  .ss-lede { font-size: 18px; }
  .ss-answer { grid-template-columns: 1fr; padding: 24px 20px; }
  .ss-answer__verdict { font-size: 28px; }
  .ss-answer__kp { text-align: left; }
  .ss-answer__kp b { font-size: 56px; }
  .ss-kpis { grid-template-columns: 1fr 1fr; gap: 12px; }
  .ss-kpi { padding: 12px 14px; }
  .ss-kpi__value { font-size: 26px; }
  [class*="st-key-ss-fig"] { padding: 16px 12px 12px; border-radius: var(--ss-r); }
  .ss-guide { grid-template-columns: 56px 1fr; gap: 14px; }
  .ss-guide__img { width: 56px; height: 56px; }
  .ss-h2 { font-size: 22px; margin-top: 36px; }
}
/* no entrance animation: Streamlit reruns (live page every 5 min) would replay it */
```

DOM hooks used and how sure I am: `stAppViewContainer`, `stHeader`, `stMainBlockContainer`, `stSidebar`, `stSidebarNav`, `stSidebarNavLink`, `stExpander` / `stExpanderDetails`, `stPlotlyChart`, `stMarkdownContainer` and the `st-key-<key>` class are stable in 1.4x–1.6x. **Check in the running app**: `stNavSectionHeader` (section headers) and `aria-current="page"` on the active nav link; if the active link has no such attribute, match Streamlit's active style instead (inspect once in DevTools).

## 10. Do / Don't

- **Do** title every page with the question it answers; put the answer in the first sentence.
- **Do** keep every chart on a light figure card with `theme=None`.
- **Do** write a takeaway sentence under every chart ("Takeaway: …"), with the number in it.
- **Do** show Kp as the official thirds ("2+") big and the decimal small.
- **Do** say what is normal next to every live value ("calm is below 500").
- **Don't** use red for anything but storms; no red buttons, no red headers.
- **Don't** use pills, gradients on cards, icons in headings, emoji, or coloured section bars.
- **Don't** add a second accent colour or colour-code page sections.
- **Don't** put more than one answer card, one guide bubble or one limit note on a page.
- **Don't** animate on load: Streamlit reruns (the live page every 5 min) would replay it.
