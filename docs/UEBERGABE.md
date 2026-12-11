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

## Phase 9 und 10 (11.12., zweiter Durchgang)
- **Variante B:** „Everything on one page“ (Link in der Seitenleiste, `/onepage`). Sechs Stationen in Vortragsreihenfolge: Now, Aurora, Sun to Earth, Track record, May 2024, Method.
- **FAQ-Seite** (`/faq`):
  - 108 Fragen aus Sicht von etwa 50 Zuhörern, gespeichert in `assets/faq.json`.
  - Die ersten 7 sind aufgeklappt, die übrigen findet eine Stichwortsuche, auch mit deutschen Wörtern.
- **Now:** Unter der Prognose-Karte stehen jetzt drei Kacheln:
  - die Streuung der 3 GRU-Netze;
  - die Hp30- und Hp60-Prognose, jeweils der Höchstwert im Block, aus dem Multi-Task-GRU. Dieses Modell war nicht Teil des vorregistrierten Tests.
- **Diagramme:** Die Werkzeugleiste und Zoom per Ziehen sind überall aus. Die Aurora-Karte lässt sich weiter drehen; sie ist größer und hat die Legende unten.
- **Kontrast:** Schalter und Beschriftungen in hellen Karten sind dunkel. Der Regionswechsel der Karte steht außerhalb der Karte.
- **Replay:** Die Play/Pause-Knöpfe verdecken die Zeitangabe nicht mehr.
- **Sternenhintergrund** nur im Hauptbereich (CSS, drei Ebenen kleiner Sterne).
- **Abnahme:** Die Punkte 1–11 sind umgesetzt, unter anderem:
  - Die Warnschwelle wurde auf Out-of-fold-Vorhersagen 1995–2015 festgelegt, nicht auf der Validierung.
  - Die FAQ-Antworten zu RMSE und Accuracy sind geschärft.
  - Historische Replays sind als Trainingsjahre markiert.
  - Holdout 2026 steht jetzt mit RMSE 0,75 in der App.
- **Offen:** Die NOAA-Verhältniszahl und die Persistenz-RMSE werden aus `data/` berechnet; die Abnahme konnte sie nicht prüfen.

## Bewusst nicht gemacht
- Die zweite App-Variante (eine lange Scrollseite): Die zehn Seiten gingen vor.

## Lokal starten
```powershell
streamlit run streamlit_app.py
```
