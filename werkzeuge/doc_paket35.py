"""Paket 35 (Mangel und offener Punkt unterscheidbar): python3 -I werkzeuge/baukasten.py 2026-10-27_0909 && python3 -I werkzeuge/doc_paket35.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc_app89  # noqa: E402
import doc_generisch as g  # noqa: E402

ERKL = {
    "conKaKarte.BorderThickness": "Offener Punkt (nach dem ersten Speichern-Versuch, es fehlt noch etwas) bekommt einen dicken Rahmen (4), ein Mangel einen normalen (2), sonst 1. Die Farbe bleibt wie bisher: rot bei Mangel oder offenem Punkt.",
    "conKaKarte.Height": "Karte wird 36 px höher, wenn das neue Schild unten sichtbar ist.",
}


def main():
    za, na, oben, anh = g.app_teil(35, ERKL, [
        "Keine neuen Spalten, keine neuen Daten. **Voraussetzung: Paket 33 eingesetzt** (Lage-Formeln der Karte).",
        "**Reihenfolge:** zuerst das YAML `lblKaStatus` (A2.1), dann `conKaKarte.Height` und `conKaKarte.BorderThickness`.",
        "**Hinweis:** `conKaKarte.BorderColor` bleibt die bisherige Fassung (rot bei n.i.O. oder offenem Punkt). Wer die orange Zwischenfassung des Einsetz-Chats eingesetzt hat, setzt `BorderColor` auf die Vorher-Fassung aus Paket 33 zurück (steht im Einsetz-Chat)."],
        nach={"lblKaStatus": ["Einfügen: in `scrKategorie › galKaPruefpunkte` die **erste Karte** und darin **`conKaKarte`** markieren → Strg+V. Danach Y/Height prüfen (Galerien verschieben beim Einfügen gern).", ""]})
    z = ["# Paket 35 – Mangel und offener Punkt unterscheidbar (Schild + Rahmenstärke)", "",
         "Stand 01.12.2026. Erzeugt vom Einsetz-Chat mit `werkzeuge/baukasten.py` (paket35) und `werkzeuge/doc_paket35.py`. Vorher = Soll nach Paket 34. "
         "Wunsch Josias 01.12.: Mängel und offene Punkte sahen gleich aus (beide roter Rahmen). Recherche: Zustand nie nur über Farbe/Rahmen zeigen, sondern mit Text/Symbol; Befund und fehlendes Pflichtfeld sind getrennte Zustände.", "",
         "## Kurzfassung", "",
         "- **Neues Schild unten in der Prüfpunktkarte (`lblKaStatus`):** bei einem Mangel hellrot „●  Mangel“; nach dem ersten Speichern-Versuch bei einem Punkt, dem noch etwas fehlt, rot gefüllt mit weißer Schrift „!  Noch offen: Kommentar fehlt“ (bzw. Antwort / Foto / Uhrzeit fehlt, Wert unzulässig, kritisch: Bescheid bestätigen). Text kommt aus `fnFehltGrund` – dieselbe Regel, die das Speichern sperrt.",
         "- **Rahmen:** offener Punkt dick (4), Mangel normal (2).",
         "- Umfang: 1 neues Steuerelement, %d Properties. Generator 0 Fehler. **Selbst geprüft, keine unabhängige Prüfung** (Nutzungsguthaben). Nicht in Studio getestet." % na,
         "- **UNSICHER:** `PaddingLeft` am klassischen Label und `Self.Text` in `Visible`/`Fill` – üblich, hier bisher nicht benutzt. Meldet Studio „Unknown property“, die Zeile im YAML weglassen.", ""] + za + [
         "## Test", "", "| # | Schritt | erwartet |", "|---|---|---|",
         "| T1 | Punkt auf n.i.O., Kommentar ausgefüllt | unten hellrotes Schild „●  Mangel“, Rahmen rot normal |",
         "| T2 | Punkt auf n.i.O., Kommentar leer → Speichern | Schild rot „!  Noch offen: Kommentar fehlt“, Rahmen dick |",
         "| T3 | Anderer Pflichtpunkt unbeantwortet → Speichern | „!  Noch offen: Antwort fehlt“, dicker Rahmen |",
         "| T4 | Kommentar nachtragen | Schild wechselt zu „●  Mangel“, Rahmen normal |",
         "| T5 | i.O.-Punkt | kein Schild, Karte wie vorher |",
         "| T6 | Kategorie im Archiv/nur Ansicht öffnen | Mängel mit „●  Mangel“, keine „Noch offen“-Schilder |", "",
         "## Rückweg", "", "`lblKaStatus` löschen, Vorher-Fassungen aus dem Anhang einsetzen.", "",
         "## Anhang – Vorher-Fassungen", ""] + anh
    open(os.path.join(doc_app89.AUS, "PAKET_35_MANGEL_OFFEN.md"), "w", encoding="utf-8").write("\n".join(z) + "\n")
    print("geschrieben: pakete/PAKET_35_MANGEL_OFFEN.md (%d Properties, neu %s)" % (na, oben))


if __name__ == "__main__":
    main()
