# Auftrag an den Analyse-Chat: Paket 28 – Prüferauswahl (User-Wechsel) wieder einführen (30.11.2026)

Vom Einsetz-Chat, auf Wunsch von Josias: „Wir müssen wieder auf User-Wechsel in der App umstellen. Bitte alle Pakete dafür vorbereiten.“

Das ist im Kern **Paket 11 Teil „Prüfer wählen“ noch einmal** – aber auf den heutigen Stand (nach Paket 24–27) gebaut und mit allen Fehlern, die beim ersten Einsetzen aufgetreten sind, von Anfang an berücksichtigt.

## 0. Ausgangslage

- Heute (nach **Paket 25**): Prüfer ist überall `User()`. `conPwWahl` (DEV), `scrPruefer` + `btnKoPruefer` (Builder) und die Datenquellen `RG_Pruefer` / Office 365-Benutzer sind **gelöscht**.
- **Bleibt unverändert und muss erhalten bleiben:** Unterschrift (P11: `conRuUnterschrift`, klassische `penRuUnterschrift`, `RG_Unterschriften`, Felder an `RG_Durchfuehrungen`), Kopfdaten (Standort/Adresse/Auftraggeber), alles aus **Paket 26** (u. a. `btnRgAktion` mit A3/A10, `btnKaSpeichern` mit A9, `App.Formulas`) und **Paket 27**.
- SharePoint: Liste `RG_Pruefer` existiert noch (Einträge: Josias Assefaw ID 1, Julia Manthey ID 2, beide aktiv). Spalte `RG_Durchfuehrungen.Geraetekonto` existiert noch. Keine neuen Listen nötig (prüfen!).
- Echte Rundgänge sind angelegt (IDs 5–9, s. `arbeit/2026-11-13_Rundgang_Plan/ANGELEGT.md`), es laufen Testläufe.
- **Bitte vor dem Bauen einen frischen Export beider Apps von Josias anfordern** (vorher veröffentlichen). Letzter Export im Repo ist vom 13.11. (vor P26/P27-Einbau). Vorher-Fassungen müssen zeichengleich mit dem neuen Export sein.

## 1. Fachliche Fragen – bitte zuerst mit Josias klären

1. **Warum der Wechsel?** Gemeinsames Gerätekonto auf dem Tablet (wie in P11 gedacht) oder eigene Konten, aber mehrere Personen am selben Gerät? Davon hängt ab, was in `Geraetekonto` landet und ob `varIstAdmin` am Konto bleibt.
2. **Wer darf prüfen?** Nur die Liste `RG_Pruefer` oder zusätzlich **„Andere Person suchen“** im Firmenverzeichnis (Office 365-Benutzer)? Die Suche braucht den Connector (IT/DLP, s. A16).
3. **Wann wird neu gefragt?** Beim App-Start, nach jedem Abschluss (wie P11), zusätzlich nach X Minuten ohne Eingabe (Zeitgeber)?
4. **Wechsel mitten im Lauf** erlaubt (P11: ja, neue Kategorien mit neuem Prüfer)?
5. **Pflege im Builder:** Bildschirm „👤 Prüfer“ wieder wie P11 (Liste, aktiv/inaktiv, Personensuche)?
6. PIN/Passwort: in P11 bewusst **keine** PIN – so lassen?

## 2. Pflicht-Erkenntnisse aus dem ersten Einsetzen (Paket 11, 09.11.) – alle einbauen

Details: `arbeit/2026-11-06_Einsetz_Chat/UEBERGABE_an_Analyse_Chat_2026-11-09.md` (Abschnitt 3) und `STAND_EINSETZ_CHAT.md`.

