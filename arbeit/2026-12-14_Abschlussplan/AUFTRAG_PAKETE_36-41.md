# Auftrag an den Analyse-Chat: Pakete 36–41 – Abschluss Rundgang (14.12.2026)

Vom Einsetz-Chat, auf Wunsch von Josias: „Das hier muss alles umgesetzt werden … dann haben wir das Projekt abgeschlossen. Der Analyse-Chat soll die Pakete bauen.“
Go-live: **01.01.2027**. Josias hat ab ca. 19.12. Urlaub. Er will so viel wie möglich **heute** fertig haben.

Quellen der Wünsche (wörtlich bei Josias, 11.12. und 08.12.): `status/EINSETZ_STATUS.md` (Einträge 08.12. und 11.12.). Klärungen vom 14.12. stehen in §0.

## 0. Was Josias am 14.12. geklärt hat (belegt, Antworten im Einsetz-Chat)

| Wunsch | Bedeutung |
|---|---|
| „infrastrukturraum label stimmt nicht“ | Label zu klein, „wie sehr oft“. Bild `bilder/P36_dev_abschnitt_ueberschrift.webp`: die **Abschnitt-Überschrift** (`lblKaAbschnitt`) „Kältemaschine 1 (Außenbereich/ Display im Infrastrukturraum)“ ist zweizeilig, die obere Zeile wird abgeschnitten. → **Paket 36** |
| „label bei mängelansicht“ | Ein bestimmtes Label im Builder, Fenster Mängel, Detailansicht. Bild `bilder/P36_builder_maengel_detail_titel.png`: Titel „Sanitärräume (Herren WC) › Kontrolle Füllstand Seifenspender …“ ist zweizeilig und läuft in die Zeile darunter (`lblMgDFrage` über `lblMgDOrt`). Dazu sichtbar: Pfad „Brandschutzrundgang TGI MMS ›  › Produktionshalle“ – leerer Bereich (ausgeblendet) erzeugt doppeltes „›“. → **Paket 36** |
| „zurücksetzen button für tests“ | Knopf in der Rundgang-App. → **Paket 37** |
| „hinweis + mängel nicht auswählbarer hinweis“ | **Hinweistexte änderbar**: die festen Texte bei Grenzmodus „Hinweis + Grund“ (heute fest in `lblKaZahlInfo`: „außerhalb, bitte begründen“, „außerhalb, begründet“, „unzulässig, bitte prüfen“) sollen im Builder änderbar sein. → **Paket 38** |
| Route (Variante 3, Text vom 11.12.) | Eine Route durch das Unternehmen über **alle** Prüfpunkte der heute fälligen Rundgänge, punktgenau gemischt („Kältemaschine 1 RG x … Temperaturmesser 3 RG y … Kältemaschine 2 RG x“). **Bericht weiter je Rundgang** (ein großer Bericht pro Tag geht nicht). Peter macht den Plan später. → **Pakete 39 + 40** |
| „flow mängel aufgabe über teams oder mail. am besten erledigbar von anderer person“ | → **Paket 41** |
| „notizen“ | **Kein Paket.** Josias: nur ein Hinweis, dass die Liste Notizen waren und nicht direkt gebaut werden sollte. |
| „von 2 bar auf 1,5 bar druck heizungspumpe“ | **Erledigt** 11.12. (IDs 498, 854, gemessen). |

## 1. Reihenfolge und Begründung

| Nr. | Paket | App | Warum an dieser Stelle |
|---|---|---|---|
| 36 | Lange Labels (Abschnitt-Überschrift DEV, Mängel-Detail Builder) | DEV + Builder | klein, klar, sofort sichtbar |
| 37 | Test-Zurücksetzen-Knopf | DEV | klein; macht alle weiteren Tests schneller |
| 38 | Hinweistexte änderbar | SP + Builder + DEV | klein–mittel; ändert dieselbe Prüfpunkt-Liste wie 39 → vorher fertig |
| 39 | Route Teil A: Daten + Builder | SP + Builder | Grundlage für 40; Startreihenfolge = alter MoreApp-Laufweg |
| 40 | Route Teil B: Routen-Ansicht | DEV | größtes Paket, braucht 39 |
| 41 | Mängel als Teams-Aufgabe | SP + Builder + Flow | unabhängig; Flow baut Josias nach Anleitung |
| – | Inbetriebnahme (Checkliste, kein Bau) | alle | zuletzt, macht der Einsetz-Chat mit Josias (§9) |

