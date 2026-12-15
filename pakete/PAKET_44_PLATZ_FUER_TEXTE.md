# Paket 44 – Platz für lange Texte (Listen in Verwaltung und App)

Stand 15.12.2026, Einsetz-Chat, Grundlage Export 15.12. Wunsch Josias: „abgeschnittene/gequetschte Labels … überall ändern“.
Alle Listen beider Apps geprüft (Skript über alle Galerien). Geändert werden Listen mit langen, wechselnden Texten in fester Höhe:

| App | Liste | Problem | Lösung |
|---|---|---|---|
| Verwaltung | scrListe › galLi | Info-Zeile (Fassung · Plan · Entwurf …) 510 breit, abgeschnitten | Info unter die Knöpfe, volle Breite, 2 Zeilen; Zeile 132 hoch |
| Verwaltung | scrRoute › galRtSt | Stationsname 2-zeilig im 40er-Knopf | Zeile 60, Knopf 54 |
| Verwaltung | scrRoute › galRtPp | „Kategorie › Frage“ 3-zeilig in 48 | Zeile 76, Text 70, Knöpfe mittig |
| Verwaltung | scrMaengel › galMg | Frage nur 1 Zeile (Wrap aus) | Frage 2 Zeilen, Zeile 100 |
| Verwaltung | scrEditor › galGl | Gliederung 1 Zeile (Wrap aus) | Zeile 52, Umbruch an |
| Verwaltung | scrEditor › galAkt | Änderungsliste 1 Zeile | Zeile 46, Umbruch an |
| App | scrRundgang › galRuKategorien | Kategoriename fest 54 hoch | wächst mit (wie scrLaufweg) |

Nicht geändert (passen oder sind bewusst einzeilig): Auswahl-Knopflisten, galKo, galPf, galMgPdf, galPl, galArListe, galStartRundgaenge, galKaKritKontakte.
Monitor Verwaltung (Trace 8): Route öffnen ~5 s (eine Abfrage RG_Pruefpunkte 2,5 s), neue Fassung anlegen 4,5 s, keine Fehler.
