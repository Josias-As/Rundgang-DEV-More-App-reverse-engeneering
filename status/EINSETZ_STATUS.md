# Einsetz-Status (vom Einsetz-Chat gepflegt)

Eine Zeile Kopf je Paket, darunter was gemacht und geprüft wurde. Neueste oben. Nach **jedem** Einbauschritt ergänzt der Einsetz-Chat hier einen Eintrag und pusht ihn.

Legende: ✅ eingebaut und geprüft · 🟡 eingebaut, noch nicht geprüft/getestet · ⏳ offen

---

## Übersicht

| Paket | App | Stand | Geprüft durch | Offen |
|---|---|---|---|---|
| 44 Platz für lange Texte | Verwaltung + App | ⏳ gebaut 15.12., Einsetzen läuft | Werte aus Export 15.12. | Einsetzen, Sichtprüfung |
| 43 Bericht-Fix + eine Unterschrift | App | ⏳ gebaut 15.12., Einsetzen läuft | Klammern ok, Ursache gemessen | Einsetzen, Test Tag abschließen |
| 42 Mangel-Verlauf | SP + Builder + Flow | 🟡 eingesetzt 14.12. (Josias „next“), Test offen | YAML ok, Ersetzungen je 1×, Klammern ok | Einsetzen, Test |
| 40 Route Raum für Raum | DEV | 🟡 eingesetzt 14.12., Navigation neu (Startseite-Karte → Übersicht → Schritt), Test offen | Generator: YAML ok, Klammern ok | Einsetzen, Test 1–7, Export-Abgleich |
| 41 Mängel als Teams-Aufgabe | SP + Builder + Flow | 🟡 SP + Builder + Flow eingesetzt 14.12.; Karte, Erledigt, Geht nicht ✅ gemessen; Fix „keine“ statt „-“ drin | – | Test T1–T10 im Testmodus, danach `Testempfaenger` leeren, Export-Abgleich |
| 39 Route Daten + Builder | SP + Builder | 🟡 eingesetzt 14.12., Startbefüllung ✅ gemessen (397/397) | REST-Nachlesen | Test T1–T11, Export-Abgleich |
| 37 Test-Zurücksetzen | DEV | 🟡 eingesetzt 14.12., Test offen (T3, T5–T7) | – | T6 Papierkorb, T7 Löschrecht Gerätekonto |
| 38 Hinweistexte | SP + DEV + Builder | 🟡 eingesetzt 14.12., Test offen | – | Test T1–T9, Export-Abgleich |
| 36 Lange Labels | DEV + Builder | 🟡 eingesetzt 14.12. (Josias „next“), Test offen | – | Test T1–T8, Export-Abgleich gegen bloecke.json |
| 28 Prüferauswahl | DEV + Builder | ✅ eingebaut 30.11. | Export-Abgleich DEV (16/16 Formeln) und Builder (scrPruefer, btnKoPruefer, Daten, R1, R2); Tests DEV 1–7 und Builder 1–6 von Josias ok | Abschluss mit Unterschrift im Testlauf (UnterschriftName = gewählter Prüfer) |
| 35 Mangel/offen unterscheidbar | DEV | ✅ eingebaut und getestet 01.12. | Generator 0 Fehler, Mutation 13/13 + 9/9; Josias getestet: funktioniert | – |
| 34 Fix Unterschrift | DEV | ✅ eingebaut und getestet 01.12. | Test T1–T4 von Josias bestanden (kein × mehr, Knopf gesperrt bis gezeichnet, Löschen sperrt wieder) | – |
| 33 Lange Texte | DEV | ✅ eingebaut und getestet 01.12. | Generator 0 Fehler, Mutation 13/13 + 9/9, Logik 124/0; Josias: Fragen wachsen (AutoHeight greift), Rundgangname zweizeilig passt | – |
| 32 Tagesrundgang Teil B | DEV | 🟡 eingebaut 01.12., Tests offen | Studio 0 Fehler nach dem Einsetzen | Test V1 (Ablauf springt selbst bis Startseite), T1–T10, Wochen-Flow (Teil C, Josias), Export-Abgleich |
| 31 Tagesrundgang Teil A | DEV | 🟡 eingebaut 01.12., Tests offen | Vorher-Fassungen (15/16 gleich, 1 = Standardwert) vor dem Einbau mit Export 30.11. verglichen; Studio 0 Fehler nach Datenquelle-Aktualisieren | Tests T1–T12 (v.a. T9 = Praxistest Paket 28, T11 Löschrecht Gerätekonto), Export-Abgleich |
| 30 Vorschau weg | Builder | ✅ eingebaut 30.11., Export 01.12. abgeglichen | Export-Abgleich: 13 Steuerelemente weg, galPr.Height/Y, lblPrLeer.Y, lblPrTitel.Y gleich | Test T1–T4 (Josias) |
| 29 Mängel im Builder | Builder | ✅ Export 04.12. abgeglichen (galMg.Y korrigiert; nur txtMgSuche.X 1046 statt 1094 offen, kosmetisch) | scrMaengel 1218 Werte gleich; Abweichungen: galMg.Y 193 statt 248 (Zeile überdeckt Kacheln, Studio verschiebt Galerien beim Einfügen, E-05), txtMgSuche.X 1046 statt 1094 (überlappt ddMgRg) | Josias setzt beide Werte, Test T1–T15 |

