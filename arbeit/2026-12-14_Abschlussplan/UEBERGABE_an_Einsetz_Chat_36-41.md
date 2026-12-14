# Übergabe an den Einsetz-Chat: Pakete 36–39 und 41 (14.12.2026)

Von: Analyse-/Engineering-Chat. Für: Einsetz-Chat (setzt mit Josias in Studio ein). Repo `Josias-As/Rundgang-DEV-More-App-reverse-engeneering`, Branch `claude/upbeat-tesla-emx06l`.

## 1. Kurzfassung

- Fünf Pakete sind fertig: **36, 37, 38, 39, 41**. Grundlage sind die **Exporte vom 14.12.** (DEV 08:21, Builder 08:17). Jede Vorher-Fassung ist zeichengleich mit diesen Exporten bzw. mit dem Stand nach dem vorigen Paket.
- **Paket 40 (Route in der DEV-App) ist nicht gebaut.** Josias hat am 14.12. entschieden: nach dem Go-live, im Januar mit Peters Plan. Paket 39 ist allein harmlos, es ändert die DEV-App nicht.
- Prüfstand:
  - Generator 0 Fehler, Mutationstest 10/10.
  - **37 und 41 sind unabhängig geprüft und freigegeben**: 0 hohe Befunde, alle 12 Befunde eingearbeitet, siehe `pruefung_unabhaengig_37_41.md`.
  - 36, 38 und 39 sind nur maschinell geprüft (so von Josias entschieden).
  - **Nichts davon ist in Studio getestet.**
- Go-live ist am 01.01.2027. Josias ist ab etwa 19.12. im Urlaub, also so viel wie möglich vorher einsetzen.

## 2. Reihenfolge (verbindlich, Kette)

| # | Paket | App | SharePoint zuerst | Umfang |
|---|---|---|---|---|
| 1 | `pakete/PAKET_36_LANGE_LABELS.md` | DEV + Builder | – | DEV 8, Builder 12 Properties |
| 2 | `pakete/PAKET_37_TEST_ZURUECKSETZEN.md` | DEV | – (Rechte prüfen) | 2 neue Elemente (`btnStartTestReset`, `conTr` mit 6 Kindern) |
| 3 | `pakete/PAKET_38_HINWEISTEXTE.md` | DEV + Builder | 3 Spalten `RG_Pruefpunkte` | DEV 1, Builder 10 Properties + 7 neue in `conZaKarte` |
| 4 | `pakete/PAKET_39_ROUTE_TEIL_A.md` | Builder | Liste `RG_Stationen` + 2 Spalten `RG_Pruefpunkte` | 2 Properties, Bildschirm `scrRoute`, `btnLiRoute`, `lblPStation` |
| 5 | `pakete/PAKET_41_TEAMS_AUFGABE.md` | Builder + Flow | 5 Spalten `RG_Maengel` | 2 neue Elemente (`btnMgDAufgabe`, `conMgAuf`) + Flow |

Warum diese Reihenfolge: **38 muss vor 39 rein.** `tmrArbeit.OnTimerEnd` und `galAkt.Items` werden in beiden Paketen ganz ersetzt, und 39 setzt auf dem Stand nach 38 auf (Anker `TextUnzulaessig`). Paket 41 ist unabhängig und kann auch vor 39. Wird eines übersprungen, passen die Vorher-Fassungen der folgenden Pakete in `tmrArbeit`/`galAkt` nicht mehr → dann beim Analyse-Chat neu erzeugen lassen.

## 3. Vor dem Start prüfen

1. **Studio-Stand = Export 14.12.?** Hat Josias nach 08:17/08:21 noch etwas geändert, vergleiche vor jedem Schritt die Vorher-Fassung im Anhang des Pakets. Weicht sie ab: stoppen und melden, nicht mischen.
2. **Formelleiste zeigt `;`**: Browser auf Deutsch (Lehre 30.11.: englische `Accept-Language` zerstört Formeln).
3. **SharePoint-Spalten immer zuerst**, danach in der App „Daten → Aktualisieren“ (bei P39 im Builder zusätzlich `RG_Stationen` **hinzufügen**).

## 4. Je Paket: worauf achten

