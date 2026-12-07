# Angelegt am 13.11.2026

- Josias hat `rundgaenge_anlegen.js` ausgeführt: FERTIG ohne Fehler.
- IDs: Rundgänge 5 (Infrastruktur), 6 (Brandschutz), 7 (Haustechnik), 8 (Legionellen), 9 (Gefahrstoffschränke); Bereiche 41–45; Zugangscode-Platzhalter ID 2; Ansprechpartner-Platzhalter ID 4.
- `rundgaenge_pruefen.js`: PRÜFUNG OK (Kategorien, Anzahl, Fragen, Reihenfolge, Plan).
- Zusätzliche Prüfung durch den Einsetz-Chat (nur lesen, SharePoint): alle 209 Prüfpunkte, 14 Merkmale je Punkt (Rundgang, Kategorie, Frage, Typ, Pflicht, Einheit, ab, bis, Abschnitt, Knopfwörter, kritisch, Code, Hinweis) – SHA-256 identisch mit dem Plan (`ff6084bb…`). Standardfelder (Fassung 1, aktiv, Foto Aus, keine Bedingung/Rückfrage/„nur steigend“/„nicht messbar“) bei allen 209 korrekt. Kritisch nur BMZ (Ansprechpartner 4), Code nur Kältemaschine 1 (3 Punkte), 14 freiwillige (9 nur Mo + 5 Bemerkungen).

## Änderung 30.11.2026: Abschnitt „WZB“ → „AV“
Franziska Krollpfeiffer: „WZB“ heißt bei uns nicht so (stammt aus MoreApp), bitte überall „AV“. In `RG_Pruefpunkte` Spalte `Abschnitt` bei ID 521, 812 (Rundgang 5) und 567 (Rundgang 6) von „WZB“ auf „AV“ gesetzt (Josias hat zugestimmt). Alte Testzeilen 90 und 172 (Rundgang 3, inaktiv, „WZB – Aktivkohlefilter …“ im Titel) bewusst unverändert. Plan-Dateien und Anlege-Skript entsprechend angepasst. Bereits gespeicherte Mängel-Texte aus früheren Läufen behalten „WZB“.

## Änderung 07.12.2026: Brandschutz – Regale und Sprinkler (TP2, Wareneingang)
Auf Bitte an Josias („Zusätzliche Überprüfung während des täglichen Brandschutzrundgangs“). Im **offenen Entwurf Fassung 2** des Brandschutzrundgangs (Rundgang 6, Bereich 46) angelegt, per Skript mit Josias' Ja: Kategorie **120 „Regale und Sprinkler (TP2, Wareneingang)“** (RgReihenfolge 35, zwischen Produktionshalle und Brandschutz) mit 7 Prüfpunkten 884–890 (i.O./n.i.O., Pflicht, Foto „Aus“ = bei n.i.O. möglich, Kommentar bei Mangel), Abschnitte „Regale TP2“ (1,40 m/7 cm Freiraum; 1,20 m Freifläche; Hochregallager Wände frei) und „Wareneingang“ (Sprinklerkopf–Coil 15 cm; Lagergut–Regalebene 70 cm; 1,40 m/7 cm Freiraum; 1,20 m Freifläche). Volltext der Regel jeweils im Hinweis.
Wird erst mit „Aktivieren“ im Builder wirksam. **Achtung beim Aktivieren:** Im Entwurf fehlt „Kontrolle Gehörschutzboxen“ (Produktionshalle, Abschnitt Allgemein, ID 574 in Fassung 1) – Josias klärt, ob Absicht.