Wenn die Zeit nicht reicht: 36–38 und 41 sind je für sich nützlich. 39/40 nur zusammen einsetzen.

## 2. Gemeinsame Regeln für alle Pakete
- Vor dem Bau **frischen Export beider Apps** von Josias anfordern (vorher veröffentlichen). Letzter Export: DEV 30.11. (vor P31–35!), Builder 04.12. Vorher-Fassungen müssen zeichengleich zum neuen Export sein.
- Lieferformat wie immer: Kurzfassung, SharePoint/Daten, geänderte Properties **komplett** (keine „…“), deutsche Formelleiste (`;`/`;;`), Vorher-Fassung, Test-Tabelle, Rückweg, **Nachprüf-Liste** (A19). Höchstens ca. 8 Properties je Einsetz-Schritt.
- Generator 0 Fehler, Mutationstest, IfError-Regel (A17). Unabhängige Prüfung nur nach Rückfrage bei Josias (Nutzungsguthaben, Feedback 01.12.).
- Namen nie raten, immer aus dem Export.
- Jede neue Spalte an `RG_Pruefpunkte`: **beim Anlegen einer neuen Fassung im Builder mitkopieren** (Kopier-Logik im Builder suchen und erweitern) – sonst verliert jede neue Fassung die Werte.
- Paketnummern 36–41 sind in `Universal/projekte/rundgang/STATUS.md` reserviert.

## 3. Paket 36 – Lange Labels
**DEV, `scrKategorie`/Galerie `galKaPruefpunkte`:** `lblKaAbschnitt` mit `AutoHeight` wie in Paket 33 (Frage/Hinweis). Die Höhe der Galerie-Vorlage und alle Y-Werte darunter müssen die echte Höhe des Abschnitts berücksichtigen (Muster P33: `Max(Mindesthöhe; lblX.Height)`). Danach **alle anderen Labels mit Nutzertext** in DEV prüfen („wie sehr oft“): Kategorie-Titel im Kopf, Kartentitel auf Start/Kategorienliste, Abschluss-/Tagesfenster. Liste im Paket: welches Label, wie lang darf der Text sein, was passiert bei 2–3 Zeilen.
**Builder, `scrMaengel`, `conMgDetail`:** `lblMgDFrage` AutoHeight; `lblMgDOrt`, `lblMgDVerlauf`, `lblMgDWdh`, `lblMgDWert` usw. rücken nach (Y relativ zum Label darüber). Pfad in `lblMgDOrt` ohne leeren Bereich (kein „›  ›“). Gleiche Prüfung für die Mängel-Liste `galMg` (Zeilentitel).
Tests: Text mit 1, 2, 3 Zeilen; Tablet hoch/quer; Builder 1366 px breit.

## 4. Paket 37 – Test-Zurücksetzen
DEV, Startseite: Knopf „Testläufe heute zurücksetzen“, **nur sichtbar für `varIstAdmin`**. Vorlage: Konsolen-Skript `vorlage_test_zuruecksetzen.js` (Einsetz-Chat 08.12., mehrfach erfolgreich benutzt).
- Betroffen: `RG_Durchfuehrungen` (TagText = heute), `RG_KategorieErgebnisse` (TagText), `RG_Maengel` und `RG_Unterschriften` (DurchfuehrungID), `RG_Tage` (TagText).
- **Abbruch, sobald ein Datensatz nicht `TestDatensatz = true` ist** – nichts löschen, Meldung zeigen.
- Bestätigungsdialog mit Anzahl je Liste („3 Läufe, 12 Kategorien, 2 Mängel … in den Papierkorb legen?“).
- Löschen mit `Remove` (landet im SharePoint-Papierkorb – **im Paket als Test belegen**, T: Eintrag im Papierkorb wiederherstellbar). Danach Sammlungen neu laden, Startseite zeigt den Tag frisch.
- Gerätekonto: Löschrecht prüfen (vgl. offener Test T11 aus P31).