**P36 Lange Labels**
- 4 Properties sind bisher Standardwerte (`lblKaAbschnitt.AutoHeight`, `lblKaKritFrage.Overflow`, `lblKaRueckFrage.Overflow`, `lblMgDFrage.PaddingTop/Bottom/Overflow`). Sie stehen nicht im Export und müssen in der Eigenschaftenliste gesucht werden.
- Test mit dem Infrastrukturrundgang („Kältemaschine 1 (Außenbereich/ Display im Infrastrukturraum)“).

**P37 Testläufe zurücksetzen**
- YAML auf `scrStart` einfügen. `conTr` muss danach **ganz oben** in der Struktur liegen, also über `conTag`, `conAuslassen` und `conPwWahl`.
- Der Knopf erscheint nur für Konten in `cfgAdmins`. Für Test T7 das **Gerätekonto** vorübergehend in `cfgAdmins` eintragen und danach wieder herausnehmen.
- **T6 Papierkorb** und **T7 Löschrecht Gerätekonto** sind offene Punkte, die nur ein Test klärt. T11 aus P31 hängt am selben Löschrecht.
- T3 braucht einen Tag, an dem **nur Testrundgänge** fällig sind (sonst bricht P37 zu Recht ab), mit „Tag abschließen“.

**P38 Hinweistexte**
- `tmrArbeit.OnTimerEnd` ist sehr lang (~18.000 Zeichen). **Ganz** kopieren und am Ende vergleichen (Nachprüf-Liste).
- Die 7 neuen Elemente kommen in `conZaKarte` (das Fenster „Verlauf, Vergleich und Hinweistexte“).

**P39 Route Teil A**
- Den Bildschirm `scrRoute` als **ganzen Bildschirm** einfügen: einen Bildschirm in der Struktur markieren und Strg+V, der YAML beginnt mit `Screens:`.
- Nach dem Einfügen **Galerie-Lage prüfen** (E-05: Studio verschiebt Galerien). Sollwerte:

  | Galerie | Y | Höhe |
  |---|---|---|
  | `galRtSt` | 108 | 420 |
  | `galRtPp` | 156 | `Parent.Height - 172` |

  `conRtLaden` muss das letzte Element sein.
- `ddRtZiel` hat `Items.Value = Title` (Anzeige-Spalte im Dropdown).
- **Startbefüllung macht der Einsetz-Chat per REST**, sobald die Spalten da sind:
  - Quelle: `arbeit/2026-12-11_Routenplanung/Pruefpunkte_Laufweg_Vorschlag_2026-12-11.xlsx` (Raum → Station, Nr. → `RoutenNr`, Prüfpunkt-Nr. aus `live_stand_2026-12-11_baum.txt`).
  - Schreiben in die **aktive Fassung** jedes Rundgangs. Gibt es einen offenen Entwurf, auch in dessen Kopie (gleiche `QuelleID`).
  - Die 5 „Bemerkungen“-Punkte bekommen keine Station.
  - `RG_Stationen.Reihenfolge` = Reihenfolge im MoreApp-Laufweg, `Aktiv` = Ja, `TestDatensatz` = Nein.

**P41 Teams-Aufgabe**
- Connector-Name im Builder: `'Office365-Benutzer'` (wie `galPfSuche`). Die DEV-App heißt anders (`Office365Users`), betrifft P41 aber nicht.
- Galerie `galMgAufSuche` nach dem Einfügen prüfen: Y 218, Höhe 200.
- **Den Flow baut Josias nach Schritt 4 im Paket.** Dabei gilt:
  - Schrittnamen genau `Merken`, `KarteJSON`, `Karte`, `Jetzt`.
  - Variable `Testempfaenger` mit Josias' Adresse füllen (Testmodus).
  - Josias' Adresse **nicht** ins Repo schreiben.
- **UNSICHER:** die Antwortpfade `responder/displayName`, `responder/email` bzw. `userPrincipalName` und `data/aktion`. Bei T3 im Ausführungsverlauf die Ausgabe von `Karte` ansehen und die Ausdrücke bei Bedarf anpassen.
- Bei T6 erst „Erneut senden“, wenn die erste Karte schon in Teams da ist (der Auslöser fragt in Abständen ab).
- Nach den Tests `Testempfaenger` leeren, erst dann ist Echtbetrieb.

