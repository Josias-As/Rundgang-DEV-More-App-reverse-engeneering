# Unabhängige Prüfung Paket 37 und Paket 41 (14.12.2026)

Geprüft: `pakete/PAKET_37_TEST_ZURUECKSETZEN.md`, `pakete/PAKET_41_TEAMS_AUFGABE.md`, Generator `werkzeuge/abschluss.py` (`paket37`, `paket41`), Exporte `2026-12-14_0821` (DEV) und `2026-12-14_Builder`, Vorlage `vorlage_test_zuruecksetzen.js`, Auftrag §4/§8. Nur gelesen, nichts geändert.

**Ergebnis:** Kein Befund der Schwere „hoch“. P37 kann keine Nicht-Testdaten löschen (belegt, siehe unten). P41 hat keine Flow-Schleife. 3 mittlere und 9 niedrige Befunde.

## Was geprüft und in Ordnung ist (belegt)

- **P37, Nicht-Testdaten:** Alle verwendeten Spalten gibt es (`TagText`, `TestDatensatz`, `DurchfuehrungID` in den 5 Listen). Gelöscht wird nur, was beim zweiten frischen Lesen in `btnTrJa` geprüft wurde. Die DEV-App schreibt `TestDatensatz` in allen Wegen: Lauf (`btnRgAktion`, `btnAuslassenJa`), Kategorie (`btnKaSpeichern`: `durch.TestDatensatz`), Mangel (`btnRuAbschluss`: `varDurch.TestDatensatz`) und Tag (`btnTagOk`: `varTagTest`). Ein leeres `TestDatensatz` zählt über `!Coalesce(…; false)` als „kein Test“ und führt zum Abbruch (sicher). `RG_Unterschriften` hat keine `TestDatensatz`-Spalte, hängt aber nur an geprüften Test-Läufen. Ein Lauf, der zwischen dem Lesen und `Remove` neu entsteht, ist nicht in `colTrDurch` und wird nicht gelöscht.
- **P37, Power Fx:** `ForAll(colTrDurch …; Collect(colTrMg …))` ändert eine andere Sammlung als die, über die es läuft. Gültig. Die Sammlungen werden in `Concurrent` angelegt, bevor sie in `ForAll` ergänzt werden. Kein `IfError` als Wert. `Status` in `RG_Durchfuehrungen` ist Text, `"(" & Status & ")"` ist also gültig. Alle Farben (`clrTextGrau`, `clrGesperrt…`, `clrPrimaerHell`, `clrKarte`) stehen in `App.Formulas`. `varSperreBis` und `varIstAdmin` werden in `App.OnStart` gesetzt.
- **P37, Doppelklick:** Für `varIsLoading` gibt es eine Sperre in der Bedingung und eine in `DisplayMode`, dazu `varSperreBis`. T10 ist plausibel.
- **P41, Schleife:** Die Triggerbedingung ist nach „Merken“ falsch (`AufgabeKarteAm` = `AufgabeGesendetAm`). Die Rückschreibungen im Flow ändern keines der drei Felder. `empty(null)` ist wahr, `equals(x; null)` ist falsch. Null-Werte sind also abgefangen.
- **P41, veraltete Karten und schon erledigte Mängel:** Die Bedingung „NochAktuell“ liest den Mangel frisch („Jetzt“) und vergleicht `AufgabeGesendetAm` und den Status. Das ist richtig.
- **P41, JSON-Escape:** Wird der Text als JSON-**Objekt** in „Verfassen“ gespeichert, setzt Power Automate jedes `@{…}` als Zeichenfolgenwert ein. Anführungszeichen in Frage und Kommentar bleiben gültig. **UNSICHER**, falls der Designer den Text als Zeichenfolge übernimmt. Das Paket weist darauf hin.
- **P41, Builder:** Der Connector-Name `'Office365-Benutzer'` und der Aufruf stimmen zeichengleich mit `galPfSuche.Items`. `colMg` lädt ganze Datensätze (`scrMaengel.OnVisible`, kein `ShowColumns`), die neuen Spalten kommen also an. Die Status-Werte stimmen: `mgInArbeit = "InArbeit"`, Flow „Offen“/„Erledigt“. `dpMgDFrist`/`txtMgDVerantw` haben kein `OnChange`, also schreibt `Reset` nichts.
- **P41, Layout:** In `conMgDetail` (Breite 1366 − 772 = 594) liegt `btnMgDAufgabe` bei X 382–578 und Y 200–232. `btnMgDPdf` endet bei Y 194, `galMgFotos` endet bei X 374 (8 px Abstand), `lblMgDStatusT` beginnt bei Y 238. Keine Überlappung.

