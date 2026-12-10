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

## Offen / zu prüfen
- **Deploy auf Streamlit Community Cloud**:
  - braucht deinen Login;
  - New app → `TokioKral/random_navigator`, Branch `main`, Datei `streamlit_app.py`, Python 3.14;
  - danach baut jeder Push neu.
- **Die Geschichtstexte** (1859, 1921, 1972, 1989, 2012) sind gängiges Wissen, aber nicht mit Quellen im Projekt belegt. Vor dem Vortrag einmal querlesen.
- Bei ruhigem Wetter (Kp 1) zeigen viele Live-Zahlen 0 %. Das stimmt, wirkt aber leer. Für die Präsentation lohnt sich die Storm-Replay-Seite (Mai 2024).
- Die zweite App-Variante (eine lange Scrollseite) habe ich nicht gebaut.

## Lokal starten
```powershell
streamlit run streamlit_app.py
```
