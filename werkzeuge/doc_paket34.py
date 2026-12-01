"""Paket 34 (Fix: kein Tagesabschluss ohne Unterschrift): python3 -I werkzeuge/baukasten.py 2026-10-27_0909 && python3 -I werkzeuge/doc_paket34.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc_app89  # noqa: E402
import doc_generisch as g  # noqa: E402

ERKL = {
    "penTagUnterschrift.ShowControls": "Blendet die eingebauten Knöpfe des Stiftfelds aus (darunter das ×). Dieses × leert das Feld, ohne `OnSelect` auszulösen, deshalb blieb `varTagDa` auf „unterschrieben“ stehen. Geleert wird jetzt nur noch über unseren Knopf „Löschen“, der `varTagDa` zurücksetzt und damit „Unterschreiben und Tag abschließen“ wieder sperrt.",
}


def main():
    za, na, oben, anh = g.app_teil(34, ERKL, [
        "Keine SharePoint-Änderung.",
        "**Vorab-Test V1 (in Studio, 1 Minute):** `scrStart › conTag › conTagKarte › penTagUnterschrift` markieren, in der Property-Liste oben links nach **`ShowControls`** suchen (deutsch evtl. „Steuerelemente anzeigen“). Gibt es sie nicht, nichts ändern und dem Analyse-Chat melden (dann kommt eine andere Lösung)."])
    za = [x.replace("## Teil A – Rundgang DEV", "## Einsetzen – Rundgang DEV") for x in za]
    z = ["# Paket 34 – Fix: kein Tagesabschluss ohne Unterschrift", "",
         "Stand 01.12.2026. Erzeugt mit `werkzeuge/baukasten.py` (paket34) und `werkzeuge/doc_paket34.py`. **Voraussetzung: Paket 32 eingesetzt.** Unabhängig von Paket 33 (lange Texte), keine gemeinsame Property.", "",
         "## Kurzfassung", "",
         "- **Fund (Einsetz-Chat, 01.12.):** Nach dem ×-Löschen im Unterschriftsfeld blieb „Unterschreiben und Tag abschließen“ aktiv, man konnte ohne Unterschrift abschließen. `!IsBlank(penTagUnterschrift.Image)` hilft nicht (getestet), weil das Bild eines leeren Stiftfelds nicht leer ist.",
         "- **Lösung:** Das eingebaute × (und die anderen eingebauten Stift-Knöpfe) ausblenden. Löschen geht nur noch über **„Löschen“** unten links; der sperrt den Abschluss-Knopf, bis neu unterschrieben wird.",
         "- Die Zusatzbedingung `!IsBlank(penTagUnterschrift.Image)`, die der Einsetz-Chat in `btnTagOk.DisplayMode` ergänzt hat, ist wirkungslos und darf bleiben.",
         "- Das alte Einzel-Unterschriftsfeld `penRuUnterschrift` (Paket 11) hat dieselbe Lücke, wird seit Paket 32 aber nicht mehr geöffnet → nicht geändert.",
         "- Bleibt so: Schon ein einzelner Punkt im Feld zählt als Unterschrift (wie bisher).",
         "- Umfang: %d Property. Generator 0 Fehler. Unabhängig geprüft (`arbeit/2026-12-01_Paket34/pruefung_unabhaengig.md`, keine hohen/mittleren Befunde) → **zum Einfügen freigegeben. Nicht in Studio getestet.**" % na, ""] + za + [
         "## Test", "", "| # | Schritt | erwartet |", "|---|---|---|",
         "| T1 | In der **Vorschau (F5)**: Startseite → „Tag abschließen“ | Stiftfeld ohne × und ohne andere Knöpfe; „Unterschreiben und Tag abschließen“ gesperrt |",
         "| T2 | unterschreiben | Knopf wird aktiv |",
         "| T3 | „Löschen“ | Feld leer, Knopf wieder gesperrt |",
         "| T4 | neu unterschreiben → „Abbrechen“ → Fenster erneut öffnen | Feld leer, Knopf gesperrt |", "",
         "## Rückweg", "", "`penTagUnterschrift.ShowControls` wieder auf `true` setzen.", ""]
    open(os.path.join(doc_app89.AUS, "PAKET_34_FIX_UNTERSCHRIFT.md"), "w", encoding="utf-8").write("\n".join(z) + "\n")
    print("geschrieben: pakete/PAKET_34_FIX_UNTERSCHRIFT.md (%d Properties)" % na)


if __name__ == "__main__":
    main()