## Befunde

### M1 (mittel) – P37: `btnStartTestReset` liegt über allen Fenstern der Startseite

- **Fundstelle:** P37 Schritt 2.1, eingefügt in `scrStart` (Export: Reihenfolge `… conStartLaden, conStartOffen, btnStartArchiv, conPwWahl, conAuslassen, btnStartTag, conTag`).
- **Begründung:** Was in `scrStart` eingefügt wird, kommt nach oben. Der Knopf (Y 104–140, X 424–744 bei 768 px) liegt dann über:
  - `conPwWahl` (deckender Hintergrund `clrHintergrund`). Er überdeckt dort `lblPwHinweis` (Y 84–132).
  - `conAuslassen` und `conTag`.

  Er ist sichtbar und anklickbar (`Visible = varIstAdmin`, gesperrt nur bei `varIsLoading`). Ein Admin kann so mitten im Tagesabschluss (`conTag` mit Unterschrift) die Läufe löschen. Danach bleibt `conTag` offen und zeigt gelöschte Läufe.
- **Korrektur:** `Visible` = `varIstAdmin && !varTagOffen && !varAuslassOffen && !conPwWahl.Visible`. Zusätzlich in der Strukturansicht `btnStartTestReset` direkt hinter `ddStartTag` verschieben (unter `conStartLaden`). In die Nachprüf-Liste aufnehmen.

### M2 (mittel) – P37: Test T3 ist so nicht ausführbar, T5 hängt daran

- **Fundstelle:** Testtabelle T3 („zwei Testrundgänge starten, einen mit Mangel (n.i.O.) abschließen“).
- **Begründung (belegt):** `btnRuAbschluss.Visible = false`. Ein einzelner Rundgang lässt sich nicht abschließen. Mängel (`Collect(RG_Maengel …)` in `btnRuAbschluss`) und Unterschriften entstehen nur über „Tag abschließen“ (`btnStartTag` → `conTag` → `tmrRuTag`). Dieser Knopf erscheint erst, wenn kein Rundgang des Tages mehr `offen`/`inarbeit` ist. Sind heute echte Rundgänge fällig, müsste der Tester sie auslassen. `btnAuslassenJa` schreibt dann Läufe mit `TestDatensatz = false` (`varAuslassTest` = `Testrundgang` des echten Rundgangs). P37 bricht danach ab (T8), und der Test bekommt nie Mängel oder Unterschriften.
- **Korrektur:** T3 umschreiben. Die Test-Rundgänge an einem Tag „Fertig“ melden, an dem nur Testrundgänge im Plan stehen, und mit „Tag abschließen“ (eine Unterschrift) abschließen. Erwartet: Zahlen inklusive 1 Tagesabschluss. Den Hinweis ergänzen, dass jeder ausgelassene echte Rundgang den Knopf sperrt. Alternativ T3 ohne Mangel (nur Kategorien) und Mängel/Unterschriften nur an einem reinen Testtag prüfen.

### M3 (mittel) – P41: Test T6 kann je nach Abfragetakt nur eine Karte erzeugen

- **Fundstelle:** P41 Test T6 („zweimal hintereinander senden …, auf der ersten Karte Erledigt“).
- **Begründung:** „Wenn ein Element erstellt oder geändert wird“ fragt in Abständen ab und sieht nur den neuesten Stand eines Elements. Wird „Erneut senden“ getippt, bevor der erste Lauf gestartet ist (Minutenbereich), hat das Element nur das zweite `AufgabeGesendetAm`. Es gibt dann eine Karte, und der Test „erste Karte veraltet“ ist nicht ausführbar. Das ist kein Fehler der Logik, aber der Testbogen führt zu einer Fehlinterpretation.
- **Korrektur:** T6 so fassen: „Senden, **warten bis die erste Karte in Teams da ist**, dann ‚Erneut senden‘, zweite Karte abwarten, dann auf der ersten ‚Erledigt‘.“ In der Kurzfassung ergänzen: „Erneut senden kurz nach dem ersten Senden ersetzt die erste Karte, bevor sie verschickt ist.“

