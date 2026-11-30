# Paket 29 – Mängel im Builder abarbeiten (Konzept, 30.11.2026)

Wunsch Josias: Im Builder ein Bereich, in dem der Admin (angemeldeter Builder-Nutzer) Mängel abhakt. Gespeichert wird, wer abgehakt hat. Ansichten per Dropdown filtern (alle, Zeitraum, offen, erledigt). Im selben Bildschirm zwei Bereiche wie in der Tischbuchung (`conDashboard`/`conBuchungen`): **Mängel** und **PDF-Berichte**, erreichbar über einen Knopf auf der Startseite.

## Was es schon gibt (belegt, Export 30.11.)
- Liste `RG_Maengel` (ein Eintrag je n.i.O.-Punkt beim Abschluss): `Title` (`D<id>-P<id>`), `DurchfuehrungID`, `PruefpunktID`, `RundgangName`, `BereichName`, `KategorieName`, `Frage`, `Wert`, `Kommentar`, `FotoUrls`, `FestgestelltAm`, `FestgestelltVon` (E-Mail), `Status` (Auswahl **Offen | InArbeit | Erledigt**, laut Übergabe 27.10.), `TestDatensatz`. Dazu **ungenutzt**: `Verantwortlich`, `Frist`, `ErledigtAm`, `Massnahme`.
- Protokoll-PDFs: Flow `RG_Protokoll_archivieren` legt sie in der Bibliothek `RG_Protokolle` ab, der Link steht in `RG_Durchfuehrungen.ProtokollUrl`.
- Es fehlt nur eine Spalte für **„erledigt von“**.

## Aufbau (Vorschlag)
- **Startseite `scrListe`:** Knopf „⚠ Mängel ›“ mit Zahl der offenen (z. B. „⚠ Mängel (7 offen) ›“).
- **Neuer Bildschirm `scrMaengel`:** Kopf wie die anderen Builder-Bildschirme, darunter zwei Reiter **„Mängel“** | **„PDF-Berichte“** (Reiter-Knöpfe schalten `conMgListe`/`conMgPdf` um, wie Dashboard/Buchungen in der Tischbuchung).

### Reiter „Mängel“
- **Kennzahl-Kacheln oben:** Offen · davon überfällig (Frist vorbei) · erledigt in den letzten 30 Tagen · ø Tage bis erledigt. Antippen einer Kachel setzt den passenden Filter.
- **Filterzeile:** Dropdown **Ansicht** (Offen / In Arbeit / Erledigt / Alle / Überfällig / Von mir erledigt), **Zeitraum** (Dropdown: Heute, 7 Tage, 30 Tage, Dieses Jahr, Alles, Eigener → zwei Datumsfelder Von/Bis), **Rundgang**-Dropdown, Suchfeld (Frage, Bereich, Kategorie, Kommentar), Schalter „Testläufe zeigen“ (aus).
- **Liste links:** je Mangel Status-Punkt (rot offen, orange in Arbeit, grün erledigt), Frage, „Rundgang › Bereich › Kategorie“, Wert, festgestellt am/von, Frist mit Ampel, 📷-Zahl. Großes **Häkchen** zum Abhaken (zweites Tippen „Wirklich erledigt?“ gegen Versehen). Sortierung: überfällig zuerst, dann älteste.
- **Vollansicht rechts** (Antippen einer Zeile): alle Angaben, Fotos als Vorschaubilder (Links aus `FotoUrls`), Link „Protokoll dieses Rundgangs (PDF)“, Felder **Maßnahme**, **Verantwortlich**, **Frist**, Status-Knöpfe Offen / In Arbeit / Erledigt, darunter der Verlauf: „festgestellt 12.11. von …“, „erledigt 14.11. von …“. „Wieder öffnen“ bei erledigten.
- **Mehrfach:** Auswahl-Kästchen + „Ausgewählte erledigen“ (z. B. nach einem Wartungstermin).

### Reiter „PDF-Berichte“
- Liste der abgeschlossenen Durchführungen mit Protokoll-PDF: Datum, Rundgang, Prüfer, Anzahl Mängel (davon offen), Knopf „PDF öffnen“. Filter Zeitraum / Rundgang / „nur mit Mängeln“. Ohne PDF: Hinweis „noch nicht archiviert“.

## Weitere Ideen (zur Auswahl)
1. **Wiederkehrende Mängel:** Markierung „3× in 90 Tagen“, wenn derselbe Prüfpunkt immer wieder n.i.O. ist (zeigt Dauerprobleme).
2. **Automatisch erledigt?** Hinweis, wenn derselbe Prüfpunkt im nächsten Rundgang wieder i.O. war („vermutlich behoben – abhaken?“).
3. **Frist-Vorschlag:** beim Setzen von „In Arbeit“ Frist = heute + 7 Tage (änderbar).
4. **Mängel-Bericht als PDF** (alle offenen Mängel eines Zeitraums/Rundgangs in einem Dokument, z. B. für die Haustechnik). Braucht einen zweiten Flow oder eine Erweiterung von `RG_Protokoll_archivieren`.
5. **„Von mir erledigt“** und Auswertung je Bereich (wo gibt es die meisten Mängel?).

## Technik (geschlussfolgert)
- Neue Spalten `RG_Maengel`: **`ErledigtVon`** (Text, Name), **`ErledigtVonEmail`** (Text), optional `ErledigtKommentar` (Text, mehrzeilig). `ErledigtAm`, `Massnahme`, `Verantwortlich`, `Frist` gibt es schon.
- Laden: `Filter(RG_Maengel, FestgestelltAm >= von && FestgestelltAm < bis+1)` (delegierbar), Status/Suche/Rundgang lokal; Obergrenze 2000 je Zeitraum mit Hinweis. Abhaken: Sperre + frisch gelesener Datensatz + Nachlese (Regeln §4), Schreiber = `User()` (der Builder läuft mit echter Anmeldung).
- Rundgang DEV ändert sich nicht (außer Idee 2, die nur im Builder rechnet).

## Entscheidungen Josias (30.11.)
- Status **Offen / In Arbeit / Erledigt** (mit Maßnahme, Verantwortlich, Frist).
- Reiter 2 = **vorhandene Protokoll-PDFs** (kein neuer Flow).
- Abhaken: **nichts Pflicht**, Kommentar optional, gespeichert erledigt am/von (Name + E-Mail), wieder öffnen möglich.
- Zusatz-Features: „was sinnvoll ist“. **Festlegung:** in Paket 29 **Kennzahl-Kacheln, Mehrfach-Abhaken, Fotos + PDF-Link in der Vollansicht** (bestimmen das Layout, später nur mit Umbau). **Später** (rein zusätzlich, je ein kleines Paket ohne neue Spalten): „Wiederkehrend (3× in 90 Tagen)“ und „vermutlich behoben“.