| # | Befund | Was das Paket tun muss |
|---|---|---|
| A16 | Im **Builder** hieß der Connector in der deutschen Formelleiste **`'Office365-Benutzer'`**; `Office365Users.*` war komplett rot (auch `MyProfileV2`). In **Rundgang DEV** funktionierte `Office365Users` (Monitor: Status 200). | Den tatsächlichen Datenquellen-Namen je App aus dem Export nehmen. Im Paket für jede Formel mit dem Connector klar sagen, wie er in der Formelleiste heißt, plus einen **Vorab-Test** (Probe-Label `…MyProfileV2().displayName`) direkt nach „Daten hinzufügen“. |
| A18 | Builder `txtPfSuche.DisplayMode` hing an `varSchreibbar` (nur im Editor wahr) → Suchfeld gesperrt. | DisplayMode nur an `varIsLoading` hängen. |
| A20 | In der veröffentlichten App war `varPruefer.Email` gefüllt, `Name` leer → „Schließen“ sichtbar, Kopf „· wechseln ›“ ohne Namen, Abschluss ohne Namen möglich. Vermutung: `ClearCollect(colPrueferAlle; RG_Pruefer)` lud `Title` nicht. | `ShowColumns(RG_Pruefer; ID; Title; Email; Aktiv)` beim Laden; „gewählt“ überall = **Name UND Email** gefüllt (`conPwWahl.Visible`, `btnPwZu.Visible/DisplayMode`, Start/Abschluss-Sperren). |
| A19 | Beim Einsetzen blieben `App.OnStart`, `lblStartNutzer`, `scrStart.OnVisible` auf der alten Fassung; in P25 landete die `btnKaSpeichern`-Formel in `btnRgAktion`. | Am Paketende eine **Nachprüf-Liste** „Formel beginnt mit … / enthält …“ für jede geänderte Property. Lange Formeln zusätzlich als Datei im Repo. |
| A17 | `IfError(Patch(…); Set(…))` als Zweig in `If` → Typfehler. | Generator-Prüfung (gibt es seit P25) aktiv lassen. |
| A15 | Stifteingabe muss die **klassische** sein. | Unterschrift bleibt – nichts daran ändern, nur den Namen darunter auf den gewählten Prüfer umstellen. |
| – | Unter der Unterschrift steht heute `User().FullName`. | Wieder gewählter Prüfer (`lblRuUText`, `lblRuUName`, `UnterschriftName`). |

## 3. Umfang (Vorschlag, nach den Antworten aus §1 anpassen)

**Rundgang DEV**
- Datenquellen: `RG_Pruefer` (+ ggf. Office 365-Benutzer) wieder hinzufügen.
- `conPwWahl` (Vollbild „Wer prüft?“) wieder einfügen – mit A18/A20 eingebaut.
- `App.OnStart` (`varPruefer`, `varPrWahl`), `scrStart.OnVisible` (`colPrueferAlle` mit ShowColumns), `lblStartNutzer.Text/OnSelect` („Name · wechseln ›“).
- Prüfer statt `User()` an: `btnRgAktion` (**P26-Fassung als Basis!** PrueferEmail/Name, Geraetekonto = `User().Email`), `btnKaSpeichern` (**P26-Fassung**), `btnKaKritOk` (KritischVon), `btnRuAbschluss` (FestgestelltVon, UnterschriftName, nach Abschluss Prüfer zurücksetzen, ohne Prüfer kein Abschluss), `lblRuUText`, `lblRuUName`.
- `varIstAdmin` bleibt an `User()` (Konto), außer §1.1 sagt anders.
- Optional (§1.3): Inaktivitäts-Zeitgeber.

**Builder**
- `scrPruefer` + `btnKoPruefer` wieder einfügen (A16 Connector-Name, A18 DisplayMode).
- Datenquellen `RG_Pruefer` (+ ggf. Office 365-Benutzer).

## 4. Lieferung

- Ein Paket `pakete/PAKET_28_PRUEFERAUSWAHL.md` (DEV + Builder), wie gewohnt: Kurzfassung, SharePoint/Daten, YAML-Blöcke, geänderte Properties **jeweils komplett** (Josias will immer ganze Formeln, keine gekürzten „…“), Vorher-Fassungen aus dem neuen Export, Vorab-Tests (A16-Connector-Test), Test-Tabelle (T1–T13 aus P11 + A20-Fall „Name leer“), Rückweg, **Nachprüf-Liste** (A19).
- Generator: 0 Fehler, Prüfung „kein `User()` mehr an Prüfer-Stellen“, „`varIstAdmin` weiter `User()`“, IfError-Regel, Mutationstest, **unabhängige Prüfung** vor Freigabe.
- Danach meldet sich Josias beim Einsetz-Chat.
