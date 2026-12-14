# Unabhängige Prüfung – P41 Flow-Importpaket „RG Mangel Teams-Aufgabe“

Stand 14.12.2026 · Rolle Prüfer (QA) · Gegenstand: `werkzeuge/flow_p41.py`, `definition.json`, `RG_Mangel_Teams-Aufgabe_P41.zip` · Soll: `pakete/PAKET_41_TEAMS_AUFGABE.md` Schritt 4.
Kennzeichnung: **belegt** (Datei/Export/echtes Paket), **geschlussfolgert**, **UNSICHER**.

## Ergebnis

**Inhaltlich hält sich der Flow vollständig an das Soll, aber das Paket wird so voraussichtlich nicht importiert.** Grund: Im Stamm-Manifest hat die Flow-Ressource einen anderen Schlüssel als ihr Ordner bzw. `assetPaths` (H1). Die Korrektur ist eine Zeile. Danach bleiben zwei Schwachstellen im Soll selbst, keine Abweichungen vom Soll. Die wichtigere ist M1: Der Schleifenschutz hängt still an Name und Typ der Spalte `AufgabeKarteAm`.

Prüfumfang: Ich habe das ZIP entpackt und `definition.json` im ZIP mit der Datei daneben verglichen (gleich). Karte und Triggerbedingung habe ich selbst aus dem Soll geparst und verglichen (gleich). Geprüft wurden außerdem jede Aktion, jeder Zweig und jedes `runAfter`, die Spalten gegen `DataSources.json` des Builder-Exports 14.12. und `validate_flow.py` (0 Fehler). Zum Vergleich dienten 6 echte exportierte Flow-Pakete von GitHub.
Nicht geprüft: echter Import, echter Lauf, die Ausgabeform der Teams-Antwort zur Laufzeit.

## Befunde

### H1 · hoch · Flow-Ressource im Manifest passt nicht zum Asset-Ordner
- **Fundstelle:** `flow_p41.py`: `R_FLOW = uuid5(…"p41/flow")` als Schlüssel in `manifest.json` (`dc84d6ee-…`), aber Ordner und `Microsoft.Flow/flows/manifest.json → assetPaths` = `FLOW_ID` (`6b1f4a41-…0041`).
- **Beleg (belegt):** In allen 5 geprüften echten Exporten ist der Schlüssel der Ressource `Microsoft.Flow/flows` im Stamm-`manifest.json` **identisch** mit dem Eintrag in `assetPaths` und mit dem Ordnernamen. Der `name` in `definition.json` darf abweichen (dailybot).
  - https://raw.githubusercontent.com/zmandel/dailybot/HEAD/flow/manifest.json + `flow/Microsoft.Flow/flows/manifest.json` (d16dcb22-…)
  - https://github.com/microsoft/site-admin (flows/SiteAdminTool, ac97e9d4-…)
  - https://github.com/Apress/pro-microsoft-power-platform (Chapter 27, 7c5b536e-…)
  - https://github.com/htxsg/citizendeveloper (powerapps/polling, a9de63bf-…)
  - https://github.com/mbrg/power-pwn (powerdoor/template_to_zip, dc8e9329-…)
- **Folge (geschlussfolgert):** Der Importer ordnet die Flow-Ressource vermutlich über diesen Schlüssel dem Ordner zu. Findet er keine Definition, meldet er beim Import „Paket ungültig“ oder zeigt den Flow nicht an. Wie der Importer intern arbeitet, ist nicht dokumentiert. Bei allen echten Paketen gilt aber dieselbe Regel.
- **Vorschlag:** In `flow_p41.py` den Flow-Schlüssel gleich dem Ordner setzen, z. B. nach der `uuid5`-Zeile `R_FLOW = FLOW_ID`. Den Rest unverändert lassen und neu erzeugen. Prüfen, dass `manifest.json.resources` den Schlüssel `6b1f4a41-0000-4e41-9a41-000000000041` enthält. Die zusammengesetzte GUID ist formal gültig. Sicherer ist eine zufällige `uuid4`, die an allen drei Stellen gleich ist.