### N1 (niedrig) – P37: Die Aussage „Gelöscht wird genau nach den gezeigten IDs“ stimmt nicht ganz

- **Fundstelle:** Kurzfassung, `btnTrJa.OnSelect` (`varTrSig`).
- **Begründung:** `varTrSig` vergleicht nur die Anzahlen und die Lauf-IDs. Gelöscht werden die IDs aus dem **zweiten** Lesen. Werden in der Zwischenzeit ein Mangel oder eine Kategorie gegen einen anderen getauscht (gleiche Zahl), weicht die Menge ab. Das ist sicher, weil alles erneut auf `TestDatensatz` geprüft wird, aber die Beschreibung ist falsch.
- **Korrektur:** Den Satz ersetzen durch „gelöscht wird, was beim zweiten Lesen gefunden und geprüft wurde“. Oder `Concat(colTrErg; ID; ",")` und `Concat(colTrMg; ID; ",")` mit in `varTrSig` aufnehmen.

### N2 (niedrig) – P37: Die Meldung beim Rest-Check kann irreführen

- **Fundstelle:** `P37_REST` (`LookUp(RG_Durchfuehrungen; TagText = varTrTag)`).
- **Begründung:** Wird während des Löschens auf einem anderen Gerät ein Lauf gestartet, meldet die App „Nicht alles gelöscht. Löschrecht des Kontos prüfen“, obwohl alle gezeigten Daten weg sind.
- **Korrektur:** Für Läufe, Kategorien und Tage über die IDs prüfen wie bei Mängeln und Unterschriften, also mit `ForAll(colTrDurch As d; {w: !IsBlank(LookUp(RG_Durchfuehrungen; ID = d.ID).ID)})`. Oder den Meldungstext um „oder inzwischen neu angelegt“ ergänzen.

### N3 (niedrig) – P37: Nur „heute“, nicht der Tag, den die Startseite gerade zeigt

- **Fundstelle:** `Set(varTrTag; Text(Today(); "yyyy-mm-dd"))`. Die Startseite arbeitet dagegen mit `varTagText` (Auswahl `ddStartTag`, Nachholen).
- **Begründung:** Testläufe, die für einen nachgeholten Vortag angelegt wurden (`TagText` = Vortag), erreicht der Knopf nicht. Das Konsolen-Skript konnte das über `TAG`. Die Wirkung entspricht dem Auftrag („heute“), ist aber eine Lücke beim Testen von „Nachholen“.
- **Korrektur:** Optional `varTrTag` = `varTagText` setzen und den Knopftext auf „Testläufe dieses Tages zurücksetzen“ ändern (Datum steht im Fenster). Sonst im Paket als Grenze nennen.

### N4 (niedrig) – P37: Reste ohne Lauf lassen sich nicht entfernen

- **Fundstelle:** `lblTrText`, `btnTrJa.DisplayMode` (`IsEmpty(colTrDurch)` → gesperrt).
- **Begründung:** Bleiben nach einem Teilfehler nur `RG_Tage`- oder `RG_KategorieErgebnisse`-Zeilen übrig (z. B. Löschrecht auf `RG_Durchfuehrungen`, aber nicht auf `RG_Tage`, oder umgekehrt beim nächsten Mal), heißt es „keinen Lauf. Nichts zu tun“. Die Reste bleiben stehen. Das ist dieselbe Grenze wie im Skript.
- **Korrektur:** Die Sperre auf `IsEmpty(colTrDurch) && IsEmpty(colTrErg) && IsEmpty(colTrTage)` ändern und den Text entsprechend anpassen. Oder die Grenze im Paket nennen (Aufräumen dann per Konsole).

### N5 (niedrig) – P37: T7 ist kaum ausführbar

