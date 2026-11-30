# Übergabe Analyse-Chat → Einsetz-Chat (30.11.2026, abends)

Ziel: Der Einsetz-Chat kann ab jetzt selbst Pakete bauen. Grundregeln stehen in `CLAUDE.md` (Repo-Wurzel) – **zuerst lesen**, dann diese Datei. Kennzeichnung: belegt / geschlussfolgert / UNSICHER.

---

## 0. Kurzstand

| Paket | App | Stand |
|---|---|---|
| 28 Prüferauswahl | beide | ✅ eingesetzt und geprüft (laut `status/EINSETZ_STATUS.md`) |
| 29 Mängel im Builder (+ Häufigkeit) | Builder | 🟡 eingesetzt, Export-Abgleich offen |
| 30 Vorschau weg | Builder | 🟡 eingesetzt, Export-Abgleich offen |
| 31 Tagesrundgang Teil A | DEV | freigegeben, **nicht eingesetzt** (`pakete/PAKET_31_TAG_TEIL_A.md`) |
| 32 Tagesrundgang Teil B | DEV | **Entwurf, NICHT freigegeben** – Prüfung fand 2 hohe Befunde, Korrekturen unten in §1.6 sind **noch nicht** im Generator |

Achtung Nummern: Die alte „Reihenfolge ab 09.11.“ in CLAUDE.md nennt 27–30 für andere Themen – diese Nummern sind vergeben. Neue Pakete ab **33**.

---

## 1. Paket 32 – Tagesrundgang Teil B „Tag abschließen“

### 1.1 Entscheidungen von Josias (alle belegt, `arbeit/2026-11-30_Tagesrundgang/ENTSCHEIDUNGEN.md`)
1. Ende eines Rundgangs = **„Fertig“** (Teil A, Spalte `Fertig`), bleibt bis Tagesende änderbar. Mängel, Status „Abgeschlossen“ und PDFs erst bei **„Tag abschließen“**.
2. Ausfall: Rundgang **mit Begründung auslassen** (Teil A, Status `Ausgelassen`, Spalte `AusgelassenGrund`); steht im Gesamtbericht.
3. Gesamtbericht wird **gesammelt** und **einmal pro Woche** an **Eduard** (Administrator) geschickt: Mail mit **Kurzübersicht + Links** (Datum, Prüfer, Mängel, Ausgelassene). Wochentag noch offen (Vorschlag Freitag 14:00).
4. Umfang eines Tages: **nur die heute fälligen** Rundgänge laut Plan; Nachholen wie bisher getrennt.
5. Eine Person macht alle Rundgänge nacheinander; **eine Unterschrift am Tagesende**; **ein Gesamt-PDF** für den Endnutzer, im Archiv zusätzlich **je Rundgang ein PDF**.
6. Bisherige Mails je Rundgang: offen – **belegt: es gibt heute keine** (Protokoll-Mail wurde nie gebaut, `quellen/2026-10-27_Uebergabe/UEBERGABE_ENGINEERING.md`). Es geht also nur um die Wochenmail.
7. Paket A zuerst, dann B (Josias).

### 1.2 Fachlicher Ablauf (Soll)
- Startseite: unten großer grüner Knopf **„Tag abschließen ✓ (n Rundgänge) ›“**, aktiv wenn jeder Rundgang des Tages fertig, abgeschlossen oder ausgelassen ist; sonst grau „noch n offen“. Nach dem Abschluss: „✓ Tag abgeschlossen · Bericht öffnen ›“ (öffnet Gesamt-PDF). Nach Abbruch: „Tag abschließen fortsetzen ›“.
- Fenster „Tag abschließen“: Liste (✓ fertig / ⊘ ausgelassen: Grund), Hinweis, **eine Stifteingabe** (klassische `PenInput@2.3.0`), „Unterschreiben und Tag abschließen“.
- Danach automatisch je Rundgang: bestehende Abschluss-Logik `btnRuAbschluss` (Mängel, `Abgeschlossen`, `RG_Unterschriften`) → `scrProtokoll` archiviert Einzel-PDF (vorhandene Automatik `tmrPrArchiv` → `btnPrArchivieren`, Flow `RG_Protokoll_archivieren(HTML, Datei, Ordner, DurchfuehrungID, Test)`) → HTML einsammeln → nächster. Am Ende **Gesamt-PDF** „Tagesbericht yyyy-mm-dd …pdf“ (Deckblatt: Übersicht, Ausgelassene, Unterschrift als data-URI, danach alle Protokolle mit Seitenumbruch) über denselben Flow mit `DurchfuehrungID = 0`, Link in `RG_Tage.GesamtUrl`.
- Fortsetzbar: erneut „Tag abschließen“ macht weiter; doppelte Mängel/Unterschriften verhindert die bestehende Titel-Nachlese (`D<id>-P<id>`) bzw. LookUp.