---

## 14.12.2026 · Paket 40 Route Raum für Raum (DEV) gebaut

- Josias wollte die Route jetzt („ist wichtig“). Frage beantwortet: **Raum für Raum** statt punktgenauer Mischung (die bräuchte Teil-Speichern).
- Gemessen: alle Kategorien mit Station liegen in genau einer Station → Route auf Kategorie-Ebene ohne Änderung am Speichern.
- Neu: `scrLaufweg` (Route), `btnStartLaufweg` (startet alle offenen Rundgänge des Tages), `scrKategorie` Zurück/Speichern führen bei `varRoute` zur Route. Paket `pakete/PAKET_40_ROUTE_DEV.md`, Kopierseite `arbeit/2026-12-14_Abschlussplan/P40_Einsetzen.html`.

## 14.12.2026 · Paket 41 Mängel als Teams-Aufgabe: SP + Builder eingesetzt (🟡), Flow offen (⏳)

- Über Kopierseite `arbeit/2026-12-14_Abschlussplan/P41_Einsetzen.html` (17 Blöcke): 5 Spalten `RG_Maengel`, `btnMgDAufgabe`, `conMgAuf` (Personensuche), Josias „next“. Korrektur: Flow war damit **nicht** gebaut → eigene Schritt-für-Schritt-Seite `P41_Flow.html` (35 Blöcke, alle Ausdrücke wörtlich aus dem Paket geprüft).
- **Test 14.12. (gemessen):** Karte vom Flowbot kam an (Frage, Ort, Kommentar, Frist richtig), genau ein Lauf. Antwort „Erledigt“ → Mangel 16 (TestDatensatz) per REST nachgelesen: Status Erledigt, ErledigtAm 14.12., ErledigtVon/-Email gesetzt, AufgabeAntwort „Erledigt (…, 14.12.2026 15:20)“, AufgabeKarteAm = AufgabeGesendetAm.
- Antwortpfade jetzt **belegt** aus dem Lauf: `responder.displayName`, `responder.email`, `responder.userPrincipalName`, `data.aktion`. `data.kommentar` fehlt, wenn das Feld leer bleibt (coalesce fängt das ab).
- Test „Geht nicht“ (gemessen): Mangel 17 → Status Offen, AufgabeAntwort „Geht nicht (…, 14.12.2026 15:53): Test geht nicht“, ErledigtVon leer. Keine Doppelläufe (Josias). Warnung „Dauerschleife“ im Flow-Prüfer ist die allgemeine Warnung, Triggerbedingung verhindert die Schleife.
- Kleinigkeit (behoben): einzelner „-“ wird in Teams zum Aufzählungspunkt „◦“ (Fotos/Frist leer) → in `KarteJSON` durch „keine“ ersetzen.
- Offen: restliche Tests, danach `Testempfaenger` leeren; Export-Abgleich gegen `bloecke.json`.
- Damit sind alle geplanten Pakete 36–39 und 41 eingesetzt; P40 (Route-Ansicht DEV) nach Go-live.

