"""Paket 32 (Tagesrundgang Teil B): python3 -I werkzeuge/baukasten.py 2026-10-27_0909 && python3 -I werkzeuge/doc_paket32.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc_app89  # noqa: E402
import doc_generisch as g  # noqa: E402

ERKL = {
    "App.OnStart": "Startwerte für „Tag abschließen“ (`varTagOffen`, `varTagDa`, `varTagLauf`, `varTagStart`, `varTagSig`, `varTagErwartet`, `varTagID`, `varTagTest`, `varTagLeer`).",
    "scrStart.OnVisible": "Neu nach `Set(varAusArchiv, false);`: beendet einen laufenden Tagesablauf. Der Ablauf kommt erst am Ende auf die Startseite; wer vorher dorthin kommt (Zurück, Neustart), hat ihn abgebrochen.",
    "btnRuZurueck.OnSelect": "Vorn: Wer selbst zurück tippt, beendet den Tagesablauf (sonst würde er beim nächsten Öffnen eines Rundgangs ungefragt weiterlaufen).",
    "btnRuProtokoll.OnSelect": "Vorn: Ein von Hand geöffnetes Protokoll setzt keinen Tagesablauf fort.",
    "conRuLaden.Visible": "Das Ladefenster deckt die Rundgang-Übersicht auch in der kurzen Wartezeit des Tagesablaufs ab (nichts antippbar).",
    "conPrLaden.Visible": "Ebenso auf dem Protokoll, solange der Tagesablauf dort wartet.",
    "btnStartTagLaden.OnSelect": "Lädt zusätzlich den Tageseintrag aus `RG_Tage` (für „✓ Tag abgeschlossen · Bericht öffnen“ und „fortsetzen“).",
    "galStartRundgaenge.Height": "Platz für den neuen Knopf „Tag abschließen“ unten.",
    "scrRundgang.OnVisible": "Am Ende: startet im Tagesablauf den Zeitgeber `tmrRuTag`.",
    "btnRuAbschluss.Visible": "„Einzeln abschließen“ ist weg. Der Knopf bleibt unsichtbar bestehen, weil der Tagesablauf seine Abschluss-Logik benutzt (`Select`).",
    "btnRuFertig.Width": "„Rundgang fertig“ jetzt über die ganze Breite.",
    "btnRuAbschluss.OnSelect": "Einzige Änderung: Im Tagesablauf (`varTagSig`) wird die Unterschrift nicht erneut hochgeladen – es gilt die eine Unterschrift vom Tagesende. Am Ende neu: Klappt der Abschluss im Tagesablauf nicht, wird der Ablauf beendet und es erscheint „Tagesabschluss angehalten … fortsetzen“. Sonst unverändert (Mängel, Status, `RG_Unterschriften`).",
    "btnRuUOk.OnSelect": "Der alte Einzelweg setzt `varTagSig` zurück (falls er je wieder benutzt wird).",
    "scrProtokoll.OnVisible": "Am Ende: setzt den Tagesablauf fort, wenn dieses Protokoll gerade dran ist. `varTagLeer` zählt, wie oft der Link noch fehlt (erst beim dritten Mal Abbruch).",
}


def main():
    pen = ["Stifteingabe `penTagUnterschrift` ist im YAML enthalten (klassische Stifteingabe `PenInput`, wie `penRuUnterschrift`). Falls Studio sie nicht annimmt: wie bei Paket 11 über **Einfügen → Suche „Stift“ → Klassisch** in `conTagKarte` einfügen, umbenennen und die Properties aus dem YAML setzen.", ""]
    za, na, oben, anh = g.app_teil(32, ERKL, [
        "1. **Neue SharePoint-Liste `RG_Tage`** mit Spalten: `TagText` (Text), `PrueferName` (Text), `PrueferEmail` (Text), `Status` (Text), `UnterschriftName` (Text), `UnterschriftZeit` (Datum und Uhrzeit), `GesamtUrl` (Mehrere Textzeilen), `AnzahlMaengel` (Zahl), `Ausgelassen` (Mehrere Textzeilen, nur Text), `GesendetAm` (Datum und Uhrzeit), `TestDatensatz` (Ja/Nein, Standard Nein). `Title` bleibt.",
        "2. Rundgang DEV: Daten → Daten hinzufügen → SharePoint → IMS+ → **`RG_Tage`**.",
        "3. **Test V1 nach dem Einsetzen (vor allen anderen Tests):** einen Testrundgang „fertig“ machen, auf der Startseite „Tag abschließen“, unterschreiben. Die App muss selbst zu „Rundgang“ → „Protokoll“ springen, das Ladefenster auf „Rundgang“ verschwindet nach höchstens 2 s. Bleibt sie mit Ladefenster auf „Rundgang“ stehen: App schließen (beendet den Ablauf), `conRuLaden.Visible` auf die Vorher-Fassung `varIsLoading || varWeiter` zurücksetzen, Stand notieren und dem Analyse-Chat melden (`Select` auf einen unsichtbaren Knopf ist in der App belegt: `scrStart.OnVisible` ruft so `btnStartTagLaden` auf).",
        "**Reihenfolge:** A3 `App.OnStart` zuerst (danach OnStart ausführen), dann die YAML-Blöcke A2 (`btnStartTag` und `conTag` auf `scrStart`, `tmrRuTag` auf `scrRundgang`, `tmrPrTag` in `conPrKopf`), dann der Rest von A3. Vorher kurz rot: `varTag…`, `colTagHeute`, `colTagHtml`."],
        nach={"conTag": pen})
    za = [x.replace("## Teil A – Rundgang DEV", "## Einsetzen – Rundgang DEV") for x in za]
    z = ["# Paket 32 – Tagesrundgang Teil B: „Tag abschließen“ mit einer Unterschrift und Gesamtbericht", "",
         "Stand 01.12.2026. Erzeugt mit `werkzeuge/baukasten.py` (paket32) und `werkzeuge/doc_paket32.py`. **Voraussetzung: Paket 31 eingesetzt.** Entscheidungen: `arbeit/2026-11-30_Tagesrundgang/ENTSCHEIDUNGEN.md`.", "",
         "## Kurzfassung", "",
         "- **Startseite:** unten großer grüner Knopf **„Tag abschließen ✓ (n Rundgänge) ›“** – aktiv, sobald jeder Rundgang des Tages fertig, abgeschlossen oder ausgelassen ist (sonst grau: „noch n offen“). Nach dem Abschluss: **„✓ Tag abgeschlossen · Bericht öffnen ›“** (öffnet das Gesamt-PDF).",
         "- **Fenster „Tag abschließen“:** Liste der Rundgänge (✓ fertig / ⊘ ausgelassen mit Grund), Hinweis, **eine Unterschrift**, Knopf „Unterschreiben und Tag abschließen“.",
         "- **Ablauf danach (automatisch, Rundgang für Rundgang):** die bestehende Abschluss-Logik (Mängel anlegen, Status „Abgeschlossen“, Unterschrift in `RG_Unterschriften`) → Einzel-PDF ins Archiv (wie bisher) → nächster Rundgang. Am Ende ein **Gesamt-PDF „Tagesbericht …“** (Deckblatt mit Übersicht, Ausgelassenen und Unterschrift, danach alle Protokolle) im Tagesordner; Link in **`RG_Tage.GesamtUrl`**.",
         "- **Fortsetzbar:** Bricht der Ablauf ab (Verbindung, Fehler, Zurück, Neustart), steht eine Meldung da bzw. ist der Ablauf beendet. Auf der Startseite heißt der Knopf dann **„Tag abschließen fortsetzen ›“** (auch wenn schon alle Rundgänge abgeschlossen sind); er macht dort weiter, schon Abgeschlossenes wird nicht doppelt angelegt, der Gesamtbericht enthält alle. Während des Ablaufs ist der Bildschirm gesperrt (Ladefenster).",
         "- **Grenze:** Der Archiv-Flow `RG_Protokoll_archivieren` gibt keine Antwort zurück. Die App erkennt nur, wenn er sich nicht starten lässt (ausgeschaltet, Verbindung). Scheitert er später in Power Automate, steht der Link trotzdem in der Liste und zeigt ins Leere. Deshalb in T6 die Dateien im Ordner prüfen und in Power Automate den Ausführungsverlauf ansehen.",
         "- **Erneuter Abschluss** (z. B. später noch ein Rundgang fertig): neuer Gesamtbericht, `GesendetAm` wird geleert, damit die Wochenmail ihn wieder mitnimmt.",
         "- **„Einzeln abschließen“ ist weg** (der Knopf bleibt unsichtbar für den Ablauf). „Rundgang fertig“ über die ganze Breite.",
         "- **Mails:** Heute verschickt kein Flow eine Mail je Rundgang (Protokoll-Mail wurde nie gebaut, belegt). Die **Wochenmail an Eduard** ist Teil C unten (Flow, baut Josias).",
         "- Umfang: 1 Liste, %d Properties, neue Steuerelemente `btnStartTag`, `conTag` (mit Stifteingabe), `tmrRuTag`, `tmrPrTag`. Generator 0 Fehler, Mutation 13/13 + 9/9. Unabhängig geprüft in zwei Runden (`arbeit/2026-11-30_Tagesrundgang/pruefung_paket32.md`, `pruefung_paket32_2.md`, Befunde eingearbeitet) → **zum Einfügen freigegeben. Nicht in Studio getestet.**" % na, ""] + za + [
         "## Teil C – Flow „RG_Wochenbericht“ (Power Automate, Josias)", "",
         "1. Neuer Flow **„Geplanter Cloud-Flow“**, Name `RG_Wochenbericht`, Wiederholung **1 Woche, Freitag 14:00** (Zeitzone Berlin).",
         "2. **SharePoint › Elemente abrufen:** Website IMS+, Liste `RG_Tage`, Filterabfrage: `Status eq 'Abgeschlossen' and TestDatensatz eq 0 and GesendetAm eq null`.",
         "3. **Bedingung:** `length(body('Elemente_abrufen')?['value'])` ist größer als 0 (sonst nichts tun).",
         "4. **HTML-Tabelle erstellen** aus dem Wert, Spalten benutzerdefiniert: Datum = `TagText`, Prüfer = `PrueferName`, Mängel = `AnzahlMaengel`, Ausgelassen = Ausdruck `replace(coalesce(item()?['Ausgelassen'], ''), decodeUriComponent('%0A'), ' · ')` (die Tabelle zeigt keine Zeilenumbrüche), Bericht = `GesamtUrl` (Outlook macht den Link meist klickbar).",
         "5. **Office 365 Outlook › E-Mail senden (V2)** an Eduard, Betreff als Ausdruck: `concat('Rundgänge bis ', formatDateTime(convertFromUtc(utcNow(), 'W. Europe Standard Time'), 'dd.MM.yyyy'))`, Text: kurzer Satz + die Tabelle.",
         "6. **Auf alle anwenden** (Wert aus Schritt 2): **SharePoint › Element aktualisieren** `RG_Tage`, ID = ID, `GesendetAm` = `utcNow()`.",
         "7. Zum Testen: einmal manuell auslösen, Mail prüfen; danach `GesendetAm` der Testzeilen wieder leeren.",
         "", "Offen bei Josias/Eduard: Wochentag und ob zusätzlich Mails je Tag gewünscht sind.", "",
         "## Test", "", "| # | Schritt | erwartet |", "|---|---|---|",
         "| T1 | Testtag: 2 Testrundgänge, einer fertig, einer offen | unten grau „Tag abschließen – noch 1 offen“ |",
         "| T2 | zweiten auslassen (Grund) | Knopf grün „Tag abschließen ✓ (1 Rundgang) ›“ |",
         "| T3 | Knopf → Fenster | Liste: „✓ … – n Kategorien“, „⊘ … – ausgelassen: Grund“; „Unterschreiben …“ gesperrt bis gezeichnet |",
         "| T4 | unterschreiben → „Unterschreiben und Tag abschließen“ | App wechselt selbst Rundgang → Protokoll → (nächster) → Startseite; Meldung „Tag abgeschlossen · …“ |",
         "| T5 | SharePoint prüfen | Durchführung `Abgeschlossen`, Mängel angelegt, `RG_Unterschriften` je Rundgang, Einzel-PDF im Tagesordner, beim Rundgang mit einer **n.i.O.-Antwort** (vorher in T1 eintragen) ein Mangel in `RG_Maengel`, `RG_Tage`-Zeile `Abgeschlossen` mit `GesamtUrl`, `Ausgelassen` = „Name: Grund“ |",
         "| T6 | Startseite: „✓ Tag abgeschlossen · Bericht öffnen ›“ | Gesamt-PDF: Deckblatt (Übersicht, Ausgelassene, Unterschrift), dann jedes Protokoll auf eigener Seite; im Tagesordner liegen alle Einzel-PDFs und der Tagesbericht; Power Automate: alle Läufe von `RG_Protokoll_archivieren` erfolgreich |",
         "| T7 | Flow `RG_Protokoll_archivieren` in Power Automate **ausschalten**, Tag mit 2 fertigen Rundgängen abschließen | Meldung „Tagesabschluss angehalten …“ (entweder sofort „nicht archiviert“ oder nach einigen Sekunden; beides richtig); Startseite: „Tag abschließen fortsetzen ›“. Flow einschalten, fortsetzen, unterschreiben → läuft durch, keine doppelten Mängel, Gesamtbericht mit beiden |",
         "| T7b | Während des Ablaufs (Ladefenster) nichts antippbar; App mitten im Ablauf schließen und neu öffnen | Ablauf beendet; Knopf „Tag abschließen fortsetzen ›“ oder „Tag abschließen ✓“; fortsetzen läuft durch |",
         "| T7c | Danach einen schon abgeschlossenen Rundgang von Hand öffnen → „Protokoll“ → zurück | nichts läuft von selbst weiter, keine Meldung „Tag …“ |",
         "| T7d | Tag, an dem alle Rundgänge ausgelassen sind | kein Knopf „Tag abschließen“ (Entscheidung Josias 01.12.: kein Abschluss) |",
         "| T7f | Gemischter Tag: ein echter und ein Testrundgang fertig → Tag abschließen | beide abgeschlossen, Einzel-PDF des Tests im Testordner; Gesamtbericht und `RG_Tage` (ohne „-TEST“) enthalten nur den echten |",
         "| T7e | Vortag (innerhalb `cfgNachholTage`) auf der Startseite wählen, fertigen Rundgang abschließen | Fenstertitel „Tag abschließen: <Datum>“, Name-Zeile mit dem Vortag, `RG_Tage.TagText` = Vortag |",
         "| T8 | Nach dem Tagesabschluss einen ausgelassenen Rundgang „Doch machen“ und fertig machen | Knopf wieder „Tag abschließen ✓“; erneuter Abschluss erstellt einen neuen Gesamtbericht mit allen Rundgängen |",
         "| T9 | „Rundgang fertig“ in der Rundgang-Übersicht | ganze Breite, kein „Einzeln abschließen“ mehr |",
         "| T10 | Flow einmal manuell | Mail an Eduard mit Tabelle und Links; `GesendetAm` gefüllt; nach T8 erneuter Abschluss → `GesendetAm` wieder leer |", "",
         "Entscheidungen Josias 01.12.: Tag nur mit ausgelassenen Rundgängen wird **nicht** abgeschlossen. Gemischter Tag: Testrundgänge werden abgeschlossen und einzeln archiviert, aber **nicht** in den echten Tagesbericht übernommen (auch nicht unter „Ausgelassen“). Offen: Vortage über `cfgNachholTage` hinaus.", "",
         "## Rückweg", "", "1. Zuerst die Vorher-Fassungen aus dem Anhang einsetzen (dann ist „Einzeln abschließen“ wieder da). 2. Danach `btnStartTag`, `conTag`, `tmrRuTag`, `tmrPrTag` löschen (umgekehrt würden die alten Verweise kurz rot). Liste `RG_Tage` darf bleiben.", "",
         "## Anhang – Vorher-Fassungen", ""] + anh
    open(os.path.join(doc_app89.AUS, "PAKET_32_TAG_TEIL_B.md"), "w", encoding="utf-8").write("\n".join(z) + "\n")
    print("geschrieben: pakete/PAKET_32_TAG_TEIL_B.md (%d Properties, neu %s)" % (na, oben))


if __name__ == "__main__":
    main()
