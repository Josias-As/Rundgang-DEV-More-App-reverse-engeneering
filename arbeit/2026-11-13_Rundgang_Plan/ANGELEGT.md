# Angelegt am 13.11.2026

- Josias hat `rundgaenge_anlegen.js` ausgeführt: FERTIG ohne Fehler.
- IDs: Rundgänge 5 (Infrastruktur), 6 (Brandschutz), 7 (Haustechnik), 8 (Legionellen), 9 (Gefahrstoffschränke); Bereiche 41–45; Zugangscode-Platzhalter ID 2; Ansprechpartner-Platzhalter ID 4.
- `rundgaenge_pruefen.js`: PRÜFUNG OK (Kategorien, Anzahl, Fragen, Reihenfolge, Plan).
- Zusätzliche Prüfung durch den Einsetz-Chat (nur lesen, SharePoint): alle 209 Prüfpunkte, 14 Merkmale je Punkt (Rundgang, Kategorie, Frage, Typ, Pflicht, Einheit, ab, bis, Abschnitt, Knopfwörter, kritisch, Code, Hinweis) – SHA-256 identisch mit dem Plan (`ff6084bb…`). Standardfelder (Fassung 1, aktiv, Foto Aus, keine Bedingung/Rückfrage/„nur steigend“/„nicht messbar“) bei allen 209 korrekt. Kritisch nur BMZ (Ansprechpartner 4), Code nur Kältemaschine 1 (3 Punkte), 14 freiwillige (9 nur Mo + 5 Bemerkungen).

## Änderung 30.11.2026: Abschnitt „WZB“ → „AV“
Franziska Krollpfeiffer: „WZB“ heißt bei uns nicht so (stammt aus MoreApp), bitte überall „AV“. In `RG_Pruefpunkte` Spalte `Abschnitt` bei ID 521, 812 (Rundgang 5) und 567 (Rundgang 6) von „WZB“ auf „AV“ gesetzt (Josias hat zugestimmt). Alte Testzeilen 90 und 172 (Rundgang 3, inaktiv, „WZB – Aktivkohlefilter …“ im Titel) bewusst unverändert. Plan-Dateien und Anlege-Skript entsprechend angepasst. Bereits gespeicherte Mängel-Texte aus früheren Läufen behalten „WZB“.
