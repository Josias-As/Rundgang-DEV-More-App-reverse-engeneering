"""Paket 32 (Tagesrundgang Teil B): python3 -I werkzeuge/baukasten.py 2026-10-27_0909 && python3 -I werkzeuge/doc_paket32.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc_app89  # noqa: E402
import doc_generisch as g  # noqa: E402

ERKL = {
    "App.OnStart": "Startwerte für „Tag abschließen“ (`varTagOffen`, `varTagDa`, `varTagLauf`, `varTagStart`, `varTagSig`, `varTagErwartet`, `varTagID`, `varTagTest`).",
    "btnStartTagLaden.OnSelect": "Lädt zusätzlich den Tageseintrag aus `RG_Tage` (für „✓ Tag abgeschlossen · Bericht öffnen“).",
    "galStartRundgaenge.Height": "Platz für den neuen Knopf „Tag abschließen“ unten.",
    "scrRundgang.OnVisible": "Am Ende: startet im Tagesablauf den Zeitgeber `tmrRuTag`.",
    "btnRuAbschluss.Visible": "„Einzeln abschließen“ ist weg. Der Knopf bleibt unsichtbar bestehen, weil der Tagesablauf seine Abschluss-Logik benutzt (`Select`).",
    "btnRuFertig.Width": "„Rundgang fertig“ jetzt über die ganze Breite.",
    "btnRuAbschluss.OnSelect": "Einzige Änderung: Im Tagesablauf (`varTagSig`) wird die Unterschrift nicht erneut hochgeladen – es gilt die eine Unterschrift vom Tagesende. Sonst unverändert (Mängel, Status, `RG_Unterschriften`).",
    "btnRuUOk.OnSelect": "Der alte Einzelweg setzt `varTagSig` zurück (falls er je wieder benutzt wird).",
    "scrProtokoll.OnVisible": "Am Ende: setzt den Tagesablauf fort, wenn dieses Protokoll gerade dran ist.",
}


def main():
    pen = ["Stifteingabe `penTagUnterschrift` ist im YAML enthalten (klassische Stifteingabe `PenInput`, wie `penRuUnterschrift`). Falls Studio sie nicht annimmt: wie bei Paket 11 über **Einfügen → Suche „Stift“ → Klassisch** in `conTagKarte` einfügen, umbenennen und die Properties aus dem YAML setzen.", ""]
    za, na, oben, anh = g.app_teil(32, ERKL, [
        "1. **Neue SharePoint-Liste `RG_Tage`** mit Spalten: `TagText` (Text), `PrueferName` (Text), `PrueferEmail` (Text), `Status` (Text), `UnterschriftName` (Text), `UnterschriftZeit` (Datum und Uhrzeit), `GesamtUrl` (Mehrere Textzeilen), `AnzahlMaengel` (Zahl), `Ausgelassen` (Mehrere Textzeilen, nur Text), `GesendetAm` (Datum und Uhrzeit), `TestDatensatz` (Ja/Nein, Standard Nein). `Title` bleibt.",
        "2. Rundgang DEV: Daten → Daten hinzufügen → SharePoint → IMS+ → **`RG_Tage`**.",
        "3. **Vorab-Test V1:** In der Vorschau einen Testrundgang „fertig“ machen, auf der Startseite „Tag abschließen“, unterschreiben. Die App muss selbst zu „Rundgang“ → „Protokoll“ springen. Bleibt sie auf „Rundgang“ stehen, löst `Select` den unsichtbaren Knopf nicht aus → `btnRuAbschluss.Visible` auf `varTagErwartet = varDurchID` setzen und dem Analyse-Chat melden.",
        "**Reihenfolge:** A3 `App.OnStart` zuerst (danach OnStart ausführen), dann die YAML-Blöcke A2 (`btnStartTag` und `conTag` auf `scrStart`, `tmrRuTag` auf `scrRundgang`, `tmrPrTag` in `conPrKopf`), dann der Rest von A3. Vorher kurz rot: `varTag…`, `colTagHeute`, `colTagHtml`."],
        nach={"conTag": pen})
    z = ["# Paket 32 – Tagesrundgang Teil B: „Tag abschließen“ mit einer Unterschrift und Gesamtbericht", "",
         "Stand 30.11.2026. Erzeugt mit `werkzeuge/baukasten.py` (paket32) und `werkzeuge/doc_paket32.py`. **Voraussetzung: Paket 31 eingesetzt.** Entscheidungen: `arbeit/2026-11-30_Tagesrundgang/ENTSCHEIDUNGEN.md`.", "",
         "## Kurzfassung", "",
         "- **Startseite:** unten großer grüner Knopf **„Tag abschließen ✓ (n Rundgänge) ›“** – aktiv, sobald jeder Rundgang des Tages fertig, abgeschlossen oder ausgelassen ist (sonst grau: „noch n offen“). Nach dem Abschluss: **„✓ Tag abgeschlossen · Bericht öffnen ›“** (öffnet das Gesamt-PDF).",
         "- **Fenster „Tag abschließen“:** Liste der Rundgänge (✓ fertig / ⊘ ausgelassen mit Grund), Hinweis, **eine Unterschrift**, Knopf „Unterschreiben und Tag abschließen“.",
         "- **Ablauf danach (automatisch, Rundgang für Rundgang):** die bestehende Abschluss-Logik (Mängel anlegen, Status „Abgeschlossen“, Unterschrift in `RG_Unterschriften`) → Einzel-PDF ins Archiv (wie bisher) → nächster Rundgang. Am Ende ein **Gesamt-PDF „Tagesbericht …“** (Deckblatt mit Übersicht, Ausgelassenen und Unterschrift, danach alle Protokolle) im Tagesordner; Link in **`RG_Tage.GesamtUrl`**.",
         "- **Fortsetzbar:** Bricht der Ablauf ab (Verbindung, Fehler), steht eine Meldung da. Erneut „Tag abschließen“ macht dort weiter; schon Abgeschlossenes wird nicht doppelt angelegt.",
         "- **„Einzeln abschließen“ ist weg** (der Knopf bleibt unsichtbar für den Ablauf). „Rundgang fertig“ über die ganze Breite.",
         "- **Mails:** Heute verschickt kein Flow eine Mail je Rundgang (Protokoll-Mail wurde nie gebaut, belegt). Die **Wochenmail an Eduard** ist Teil C unten (Flow, baut Josias).",
         "- Umfang: 1 Liste, %d Properties, neue Steuerelemente `btnStartTag`, `conTag` (mit Stifteingabe), `tmrRuTag`, `tmrPrTag`. Generator 0 Fehler, Mutation 13/13 + 9/9. **Nicht in Studio getestet.**" % na, ""] + za + [
         "## Teil C – Flow „RG_Wochenbericht“ (Power Automate, Josias)", "",
         "1. Neuer Flow **„Geplanter Cloud-Flow“**, Name `RG_Wochenbericht`, Wiederholung **1 Woche, Freitag 14:00** (Zeitzone Berlin).",
         "2. **SharePoint › Elemente abrufen:** Website IMS+, Liste `RG_Tage`, Filterabfrage: `Status eq 'Abgeschlossen' and TestDatensatz eq 0 and GesendetAm eq null`.",
         "3. **Bedingung:** `length(body('Elemente_abrufen')?['value'])` ist größer als 0 (sonst nichts tun).",
         "4. **HTML-Tabelle erstellen** aus dem Wert, Spalten benutzerdefiniert: Datum = `TagText`, Prüfer = `PrueferName`, Mängel = `AnzahlMaengel`, Ausgelassen = `Ausgelassen`, Bericht = `GesamtUrl`.",
         "5. **Office 365 Outlook › E-Mail senden (V2)** an Eduard, Betreff „Rundgänge KW …“, Text: kurzer Satz + die Tabelle.",
         "6. **Auf alle anwenden** (Wert aus Schritt 2): **SharePoint › Element aktualisieren** `RG_Tage`, ID = ID, `GesendetAm` = `utcNow()`.",
         "7. Zum Testen: einmal manuell auslösen, Mail prüfen; danach `GesendetAm` der Testzeilen wieder leeren.",
         "", "Offen bei Josias/Eduard: Wochentag und ob zusätzlich Mails je Tag gewünscht sind.", "",
         "## Test", "", "| # | Schritt | erwartet |", "|---|---|---|",
         "| T1 | Testtag: 2 Testrundgänge, einer fertig, einer offen | unten grau „Tag abschließen – noch 1 offen“ |",
         "| T2 | zweiten auslassen (Grund) | Knopf grün „Tag abschließen ✓ (1 Rundgänge) ›“ |",
         "| T3 | Knopf → Fenster | Liste: „✓ … – n Kategorien“, „⊘ … – ausgelassen: Grund“; „Unterschreiben …“ gesperrt bis gezeichnet |",
         "| T4 | unterschreiben → „Unterschreiben und Tag abschließen“ | App wechselt selbst Rundgang → Protokoll → (nächster) → Startseite; Meldung „Tag abgeschlossen · …“ |",
         "| T5 | SharePoint prüfen | Durchführung `Abgeschlossen`, Mängel angelegt, `RG_Unterschriften` je Rundgang, Einzel-PDF im Tagesordner, `RG_Tage`-Zeile `Abgeschlossen` mit `GesamtUrl`, `Ausgelassen` = „Name: Grund“ |",
         "| T6 | Startseite: „✓ Tag abgeschlossen · Bericht öffnen ›“ | Gesamt-PDF: Deckblatt (Übersicht, Ausgelassene, Unterschrift), dann jedes Protokoll auf eigener Seite |",
         "| T7 | Abbruch simulieren: während des Ablaufs WLAN aus | Meldung „angehalten …“; WLAN an, „Tag abschließen“ erneut → macht weiter, keine doppelten Mängel |",
         "| T8 | Nach dem Tagesabschluss noch einen Rundgang fertig machen | Knopf wieder „Tag abschließen ✓“; erneuter Abschluss erstellt einen neuen Gesamtbericht mit allen Rundgängen |",
         "| T9 | „Rundgang fertig“ in der Rundgang-Übersicht | ganze Breite, kein „Einzeln abschließen“ mehr |",
         "| T10 | Flow einmal manuell | Mail an Eduard mit Tabelle und Links; `GesendetAm` gefüllt |", "",
         "## Rückweg", "", "1. `btnStartTag`, `conTag`, `tmrRuTag`, `tmrPrTag` löschen. 2. Vorher-Fassungen aus dem Anhang einsetzen (dann ist „Einzeln abschließen“ wieder da). Liste `RG_Tage` darf bleiben.", "",
         "## Anhang – Vorher-Fassungen", ""] + anh
    open(os.path.join(doc_app89.AUS, "PAKET_32_TAG_TEIL_B.md"), "w", encoding="utf-8").write("\n".join(z) + "\n")
    print("geschrieben: pakete/PAKET_32_TAG_TEIL_B.md (%d Properties, neu %s)" % (na, oben))


if __name__ == "__main__":
    main()
