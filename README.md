# SunAmp – SolarSentinel web app with mobile view

Live forecast of geomagnetic storms: the Kp index of the next 3-hour block, about one hour ahead, from the solar
wind measured at L1. With a what-if lab, storm replays, the evaluation and the key findings.

**On a phone** the app shows one page that answers three questions: *Is a storm coming?* (with a map of where the
aurora may be seen) · *What is driving it?* · *Can I trust it?* **On a computer** it shows the full page menu.

## Run locally

```powershell
pip install -r requirements.txt
streamlit run streamlit_app.py
```

- Phone view on a computer: `http://localhost:8501/?view=mobile` (back with `?view=desktop`).
- On a real phone in the same Wi-Fi: the *Network URL* that Streamlit prints.

## Deploy (Streamlit Community Cloud)

New app → this repository, branch `main`, main file `streamlit_app.py`, Python 3.14.
Community Cloud reads `requirements.txt`, `packages.txt` (system library for LightGBM) and `.streamlit/config.toml`
from the repository root. Every push to `main` updates the app.

## The mobile switch

One line in `streamlit_app.py`:

```python
MOBILE_VIEW = True   # False: every visitor gets the desktop pages
```

Phones are recognised by the word "Mobi" that every phone browser sends in its name (User-Agent).
Tablets count as computers.

## Folder

| | |
|---|---|
| `streamlit_app.py` | entry point: checks the files, picks phone or desktop pages |
| `views/` | the pages; `mobile.py` is the phone page |
| `core/` | model code (NumPy GRU ensembles, LightGBM), live data, scenarios, charts |
| `model/`, `data/` | trained models and results; every file is listed with its SHA-256 checksum in `manifest.json`, which the app checks at start |
| `.gitattributes` | keeps all files byte for byte, so the checksums stay valid after a git checkout |

## Sources

- Data: NASA OMNI (solar wind, 1995–2026), GFZ Potsdam (Kp index), NOAA SWPC (real-time solar wind and 3-day forecast).
- Models, evaluation and the original web app: Nooshin (SolarSentinel team). Real-time data pipeline: Alex.
- Research prototype, not an official space weather forecast. For official forecasts see
  [NOAA SWPC](https://www.swpc.noaa.gov) and [GFZ](https://kp.gfz.de).