- **Fundstelle:** T7 („Josias' Konto testweise ohne Löschrecht“).
- **Begründung:** Josias ist Website-Besitzer. Ihm Rechte zu entziehen ist im Alltag nicht praktikabel. Getestet wird faktisch nur der Fall „mit Recht“.
- **Korrektur:** T7 auf das Gerätekonto beschränken: eintragen in `cfgAdmins`, vorher dessen Berechtigungsstufe in den 5 Listen nachsehen (Listeneinstellungen → Berechtigungen → „Berechtigungen prüfen“). Ohne-Recht-Fall als „nicht getestet“ führen.

### N6 (niedrig) – P41: Ein veraltetes oder schon erledigtes Element bestätigt trotzdem „ist eingetragen“

- **Fundstelle:** Flow Schritt 5, Aktualisierungsnachricht „Danke, ist im Rundgang eingetragen.“
- **Begründung:** Die Nachricht ersetzt die Karte sofort bei der Antwort, also bevor „NochAktuell“ geprüft wird. Bei T6 (erste Karte) und T7 (schon erledigt) liest die Person „eingetragen“, obwohl nichts geschrieben wurde.
- **Korrektur:** Einen neutralen Text verwenden: „Danke für die Rückmeldung.“ Optional im Zweig „Wenn nein“ eine Teams-Nachricht „Diese Aufgabe war schon erledigt oder wurde neu gesendet – nichts geändert.“ an den Antwortenden senden.

### N7 (niedrig) – P41: `ErledigtAm` nach UTC-Datum

- **Fundstelle:** Flow 7, `ErledigtAm` = `formatDateTime(utcNow(); 'yyyy-MM-dd')`.
- **Begründung:** Zwischen 00:00 und 01:00 (Winterzeit) bzw. 02:00 (Sommerzeit) Ortszeit steht der Vortag in der Liste.
- **Korrektur:** `convertFromUtc(utcNow(), 'W. Europe Standard Time', 'yyyy-MM-dd')` verwenden.

### N8 (niedrig) – P41: Nachlese in `btnMgAufJa` ohne `Refresh`, der Vergleich ist bei erneutem Senden blind

- **Fundstelle:** `If(!varPatchFehler && LookUp(RG_Maengel; ID = varMgID).ZustaendigEmail = varMgAufPerson.Email; …)`.
- **Begründung:** Die Formelregel lautet „Refresh vor jedem Frisch-Lesen (E-01)“. Hier wird ohne `Refresh` gelesen, also aus dem Zwischenspeicher. Beim erneuten Senden an dieselbe Person ist `ZustaendigEmail` schon vorher gleich. Ein Patch, der still nicht ankommt, bliebe unentdeckt. `IsError` fängt das Meiste ab, deshalb niedrig.
- **Korrektur:** Vor der Nachlese `Refresh(RG_Maengel);;` einfügen und zusätzlich `Text(LookUp(RG_Maengel; ID = varMgID).AufgabeGesendetAm; "yyyymmddhhmm") = Text(t; "yyyymmddhhmm")` prüfen (innerhalb des `With` mit `t`).

### N9 (niedrig) – P41: Unbeantwortete Karten und gelöschte Test-Mängel

- **Fundstelle:** Flow Schritt 5–7, Zusammenspiel mit P37.
- **Begründung:** Eine Karte ohne Antwort endet nach dem Zeitlimit der Aktion (höchstens 30 Tage Laufzeit) mit einem Fehler. Der Mangel bleibt „InArbeit“ und zeigt „noch keine Antwort“. Löscht P37 einen Test-Mangel, während seine Karte wartet, schlagen „Jetzt“ und „Element aktualisieren“ fehl. Es entstehen nur Fehlermails, kein Datenschaden. Ebenso: Schlägt „Merken“ fehl, kommt keine Karte, der Builder zeigt aber „gesendet“.
- **Korrektur:** In der Anleitung den Satz ergänzen: „Fehlgeschlagene Läufe zu gelöschten Test-Mängeln sind normal.“ Optional: Zeitlimit der Karte (Einstellungen → Timeout, z. B. `P14D`) setzen und danach `AufgabeAntwort` = „keine Antwort“.

### Zusatz (UNSICHER, keine Änderung nötig)

- `responder/userPrincipalName` ist nicht immer gleich der Mailadresse. P29 nennt das Feld `ErledigtVonEmail`. Falls der Lauf in T3 `responder/email` zeigt, das Feld lieber daraus füllen.
- Der Empfänger in der Teams-Aktion ist `ZustaendigEmail` (`Mail` aus `SearchUserV2`). Bei Konten, deren Mail nicht der UPN entspricht, kann der Flowbot die Person nicht finden. Beim ersten Echtversand an eine andere Person prüfen.