## 14.12.2026 · Paket 39: Startbefüllung Route per REST (✅ gemessen)

- Auf „ja“ von Josias. `RG_Stationen` war leer → 15 Stationen angelegt (ID 1–15, Reihenfolge 1–15 = Räume aus dem MoreApp-Laufweg, Aktiv ja, TestDatensatz nein).
- `StationID`/`RoutenNr` gesetzt bei 201 Prüfpunkten der aktiven Fassungen + 196 Kopien in den offenen Entwürfen (Infrastruktur F2, Brandschutz F2, Haustechnik F3, Gefahrstoffschränke F2; über QuelleID). Nachgelesen: 397/397 richtig, 0 Abweichungen.
- Zuordnung vorher geprüft: Live-Reihenfolge heute = Stand 11.12. (206 Punkte, Titel-Anfang je Nr. gleich, 0 Fehler).
- Ohne Station (gewollt): 5 × „Bemerkungen“ (IDs 551, 597, 676, 683, 770). Neue Punkte nur im Entwurf (z. B. Brandschutz-Regale 884–890) haben noch keine Station → im Route-Bildschirm unter „Ohne Station“ nach dem Aktivieren zuordnen.
- Kopierseite für Josias: `arbeit/2026-12-14_Abschlussplan/P39_Einsetzen.html`, Werkzeug `werkzeuge/kopierseite.py`.

## 14.12.2026 · Pakete 37 und 38 eingesetzt (🟡)

- P37: `btnStartTestReset` + `conTr` (YAML) auf `scrStart`. Josias „next“.
- P38: 3 Spalten `RG_Pruefpunkte` (TextAusserhalb/TextBegruendet/TextUnzulaessig), DEV `lblKaZahlInfo.Text`, Builder conZaKarte/lblZaTitel/lblZaHinweis/btnZaFertig, 7 neue Elemente, btnPZahlMehr OnSelect/Text/Fill/HoverFill, `tmrArbeit`/`galAkt` (Einfüge-Weg A angeboten). Josias „next“. Tests offen.

## 14.12.2026 · Paket 36 Lange Labels eingesetzt (🟡)

- DEV 8 Properties (lblKaAbschnitt.AutoHeight, conKaKarte.Y, lblRuKatName Size/Height/Y, lblRuKatZustand.Y, lblKaKritFrage/lblKaRueckFrage.Overflow), Builder 12 Properties (lblMgDFrage Y/Height/Size/Padding/Overflow, lblMgDOrt/Verlauf/Wdh/Wert.Y, lblMgDOrt.Text, lblMgOrt.Text). Von Josias mit „next“ bestätigt, Test-Rückmeldung fehlt noch.

## 14.12.2026 · Abschlussplan: Aufträge Pakete 36–41 an den Analyse-Chat

- Auftrag: `arbeit/2026-12-14_Abschlussplan/AUFTRAG_PAKETE_36-41.md` (Bilder in `bilder/`, Vorlage Test-Reset `vorlage_test_zuruecksetzen.js`).
- Klärungen Josias 14.12.: Infrastrukturraum-Label = Abschnitt-Überschrift zu klein; Mängel-Label = `lblMgDFrage` im Builder-Detail; Hinweis-Wunsch = Hinweistexte änderbar; „Notizen“ = kein Paket.
- Reihenfolge: 36 Lange Labels · 37 Test-Zurücksetzen · 38 Hinweistexte · 39 Route Daten+Builder · 40 Route-Ansicht DEV · 41 Mängel als Teams-Aufgabe · danach Inbetriebnahme.
- Entscheidung Einsetz-Chat: Mängel-Aufgabe über Teams (Adaptive Card), Route mit Stationen + RoutenNr, Startreihenfolge = MoreApp-Laufweg.

## 11.12.2026 · Abgabe-Datei für Peter (Routenplanung)

