"""Paket 29 (Mängel im Builder abarbeiten): python3 -I werkzeuge/builder.py && python3 -I werkzeuge/doc_paket29.py
Vorher Builder = arbeit/2026-11-02_Paket8/builder_nach_p28.json (Soll nach Paket 28)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc_app89  # noqa: E402
import doc_generisch as g  # noqa: E402

ERKL = {
    "App.Formulas": "Neu: die drei Status-Werte `mgOffen`, `mgInArbeit`, `mgErledigt` (an **einer** Stelle, falls SharePoint andere Schreibweisen hat) und `fnLinkAnzahlMg` (Zahl der Fotos).",
    "App.OnStart": "Neu: Startwerte der Mängel-Ansicht (`varMgTab`, `varMgAnsicht`, `varMgPdfAnsicht`, `varMgZeitraum`, `varMgVon`, `varMgBis`, `varMgRg`, `varMgTest`, `varMgID`).",
    "scrListe.OnVisible": "Lädt zusätzlich die offenen und in Arbeit befindlichen Mängel (nur ID und Test-Kennzeichen) für die Zahl auf dem Knopf „⚠ Mängel“.",
}


def main():
    zb, keys_b, neu_b, anh_b = g.builder_teil("builder_nach_p28.json", "builder_nach_p29.json", ERKL, [
        "**Voraussetzung: Paket 28 im Builder** (Datenquelle `RG_Pruefer`, für die Namen „festgestellt von“).",
        "1. SharePoint-Liste **`RG_Maengel`** → drei neue Spalten: **`ErledigtVon`** (Eine Textzeile), **`ErledigtVonEmail`** (Eine Textzeile), **`ErledigtKommentar`** (Mehrere Textzeilen, nur Text).",
        "2. Builder: Daten → Daten hinzufügen → SharePoint → IMS+ → **`RG_Maengel`**. Steht sie schon drin: ⋯ → **Aktualisieren**.",
        "3. **Vorab-Test V1:** In SharePoint `RG_Maengel` → Listeneinstellungen → Spalte `Status`: Die Auswahlwerte müssen genau **`Offen`**, **`InArbeit`**, **`Erledigt`** heißen, **Standardwert `Offen`** (sonst zählen Mängel ohne Status in der Liste als offen, auf dem Knopf aber nicht). Heißt einer anders (z. B. „In Arbeit“ mit Leerzeichen), in B2 `App.Formulas` nur die Zeile `mgInArbeit = \"InArbeit\";` anpassen.",
        "4. **Vorab-Test V2:** Einstellungen → Allgemein → **Datenzeilenlimit** nachsehen (Standard 500). Mehr als so viele Mängel lädt ein Zeitraum nicht; die App zeigt dann oben rechts einen roten Hinweis.",
        "**Reihenfolge (wichtig):** 1. B2 `App.Formulas` und `App.OnStart` (danach App.OnStart einmal ausführen: ⋯ → „OnStart ausführen“). 2. B1.2 **`scrMaengel`** (Bildschirm). 3. B2 `scrListe.OnVisible`. 4. B1.1 `btnLiMaengel`. So bleibt nichts rot."],
        hinweise={"btnLiMaengel": ["Liegt im blauen Kopf der Übersicht links neben dem Namen. Die Zahl zählt nicht erledigte Mängel ohne Testläufe.", ""]})
    z = ["# Paket 29 – Mängel im Builder abarbeiten", "",
         "Stand 30.11.2026. Erzeugt mit `werkzeuge/builder.py` (`scr_maengel`, Prüfung `pruefe_maengel`) und `werkzeuge/doc_paket29.py`. "
         "Konzept und Entscheidungen: `arbeit/2026-11-30_Paket29_Maengel/KONZEPT_Maengel_Builder.md`. Nur Builder, Rundgang DEV ändert sich nicht.", "",
         "## Kurzfassung", "",
         "- **Knopf „⚠ Mängel (n offen) ›“** in der Übersicht → neuer Bildschirm **Mängel** mit zwei Reitern **„Mängel“** und **„PDF-Berichte“** (umschalten wie Dashboard/Buchungen in der Tischbuchung).",
         "- **Filter:** Ansicht (Nicht erledigt / Nur in Arbeit / Überfällig / Erledigt / Von mir erledigt / Alle), Zeitraum (Heute, 7 Tage, 30 Tage, Dieses Jahr, Alles, Eigener mit Von/Bis), Rundgang, Suche, Testläufe ein/aus.",
         "- **Kennzahlen oben:** nicht erledigt · überfällig · erledigt in 30 Tagen · ø Tage bis erledigt. Antippen setzt die passende Ansicht.",
         "- **Liste:** Status-Punkt (rot offen, orange in Arbeit, grün erledigt), Frage, Rundgang › Bereich › Kategorie, Wert, Frist (rot wenn überfällig), Fotos. **„✓ Erledigt“** mit zweitem Tippen („Wirklich?“). Kästchen + **„Ausgewählte erledigen“** für mehrere.",
         "- **Vollansicht rechts:** alles zum Mangel, Verlauf „festgestellt … von …, erledigt … von …“, Fotos öffnen, **Protokoll (PDF)** des Laufs, Status Offen / In Arbeit / Erledigt, Maßnahme, Verantwortlich, Frist (bei „In Arbeit“ automatisch +7 Tage, wenn leer), Kommentar zur Erledigung, Speichern.",
         "- **Gespeichert beim Erledigen:** `ErledigtAm` (heute), `ErledigtVon` (Name), `ErledigtVonEmail` – vom angemeldeten Builder-Konto. „Wieder öffnen“ löscht diese drei.",
         "- **Reiter „PDF-Berichte“:** abgeschlossene Läufe im Zeitraum mit Datum, Rundgang, Prüfer, Zahl der Mängel (davon offen) und „PDF öffnen ›“. Filter: alle / mit Mängeln / mit offenen Mängeln.",
         "- **Wie oft und wie lange (Ergänzung 30.11.):** Orange Marke in der Zeile, z. B. „3× · seit 21 Tagen“, wenn derselbe Mangel (gleicher Rundgang + gleiche Frage) mehrfach festgestellt wurde oder seit mindestens 7 Tagen offen ist. In der Vollansicht: „Kam 3× vor: 09.11., 16.11., 23.11. · zuerst vor 21 Tagen“. Gezählt wird im geladenen Zeitraum (Standard „Alles“), Testläufe nur wenn eingeschaltet.",
         "- **Später (kleines Paket, ohne neue Spalten):** „vermutlich behoben“.",
         "- Jede Schreibstelle liest den Mangel frisch (`Refresh` + `LookUp`), sperrt Doppelklick und liest nach (Generator-Prüfung `pruefe_maengel`, 4 Schreibstellen). "
         "Umfang: 1 Bildschirm + 1 Knopf, %d Properties. Generator 0 Fehler, Mutation 22/22. Unabhängig geprüft (`arbeit/2026-11-30_Paket29_Maengel/pruefung_unabhaengig.md`, Befunde 1–9 eingearbeitet) → **zum Einfügen freigegeben. Nicht in Studio getestet.**" % len(keys_b),
         "- **Zeitraum** bezieht sich auf das Datum, an dem der Mangel **festgestellt** wurde (steht oben rechts dabei). Hängt das Laden, führt „Zur Übersicht“ im Ladefenster zurück.", ""] + zb + [
         "## Test", "", "| # | Schritt | erwartet |", "|---|---|---|",
         "| T1 | Übersicht öffnen | Knopf „⚠ Mängel (n offen) ›“, n = nicht erledigte Mängel ohne Testläufe |",
         "| T2 | Knopf antippen | Reiter „Mängel“, Ansicht „Nicht erledigt“, Zeitraum „Alles“; Kacheln zeigen Zahlen |",
         "| T3 | Zeitraum „Letzte 7 Tage“, dann „Eigener Zeitraum“ mit Von/Bis | Liste und Zahl oben rechts passen sich an |",
         "| T4 | Rundgang wählen, Suchwort eingeben | nur passende Mängel |",
         "| T5 | Mangel antippen | Vollansicht rechts mit Verlauf, Fotos, Protokoll-Knopf |",
         "| T6 | Status „In Arbeit“ | Punkt orange; Frist = heute + 7 (wenn leer); in SharePoint `Status` = InArbeit |",
         "| T7 | Maßnahme, Verantwortlich, Frist ändern → Speichern | „Gespeichert.“; nach „↻ Neu laden“ noch da |",
         "| T8 | „✓ Erledigt“ einmal tippen | Text „Wirklich?“, nichts gespeichert |",
         "| T9 | nach 1 s noch einmal tippen | Mangel verschwindet aus „Nicht erledigt“; unter „Erledigt“ mit „erledigt <heute> von <dein Name>“; in SharePoint `ErledigtVon`/`ErledigtVonEmail` gefüllt und `ErledigtAm` = **heutiges Datum** (nicht gestern) |",
         "| T10 | „✓ Erledigt“ an einem anderen Mangel doppelt schnell tippen | erster Tipp zeigt „Wirklich?“, der zweite (zu schnell) tut nichts; SharePoint-Versionsverlauf des Mangels: keine neue Version |",
         "| T11 | drei Kästchen ankreuzen → „Ausgewählte erledigen“ → nach 1 s „Wirklich 3 erledigen?“ | alle drei erledigt, Auswahl leer |",
         "| T12 | Erledigten Mangel → Status „Offen“ | `ErledigtAm/Von/VonEmail` leer, wieder in „Nicht erledigt“ |",
         "| T13 | Ansicht „Von mir erledigt“ | nur die in T9/T11 erledigten Mängel; Kachel „überfällig“ antippen → Ansicht springt auf „Überfällig“, nur Mängel mit Frist vor heute |",
         "| T13b | Kommentar zur Erledigung tippen, dann Status „Erledigt“ | Kommentar bleibt im Feld stehen; „Speichern“ speichert ihn |",
         "| T13c | 2 Mängel ankreuzen, dann Ansicht oder Zeitraum wechseln | Auswahl ist leer (nichts Unsichtbares wird mit erledigt) |",
         "| T13e | Denselben Prüfpunkt in zwei Läufen n.i.O. melden (Testlauf, „Testläufe“ an) | beide Zeilen zeigen „2× · seit … Tagen“; Vollansicht „Kam 2× vor: …“ mit beiden Daten |",
         "| T13f | Mangel, der seit 7+ Tagen offen ist und nur einmal vorkam | Marke „seit n Tagen“ (ohne „×“); erledigte Einzelmängel ohne Marke |",
         "| T13d | Mangel mit 4 oder mehr Fotos | alle Fotos als Knöpfe sichtbar (2 Zeilen, darüber scrollen) |",
         "| T14 | Reiter „PDF-Berichte“ → „PDF öffnen ›“ | Protokoll öffnet im Browser; Läufe ohne Archiv zeigen „noch nicht archiviert“ (gesperrt) |",
         "| T15 | „Testläufe“ an/aus | Testläufe erscheinen/verschwinden in beiden Reitern und in den Zahlen |", "",
         "## Rückweg", "", "1. `btnLiMaengel`, dann `scrMaengel` löschen. 2. B2-Vorher-Fassungen aus dem Anhang einsetzen. Die neuen SharePoint-Spalten dürfen bleiben.", "",
         "## Anhang – Vorher-Fassungen", ""] + anh_b
    open(os.path.join(doc_app89.AUS, "builder", "PAKET_29_MAENGEL.md"), "w", encoding="utf-8").write("\n".join(z) + "\n")
    print("geschrieben: pakete/builder/PAKET_29_MAENGEL.md (%d Properties, neu %s)" % (len(keys_b), neu_b))


if __name__ == "__main__":
    main()