### M1 · mittel · Der Schutz gegen eine Endlosschleife hängt still an der Spalte `AufgabeKarteAm` (Soll-Thema)
- **Fundstelle:** `Merken` (PatchItem `item/AufgabeKarteAm`) zusammen mit der Triggerbedingung `not(equals(…AufgabeGesendetAm, …AufgabeKarteAm))`.
- **Beleg:** Die 5 neuen Spalten fehlen noch im Export, ihre internen Namen sind also nicht belegt. SharePoint ignoriert falsche Feldnamen still (Skill, Goldene Regel 2). Wird `AufgabeKarteAm` mit anderem internem Namen angelegt (Tippfehler, Umbenennung) oder als **„Nur Datum“**, gilt geschlussfolgert: `Merken` schreibt nichts oder nur das Datum, Gesendet ≠ Karte bleibt wahr, und die eigene Änderung durch `Merken` löst den Trigger erneut aus. Dann geht **jede Minute eine neue Karte** raus, bis der Flow ausgeschaltet wird. Test T3 („Auslöser genau einmal“) würde das im Testmodus aufdecken, der Schaden bliebe dort auf Josias' Chat begrenzt.
- **Vorschlag:** Das Problem unmöglich machen. Direkt nach `Merken` eine Bedingung `equals(body('Merken')?['AufgabeKarteAm'], triggerOutputs()?['body/AufgabeGesendetAm'])` einbauen, sonst `Terminate` (Failed, Meldung „AufgabeKarteAm nicht geschrieben“), bevor `KarteJSON`/`Karte` laufen. Dazu im Soll Schritt 1 eine REST-Nachprüfung vor dem Import ergänzen: `_api/web/lists/getbytitle('RG_Maengel')/fields?$select=InternalName,TypeAsString,DisplayFormat&$filter=startswith(InternalName,'Aufgabe') or startswith(InternalName,'Zustaendig')` → `AufgabeKarteAm`/`AufgabeGesendetAm` als `DateTime` mit `DisplayFormat` 1 (Datum und Uhrzeit). Das ist ein neuer Zweig und braucht eine Soll-Änderung plus eine kurze Prüfung.