- Datei: `arbeit/2026-12-11_Routenplanung/Pruefpunkte_Rundgaenge_TGI_MMS_2026-12-11.xlsx` – eine Datei mit Info, „Stand heute (Baum)“, „Stand heute (Liste)“ (= Rohliste, unverändert, nur Nr.-Spalte ergänzt) und „Laufweg-Vorschlag“ (dieselben 206 Punkte mit heutigen Namen in MoreApp-Laufweg-Reihenfolge, Spalten „Neuer Raum / Neue Reihenfolge / Bemerkung“ zum Ausfüllen).
- Geprüft (gemessen, `pruef_abgabe.ps1`): 206 verschiedene Nr. im Laufweg-Blatt, Rundgang/Kategorie/Abschnitt/Prüfpunkt je Nr. identisch zur Liste, 0 Abweichungen. Ansicht per Bild-Export kontrolliert.
- Die Prüf-Fassung mit Screenshot-Texten und Abgleich (`Laufweg_MoreApp_Screenshots_2026-12-11.xlsx`) bleibt als interne Arbeitsdatei.
- Offen für Josias/Eduard: 3 Haustechnik-Punkte aus MoreApp seit F2 (30.11.) nicht mehr in der App (Reinigungsstand Büro EG/1. OG, Ordnung und Sauberkeit Küchenbereich 1. OG).

## 11.12.2026 · Laufweg-Liste aus den MoreApp-Screenshots

- Wunsch Josias: Liste auf Basis der Screenshot-Rohdaten, sortiert wie im alten MoreApp-Formular (Laufweg statt Rundgang), geprüft.
- Datei: `arbeit/2026-12-11_Routenplanung/Laufweg_MoreApp_Screenshots_2026-12-11.xlsx` (Blätter Laufweg = Baum Raum › Station › Abschnitt › Prüfpunkt, Liste = flach mit Filter, Hinweise).
- Grundlage: `arbeit/2026-11-10_Bildanalyse/04_rundgang_*.csv` (204 Fragen) + Reihenfolge der Unterformulare aus `01_inventar.md`/`02_struktur_*.md`. 18 Stationen; Station 17 (Legionellen) Position UNSICHER.
- Abgleich mit live (aktive Fassungen, Stand 11.12.; gemessen): 193 gleich, 2 Text geändert (Heizungspumpe 1,5 bar, „Kühllamellen“), 6 Abschnitt geändert (Kältemaschine 1 Tippfehler, WZB→AV), 3 fehlen in der App (Haustechnik Büro EG/1. OG „Kontrolle Reinigungsstand“ ×2, Küchenbereich „Kontrolle Ordnung und Sauberkeit“ – in F1 drin, seit F2 vom 30.11. nicht mehr), 5 nur in App (Abschluss „Bemerkungen“ je Rundgang).
- Skripte: `laufweg.py` (Abgleich), `excel_laufweg.ps1` (Excel per COM), Live-Stand `live_stand_2026-12-11_baum.txt`.
- Keine Änderung an Apps oder SharePoint.

## 11.12.2026 · Heizungspumpe 1,5 bar; Prüfpunkt-Liste für die Routenplanung

- Infrastrukturrundgang › Infrastrukturraum › ONI Kühlanlage › „Druck Heizungspumpe (WR6) PCC71“: Grenze **min. 2,0 → 1,5 bar** (Text und `MinWert`), in der aktiven Fassung (ID 498, sofort wirksam) und in Franziskas Entwurf F2 (ID 854). Auf Wunsch von Josias.
- Excel `arbeit/2026-12-11_Routenplanung/Pruefpunkte_alle_Rundgaenge_2026-12-11.xlsx`: alle 206 aktiven Prüfpunkte der Rundgänge 5–9 (live aus SharePoint, aktive Fassungen, App-Reihenfolge), Blatt „Baum“ (Rundgang › Kategorie › Abschnitt › Prüfpunkt, aufklappbar) und „Liste“ (flach, mit Filter). Für Peters Routenplanung (Variante „Route durch das Unternehmen“).
- Offene Entwürfe: Infrastruktur F2 (Franziska), Brandschutz F2 (Josias, neue Regal-Kategorie), Haustechnik F3 und Gefahrstoffschränke F2 (Eduard).

---

## 08.12.2026 · Neue Wünsche von Josias (⏳ offen, noch nicht geplant)