## 5. Paket 38 – Hinweistexte änderbar
- SP `RG_Pruefpunkte`: neue Textspalten (Vorschlag) `TextAusserhalb`, `TextBegruendet`, `TextUnzulaessig` (leer = heutiger Standardtext).
- DEV `lblKaZahlInfo`: `Coalesce(ThisItem.TextAusserhalb; "außerhalb, bitte begründen")` usw. (`ThisItem`-Feld muss in die Sammlung der Prüfpunkte geladen werden – prüfen, wie `KategorieListe`/Prüfpunkt-Sammlung geladen wird).
- Builder, Prüfpunkt-Bearbeitung: drei Felder, nur sichtbar bei Grenzmodus mit Hinweis; Platzhalter = Standardtext. Fassungs-Kopie (§2).
- Klären im Paket: gilt „unzulässig“ auch bei Grenzmodus „Mangel“? Dann dort ebenfalls änderbar.

## 6. Paket 39 – Route Teil A: Daten + Builder
**Idee:** Station = Raum/Ort. Jeder Prüfpunkt bekommt eine Station und eine Routen-Nummer. Damit lässt sich über alle Rundgänge hinweg punktgenau sortieren, ohne die Rundgänge, Kategorien oder Berichte anzufassen.
- SP neue Liste **`RG_Stationen`**: `Title` (Raumname), `Reihenfolge` (Zahl), `Aktiv`, `Hinweis` (optional, z. B. Zugang), `TestDatensatz`.
- SP `RG_Pruefpunkte`: `StationID` (Zahl), `RoutenNr` (Zahl, Reihenfolge **innerhalb** der Station über alle Rundgänge).
- Builder: neuer Bereich „Route“ (eigenes Fenster oder Reiter): Stationen anlegen/umbenennen/sortieren/deaktivieren; je Station die Prüfpunkte aller Rundgänge (aktive Fassung) in Routen-Reihenfolge, verschieben (hoch/runter oder Nummer eintragen), Prüfpunkt einer Station zuordnen; Filter „ohne Station“. Prüfpunkt-Bearbeitung zeigt Station + RoutenNr. Fassungs-Kopie (§2).
- **Startbefüllung** (macht der Einsetz-Chat per REST-Skript, sobald die Spalten da sind): Stationen und Reihenfolge aus dem alten MoreApp-Laufweg, Datei `arbeit/2026-12-11_Routenplanung/Pruefpunkte_Laufweg_Vorschlag_2026-12-11.xlsx` (Spalten Raum, Station, Nr. = Prüfpunkt-Nr. aus `live_stand_2026-12-11_baum.txt`). Später trägt Peter seine Reihenfolge in dieselbe Datei ein (gelbe Spalten) → gleiches Skript.
- Die 5 „Bemerkungen“-Punkte (Abschluss je Rundgang) bekommen **keine** Station; sie bleiben beim Rundgang (siehe Paket 40).

## 7. Paket 40 – Route Teil B: Routen-Ansicht (DEV)
- Baut auf **Tagesrundgang P31/P32** auf (Startseite „Rundgänge heute“, „Fertig“, „Tag abschließen“, Einzel-PDF je Rundgang + Gesamt-PDF). Berichte bleiben **je Rundgang** – nichts daran ändern.
- Startseite: Knopf **„Route gehen“** (neben der bisherigen Liste, die als Rückfall bleibt). Legt für alle heute fälligen, noch nicht gestarteten Rundgänge die Durchführung an (gleiche Logik wie Start eines Rundgangs).
- Fenster **Stationsliste**: Stationen in Reihenfolge mit Fortschritt „x von n“ (nur Punkte heutiger Rundgänge), Haken wenn fertig. Stationen ohne heutige Punkte ausblenden. „Ohne Station“ am Ende.
- **Stations-Fenster**: alle Prüfpunkte der Station aus allen heutigen Läufen, sortiert nach `RoutenNr`, je Karte ein kleines Rundgang-Kennzeichen (Farbe/Kürzel). Eingabe, Pflicht, Grenzen, Foto, Kritisch, Bedingungen **genau wie in `scrKategorie`** – möglichst dieselbe Galerie/Logik wiederverwenden (z. B. Modus-Variable), nicht kopieren, damit P33/P35/P38 überall gelten.
- **Speichern:** Antworten gehen in die richtige Durchführung und das richtige `RG_KategorieErgebnisse` (ein Stationsfenster berührt mehrere Kategorien und Läufe). Prüfen, wie `btnKaSpeichern` heute speichert, und das gruppiert je Durchführung+Kategorie nutzen. Teilweise ausgefüllte Kategorien müssen in der Kategorie-Ansicht korrekt weiter bearbeitbar sein (beide Wege dürfen gemischt werden).
- „Rundgang fertig“: ein Rundgang ist fertig, wenn alle seine Pflichtpunkte erledigt sind (egal über welchen Weg); die „Bemerkungen“ je Rundgang am Ende der Route in einem Abschluss-Schritt abfragen, danach wie heute „Tag abschließen“.
- Nachholen vergangener Tage: bleibt wie heute je Rundgang (keine Route).
- Tests: gemischt Route + Kategorie, Abbruch mitten in einer Station, zwei Rundgänge mit Punkten im selben Raum, Fassung neu aktiviert, Station ohne heutige Punkte, Tablet offline kurz.