### 1.3 Daten
- **Neue Liste `RG_Tage`:** `Title` (`T-yyyy-mm-dd`, bei reinem Testtag `-TEST`), `TagText`, `PrueferName`, `PrueferEmail`, `Status` (Text: `InArbeit`/`Abgeschlossen`, Konstanten `stInArbeit`/`stAbgeschlossen`), `UnterschriftName`, `UnterschriftZeit` (Datum+Uhrzeit), `GesamtUrl` (mehrzeilig), `AnzahlMaengel` (Zahl), `Ausgelassen` (mehrzeilig, „Name: Grund“ je Zeile), `GesendetAm` (Datum+Uhrzeit), `TestDatensatz` (Ja/Nein).
- Aus Teil A: `RG_Durchfuehrungen.Fertig` (Ja/Nein), `AusgelassenGrund` (Text), Status-Konstante `stAusgelassen = "Ausgelassen"`.

### 1.4 Steuerelemente und Properties (Stand Generator, `werkzeuge/baukasten.py` → `paket32`)
- Neu auf `scrStart`: `btnStartTag`, Fenster `conTag` (`btnTagSperre`, `conTagKarte` mit `lblTagTitel`, `lblTagListe`, `lblTagHinweis`, `penTagUnterschrift`, `lblTagName`, `btnTagLoeschen`, `btnTagAbbrechen`, `btnTagOk`).
- Neu: `tmrRuTag` (auf `scrRundgang`, Start `varTagStart`), `tmrPrTag` (in `conPrKopf`, Start `varTagLauf`, Repeat, 1500 ms).
- Geändert: `App.OnStart` (Variablen `varTagOffen/Da/Lauf/Start/Sig/Erwartet/ID/Test`), `btnStartTagLaden.OnSelect` (lädt `colTagHeute` aus `RG_Tage` + Refresh), `galStartRundgaenge.Height` (−84 bei sichtbarem Knopf), `scrRundgang.OnVisible` (+`Set(varTagStart, varTagLauf)`), `btnRuAbschluss.Visible` = false (Knopf bleibt für `Select`; **belegt**: `Select` auf unsichtbaren Knopf funktioniert – `scrStart.OnVisible` tut das schon mit `btnStartTagLaden`), `btnRuFertig.Width` = ganze Breite, `btnRuAbschluss.OnSelect` (Upload der Unterschrift nur wenn `!varTagSig`), `btnRuUOk.OnSelect` (+`Set(varTagSig, false)`), `scrProtokoll.OnVisible` (+`Set(varTagLauf, varTagErwartet > 0 && varTagErwartet = varDurchID)`).
- Zustandsvariablen: `varTagLauf` (Ablauf aktiv, Start von `tmrPrTag`), `varTagStart` (Start von `tmrRuTag`), `varTagErwartet` (Durchführung, deren Protokoll den Ablauf fortsetzt), `varTagSig` (Tagesunterschrift gilt), `colTagQueue {ID, Test}`, `colTagHtml {ID, Name, NIO, Html}`.

### 1.5 Prüfbericht (`arbeit/2026-11-30_Tagesrundgang/pruefung_paket32.md`) – Kurz
Hoch: (1) Fortsetzen unmöglich, wenn kein Rundgang mehr „fertig“ (Knopf unsichtbar); (2) „Zurück“ während des Ablaufs lässt `varTagLauf` true → später ungewollter Abschluss. Mittel: (3) `varTagErwartet` bleibt nach Fehler stehen; (4) Rennen tmrPrArchiv/tmrPrTag → falsches „nicht archiviert“; (5) Timer-Flanke nicht garantiert; (6) Tag nur mit Ausgelassenen nie abschließbar; (7) Doku (zwei Blöcke für `btnStartTagLaden`, V1-Name, Rückweg-Reihenfolge). Niedrig: Plural, `lblTagName` Today()→varTag, Knopfbreite, `!!IsEmpty`, Flow: Wiederabschluss bleibt „gesendet“.

