# SunAmp – Roadmap (dynamisch)

> Stand: 10. Dezember 2026, Version 0. Diese Roadmap darf sich während des Projekts ändern.
> Jede Änderung steht unten im **Änderungsprotokoll**, mit Grund.
> Status: ⬜ offen · 🟨 läuft · ✅ fertig · ⏸ wartet auf Karl

## Ziel

Eine **saubere, allumfassende Streamlit-App**, die Vorhersage, Geschichte, Methode und Daten zeigt. Inhaltlich deckt sie ab, was das Team schon gebaut hat, ist aber **deutlich verständlicher** und grafisch **schlicht und hochwertig**. Sie läuft auf dem Computer und auf dem Handy.

## Leitprinzipien

1. **Eine Frage pro Seite.** Jede Seite beginnt mit ihrer Antwort in einem Satz, danach kommen die Details.
2. **Erst einfach, dann tiefer.** Zuerst Laien-Ebene, dann Fachebene, dann die Rohdaten. Die tieferen Ebenen sind aufklappbar und versteckt nichts.
3. **Ein Blickfang pro Ansicht.** Pro Ansicht ist ein Diagramm oder eine Zahl die Hauptsache, alles andere tritt zurück.
4. **Ehrlich.** Grenzen und Fehler stehen sichtbar neben den Erfolgen.
5. **Modelle und Daten unverändert.** Gebaut wird nur an Darstellung und Struktur. Die Prüfsummen in `manifest.json` bleiben gültig.
6. **Kleinster vollständiger Schritt.** Was es in `core/` schon gibt, wird weiterverwendet und nicht neu gebaut.

## Katalog: alles, was eine solche Web-App zeigen kann

✅ = vorläufige Top 10 (wird in Phase 1 bestätigt oder getauscht)

| # | Möglichkeit | Frage der Nutzer | Top 10 |
|---|---|---|---|
| 1 | **Live-Vorhersage „Jetzt“**: Ampel, Kp, 80-%-Intervall, Sturmwahrscheinlichkeit | Kommt ein Sturm? | ✅ |
| 2 | **Polarlicht-Karte**: wo sichtbar, Chance pro Stadt, Dunkelheit | Kann ich Polarlicht sehen? | ✅ |
| 3 | **Warum diese Vorhersage?** Treiber Bz, Tempo, Dichte; Beitrag jedes Merkmals | Was treibt das gerade? | ✅ |
| 4 | **Geschichte Sonne → L1 → Erde** als Scrollstory mit den 4 Clips | Was passiert da überhaupt? | ✅ |
| 5 | **Sturm-Replay**: Mai 2024 und weitere, Vorhersage gegen echten Verlauf | Hätte es gewarnt? | ✅ |
| 6 | **What-if-Labor**: Sonnenwind selbst einstellen | Ab wann wird es ein Sturm? | ✅ |
| 7 | **Kann ich dem trauen?** Trefferquote, gegen NOAA, gegen „Kp bleibt gleich“ | Wie gut ist das? | ✅ |
| 8 | **Methode in einem Bild**: Daten → Bereinigung → Modelle → Test → Live | Wie wurde das gebaut? | ✅ |
| 9 | **Daten-Explorer**: 31 Jahre Sonnenwind und Kp, Sonnenzyklus, Sturmhäufigkeit | Was steckt in den Daten? | ✅ |
| 10 | **Sturm-Archiv und Zeitstrahl**: 1859 bis heute plus alle Stürme im Datensatz | Wie oft passiert das? | ✅ |
| 11 | Auswirkungen: Stromnetz, GPS, Funk, Satelliten, Flugzeuge je G-Stufe | Was bedeutet G3 für mich? | (in 1 integriert) |
| 12 | Modellvergleich aller 13 Vorhersagen | Warum gerade GRU? | (in 7/8 integriert) |
| 13 | Kalibrierung, Reliability- und Murphy-Diagramme | Stimmen die Wahrscheinlichkeiten? | (in 7, Fachebene) |
| 14 | Grenzen und Fehlerfälle (Stürme zu niedrig, Lücken) | Wo liegt es daneben? | (in 7) |
| 15 | Offizielle NOAA-3-Tage-Vorhersage daneben | Was sagt NOAA? | (in 1) |
| 16 | Live-Sonnenbild (NASA SDO) | Wie sieht die Sonne gerade aus? | (in 1 oder 4) |
| 17 | Glossar: Kp, Bz, G-Skala, L1, CME | Was heißt das Wort? | (überall als Tooltip) |
| 18 | Downloads (CSV) und Zitierhinweis | Kann ich die Daten haben? | (in 9) |
| 19 | Team, Ziele und Quellen | Wer hat das gemacht? | (Fußzeile und Über-Seite) |
| 20 | Handy-Ansicht in 3 Schritten | Kurz unterwegs nachsehen | (Pflicht, kein Top-10-Platz) |
| 21 | Warnungen per E-Mail oder Push | Sag mir Bescheid | ✗ (braucht Server, später) |
| 22 | Öffentliche API (JSON) | Für andere Programme | ✗ (braucht FastAPI, später) |
| 23 | Mehrsprachig (DE/EN) | | ✗ (erst nach Release) |
| 24 | 3D-Erde mit Magnetosphäre | Wow-Effekt | ✗ (viel Aufwand, wenig Erkenntnis) |
| 25 | Vorhersage-Archiv: alle Live-Vorhersagen der letzten Tage | Lag es gestern richtig? | (in 7, wenn Daten da) |