## 5. Nach dem Einsetzen

1. Josias **veröffentlicht** beide Apps und exportiert sie (ein Export enthält die zuletzt veröffentlichte Fassung, nicht den Studio-Stand).
2. Abgleich gegen den Soll-Stand: `arbeit/2026-12-14_Abschlussplan/bloecke.json`.
   - `pakete[*].dev|bld.props[*].nachher` sind geänderte Properties (englisch).
   - `neu_dev`/`neu_bld` sind neue Elemente mit allen Properties.
   - Abweichungen bitte mit Steuerelement und Property melden. Den Analyse-Chat bei Fehleinfügungen um ein Reparatur-Paket bitten.
3. `status/EINSETZ_STATUS.md` je Paket ergänzen (✅/🟡/⏳) und pushen.
4. `Universal/projekte/rundgang/STATUS.md` (Repo `Josias-As/Universal`) nachtragen. Der Analyse-Chat hatte keinen Zugriff darauf.

## 6. Offen / nicht in diesen Paketen

- **P40 Route in der DEV-App**: nach Go-live. Grund: Das Speichern verlangt heute eine vollständige Kategorie. Eine Stationsansicht über mehrere Läufe braucht Teil-Speichern.
- Hinweistext bei Grenzmodus „Mangel“ („außerhalb des Sollbereichs“) bleibt fest, der PDF-Text ebenso.
- Inbetriebnahme-Checkliste (Auftrag §9) mit Josias.

## 7. Startprompt für den Einsetz-Chat

```
Du bist der Einsetz-Chat für die Power Apps „Rundgang DEV“ (Tablet) und „Rundgang Builder“ (PC) von Josias (Technoform). Du setzt mit ihm Pakete in Power Apps Studio ein. Er fügt jede Formel selbst ein; du änderst App, Listen und Flows nie selbst, außer per REST-Skript, wenn ein Paket das ausdrücklich vorsieht.

Repo: Josias-As/Rundgang-DEV-More-App-reverse-engeneering, Branch claude/upbeat-tesla-emx06l. Lies zuerst:
1. CLAUDE.md (Regeln, Abschnitt 4 Formelregeln, Abschnitt 6 Lieferstil)
2. arbeit/2026-12-14_Abschlussplan/UEBERGABE_an_Einsetz_Chat_36-41.md (diese Übergabe)
3. status/EINSETZ_STATUS.md (neueste oben)

Aufgabe: Pakete in dieser Reihenfolge einsetzen: 36 → 37 → 38 → 39 → 41 (Dateien in pakete/). Paket 40 gibt es noch nicht (nach Go-live).

Arbeitsweise:
- Je Nachricht eine Gruppe von höchstens ca. 8 Properties, Josias antwortet „next“/„ok“.
- Je Property: Steuerelement, Pfad, ganzer Block zum Kopieren (deutsch, ohne „=“), was sich ändert (diff), kurz erklärt, Nachprüfen.
- SharePoint-Spalten immer zuerst, danach „Daten aktualisieren“.
- Vor jedem Schritt die Vorher-Fassung mit Studio vergleichen. Weicht sie ab: stoppen und melden.
- Nach dem Einfügen neuer Galerien Y/Höhe prüfen (Studio verschiebt sie).
- Rote Fehler vorher ankündigen; bei Rot Ursache und Behebung der Reihe nach.
- Fortschritt ehrlich in Prozent. Nichts als getestet melden, was nicht getestet ist.
- Fragen an Josias nur über Abfragefelder, kurz. Josias' E-Mail-Adresse nie ins Repo.
- Nach jedem Paket status/EINSETZ_STATUS.md ergänzen, committen, pushen.
- Am Ende: Josias veröffentlicht und exportiert beide Apps → Abgleich gegen arbeit/2026-12-14_Abschlussplan/bloecke.json.

Josias ist ab etwa 19.12. im Urlaub, Go-live ist am 01.01.2027. Fang mit Paket 36, Schritt 1 an.
```
