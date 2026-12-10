# Übergabe – Solar Sentinel (Nachtlauf 10./11.12.2026)

## Was fertig ist
- **10 Seiten in 4 Gruppen**:
  - Forecast: Now, Aurora map, Why this forecast
  - Story: Sun to Earth, Storm history
  - Evidence: Track record, Storm replay, What-if lab
  - Behind it: Method, Data
- **Handy-Seite** (`modules/mobile.py`): Handys bekommen sie automatisch. Mit `?view=desktop` oder `?view=mobile` lässt sich umschalten.
- **Team-Seite als Reserve**: nur über `/team` erreichbar, nicht im Menü. Sie zeigt das Teambild und alle drei mit Vornamen, nur Karl mit vollem Namen.
- **Design im Stil des Final-Decks**:
  - Navy, ein Akzent Amber, Diagramme auf hellen Karten;
  - Regeln in `docs/DESIGN.md`, CSS in `kit/style.css`.
- **Karls Figur als Erklärer** auf drei Seiten: Story (erklärt), Why (Lupe), Track record (rechnet).
- **Die 4 Remotion-Clips** laufen auf „Sun to Earth“ (`assets/clips/`).
- **Rechnungen**: Modelle, Daten und Rechnungen in `core/` sind unverändert, die Prüfsummen sind gültig.

## Wie jede Seite gebaut ist
Jede Seite folgt derselben Reihenfolge:
1. Frage als Titel und Antwort in einem Satz.
2. Ein Blickfang.
3. Höchstens drei Diagrammkarten, jede mit „Takeaway“ und Quelle.
4. „Go deeper“-Aufklapper für die Details.
5. Eine ehrliche Grenze.
6. Quellen.

## Vor dem Vortrag
- **Deploy** läuft automatisch: Das Repo ist mit Streamlit Community Cloud verbunden, jeder Push auf `main` baut neu.
- **Why this forecast** und **What-if lab** brauchen beim ersten Aufruf nach einem Neustart über 40 s (Erklärung und Raster werden gerechnet). Beide Seiten vorher einmal öffnen, dann sind sie gecacht.
- **Bei ruhigem Wetter** (Kp 1) zeigen viele Live-Zahlen 0 %. Das stimmt, wirkt aber leer. Für die Präsentation eignet sich **Storm replay** mit Mai 2024.

## Nach der Abnahme geändert (11.12.)
- **Startseite:** erklärt jetzt Kp und L1.
- **Track record:** vergleicht fair mit NOAA (1 h gegen 2,5–11,5 h Vorlauf) und zeigt die Fehlalarme.
- **Storm history:** „Kleine Stürme etwa einmal pro Woche“ statt „selten“.
- **Data:** SYM-H und AE sind als Zusatz-Ziele benannt, nicht als Eingaben.
- **Method:**
  - „10 Modelle und 3 Baselines“;
  - die Lückenfüllung ist beschrieben;
  - der Unterschied zwischen dem vorregistrierten GRU und dem Ensemble der App ist genannt.
- **G-Stufen-Chips** beginnen jetzt an der Sturmlinie Kp 5− (4,67). Vorher konnte „G1“ neben „No storm expected“ stehen.
- **Feste Zahlen** (Anzahl Testblöcke, Anzahl Prognosen, NOAA-Vergleich) werden aus den Daten berechnet.
- **Geschichtstexte** geprüft: 1859 „bis in die Karibik“ statt „nahe dem Äquator“, 1972 „unter 15 Stunden“.

## Bewusst nicht gemacht
- Die zweite App-Variante (eine lange Scrollseite): Die zehn Seiten gingen vor.
- Holdout 2026 hat noch kein Ergebnis in der App („scored after the course“).

## Lokal starten
```powershell
streamlit run streamlit_app.py
```