1. **Hinweis-Punkt ohne Antwort** („Hinweis + Mängel, nicht auswählbarer Hinweis“) – genaue Bedeutung wird geklärt.
2. **Mängel als Aufgabe per Teams oder Mail**, erledigbar von einer anderen Person (Rückschreiben nach `RG_Maengel`).
3. **Label in der Mängelansicht** (Builder) – was genau, wird geklärt.
4. **Zurücksetzen-Knopf für Tests** in der Rundgang-App (nur Testläufe, nur Admin) – bisher per Konsolen-Skript (Einsetz-Chat 08.12.).
5. **Notizen** – wo und wofür, wird geklärt.

---

## 07.12.2026 · Builder-Export 04.12. abgeglichen; Brandschutz erweitert (🟡)

- Export `RundgangBuilder04.12.26`: scrMaengel 1219 Werte gleich, einzige Abweichung `txtMgSuche.X` 1046 (Soll 1094, Suchfeld überlappt Rundgang-Auswahl leicht); `galMg.Y` 248 ✓; `scrPruefer` 0 Abweichungen (galPfSuche.Y 204 ✓); Paket 30 ✓.
- Brandschutzrundgang: neue Kategorie 120 „Regale und Sprinkler (TP2, Wareneingang)“ mit 7 Prüfpunkten im **Entwurf Fassung 2** angelegt (Details `arbeit/2026-11-13_Rundgang_Plan/ANGELEGT.md`). Offen: Josias prüft im Builder und aktiviert; vorher klären, ob „Kontrolle Gehörschutzboxen“ (fehlt im Entwurf) wegfallen soll.
- DEV-Export nach Paket 31–35 steht weiter aus.

---

## 01.12.2026 · Paket 35 Mangel und offener Punkt unterscheidbar (✅)

- **Eingebaut und von Josias getestet: funktioniert.** Änderung auf Wunsch: bei Mängeln **kein** Schild, nur offene Punkte zeigen „!  Noch offen: …“ (Mangel nur roter Rahmen, offen dicker Rahmen + Schild).
- Wunsch Josias: Mängel und offene Punkte sahen gleich aus. Zwischenschritte im Chat (orange Rahmen, dann dicker Rahmen) verworfen bzw. übernommen. Recherche: Zustand nicht nur über Farbe/Rahmen, sondern mit Text. Entscheidung: Stufe B.
- Gebaut: Schild `lblKaStatus` unten in der Karte (`●  Mangel` hellrot / `!  Noch offen: <Grund aus fnFehltGrund>` rot gefüllt, erst nach dem ersten Speichern-Versuch), `conKaKarte.BorderThickness` (offen 4, Mangel 2, sonst 1), `conKaKarte.Height` (+36 bei Schild). `BorderColor` bleibt die Fassung vor dem Chat.
- Selbst geprüft, keine unabhängige Prüfung. UNSICHER: `PaddingLeft` am klassischen Label, `Self.Text` in Visible/Fill.

---

## 01.12.2026 · Paket 34 Fix Unterschrift (✅)

- `penTagUnterschrift.ShowControls` = false (Vorab-Test: Property vorhanden). Josias getestet: funktioniert, Tagesabschluss ohne Unterschrift nicht mehr möglich. Der Fund von heute früh (Stiftfeld-× lässt den Knopf aktiv) ist damit behoben; die Zusatzbedingung `!IsBlank(penTagUnterschrift.Image)` in `btnTagOk.DisplayMode` bleibt (wirkungslos).
- Testläufe 39/40 danach noch zweimal auf InArbeit zurückgesetzt (Unterschriften, Mängel, Tageszeile in den Papierkorb).

---

## 01.12.2026 · Paket 33 Lange Texte (✅)