## Phasen

| Phase | Inhalt | Ergebnis (prüfbar) | Werkzeuge und Skills | Status |
|---|---|---|---|---|
| **0 · Klärung** | Roadmap und 7 Fragen an Karl | Antworten liegen vor | – | ✅ |
| **1 · Bestandsaufnahme** | die ursprüngliche App (10 Seiten), Dashboard v1, ihre Version 2, alle Daten und Modelle in `data/` und `model/` sichten; jede Seite bewerten: behalten, verbessern, streichen | `docs/INVENTAR.md` und endgültige Top 10 | rechercheur, Explore | ✅ |
| **2 · Storyline und Struktur** | Seitenplan, roter Faden, Texte in 3 Ebenen, Navigation (Computer und Handy) | `docs/STRUKTUR.md` mit Seitenplan und Wireframes | planer, grilling | ✅ |
| **3 · Designsystem** | Farben, Schrift, Abstände, Kartenbausteine, Diagrammstil (Hell/Dunkel), Handy-Raster; klickbarer HTML-Prototyp mit erfundenen Daten | `docs/DESIGN.md` und Prototyp, von Karl abgenommen | look-and-feel, dataviz, developing-with-streamlit, theme-factory | ✅ |
| **4 · Fundament** | Neues App-Gerüst: Navigation, Theme, gemeinsame Bausteine (`ui/`), Caching; `core/` unverändert übernehmen | App startet, alle Prüfsummen ok, Selbsttests grün | developing-with-streamlit, baumeister | ✅ |
| **5 · Die Top 10 bauen** | in dieser Reihenfolge: 1 Jetzt → 2 Karte → 7 Vertrauen → 3 Warum → 5 Replay → 4 Story → 8 Methode → 9 Daten → 10 Archiv → 6 What-if | jede Seite mit Screenshot (Computer und Handy) und Selbsttest | baumeister, dataviz | ✅ |
| **6 · Medien** | Die 4 Clips und die Sturm-Animation einbinden, Standbilder als Ersatz | Clips laufen, Seite lädt in unter 3 s | – | ✅ |
| **7 · Qualität** | Code-Review, Last (Cache, NOAA-Ausfall), Barrierefreiheit (Kontrast, Alt-Texte), Texte vereinfachen, Abnahme | Mängelliste abgearbeitet | pruefer, ponytail-review, abnahme, humanizer, datenschutz | ✅ |
| **8 · Release** | README, Deploy-Anleitung, Übergabebericht; Push nur nach Karls Regel | `docs/UEBERGABE.md`, App lokal grün | schreiber | ✅ |

**Kontrollpunkte für den Nachtlauf:**
- Nach jeder Phase: Commit lokal, Screenshot und eine kurze Notiz in `docs/LOG.md`.
- Hält eine Phase länger als geplant an oder ist ein Test rot, wird der Umfang verkleinert, statt weiterzumachen.
- Was Karl entscheiden muss, kommt in `docs/OFFEN.md` und blockiert den Rest nicht.

**Grobe Dauer:** Phase 1–3 etwa 3 h, Phase 4 etwa 1 h, Phase 5 etwa 5–6 h, Phase 6–8 etwa 2 h.

## Änderungsprotokoll

| Datum | Änderung | Grund |
|---|---|---|
| 10.12.2026 | Version 0 angelegt | Start |
| 10.12.2026 | Inventar ohne eigene Datei; Ergebnis direkt in `STRUKTUR.md` | spart einen Zwischenschritt, die Seiten-Specs stehen dort |
| 10.12.2026 | Designsystem vom Design-Agenten, ohne Abnahme durch Karl übernommen | Karl wollte den Lauf ohne Rückfragen; Prototyp liegt außerhalb des Repos |
| 11.12.2026 | Navigation in 4 Gruppen statt 3 (Forecast, Story, Evidence, Behind it) | jede Gruppe beantwortet eine Frage des roten Fadens |
| 11.12.2026 | Alte Seiten `views/` entfernt; Seiten liegen in `modules/`, Bausteine in `kit/` | eine Stelle für jede Seite, keine doppelten Stile |
| 11.12.2026 | Zweite App-Variante (eine lange Scrollseite) nicht gebaut | Qualität der zehn Seiten ging vor |
| 11.12.2026 | Deploy offen | Community Cloud braucht Karls Login; Repo ist fertig vorbereitet |
