"""Paket 31 (Tagesrundgang Teil A): python3 -I werkzeuge/baukasten.py 2026-10-27_0909 && python3 -I werkzeuge/doc_paket31.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc_app89  # noqa: E402
import doc_generisch as g  # noqa: E402

ERKL = {
    "App.Formulas": "Neuer Status-Wert `stAusgelassen = \"Ausgelassen\"` für ausgelassene Rundgänge.",
    "App.OnStart": "Startwerte für das Fenster „Rundgang auslassen“.",
    "galStartRundgaenge.Items": "Neue Zustände je Karte: „fertig“ (Spalte `Fertig`) und „ausgelassen“ (Status `Ausgelassen`).",
    "lblStartListeTitel.Text": "Überschrift mit Tagesfortschritt: „Rundgänge heute – 2 von 5 fertig“ (fertig, abgeschlossen und ausgelassen zählen).",
    "lblRgStatus.Text": "Kartentext für „fertig“ und „ausgelassen“ (mit Grund).",
    "lblRgStatus.Color": "Grün für fertig/abgeschlossen, orange für ausgelassen.",
    "btnRgAktion.Text": "Bei fertigen Rundgängen „Ansehen / ändern“ (bis zum Tagesabschluss änderbar).",
    "btnRgAktion.Fill": "Fertige Rundgänge mit hellem Knopf wie abgeschlossene.",
    "btnRgAktion.Color": "Passend zur Füllung.",
    "btnRgAktion.Visible": "Bei ausgelassenen Rundgängen kein Start-Knopf (stattdessen „↩ Doch machen“).",
    "galStartRundgaenge.TemplateSize": "Karten 16 px höher, damit „Auslassen …“ mit Abstand unter dem Hauptknopf liegt (kein Fehltippen).",
    "btnRuAbschluss.X": "Rechts neben dem neuen Knopf „Rundgang fertig“.",
    "btnRuAbschluss.Width": "38 % der Breite.",
    "btnRuAbschluss.Size": "Kleinere Schrift (Nebenweg).",
    "btnRuAbschluss.Text": "Heißt jetzt „Einzeln abschließen“ – der bisherige Weg bleibt bis Paket B (Tag abschließen) erhalten.",
    "btnRuAbschluss.Fill": "Blau statt Grün, damit „Rundgang fertig“ (grün) der Hauptweg ist.",
}


def main():
    za, na, oben, anh = g.app_teil(31, ERKL, [
        "1. SharePoint-Liste **`RG_Durchfuehrungen`** → zwei neue Spalten: **`Fertig`** (Ja/Nein, Standard **Nein**) und **`AusgelassenGrund`** (Eine Textzeile).",
        "2. Rundgang DEV: Daten → `RG_Durchfuehrungen` → ⋯ → **Aktualisieren**.",
        "**Reihenfolge:** A3 `App.Formulas` und `App.OnStart` zuerst (danach OnStart ausführen), dann die YAML-Blöcke A2, dann den Rest von A3. Sonst sind `stAusgelassen`/`varAuslass…` kurz rot."],
        nach={"btnRgAuslassen": ["Einfügen: in `scrStart › galStartRundgaenge` die **erste Karte** und darin **`conRgKarte`** markieren → Strg+V.", ""]})
    z = ["# Paket 31 – Tagesrundgang Teil A: „Rundgang fertig“, Auslassen, Tagesfortschritt", "",
         "Stand 30.11.2026. Erzeugt mit `werkzeuge/baukasten.py` (paket31) und `werkzeuge/doc_paket31.py`. Konzept und Entscheidungen: `arbeit/2026-11-30_Tagesrundgang/`. "
         "Vorher = Soll nach Paket 28 (Export 30.11. + P28). Hinweis: `lblStartNutzer`/`btnStartNutzer` werden nicht berührt.", "",
         "## Kurzfassung", "",
         "- **Startseite:** Überschrift zeigt den Tagesfortschritt („Rundgänge heute – 2 von 5 fertig“). Jede Karte zeigt offen / in Arbeit / **Fertig ✓** / **Ausgelassen: Grund** / abgeschlossen.",
         "- **„Auslassen …“** unter dem Karten-Knopf: Fenster mit Pflicht-Begründung → Rundgang gilt heute als ausgelassen (Status `Ausgelassen`, Grund in `AusgelassenGrund`). „↩ Doch machen“ nimmt das zurück.",
         "- **Rundgang-Übersicht:** neuer grüner Hauptknopf **„Rundgang fertig ✓ · zur Tagesliste“** (wenn alle Kategorien gespeichert sind): markiert `Fertig = Ja`, ohne Unterschrift, ohne Mängel, ohne PDF, und springt zur Startseite. Ein fertiger Rundgang bleibt änderbar („Ansehen / ändern“).",
         "- **Übergang bis Paket B:** Daneben bleibt der bisherige Abschluss als blauer Nebenknopf **„Einzeln abschließen“** (mit Unterschrift, Mängeln, PDF wie heute). Paket B bringt „Tag abschließen“ (eine Unterschrift, Gesamt-PDF) und nimmt den Nebenknopf heraus.",
         "- **Wichtig: Teil A allein ist nur zum Testen.** Fertige Rundgänge bleiben im Status „In Arbeit“; erst Paket B schließt den Tag ab (Mängel, PDF). Bis dahin echte Läufe weiter mit „Einzeln abschließen“ beenden. Fertige Rundgänge von Vortagen erscheinen bis Paket B im roten Hinweis „nicht abgeschlossen“.",
         "- Umfang: 2 Spalten, %d Properties, 10 neue Steuerelemente (Fenster `conAuslassen`, Knöpfe `btnRgAuslassen`, `btnRuFertig`). Generator 0 Fehler, Mutation 13/13 + 9/9, Logik 124. Unabhängig geprüft (`arbeit/2026-11-30_Tagesrundgang/pruefung_paket31.md`, M1/M2/N2/N3 behoben, N1/N4 als Test) → **freigegeben. Nicht in Studio getestet.**" % na, ""] + za + [
         "## Test", "", "| # | Schritt | erwartet |", "|---|---|---|",
         "| T1 | Startseite (Testmodus, Testrundgang) | „Rundgänge heute – 0 von n fertig“ |",
         "| T2 | Testrundgang starten, alle Kategorien speichern | unten grün „Rundgang fertig ✓ · zur Tagesliste“, daneben blau „Einzeln abschließen“ |",
         "| T3 | „Rundgang fertig“ | Meldung, Startseite: Karte „Fertig ✓ · Unterschrift am Tagesende“, Überschrift „1 von n fertig“; in SharePoint `Fertig = Ja`, Status weiter `InArbeit`, keine Mängel angelegt |",
         "| T4 | Fertige Karte → „Ansehen / ändern“ → eine Kategorie ändern und speichern | geht; Karte bleibt „Fertig ✓“ |",
         "| T5 | Anderer Rundgang → „Auslassen …“ ohne Text | „Auslassen“ gesperrt |",
         "| T6 | Grund eintragen → „Auslassen“ | Karte „Ausgelassen: Grund“, kein Start-Knopf, Zähler +1; in SharePoint Zeile mit Status `Ausgelassen` |",
         "| T7 | „↩ Doch machen“ | Karte wieder „Noch nicht begonnen“ (Zeile gelöscht) bzw. „In Arbeit“ (wenn schon begonnen) |",
         "| T8 | Begonnenen Rundgang auslassen und zurücknehmen | gespeicherte Kategorien sind noch da |",
         "| T9 | „Einzeln abschließen“ an einem Testrundgang | wie bisher (Unterschrift, Mängel, PDF) |",
         "| T11 | **Mit dem Gerätekonto:** begonnenen und nie begonnenen Rundgang auslassen, dann „↩ Doch machen“ | nie begonnen: Zeile wird gelöscht – meldet die App „Konnte nicht zurückgenommen werden“, fehlt dem Konto das Löschrecht → dem Analyse-Chat melden (Ausweichweg ohne Löschen) |",
         "| T12 | Archiv (Startseite › 🗂) mit „offene“ an | ausgelassene Läufe erscheinen; Öffnen zeigt keine Kategorien (bekannt, wird mit Paket B bereinigt) |",
         "| T10 | Vortag im Tages-Auswahlfeld | Überschrift „Rundgänge am TT.MM.JJJJ – …“; Auslassen nur innerhalb der Nachholtage |", "",
         "## Rückweg", "", "1. `conAuslassen`, `btnRgAuslassen`, `btnRuFertig` löschen. 2. Vorher-Fassungen aus dem Anhang einsetzen. Die neuen Spalten dürfen bleiben; Zeilen mit Status `Ausgelassen` vorher auf `InArbeit` setzen oder löschen.", "",
         "## Anhang – Vorher-Fassungen", ""] + anh
    open(os.path.join(doc_app89.AUS, "PAKET_31_TAG_TEIL_A.md"), "w", encoding="utf-8").write("\n".join(z) + "\n")
    print("geschrieben: pakete/PAKET_31_TAG_TEIL_A.md (%d Properties, neu %s)" % (na, oben))


if __name__ == "__main__":
    main()