- **Eingebaut und von Josias getestet: passt.** Beim Einbau zuerst nur `lblRgName.Height` gesetzt → Name lief in die Statuszeile; nach dem Setzen aller fünf Startseiten-Werte (TemplateSize 172, lblRgName Y 8 / Height 62, lblRgStatus.Y 72, conRgBalken.Y 108) in Ordnung. `btnKaIO.OnSelect` war versehentlich überschrieben und wurde mit der Soll-Formel wiederhergestellt.
- Wunsch Josias: Frage und Hinweis in der Prüfpunktkarte sollen mitwachsen, Hinweise mehrzeilig, Rundgangname auf der Startseite nicht abgeschnitten. Entscheidungen: Name 2 Zeilen (alle Karten +20 px), Frage/Hinweis wachsen (`AutoHeight`).
- Vom Einsetz-Chat im Generator gebaut (`baukasten.py` paket33, `doc_paket33.py` → `pakete/PAKET_33_LANGE_TEXTE.md`). Alle 15 Stellen mit fester Basis `54 + If(ThisItem.Hinweis <> "", 24, 0)` ersetzt durch `(22 + Max(32, lblKaFrage.Height) + If(ThisItem.Hinweis <> "", Max(24, lblKaHinweis.Height), 0))`; Generator prüft, dass keine alte Basis übrig ist.
- Keine unabhängige Prüfung (Nutzungsguthaben). UNSICHER: `AutoHeight` am klassischen Label in variabler Galerie.

---

## 01.12.2026 · Tests Paket 31/32, Fund Unterschrift (🟡)

- Test V1 (Tag abschließen) lief durch: Tag `T-2026-12-01-TEST` abgeschlossen, Gesamtbericht-Link, 1 Mangel, 2 Unterschriften. Danach auf Wunsch von Josias die zwei Testläufe 39/40 zurückgesetzt (Status InArbeit, Fertig Nein, ProtokollUrl leer; Mangel, Unterschriften und Tageszeile in den Papierkorb; Kategorie-Ergebnisse unberührt).
- **Fund (Einsetz-Chat, 01.12.):** Im Unterschriftsfeld des Tagesabschlusses bleibt `btnTagOk` nach dem ×-Löschen des Stiftfelds aktiv (`varTagDa` wird nur in `OnSelect` gesetzt). Abschluss ohne Unterschrift ist möglich, keine Meldung. Versuch: `btnTagOk.DisplayMode` zusätzlich `!IsBlank(penTagUnterschrift.Image)` – Josias getestet: **wirkt nicht** (Knopf bleibt aktiv). Von Josias als nicht schlimm eingestuft, bleibt offen. Idee für ein späteres Paket: Prüfung über die Länge von `JSON(penTagUnterschrift.Image; JSONFormat.IncludeBinaryData)` oder Pflicht-Hinweis. Gleiches Verhalten beim alten Einzel-Unterschriftsfeld (Paket 11, jetzt unsichtbar).
- Abweichung vom Paket: `btnTagOk.DisplayMode` enthält jetzt die zusätzliche Bedingung `!IsBlank(penTagUnterschrift.Image)` (wirkungslos, kann bleiben oder auf die Paketfassung zurück).

---

## 01.12.2026 · Paket 32 Tagesrundgang Teil B (🟡)

- SharePoint (Skript, Ausgabe geprüft): neue Liste `RG_Tage` mit TagText, PrueferName, PrueferEmail, Status (Text), UnterschriftName, UnterschriftZeit, GesamtUrl, AnzahlMaengel, Ausgelassen, GesendetAm, TestDatensatz (Standard Nein). Datenquelle in Studio hinzugefügt.
- DEV: `App.OnStart`, YAML `btnStartTag`, `conTag` (mit klassischer Stifteingabe), `tmrRuTag`, `tmrPrTag`; Properties `btnStartTagLaden.OnSelect`, `scrStart.OnVisible`, `galStartRundgaenge.Height`, `scrRundgang.OnVisible`, `btnRuAbschluss.Visible/OnSelect`, `btnRuFertig.Width`, `conRuLaden.Visible`, `btnRuZurueck.OnSelect`, `btnRuProtokoll.OnSelect`, `btnRuUOk.OnSelect`, `scrProtokoll.OnVisible`, `conPrLaden.Visible`.
- Entscheidungen Josias 01.12. (im Paket): Tag nur mit Ausgelassenen wird nicht abgeschlossen; Testrundgänge kommen nicht in den echten Tagesbericht.
- Noch nicht per Export abgeglichen, Tests und Wochen-Flow offen.

---