### N1 · niedrig · Null-Werte in `toLower`/`concat` (Soll-Thema)
- **Fundstelle:** `Element_aktualisieren_Erledigt.item/ErledigtVonEmail` = `toLower(coalesce(email, userPrincipalName))`, `AufgabeAntwort` = `concat(…, responder.displayName, …)`.
- **Beleg:** Laut Microsoft ergeben Null-Werte in Ausdrücken, die einen String erwarten, `InvalidTemplate … of type 'Null'`, Abhilfe ist `coalesce(…, '')` (https://learn.microsoft.com/en-us/troubleshoot/power-platform/power-automate/getting-errors-null-fields). Sind E-Mail und UPN beide leer, scheitert `toLower` (geschlussfolgert, unwahrscheinlich). `concat` mit `null` ist **UNSICHER**: Meiner Erinnerung nach wird `null` dort als leerer Text behandelt, das konnte ich aber nicht belegen.
- **Vorschlag:** `toLower(coalesce(…email, …userPrincipalName, ''))` und `coalesce(body('Karte')?['responder']?['displayName'], '?')` in beiden `concat`.

### N2 · niedrig · Leerer Kommentar ergibt `""` statt `-` (Soll-Thema)
- **Fundstelle:** `coalesce(body('Karte')?['data']?['kommentar'], '-')` im Zweig „Geht nicht“; `ErledigtKommentar` im Zweig „Erledigt“.
- **Beleg (UNSICHER):** Ob Teams ein leeres `Input.Text` weglässt oder als `""` schickt, ist nicht belegt. Bei `""` greift `coalesce` nicht, die Antwort endet dann auf `"): "`. `ErledigtKommentar` überschreibt einen vorhandenen Wert mit leer/null, das ist laut Soll so gewollt.
- **Vorschlag:** `if(empty(body('Karte')?['data']?['kommentar']), '-', body('Karte')?['data']?['kommentar'])`.

### N3 · niedrig · Antwortfelder `responder.*` online nicht belegbar
- **Beleg:** `PostCardAndWaitForResponse` liefert laut Connector-Swagger **dynamische** Ausgaben (`DynamicPostGatherInputToConversationResponse`, https://github.com/Azure/connectors-python-sdk `src/azure/connectors/teams.py`; Referenz https://github.com/sbiothmane/vibeflow `generated/connectors/raw/shared_teams.md`: „The outputs of this operation are dynamic“). `data.<id>` ist **belegt** durch einen echten Export (`body('Post_and_wait')?['data']?['comment']`, https://github.com/dyshah28/speckit-power-platform `flows/SubmitMyWeek.json`) und durch dailybot (`body('Post_Form_to_user')?['data']?['goalsToday']`). Ein echter Export mit `responder.displayName/email/userPrincipalName` war nicht zu finden → **UNSICHER**, wie schon im Soll vermerkt (T3).
- **Vorschlag:** Beibehalten. Bei T3 die Rohausgabe von `Karte` sichern und mit N1 absichern.

### N4 · niedrig · Fehlgeschlagene Zustellung bleibt stumm (Soll-Thema, im Soll bewusst akzeptiert)
- **Fundstelle:** `Jetzt` läuft nur nach `Karte` = Succeeded. Bei Failed (Empfänger nicht gefunden, Teams-App gesperrt) oder TimedOut ist `AufgabeKarteAm` schon gesetzt. Dann gibt es keinen neuen Versuch, und der Builder zeigt weiter „noch keine Antwort“.
- **Vorschlag (optional):** Einen Zweig nach `Karte` mit `runAfter [Failed, TimedOut]` einbauen, der `AufgabeAntwort` = `Nicht zugestellt / keine Antwort (Datum)` schreibt. Das wäre ein neuer Zweig, also Soll-Änderung und Prüfung.

### N5 · niedrig · Hinweise zum Import (geschlussfolgert)
- `connectionReferences.connectionName` (`shared-…-p41`) ist erfunden. Beim Legacy-Import werden die Verbindungen über `connectionsMap.json` → Ressource → „Auswahl beim Import“ neu zugeordnet. Das passt zum Aufbau der echten Pakete (dailybot: `connectionName` mit GUID, sonst gleich). Nach dem Import Verbindungen, Status (aus) und Triggerbedingung prüfen (PROBLEME P-0006).
- Laut einer Antwort auf Microsoft Q&A braucht der Empfänger eine Objekt-ID (https://learn.microsoft.com/en-us/answers/questions/5612929/…). Das ist **widerlegt**: Echte Exporte setzen `body/body/recipient/to` auf eine E-Mail (nyoung30 `Owner/Email`, dyshah28 `tk_email`). T3 prüft das ohnehin.
- Für den Flow-Bot muss die Teams-App „Workflows/Power Automate“ beim Empfänger erlaubt sein (**UNSICHER**, Mandantenrichtlinie, im Zweifel Michael).

## Prüfpunkte ohne Befund

1. **Treue zum Soll (belegt, maschinell und von Hand):** Reihenfolge Trigger → Variable → `Merken` → `KarteJSON` → `Karte` → `Jetzt` → `NochAktuell`. Jeder Ausdruck steht wörtlich im Soll. Die Triggerbedingung ist zeichengleich. Die Karte ist als JSON-Objekt gleich dem Soll-JSON (Titel, Frage, FactSet Ort/Wert/Kommentar/Maßnahme/Frist/Fotos, `Input.Text id=kommentar`, Knöpfe „Erledigt“/„Geht nicht“ mit `aktion`). Weiter gleich: `Testempfaenger` (string, Josias' Adresse), Empfängerausdruck, `string(outputs('KarteJSON'))`, Aktualisierungstext, `limit.timeout = P14D`, `NochAktuell` = AND(gleich `AufgabeGesendetAm`, ungleich `Erledigt`), **„Wenn nein: nichts tun“** = leeres `else`. Die innere Bedingung prüft `aktion = erledigt`. Ja-Zweig: Title, Status Erledigt, ErledigtAm (`yyyy-MM-dd`), ErledigtVon, ErledigtVonEmail, ErledigtKommentar, AufgabeAntwort. Nein-Zweig: Title, Status Offen, AufgabeAntwort. Schrittnamen `Merken`, `KarteJSON`, `Karte`, `Jetzt`, `NochAktuell` stimmen. **Keine Abweichung.**
2. **Paketaufbau** (außer H1): Dateien, `packageSchemaVersion`, Ressourcentypen (`Microsoft.Flow/flows` Root, `Microsoft.PowerApps/apis` System/Child mit id+name, `…/apis/connections` User/Child mit `dependsOn` auf die API), `dependsOn` der Flow-Ressource, `apisMap`/`connectionsMap` nach Referenzschlüssel. `connectionReferences` haben dieselbe Form wie bei dailybot. ZIP mit `/`-Pfaden.
3. **Teams-Aktion (belegt, dailybot `Post_Form_to_user`, nyoung30):** `OpenApiConnectionWebhook`, `operationId PostCardAndWaitForResponse`, `poster "Flow bot"`, `location "Chat with Flow bot"`, `body/body/messageBody`, `body/body/updateMessage`, `body/body/recipient/to`, Zeitlimit unter `limit.timeout`.
4. **SharePoint (belegt):** Der Trigger `GetOnUpdatedItems` hat dieselbe Form wie ein echter PnP-Export (`recurrence` 1 Minute, `splitOn @triggerOutputs()?['body/value']`, `conditions[].expression`; https://github.com/pnp/powerplatform-samples `sharepoint-brokenlinks-checker`). `dataset` und `table` (GUID `499cf280-…`) sind gleich dem Builder-Export. `item/Status/Value` für eine Auswahlspalte ist belegt (nyoung30, `"item/Status/Value": "Completed"`). Die Auswahlwerte `Offen`/`Erledigt` sind gleich `mgOffen`/`mgErledigt`, Standardwert `Offen` (Export). `Frist` und `ErledigtAm` sind laut Export **Nur-Datum** (`format: date`), also passen `yyyy-MM-dd` und `formatDateTime(Frist,'dd.MM.yyyy')` ohne Tagesverschiebung. Keine Pflichtspalten (`required: []`), `Title` ist also unkritisch. Dass nicht gesetzte Felder unverändert bleiben, ist geschlussfolgert: Echte Exporte schicken PatchItem nur mit `id` und einem Feld (nyoung30).
5. **Laufzeit:** Die Schreibvorgänge des Flows lösen ihn nicht erneut aus, weil nach `Merken` Gesendet = Karte gilt und die späteren Patches daran nichts ändern (geschlussfolgert, Grenze siehe M1). Bei erneutem Senden in einem Zwischenzustand wird die alte Karte ignoriert und die neue korrekt ausgelöst. `Compose` mit Objekt und `@{…}` interpoliert die String-Werte, und Anführungszeichen in Freitext bleiben gültiges JSON. Die Datumswerte in `NochAktuell` kommen beide vom selben Connector im selben ISO-Format und sind auf Sekunden genau (geschlussfolgert). Ein gelöschter Mangel lässt `Jetzt` mit 404 fehlschlagen und richtet keinen Schaden an.

## Testergänzung

- Vor dem Import: REST-Abfrage der 5 Spalten (M1).
- Nach dem Import: H1 behoben, Flow einschalten, ~1 Min. warten (P-0006).
- T3: zusätzlich die Rohausgabe von `Karte` sichern (N3), im Verlauf **genau einen** Lauf je Senden zählen und nach 3 Minuten erneut nachsehen (M1).
