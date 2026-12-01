# Unabhängige Prüfung Paket 32, Runde 2 (01.12.2026)
Statisch: PAKET_32_TAG_TEIL_B.md (neue Fassung), Export 30.11. (Z-Reihenfolge, alle `Navigate`-Stellen), Runde 1. Generator nicht neu gelaufen, nichts in Studio getestet. Schwere: hoch / mittel / niedrig.

## (a) Befunde Runde 1
1. Fortsetzen unmöglich (hoch): **behoben.** `btnStartTag.Visible` enthält `Status = stInArbeit`; Text „fortsetzen“ nur bei alle fertig/abgeschlossen; „Bericht“ nur mit `GesamtUrl` und ohne offene Zeile. Zustände Text/Fill/Color/OnSelect/DisplayMode sind einheitlich (gleiche Bedingung „Bericht“ in allen vier).
2. Zurück während des Ablaufs (hoch): **behoben.** `scrStart.OnVisible` setzt alle vier Variablen zurück; der Ablauf berührt `scrStart` nur am Ende (alle `Navigate` im Export geprüft). `conRuLaden` (Z-Reihenfolge nach `conRuKopf`) und `conPrLaden` (nach `conPrKopf`) decken die Zurück-Knöpfe ab.
3. Abbruch in `btnRuAbschluss` (mittel): **teilweise.** `varTagErwartet`/`varTagSig` werden in Zurück/Protokoll-Knöpfen und `scrStart` geleert, das reicht. Offen: Meldungen „Bitte … erneut tippen“ (Knopf unsichtbar) und kein „Tagesabschluss angehalten“-Hinweis, siehe N2.
4. Rennen tmrPrArchiv/tmrPrTag (mittel): **teilweise.** `varTagLeer` (3. leerer Tick bricht ab) behebt das Rennen. Offen: Flow ohne Antwort, Fehler im Flow bleiben unbemerkt, `GesamtUrl` kann ins Leere zeigen; im Dokument nicht benannt (N4).
5. Timer-Flanke (mittel): **behoben.** `varTagLauf` wird vor jedem `Navigate` nach `scrProtokoll` auf false gesetzt, `OnVisible` setzt es wieder true; Gleiches für `varTagStart` (Timer setzt es selbst false).
6. Tage nur mit Ausgelassenen / Vortage über `cfgNachholTage` (mittel): **offen** (bewusst, Frage an Josias, T7d). Unverändert.
7. Dokument (mittel): **behoben** (A3.2 ein Block, V1 „nach dem Einsetzen“, Rückweg-Reihenfolge, Rückfall-Hinweis weg). Rest: N5.
8. Unterschrift/Mischtag (niedrig): **teilweise** (Mischtag weiter offen, im Dokument genannt; Lücke „Status vor Unterschriften-Zeile“ vorbestehend).
9. Anzeige (niedrig): **behoben** (Plural, Knopfbreiten, `lblTagName` laut Dokument); `!(!IsEmpty())` bleibt, nur kosmetisch.
10. Tests (niedrig): **weitgehend behoben** (T7 per Flow aus, T7b–e neu, T5 mit n.i.O.). Fehlt: T-„Abbruch in der Mitte, dann ‚Protokoll‘ von Hand“ ist als T7c da; „alle Rundgänge schon abgeschlossen, Flow-Fehler beim Gesamt-PDF“ fehlt (N4).
11. Flow (niedrig): **behoben** (`GesendetAm: Blank()` im Patch, Betreff-Ausdruck, Ausgelassen mit „ · “).

## (b) Neue Befunde
N1 niedrig – Kein Fehler in der Power-Fx-Logik gefunden: mehrarmiges `If` in `tmrPrTag` (Arme: `IsBlank && varTagLeer < 2` / `IsBlank` / sonst) ist wohlgeformt, `varTagLeer` wird bei jedem `OnVisible` auf 0 gesetzt; Schema `colTagHtml` einheitlich; Patch-Felder passen zur Spaltenliste A1. Sperre kann nicht hängen: leere URL bricht nach 3 Ticks ab, Status ≠ abgeschlossen ebenso (beide setzen `varTagLauf = false`).
N2 mittel – `tmrRuTag`, Arm 2: `varTagErwartet`/`varTagSig` werden vor `Select(btnRuAbschluss)` gesetzt. Scheitert dessen Abschluss (Kategorien fehlen, Mängel, Status), bleibt der Nutzer auf `scrRundgang` mit nur der Standard-Notify („Rundgang abschließen erneut tippen“ – der Knopf ist unsichtbar), ohne Hinweis auf den Tagesabschluss. Vorschlag: im `tmrRuTag` nach dem `Select` `If(varDurch.Status <> stAbgeschlossen; Notify("Tagesabschluss angehalten bei …, bitte Startseite → Tag abschließen"))` (nach `Refresh` prüfen) oder Texte mit `If(varTagSig; …)`.
N3 mittel (UNSICHER) – Hänger durch Timer: `conRuLaden` zeigt bei `varTagStart`; löst `tmrRuTag` (Visible false, 700 ms) nicht aus, bleibt der Bildschirm gesperrt, auch Zurück. Unsichtbare Zeitgeber laufen in dieser App sonst (belegt?), Test V1 würde es zeigen. Absicherung: `conRuLaden` nur bis 5 s (`varTagStart && DateDiff(varProtokollZeit; Now(); Seconds) < 5` ist keine saubere Lösung); einfacher: V1 ausdrücklich „Ladefenster verschwindet innerhalb 2 s“ prüfen und im Rückfall Vorher-Fassung `conRuLaden.Visible` nennen.
N4 mittel – Dokument verschweigt, dass der Archiv-Flow keine Antwort liefert: Flow-Fehler nach dem Start (Datei fehlt) bleiben unbemerkt, `GesamtUrl`/`ProtokollUrl` können leer verlinken. Kurzfassung „Bricht ab … Meldung“ gilt nur für Run-Fehler und leere URL. Vorschlag: einen Satz in die Kurzfassung und T6 „Link öffnet, Datei vorhanden“ (steht fast: T6 prüft Inhalt) um „und Einzel-PDFs im Ordner“ ergänzen.
N5 niedrig – Doku: Kopf nennt „Teil B“, Abschnitte heißen A1–A3 (A3 `App.OnStart` vor A2 einzufügen, im Text erklärt, aber verwirrend); Kurzfassung behauptet „zwei Runden geprüft“ vor Abschluss dieser Runde, Zahl „14 Properties“ stimmt (14 A3-Blöcke).
N6 niedrig – `colTagHeute` filtert nur `TagText`, bei Test- und echter Zeile am selben Tag (`T-…` und `T-…-TEST`) liefert `LookUp` die erste: Knopfzustand kann wechseln. Vorschlag: Filter zusätzlich `TestDatensatz = varTagTest`-Logik oder im Dokument als Grenzfall nennen.
N7 niedrig – T7 setzt voraus, dass `Run` bei ausgeschaltetem Flow einen Fehler liefert (sonst greift nur der „nicht archiviert“-Pfad nach 3 Ticks, auch gut). Beide Ausgänge sind erlaubt; Erwartung im Test so formulieren.

## Fazit
Beide hohen Befunde (1, 2) sind behoben, keine neuen hohen Fehler. Freigabe möglich, wenn N2 und N4 (kurz) eingearbeitet werden; N3 durch Test V1 absichern. Rest niedrig.