## 01.12.2026 · Paket 31 Tagesrundgang Teil A (🟡)

- SharePoint (Skript, Ausgabe geprüft): `RG_Durchfuehrungen.Fertig` (Ja/Nein, Standard Nein) und `AusgelassenGrund` (Text). `Status` ist dort eine **Textspalte**, `Ausgelassen` ist also ohne Änderung speicherbar.
- DEV: `App.Formulas` (+`stAusgelassen`), `App.OnStart` (+`varAuslass…`), `btnRgAuslassen` (in `conRgKarte`), `conAuslassen` (`scrStart`), `btnRuFertig` (`conRuFuss`), `galStartRundgaenge.Items/TemplateSize`, `lblStartListeTitel.Text`, `lblRgStatus.Text/Color`, `btnRgAktion.Text/Fill/Color/Visible`, `btnRuAbschluss.X/Width/Size/Text/Fill`.
- **Vorfall:** Nach dem Einsetzen 20 Fehler (`Fertig`/`AusgelassenGrund` unbekannt), weil Studio die neuen Spalten nicht kannte. Behoben durch Aktualisieren der Datenquelle `RG_Durchfuehrungen` und Neuladen von Studio. **Merke:** Nach neuen SharePoint-Spalten immer Datenquelle aktualisieren und Studio neu laden, bevor Formeln eingesetzt werden.
- Noch nicht per Export abgeglichen, Tests offen.

---

## 01.12.2026 · Export-Abgleich Builder (Paket 29 und 30)

- Export `RundgangBuilder_01.12.2026_20261201074017.zip`. Paket 30: alles gleich. Paket 29: `App.Formulas`, `App.OnStart`, `scrListe.OnVisible`, `btnLiMaengel` (in `conLiKopf`), Datenquelle `RG_Maengel` da; `scrMaengel` 1218 Werte gleich, 71 fehlen (Studio-Standardwerte).
- **Abweichungen:** `galMg.Y` = 193 (Soll 248) – Josias sah die Listenzeile über den Kacheln; `txtMgSuche.X` = 1046 (Soll 1094) – Suchfeld überlappt die Rundgang-Auswahl. Gleiches Muster wie `galPfSuche.Y` 193 statt 204 in Paket 28 (Studio verschiebt Galerien beim Einfügen). Josias setzt beide Werte von Hand.
- Merke für künftige Pakete: Nach dem Einfügen von YAML mit Galerien immer Y/Height prüfen (steht in CLAUDE.md §4).

---

## 30.11.2026 · Werkzeug Python auf dem Einsetz-Rechner (✅)