## 8. Paket 41 – Mängel als Teams-Aufgabe
**Entscheidung Einsetz-Chat (Josias kann widersprechen):** Teams statt Mail – Adaptive Card mit Knöpfen, die Person kann direkt in Teams erledigen, ohne App.
- SP `RG_Maengel`: `ZustaendigName`, `ZustaendigEmail`, `AufgabeGesendetAm`, `ErledigtVon`, `ErledigtAm` (vorhandene Felder aus P29 zuerst prüfen, nicht doppelt anlegen).
- Builder `scrMaengel`, Detail: „Zuständig“ wählen (Personensuche; Connector-Name je App aus dem Export, A16!) + Knopf „Als Aufgabe senden“ (setzt Felder, Status „In Arbeit“).
- Flow (Josias baut nach Schritt-für-Schritt-Anleitung im Paket): Auslöser SharePoint „Element erstellt oder geändert“ `RG_Maengel` mit Trigger-Bedingung (ZustaendigEmail gesetzt, AufgabeGesendetAm gesetzt, noch nicht verschickt) → „Adaptive Karte an Benutzer senden und auf Antwort warten“ (Text: Fundort, Frage, Foto-Link, Kommentar, Frist) mit „Erledigt“ / „Geht nicht – Kommentar“ → `RG_Maengel` aktualisieren (Status, ErledigtVon = Antwortender, ErledigtAm, Maßnahme/Kommentar). Testmodus: nur an Josias. Erinnerung nach X Tagen optional.
- Rechte: Der Flow schreibt mit Josias' Verbindung; die zuständige Person braucht **keine** App-Rechte.
- Tests: senden, erledigen, „geht nicht“, zweimal senden, Mangel im Builder schon erledigt bevor Karte beantwortet.

## 9. Inbetriebnahme (Einsetz-Chat + Josias, kein Bau)
1. DEV-Export nach allen Paketen, Abgleich 31–40; Builder-Export Abgleich 36–41.
2. Offene Tests P31 (T1–T12, v. a. T9, T11), P32 (V1, T1–T10), Wochen-Flow (Fr 14:00 an Eduard).
3. Brandschutz-Entwurf F2: Gehörschutzboxen entscheiden, aktivieren; Franziskas Infrastruktur-F2 und Eduards Entwürfe klären.
4. Haustechnik: 3 seit F2 fehlende MoreApp-Punkte mit Eduard klären (Reinigungsstand Büro EG/1. OG, Ordnung und Sauberkeit Küchenbereich).
5. Testkennzeichen/Testmodus aus, Testdaten aufräumen (Papierkorb), Rechte Gerätekonto/Nutzer (mit Julia), Platzhalter, Flows auf Echtbetrieb.
6. Schulung Eduard (Builder, Route, Mängel-Aufgaben).
7. Repos auf privat (N-261208-04).

## 10. Rückmeldung
Je Paket Datei `pakete/PAKET_3x_….md` + Eintrag in `Universal/projekte/rundgang/STATUS.md`. Danach meldet sich Josias beim Einsetz-Chat.
