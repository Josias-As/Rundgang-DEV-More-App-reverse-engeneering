# Tagesrundgang – technisches Konzept (30.11.2026, Entwurf)

Ziel: wenig Umbau, viel Wirkung. Die Durchführung je Rundgang (`RG_Durchfuehrungen`) bleibt das Herzstück; neu ist eine Klammer „Tag“.

## Daten
- **Neue Liste `RG_Tage`** (eine Zeile je Tag und Standort): `Title` (`T-yyyy-mm-dd`), `TagText`, `PrueferName`, `PrueferEmail`, `Status` (Text: InArbeit / Abgeschlossen), `UnterschriftUrl`, `UnterschriftName`, `UnterschriftZeit`, `GesamtUrl` (Link Gesamt-PDF), `AnzahlMaengel`, `Ausgelassen` (Text: „Rundgang – Grund“ je Zeile), `GesendetAm` (für die Wochenmail), `TestDatensatz`.
- **`RG_Durchfuehrungen`** neu: `TagID` (Zahl), `AusgelassenGrund` (Text). Neuer Status-Wert **`Fertig`** (zwischen InArbeit und Abgeschlossen).

## Rundgang DEV (Paket A: „Tag“)
1. **Startseite:** oben „Rundgänge heute – x von n fertig“ mit Balken; je Karte Status offen / in Arbeit / fertig ✓ / ausgelassen; Knopf „Auslassen …“ mit Pflicht-Begründung; unten **„Tag abschließen“**, aktiv erst, wenn alle fertig oder ausgelassen.
2. **Rundgang-Übersicht:** „Rundgang abschließen“ wird **„Rundgang fertig – zurück zur Tagesliste“**: setzt nur `Status = Fertig` (keine Mängel, keine Unterschrift, kein PDF). Ein fertiger Rundgang lässt sich bis zum Tagesabschluss wieder öffnen und ändern.

## Rundgang DEV (Paket B: „Tag abschließen“)
3. Neues Fenster **„Tag abschließen“**: Zusammenfassung (Rundgänge, Mängel, Ausgelassene), Unterschrift (vorhandene klassische Stifteingabe), Knopf „Unterschreiben und Tag abschließen“.
4. Ablauf im Zeitgeber (Schritt für Schritt, fortsetzbar bei Abbruch): je fertiger Durchführung die **bestehende Abschluss-Logik** (Mängel anlegen, `Abgeschlossen`), dann **Einzel-PDF ins Archiv** (vorhandener Flow), dann **Gesamt-PDF** (alle Protokolle hintereinander + Deckblatt mit Unterschrift und Ausgelassenen, gleicher Flow, Tagesordner), Link in `RG_Tage.GesamtUrl`.
5. Unterschrift einmal je Tag (`RG_Tage`), Einzel-Protokolle verweisen darauf.

## Flow (Josias, Power Automate)
6. **Neuer Wochen-Flow** (Zeitplan, z. B. Freitag 14 Uhr): `RG_Tage` mit `Status = Abgeschlossen`, `GesendetAm` leer, kein Test → **eine Mail an Eduard** mit Tabelle (Datum, Prüfer, Mängel, Ausgelassene) und Links zu den Gesamt-PDFs → `GesendetAm` setzen. Anleitung Schritt für Schritt im Paket.
7. Bisherige Mails je Rundgang: **offen** (Josias klärt mit Eduard).

## Builder
8. Reiter „PDF-Berichte“ (Paket 29) zeigt zusätzlich die Tagesberichte (später, klein).

## Aufwand (geschätzt)
- Paket A: ca. 15–20 Properties + Spalten, Einsetzen ~1,5 h.
- Paket B: neues Fenster + Zeitgeber-Ablauf, ca. 15 Properties + 1 YAML-Block, Einsetzen ~2 h, Tests ~1 h.
- Flow: ~1 h mit Anleitung.
- Risiko vor allem in B (Abschluss mehrerer Rundgänge am Stück, Tablet-Verbindung) → fortsetzbar bauen, jeder Schritt einzeln nachlesbar.