### 1.6 Korrekturen, die noch einzubauen sind (vorbereitet, aber **nicht** im Generator – mein letztes Skript brach ab)
1. Konstanten: `TAG_ZU = LookUp(colTagHeute, Status = stAbgeschlossen && TagText = varTagText && !IsBlank(GesamtUrl))`, neu `TAG_OFFEN = LookUp(colTagHeute, Status = stInArbeit && TagText = varTagText)`, `TAG_NEU` in Klammern `(!IsEmpty(…fertig…))`, `TAG_BERICHT = (!IsBlank(TAG_ZU) && !TAG_NEU && IsBlank(TAG_OFFEN))`, `TAG_N` = Zahl fertig+abgeschlossen.
2. `btnStartTag`: Fill/Color/OnSelect-Zweig „Bericht öffnen“ an `TAG_BERICHT`; Text dreistufig: Bericht / „Tag abschließen fortsetzen ›“ (wenn `TAG_FERTIG_ALLE` und `TAG_OFFEN`) / „Tag abschließen ✓ (n Rundgang|Rundgänge) ›“ / „noch n offen“; Visible zusätzlich `|| !IsBlank(TAG_OFFEN)`; DisplayMode `If(varIsLoading || (!(TAG_FERTIG_ALLE) && !TAG_BERICHT), Disabled, Edit)`.
3. `scrStart.OnVisible`: nach `Set(varAusArchiv, false);` → `Set(varTagLauf, false); Set(varTagStart, false); Set(varTagErwartet, 0); Set(varTagSig, false);` (Befund 2).
4. `btnRuZurueck.OnSelect` und `btnRuProtokoll.OnSelect` vorn: `Set(varTagErwartet, 0); Set(varTagSig, false);` (Befund 3).
5. Sperre während des Ablaufs: `conRuLaden.Visible` = `varIsLoading || varWeiter || varTagStart` (heute `varIsLoading || varWeiter`), `conPrLaden.Visible` = `varIsLoading || varTagLauf` (heute `varIsLoading`).
6. `TMR_RU_TAG`, Zweig „schon abgeschlossen“: vor `Navigate(scrProtokoll…)` auch `Set(varTagLauf, false)` (Flanke für `tmrPrTag`, Befund 5).
7. `TMR_PR_TAG`: leere `ProtokollUrl` erst beim 2. Mal abbrechen: neue Variable `varTagLeer` (OnStart 0; `scrProtokoll.OnVisible` setzt 0), Bedingung `If(IsBlank(url) && varTagLeer < 2, Set(varTagLeer, varTagLeer + 1), IsBlank(url), <Stopp inkl. Set(varTagSig, false)>, <weiter>)` (Befund 4).
8. `btnStartTagLaden.OnSelect`: beide Ersetzungen in **einem** `aendern` (Befund 7).
9. `btnTagOk`-Patch auf bestehende `RG_Tage`-Zeile zusätzlich `GesendetAm: Blank(), GesamtUrl: ""` (Wiederabschluss wird wieder gemailt).
10. Plural in der Notify-Meldung; `lblTagName` → `Text(varTag, "dd.mm.yyyy")` (Anker eindeutig über `"lblTagName"` wählen – derselbe Text steht auch in `lblRuUName`); Knöpfe: Löschen 120 / Abbrechen X 152 W 140 / Ok X 304 W `Parent.Width - 324`.
11. Doku: V1 heißt „Test V1 nach dem Einsetzen“, Rückfall-Hinweis zu `btnRuAbschluss.Visible` streichen, Rückweg: erst Vorher-Fassungen, dann Steuerelemente löschen; Tests ergänzen: Zurück während Ablauf, Neustart mitten drin, Vortag, alle ausgelassen, schon abgeschlossener in der Warteschlange, T7 „Flow ausschalten“ statt WLAN, T5 mit n.i.O.-Antwort; Flow: Betreff-Ausdruck, Zeilenumbrüche in „Ausgelassen“ (`replace(...,decodeUriComponent('%0A'),'<br>')`).
Danach: Generator, Mutation, **erneute unabhängige Prüfung**, erst dann freigeben.

