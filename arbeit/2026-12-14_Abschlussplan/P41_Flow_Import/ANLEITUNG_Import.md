# P41 · Flow „RG Mangel Teams-Aufgabe“ importieren (statt von Hand bauen)

Stand 14.12.2026 · H-CH-261214-RG-P41-FLOW · Paket: `RG_Mangel_Teams-Aufgabe_P41.zip` (erzeugt mit `werkzeuge/flow_p41.py`).
Inhalt = Paket 41 Schritt 4, Ausdrücke wörtlich aus `pakete/PAKET_41_TEAMS_AUFGABE.md` (das Skript bricht ab, wenn einer nicht wörtlich drinsteht). Liste `RG_Maengel` = `499cf280-95bc-4f64-920e-88a837ff1b59` auf `/sites/IMSKonzept` (belegt, Builder-Export 14.12.). `validate_flow.py`: 9 Aktionen, 0 Fehler, Mutation 5/5. Unabhängig geprüft (`pruefung_unabhaengig.md`): treu zum Soll, H1 (Ressourcen-ID) behoben, M1 → Vorab-Prüfung 0.
**Nicht in Power Automate getestet.** Fällt der Import aus: Handbau nach `P41_Flow.html`.

## 0. Vorab (Pflicht, Schutz gegen Endlosschleife, Prüfung M1)
Im Browser öffnen:
`https://technoformgroup.sharepoint.com/sites/IMSKonzept/_api/web/lists/getbytitle('RG_Maengel')/fields?$select=InternalName,TypeAsString,DisplayFormat&$filter=startswith(InternalName,'Zustaendig') or startswith(InternalName,'Aufgabe')`

Erwartet genau 5 Einträge: `ZustaendigName` Text, `ZustaendigEmail` Text, `AufgabeGesendetAm` DateTime **DisplayFormat 1**, `AufgabeKarteAm` DateTime **DisplayFormat 1**, `AufgabeAntwort` Note. (1 = mit Uhrzeit, 0 = nur Datum.)
Weicht ein Name ab (z. B. `AufgabeKarteAm0`) oder steht bei einem Datum 0: **nicht einschalten**, mir den Text schicken. Sonst schreibt `Merken` nichts Passendes und der Flow schickt jede Minute eine neue Karte.

## Import
| Schritt | Wo | Was |
|---|---|---|
| 1 | make.powerautomate.com → Meine Flows | **Importieren → Paket importieren (Legacy)** → ZIP hochladen |
| 2 | Zeile „RG Mangel Teams-Aufgabe“ (Flow) | Einrichtung: **Als neu erstellen** |
| 3 | Zeile SharePoint (Verbindung) | **Während des Imports auswählen** → deine SharePoint-Verbindung |
| 4 | Zeile Microsoft Teams (Verbindung) | **Während des Imports auswählen** → deine Teams-Verbindung (fehlt sie: dort neu anlegen) |
| 5 | unten | **Importieren** |

## Nach dem Import (P-0006: Import schaltet aus)
| Schritt | Aktion | Prüfen |
|---|---|---|
| 6 | Flow öffnen → Bearbeiten | keine roten Aktionen, Verbindungen grün |
| 7 | Auslöser „Wenn_ein_Element_erstellt_oder_geaendert_wird“ → … → Einstellungen | Triggerbedingung steht drin (`@and(not(empty(…ZustaendigEmail…` ) |
| 8 | Auslöser | Website `IMSKonzept`, Liste `RG_Maengel` |
| 9 | `Variable_initialisieren_Testempfaenger` | Wert = deine Adresse (Testmodus) |
| 10 | `Merken` | Feld `AufgabeKarteAm` = Ausdruck `triggerOutputs()?['body/AufgabeGesendetAm']` (zeigt der Designer das Feld nicht: SharePoint-Spalte fehlt oder Liste neu laden) |
| 11 | `Karte` | Posten als **Flowbot**, Posten in **Chat mit Flowbot**, Empfänger = Ausdruck `if(empty(variables('Testempfaenger')), …)`, Einstellungen → Zeitlimit `P14D` |
| 12 | `NochAktuell` → `Bedingung_Antwort_Erledigt` | Ja: `Element_aktualisieren_Erledigt`, Nein: `Element_aktualisieren_Geht_nicht`; Statusfeld zeigt `Erledigt` bzw. `Offen` |
| 13 | Speichern → zurück → **Einschalten** | Status „Ein“, ~1 Min warten (Abfrage-Auslöser) |

Dann Tests T1–T10 aus dem Paket. **Bei T3 zusätzlich:** im Verlauf darf nach der ersten Karte kein zweiter Lauf kommen. Kommt jede Minute einer: Flow sofort ausschalten. Bei T3 im Ausführungsverlauf die Ausgabe von `Karte` öffnen und die Pfade `data/aktion`, `data/kommentar`, `responder/displayName`, `responder/email` ablesen (UNSICHER laut Paket).

## Rückweg
Flow ausschalten oder löschen. Liste und Builder bleiben unberührt.