- Python 3.15.2 liegt unter `C:UsersJAssefawAppDataLocalProgramsPythonPython315python.exe` (`python` im PATH ist nur die Store-Verknüpfung; immer den vollen Pfad nehmen). PyYAML 6.0.4 installiert (mit Josias' Ja) und in die Haupt-Installation kopiert, damit `python -I` es findet. Alle anderen Importe der Werkzeuge sind Standardbibliothek.
- Probe: `python -I werkzeuge/baukasten.py 2026-11-30_0737` läuft, bricht aber erwartungsgemäß mit „Anker 0x statt 1x gefunden“ ab (Baukasten 1–6 ist auf den Export 27.10. gebaut). Für Paket 31/B braucht der Einsetz-Chat die Übergabe des Analyse-Chats (genaue Aufrufe, Basis-Export).

---

## 30.11.2026 · Paket 29 Mängel im Builder (🟡)

- SharePoint: drei neue Spalten in `RG_Maengel` angelegt (`ErledigtVon`, `ErledigtVonEmail`, `ErledigtKommentar`) per Konsolen-Skript, Ausgabe geprüft. Vorab-Test V1: `Status` hat `Offen`/`InArbeit`/`Erledigt`, Standard `Offen`. `RG_Maengel` hatte 1 Eintrag.
- Builder: Datenquelle `RG_Maengel` hinzugefügt, `App.Formulas`, `App.OnStart` (OnStart ausgeführt), Bildschirm `scrMaengel` (Datei `pakete/builder/scrMaengel.yaml`, 1579 Zeilen, identisch mit Paketblock), `scrListe.OnVisible`, Knopf `btnLiMaengel` in `conLiKopf`.
- Noch nicht per Export verglichen. Datenzeilenlimit (V2) nicht notiert.

## 30.11.2026 · Paket 30 Vorschau weg (🟡)

- Builder `scrEditor › conEdRechts`: `lblVsTitel`, `conVsKarte` (mit Kindern), `lblVsListe` gelöscht; `galPr.Height` = `Parent.Height - 52`, `galPr.Y` = 44, `lblPrLeer.Y` = 44, `lblPrTitel.Y` = 8. Vorher-Werte (392 / 384 / 384 / 350) vor dem Einbau mit dem Export vom 30.11. verglichen: gleich.
- Noch nicht per Export verglichen.

## 30.11.2026 · Datenänderung Abschnitt „WZB“ → „AV“ (✅)

- Auf Wunsch von Franziska Krollpfeiffer (Bezeichnung stammt aus MoreApp). `RG_Pruefpunkte.Abschnitt` bei ID 521, 812 (Rundgang 5) und 567 (Rundgang 6) von „WZB“ auf „AV“, Status 204, nachgelesen. Alte Testzeilen 90/172 (Rundgang 3, inaktiv) unverändert. Plan-Dateien und Anlege-Skript angepasst (Commit 1275112). Details in `arbeit/2026-11-13_Rundgang_Plan/ANGELEGT.md`.
- Hinweis: `rundgaenge_pruefen.js` meldet wegen der Umbenennung Abweichungen bei diesen 3 Zeilen, bis es nachgezogen ist.

## 30.11.2026 · Paket 28 Prüferauswahl (✅)

**Rundgang DEV**
- Reparatur R3: `conKaBild`/`btnKaBild` gelöscht.
- Datenquellen `RG_Pruefer` und `Office365Users` (in DEV heißt der Connector so, auch bei deutscher Oberfläche; Builder: `'Office365-Benutzer'`).
- `conPwWahl` (YAML), `App.OnStart`, `scrStart.OnVisible`, `btnRgAktion`, `btnKaSpeichern`, `btnKaKritOk`, `btnRuAbschluss`, `lblRuUText`, `lblRuUName`.
- Abweichung vom Paket auf Wunsch von Josias: `lblStartNutzer` ersetzt durch den runden Knopf `btnStartNutzer` („👤 Name ▾“) in `conStartKopf`.
- Export-Abgleich: 16 von 16 Formeln identisch (Abweichungen nur: Connector-Name, Studio schreibt `Titel:` statt `Title:`). `User()` nur noch in `varIstAdmin` und `Geraetekonto`.

**Builder**
- R1 (`btnPZahlMehr` alt gelöscht, `_1` umbenannt), R2 (`lblPKat.Y` 186), Datenquellen `RG_Pruefer` und `Office365-Benutzer`, Bildschirm `scrPruefer`, Knopf `btnKoPruefer`.
- Export-Abgleich: `scrPruefer` 213 von 232 Werten gleich, Rest sind Studio-Standardwerte; einzige echte Abweichung `galPfSuche.Y` 193 statt 204 (ohne Folgen).

**Vorfall beim Einbau (wichtig für später)**
- Chrome sendete `Accept-Language: en-US`; dadurch liefen Power Apps, Power Automate und SharePoint auf Englisch. Formeln, die in dieser Zeit eingegeben wurden (`App.OnStart`, `scrStart.OnVisible`, `lblStartNutzer.Text`), waren kaputt (160 → 83 → 102 Fehler, Folge-Typfehler) und mussten bei deutscher Oberfläche neu eingesetzt werden; Datenquelle `RG_Durchfuehrungen` danach aktualisieren. Behoben durch Chrome-Neustart mit Deutsch an erster Stelle. **Vor dem Einsetzen immer prüfen: Formelleiste zeigt `;`.**

## 15.12.2026 · Idee zurückgestellt (nach Go-live)
- Verwaltung „PDF-Berichte“: Tagesberichte (RG_Tage.GesamtUrl) zusätzlich anzeigen + Filter „Art“. Josias: „nicht so wichtig“ → kein Paket, Nummer 45 bleibt frei.