### 1.7 Offene Fragen an Josias (über Abfragefelder stellen)
- Tag nur mit ausgelassenen Rundgängen: soll er abschließbar sein (Gesamtbericht nur mit Ausgelassenen)? Heute nicht möglich (Befund 6).
- Wochentag/Uhrzeit der Mail an Eduard; Eduards Adresse (nicht ins Repo schreiben, im Flow eintragen).
- Mischtag Test + echt: Testrundgang landet im echten Gesamtbericht – so lassen?
- Vortage jenseits `cfgNachholTage` mit fertigen Rundgängen sind nicht abschließbar.

### 1.8 Risiken
- Mehrere Abschlüsse am Stück auf dem Tablet (Verbindung) → fortsetzbar gebaut; Test mit Flow aus.
- Timer laufen evtl. nicht auf unsichtbaren Bildschirmen (UNSICHER) → Flanken über `varTagStart`/`varTagLauf`.
- Flow hat keine Antwort-Aktion: Fehler nach dem Aufruf sind in der App unsichtbar; `GesamtUrl` kann ins Leere zeigen → T6 prüft die Datei.
- `RG_Protokoll_archivieren` mit `DurchfuehrungID = 0` ungetestet (setzt nur Dateieigenschaften, laut Übergabe 27.10.).
- data-URI-Bild im PDF-Konverter ungeprüft (Einzelprotokolle nutzen es schon, belegt seit P11).

### 1.9 Wochen-Flow `RG_Wochenbericht` (Teil C, baut Josias) – steht im Paket-32-Dokument
Geplanter Flow 1×/Woche → SharePoint „Elemente abrufen“ `RG_Tage` Filter `Status eq 'Abgeschlossen' and TestDatensatz eq 0 and GesendetAm eq null` → Bedingung Anzahl > 0 → HTML-Tabelle → Outlook „E-Mail senden (V2)“ an Eduard → je Element `GesendetAm = utcNow()`.

---

## 2. Wie man Pakete baut

### 2.1 Grundsätze
- Pakete werden **maschinell aus dem Export** erzeugt. Rundgang DEV = **Zustandskette** in `werkzeuge/baukasten.py`, Builder = **Gesamtgenerator** `werkzeuge/builder.py` (erzeugt die ganze Soll-App; ein Paket = Differenz zweier Stände).
- Immer `python3 -I`, aus dem Repo-Ordner.

