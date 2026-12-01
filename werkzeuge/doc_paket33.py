"""Paket 33 (lange Texte): python3 -I werkzeuge/baukasten.py 2026-10-27_0909 && python3 -I werkzeuge/doc_paket33.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc_app89  # noqa: E402
import doc_generisch as g  # noqa: E402

KARTE = "Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind."
ERKL = {
    "lblKaFrage.AutoHeight": "Die Frage wächst mit dem Text (beliebig viele Zeilen statt abgeschnitten).",
    "lblKaHinweis.AutoHeight": "Der Hinweis wächst mit dem Text; Zeilenumbrüche aus dem Builder werden angezeigt.",
    "lblKaHinweis.Y": "Hinweis steht direkt unter der (evtl. mehrzeiligen) Frage.",
    "conKaKarte.Height": "Karte wird so hoch wie Frage + Hinweis + Eingabe (+ Kommentar/Foto).",
    "galStartRundgaenge.TemplateSize": "Karten 20 px höher, damit der Rundgangname zwei Zeilen haben kann.",
    "lblRgName.Y": "Name etwas höher, Platz für zwei Zeilen.",
    "lblRgName.Height": "Zwei Zeilen statt einer (lange Namen wie „Sichtprüfung Gefahrstoffschränke TGI MMS“).",
    "lblRgStatus.Y": "Statuszeile 20 px tiefer, unter dem zweizeiligen Namen.",
    "conRgBalken.Y": "Fortschrittsbalken 20 px tiefer.",
}
for k in ["btnKaDatumLeeren.Y", "btnKaFoto.Y", "btnKaIO.Y", "btnKaNIO.Y", "btnKaNM.Y", "cboKaMehrfach.Y", "ddKaAuswahl.Y", "ddKaMinute.Y",
          "ddKaStunde.Y", "dpKaDatum.Y", "lblKaZahlInfo.Y", "txtKaKommentar.Y", "txtKaText.Y", "txtKaZahl.Y"]:
    ERKL[k] = KARTE


def main():
    za, na, oben, anh = g.app_teil(33, ERKL, [
        "Keine neuen Spalten, keine neuen Daten.",
        "**Reihenfolge:** zuerst `lblKaFrage.AutoHeight` und `lblKaHinweis.AutoHeight`, dann der Rest. Die neuen Formeln verweisen auf `lblKaFrage.Height`/`lblKaHinweis.Height`."])
    z = ["# Paket 33 – Lange Texte: Frage und Hinweis wachsen mit, Rundgangname zweizeilig", "",
         "Stand 01.12.2026. Erzeugt vom Einsetz-Chat mit `werkzeuge/baukasten.py` (paket33) und `werkzeuge/doc_paket33.py`. "
         "Vorher = Soll nach Paket 32. Wunsch Josias 01.12. (Screenshots: „Sichtprüfung Gefahrstoffschränke TGI MMS“ abgeschnitten, Frage „Sichtprüfung Innen (beschädigte Gefäße, …)“ abgeschnitten).", "",
         "## Kurzfassung", "",
         "- **Prüfpunktkarte (Kategorie):** Frage und Hinweis haben keine feste Höhe mehr (`AutoHeight`). Die Galerie hat schon variable Höhe; Antwortknöpfe, Eingaben, Kommentar und Foto rutschen nach unten, die Karte wächst mit. Einzeilige Fragen sehen aus wie bisher (Mindesthöhen 32/24 bleiben).",
         "- **Hinweise mehrzeilig:** Zeilenumbrüche im Hinweis (Builder-Feld ist schon mehrzeilig) werden angezeigt, lange Hinweise umbrechen.",
         "- **Startseite:** Rundgangname darf zwei Zeilen haben; alle Karten 20 px höher (diese Galerie hat feste Höhe je Karte, Entscheidung Josias 01.12.).",
         "- Umfang: %d Properties, keine neuen Steuerelemente. Generator 0 Fehler (Prüfung: keine Stelle mehr mit der alten festen Basis `54 + If(ThisItem.Hinweis …, 24, 0)`), Mutation 13/13 + 9/9, Logik unverändert. "
         "**Selbst geprüft, keine unabhängige Prüfung** (Nutzungsguthaben; Änderung ist eine gleichförmige Ersetzung). Nicht in Studio getestet." % na,
         "- **UNSICHER:** `AutoHeight` am klassischen Label (`Label@2.5.1`) in einer Galerie mit variabler Höhe – erwartet, aber in dieser App bisher nicht benutzt. Test T1 zeigt es sofort.", ""] + za + [
         "## Test", "", "| # | Schritt | erwartet |", "|---|---|---|",
         "| T1 | Kategorie mit langer Frage öffnen (z. B. Gefahrstoffschränke „Sichtprüfung Innen …“) | Frage vollständig in 2 Zeilen, i.O./n.i.O.-Knöpfe darunter, nichts überlappt |",
         "| T2 | Kurze Frage ohne Hinweis | sieht aus wie vorher |",
         "| T3 | Im Builder einem Test-Prüfpunkt einen Hinweis mit zwei Zeilen (Enter) geben, aktivieren, in der App öffnen | beide Zeilen sichtbar, Eingabe darunter |",
         "| T4 | n.i.O. tippen (Kommentar + Foto erscheinen) | Kommentar und Foto unter der Eingabe, Karte wächst |",
         "| T5 | Zahl-Prüfpunkt mit Info-Zeile und Datum+Uhrzeit-Prüfpunkt | Infozeile/Dropdowns an der richtigen Stelle |",
         "| T6 | Startseite | „Sichtprüfung Gefahrstoffschränke TGI MMS“ vollständig in zwei Zeilen; Status und Balken darunter; Knöpfe „Starten“/„Auslassen …“ nicht verdeckt |",
         "| T7 | Startseite mit Knopf „Tag abschließen“ unten | letzte Karte nicht verdeckt (Galerie scrollt) |", "",
         "## Falls `AutoHeight` nicht greift", "",
         "Bleibt die Frage abgeschnitten (Label wächst nicht): dem Einsetz-Chat melden – Ausweg ist eine geschätzte Höhe nach Textlänge statt `AutoHeight` (nur `lblKaFrage.Height`/`lblKaHinweis.Height` ändern, die anderen Formeln bleiben).", "",
         "## Rückweg", "", "Vorher-Fassungen aus dem Anhang einsetzen; `AutoHeight` beider Labels auf `false`.", "",
         "## Anhang – Vorher-Fassungen", ""] + anh
    open(os.path.join(doc_app89.AUS, "PAKET_33_LANGE_TEXTE.md"), "w", encoding="utf-8").write("\n".join(z) + "\n")
    print("geschrieben: pakete/PAKET_33_LANGE_TEXTE.md (%d Properties, neu %s)" % (na, oben))


if __name__ == "__main__":
    main()
