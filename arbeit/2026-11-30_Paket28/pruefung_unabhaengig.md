# Paket 28 – unabhängige Prüfung (30.11.2026)

Urteil: **kein hoher Befund, einsetzbar**. Maschinell gegen Export 30.11. (DEV 07:37, Builder) abgeglichen: Die Formeln in `pakete/paket28_formeln/` unterscheiden sich von den Vorher-Fassungen (Export) nur an den Prüfer-Stellen; Klammern ok; `User()` bleibt nur an `varIstAdmin` und `Geraetekonto`; P26-Inhalte erhalten (btnRgAktion: Geraetekonto, Nachholtage, Kategorienliste; btnKaSpeichern: nur die Zeile PrueferEmail/-Name geändert).

## Zu Frage 1 (Antworten/Auftrag)
- Kein Zurücksetzen nach Abschluss: stimmt (nur `lblStartNutzer`/Paket-Start setzen `varPrWahl`). `lblPwHinweis`, Kurzfassung, T7, T10 passen. A16 (Name in DEV-Export 09.11. belegt, Vorab-Test V1), A18, A20 (Name UND Email überall), A19 (Liste + Dateien), A17 eingehalten.

## Befunde
1. **mittel** – T8 „App schließen und neu öffnen“: Im Power-Apps-Player (Tablet) bleibt die App beim Schließen oft im Hintergrund, `App.OnStart` läuft dann nicht → Prüfer bleibt. Vorschlag: „App aus der Liste wegwischen / im Browser Seite neu laden“, erwartet „Wer prüft?“.
2. **mittel** – `btnPwTreffer.OnSelect`: Wer in `RG_Pruefer` schon steht, aber **inaktiv** ist, wird über die Suche trotzdem gewählt (LookUp findet ihn, keine Aktiv-Prüfung); der Builder (`btnPfNeu`) reaktiviert dagegen. Vorschlag: bei vorhandenem inaktivem Eintrag entweder reaktivieren (wie Builder) oder Notify „ist deaktiviert“ und nicht wählen. Randfall „Prüfer später inaktiv“: gewählter bleibt bis Neustart/Wechsel gültig (bei Tablet-Dauerbetrieb lange) – im Dokument erwähnen.
3. **mittel** – T14: `Title` leeren geht in SharePoint nur, wenn die Spalte nicht „erforderlich“ ist (Standard: erforderlich). Vorschlag Alternative: `Title` = ein Leerzeichen (Filter nutzt `Trim`) und Hinweis „Fehlermeldung von SharePoint = Test nicht nötig“. Zusätzlich fehlt ein Test „Prüfer inaktiv setzen/Suche-Treffer inaktiv“ (zu Befund 2).
4. **niedrig** – Tablet-Betrieb mit Gerätekonto und ohne Zurücksetzen: Nachfolger kann unter dem Namen des Vorgängers weiterprüfen (bewusste Entscheidung Josias Nr. 3). Nur sichtbar am Namen oben rechts. Vorschlag: einen Satz in die Kurzfassung („Name oben prüfen“), kein Code.
5. **niedrig** – `btnKaSpeichern`/`btnKaKritOk` ohne Leer-Prüfung: Nur relevant, wenn die App in Studio direkt auf `scrKategorie` gestartet wird (`App.StartScreen` = `scrStart`, `conPwWahl` nur dort) → speichert `PrueferName` leer. Im Betrieb nicht erreichbar (Rundgang nur über `btnRgAktion` mit Sperre). Nur Hinweis „Test immer ab scrStart“.
6. **niedrig** – `galPwListe` blendet Prüfer ohne Title/Email still aus; `lblPwLeer` meldet das nur, wenn gar keiner aktiv ist. Vorschlag: Text „… fehlt der Name“ nicht nötig, aber T14-Erwartung („erscheint nicht“) ist korrekt.
7. **niedrig** – Nachprüf-Liste: fehlen `galPwListe.Items`, `btnPwZu.OnSelect`, `lblPwHinweis.Text`, `btnKoPruefer` (Builder-Liste hat ihn). Ergänzen.
8. **niedrig** – Rückweg: Reihenfolge nennen (erst Vorher-Formeln, dann `conPwWahl`/`scrPruefer`, zuletzt Datenquellen), sonst kurz rote Stellen. `lblStartNutzer` bei „TESTMODUS“ + langem Namen in 360 px evtl. abgeschnitten (Hochformat 768).

## Zu Frage 2 (Power Fx)
Ok: `varPruefer` überall `{Name; Email}` Text, `Coalesce(DisplayName; Mail)`, `IfError` nur als Kettenglied (btnPwTreffer, Builder `If(IsError…)`), `Patch(colPfAlle; …; {Aktiv})` Teil-Datensatz auf Sammlung zulässig, `ShowColumns(…; Aktiv)` als Bezeichner, Filter lokal auf Sammlung (keine Delegation), Doppelklick: 1-s-Sperre + `varIsLoading`, `Visible` vor OnStart-Ende wahr (Blank → Coalesce „“) = kein Aufblitzen. `btnRuAbschluss`: Prüfer-Leer-Arm nur im ersten Tipp, zweiter Tipp (Frage) unkritisch, weil Prüfer dazwischen nicht änderbar. „Wechseln“ während Laden gesperrt (`!varIsLoading`). Treffer ohne DisplayName ok. Layout 768×1366 passt (galPwSuche Höhe 594).

## Zu Frage 3 (Teil 0)
Gegen Export bestätigt: Builder hat `btnPZahlMehr` (alt, Höhe 26, Y 56, Text „an ›“) **und** `btnPZahlMehr_1` (neu, Visible nur ZAHL); keine Formel verweist auf einen der Namen → Löschen + Umbenennen gefahrlos, Reihenfolge (erst alt löschen, dann umbenennen) richtig. `lblPKat.Y` 206 = Höhe von `ddPKategorie` (206) → Überdeckung real, 186 passt zu `lblPAbschnitt` (184). DEV `btnKaBild`/`conKaBild`: keine Verweise im Export. Alles unabhängig von Paket 28, Reihenfolge Teil 0 zuerst ok.

## Zu Frage 4 (Dokument)
Schritte A1→A2→A3.1 und B0→B1.2→B1.1 ausführbar, rote Stellen angekündigt (DEV A1; Builder Reihenfolge). T1–T13 eindeutig; T8/T14 siehe Befunde 1/3. Anhang-Vorher-Fassungen für alle 10 DEV-Properties vorhanden.