### 2.2 Rundgang DEV (baukasten)
1. Neuer Export: ZIP nach `quellen/<datum>_RundgangApp/`, Schlüssel in `werkzeuge/rg.py` → `EXPORTE` eintragen (z. B. `"2026-11-30_0737": "quellen/2026-11-30_RundgangApp/…zip"`).
2. Die Kette startet **immer** beim Export `2026-10-27_0909` und spielt alle Pakete nach `PAKETE = [paket1, …, paket26, paket28, paket31, paket32]` ab. Ein neues Paket = neue Funktion `paketNN(st)` mit `aendern(st, p, schritt, key, f)` (Anker mit `rep(text, alt, neu)` – bricht ab, wenn der Anker nicht genau einmal passt), `ganz(...)`, `standard_ersetzen(...)` (Property war Standard, fehlt im Export), `neues_control(st, p, name, eltern, typ, props)`. Hilfen `_knopf("primaer"|"sekundaer", …)`, `_label(…)`. Funktion ans Ende von `PAKETE` hängen.
3. Laufen lassen: `python3 -I werkzeuge/baukasten.py 2026-10-27_0909` → `arbeit/2026-10-27_Baukasten/bloecke.json` + `pruefung_auto.txt`. **Bestanden = „Fehler gesamt: 0“.** Geprüft werden Namen, Klammern, Kommentare, Rückübersetzung de↔en, `.Value`/Coalesce, Schema der colAntworten-Zweige, IfError als Wert (A17), Textbreiten (Liste `TEXTE` – neue Texte dort eintragen: `(ctl, text, size, breite, zeilen_max, pad)`).
4. **Vorher-Stand prüfen** (Pflicht): Die Kette muss dem neuen Export entsprechen. Abgleich wie in dieser Sitzung: `abgleich_app.staende()` liefert alle Stände; Export laden mit `rg.App("<Schlüssel>")`; normalisieren (`Miniaturansicht`≡`Thumbnail`, `'Office365-Benutzer'`≡`Office365Users`, `Fassungf`≡`Fassung`). Für jede Property des neuen Pakets muss `vorher` gleich dem Export sein. Abweichungen (Fehleinfügungen, Josias' Optik) als Reparatur ins Paket („Teil 0“) oder als neuen Soll in die Kette übernehmen. **Bekannte Abweichung nach P28:** `lblStartNutzer` wurde durch den Knopf `btnStartNutzer` („👤 Name ▾“) in `conStartKopf` ersetzt; DEV-Connector heißt `Office365Users` (Builder `'Office365-Benutzer'`) – beim nächsten DEV-Export in die Kette übernehmen.
5. Mutation: `python3 -I werkzeuge/mutation_baukasten.py 2026-10-27_0909` → **13/13**; Paket-28-Prüfungen `python3 -I werkzeuge/mutation_p28.py` → **9/9**. Logik: `python3 -I werkzeuge/logik_probe.py` → **124 Szenarien, 0 Fehler** (bei UDF-Änderungen ergänzen).
6. Dokument: `werkzeuge/doc_paketNN.py` nach Vorbild `doc_paket31.py`/`doc_paket32.py` mit `doc_generisch.app_teil(nr, ERKL, sp_schritte, zusatz_vor=…, ohne=…, nach=…)` → `pakete/PAKET_NN_….md`. `ERKL` braucht einen Satz je geänderter Property.

### 2.3 Builder
1. **Vor** der Änderung den aktuellen Stand sichern: `cp arbeit/2026-10-30_Builder/bloecke.json arbeit/2026-11-02_Paket8/builder_nach_pNN.json` (letzter: `builder_nach_p29.json`; der Stand nach P30 = aktuelles `bloecke.json`).
2. `werkzeuge/builder.py` ändern (Bausteine `btn`, `lbl`, `txt`, `dd`, `dp`, `gal`, `con`, `optionen`, `overlay`, `laden_overlay`; Bildschirme `scr_*`, `SCREENS`). Neue Spalten in `NEU_SPALTEN`, neue Listen in `QUELLEN`, neue Variablen in `ONSTART_VARS`, neue Funktionen in `FORMULAS`, unbekannte Power-Fx-Namen in `BUILTINS`, Texte in `TEXTE`.
3. `python3 -I werkzeuge/builder.py` → **„Fehler gesamt: 0“** (inkl. YAML-Rücklesen, Patch-Felder, Rechtecke in `conEdP` je Eingabetyp, Prüferauswahl A16/A18/A20, Mängel-Schreibstellen).
4. `python3 -I werkzeuge/mutation_builder.py` → **22/22**; `python3 -I werkzeuge/logik_builder.py` → **27/0**; optional Sichtprüfung `python3 -I werkzeuge/vorschau_builder.py` (HTML in `arbeit/2026-10-30_Builder/`).
5. Dokument mit `doc_generisch.builder_teil("builder_nach_pNN.json", None, ERKL, sp_schritte, hinweise)` (Vorbild `doc_paket29.py`, `doc_paket30.py`). Gelöschte Steuerelemente muss das Dokument selbst nennen (siehe `doc_paket30.py`).
6. Builder-Export-Abgleich: `werkzeuge/abgleich_builder.py` bzw. wie in §2.2.4 mit `bloecke.json`.

---

## 3. Unabhängige Prüfung
- **Pflicht für jedes Paket, auch Fix-Pakete** (Josias, 06.11.), vor „freigegeben“.
- Wie: Agent (Modell „sonnet“, Vordergrund) mit Auftrag: Paket-Dokument + Entscheidungen + Generator-Funktion lesen, gezielt prüfen (1. erfüllt es die Entscheidungen, 2. Logik/Randfälle/Zustände, 3. Power-Fx-Gültigkeit und Delegation, 4. Dokument: Reihenfolge, YAML-Orte, Tests ausführbar, Rückweg), **nichts ändern außer der Berichtsdatei**. Josias: „leicht prüfen, nicht zu viele Token“ – bei kleinen Paketen max. 15–30 Zeilen, bei großen 40.
- Berichtsdatei: `arbeit/<datum>_PaketNN/pruefung_unabhaengig.md` (oder im Themenordner, z. B. `arbeit/2026-11-30_Tagesrundgang/pruefung_paket32.md`). Format: Kopfzeile (was geprüft, Studio nein), Befunde nummeriert mit Schwere **hoch / mittel / niedrig**, Stelle, Vorschlag; „ohne Befund geprüft“; Urteil.
- Danach: Befunde einarbeiten (hoch/mittel immer), Paket-Dokument mit Satz „Unabhängig geprüft (Pfad), Befunde … eingearbeitet → freigegeben“, CLAUDE.md-Eintrag, Commit + Push.

---

## 4. Regeln und Fallen (aus dem Chat)
- **Fragen an Josias nur über die Abfragefelder (AskUserQuestion)**; erst kurze Antwort, dann die Abfrage; Kontext knapp in die Optionen. Keine langen Texte.
- **Immer ganze Formeln** (ganze Property), deutsch (`;`/`;;`), ohne `=`, **keine Kommentare**, nie gekürzt mit „…“. Lange Formeln zusätzlich als Datei (Vorbild `pakete/paket28_formeln/`).
- **Nachprüf-Liste** am Paketende (beginnt mit / enthält / endet auf) – Fehleinfügungen kamen mehrfach vor (P23, P25).
- Lieferstil beim Einsetzen: höchstens ~8 Properties je Nachricht, Josias antwortet „next“; je Property Pfad, Block, diff, „Kurz erklärt“, „Nachprüfen“ (CLAUDE.md §6).
- **Browser muss auf Deutsch stehen** (Formelleiste zeigt `;`) – Englisch zerstörte am 30.11. Formeln.
- Neue Steuerelemente per YAML; Galerievorlage: ein Kind der Vorlage markieren; Stifteingabe = **klassische** (`PenInput@2.3.0`, sonst Einfügen → Suche „Stift“ → Klassisch).
- Lage-Werte in Galerien frieren beim Einfügen ein (E-05): z. B. `btnGlZeile.Y` stand auf 20 (30.11. behoben) – nach dem Einfügen Y/Height prüfen.
- `Ungroup` liefert für leere Teiltabellen **leere Zeilen** → immer filtern.
- `IfError(Patch…, Set…)` nie als If-Zweig-Wert; `If(IsError(…), Set(…))`.
- `Concat(Filter(… As x), x.F)` ungültig; `As` am ersten Argument von Concat ist ok.
- Spaltennamen in Add/Drop/Show/RenameColumns als Bezeichner; neue Spalten nie `Name` nennen.
- Optik (Josias): Builder grün = „Aktivieren …“ (`clrErfolg`), Knöpfe ≥ 4 px Abstand, nichts abgeschnitten (Textbreiten-Prüfung), Hauptweg grün, Nebenweg blau/weiß. Keine Personen/Passwörter auf Bildern; echte Passwörter nie in die App.
- Exporte enthalten nur die **veröffentlichte** Fassung → vor dem Export veröffentlichen.
- `Fassungf` = interner Name von „Fassung“ – nie „korrigieren“.
- Josias' Optik-Werte im Builder nicht zurücksetzen: `txtPHinweis.Size` 9, `lblPAbschnitt.Y` 184, `lblLiName.Width` 500, `btnLiVerwerfen.Width` 170, `conPlTermine` 982/116.
- Status-Datei `status/EINSETZ_STATUS.md` nach jedem Einbauschritt pflegen.

---

## 5. Geplante Pakete
| Thema | Stand | Notiz |
|---|---|---|
| **32 Tag abschließen (B)** | Entwurf, Korrekturen §1.6 offen, neu prüfen | danach Einsetzen nach 31 |
| **Wochen-Flow an Eduard** | Anleitung im P32-Dokument | baut Josias; Wochentag offen |
| **„Vermutlich behoben“** (Builder-Mängel) | Idee | Hinweis + Knopf, wenn derselbe Prüfpunkt (RundgangName + Frage) im nächsten Lauf wieder i.O. war; ohne neue Spalten; klein |
| **„Wiederkehrend“** | **erledigt in P29** (Marke „3× · seit 21 Tagen“ + Vollansicht) | evtl. eigene Ansicht „Wiederkehrend“ im Dropdown (nicht gebaut: `As`-Verschachtelung im Items-Filter heikel) |
| **Knopf „Rundgang zurücksetzen“** | Idee (alt „Zurücksetzen mit Code“) | `btnRuZuruecksetzen` existiert für Admins; Wunsch war Zurücksetzen mit Code – Anforderung bei Josias klären |
| **Wochentags-Rundgänge** (Fragen/Kategorien nur an bestimmten Tagen, z. B. Gaszähler nur Mo) | offen, Entscheidung Josias (`arbeit/2026-11-10_Bildanalyse/00_offene_fragen.md` Q-IS-1) | betrifft DEV-Leselogik + Builder-Feld |
| Archiv-Schalter vor Go-live, Flows rückmelden (Foto/Archiv/Unterschrift), Aufräumen C1–C27, Entscheidungen B1–B4, Tablet-Test D1 | alt, offen | siehe CLAUDE.md §5 |
| Builder „PDF-Berichte“ zeigt Tagesberichte (`RG_Tage`) | nach P32 | klein |
| Archiv (DEV) behandelt `Ausgelassen` | nach P32 | Ausgelassene öffnen ohne Kategorien (P31-Befund N1) |

---

## 6. Dateien im Repo
**Aktuell**
- `CLAUDE.md` (Regeln + Stand), `status/EINSETZ_STATUS.md` (Einsetz-Stand, neueste oben).
- Generatoren: `werkzeuge/baukasten.py` (DEV-Kette bis P32-Entwurf), `werkzeuge/builder.py` (Builder bis P30), `werkzeuge/rg.py` (Exporte), `doc_generisch.py`, `doc_paket28.py`–`doc_paket32.py`, `mutation_baukasten.py`, `mutation_builder.py`, `mutation_p28.py`, `logik_probe.py`, `logik_builder.py`, `vorschau_builder.py`, `abgleich_app.py`.
- Pakete: `pakete/PAKET_28_PRUEFERAUSWAHL.md` (+`paket28_formeln/`), `pakete/builder/PAKET_29_MAENGEL.md`, `pakete/builder/PAKET_30_VORSCHAU_WEG.md`, `pakete/PAKET_31_TAG_TEIL_A.md`, `pakete/PAKET_32_TAG_TEIL_B.md` (**Entwurf**), `pakete/builder/scrMaengel.yaml` u. a. YAML in `pakete/builder/`.
- Exporte: `quellen/2026-11-30_RundgangApp/` (`2026-11-30_0737`), `quellen/2026-11-30_Builder/` (`2026-11-30_Builder`) – **vor** P28/29/30-Einbau; nach dem Einsetzen neu exportieren.
- Snapshots Builder: `arbeit/2026-11-02_Paket8/builder_nach_p27.json`, `_p28`, `_p29` (P29 ohne P30), aktueller Stand `arbeit/2026-10-30_Builder/bloecke.json` (= nach P30).
- Tagesrundgang: `arbeit/2026-11-30_Tagesrundgang/` (ENTSCHEIDUNGEN, KONZEPT_TECHNIK, Prüfberichte P31/P32, Bild-Prompts); Entwürfe als Artifacts (Links in CLAUDE.md).
- Prüfberichte: `arbeit/2026-11-30_Paket28/`, `…_Paket29_Maengel/`, `…_Paket30/`.

**Veraltet / nur Geschichte (nicht mehr als Vorher benutzen)**
- Exporte vor 30.11., `builder_nach_p8…p26.json`, eingefrorene Doku-Generatoren (`doc_paket8_builder.py`, `doc_paket9…`, `doc_paket11.py`, `doc_paket13.py`, `doc_paket14_15.py`) – nicht neu laufen lassen, sie überschreiben alte Dokumente.
- `arbeit/2026-11-03_Abgleich_Exporte/` (Stand 03.11.), Paket 11-Dokument (Prüferwahl durch P25/P28 ersetzt), „Reihenfolge ab 09.11.“ in CLAUDE.md (Nummern veraltet).
- `pakete/EINBAU_ASSISTENT.html` (nicht mehr gepflegt).
