# Paket 41 – Mängel als Teams-Aufgabe (Builder + Flow)

Stand 14.12.2026. Erzeugt mit `werkzeuge/abschluss.py` und `werkzeuge/doc_abschluss.py` direkt aus den Exporten vom 14.12. (DEV 08:21, Builder 08:17). Alle Vorher-Fassungen sind zeichengleich mit diesen Exporten bzw. mit dem Stand nach Paket 38. Auftrag: `arbeit/2026-12-14_Abschlussplan/AUFTRAG_PAKETE_36-41.md`.

## Kurzfassung

- **Builder, Mängel-Vollansicht:** neuer Knopf **„👥 Teams-Aufgabe ›“** unter „Protokoll (PDF) ›“. Er öffnet ein Fenster mit Personensuche (`'Office365-Benutzer'.SearchUserV2`, gleicher Connector-Name wie in `scrPruefer`, A16). Person wählen → **„Als Aufgabe senden“**.
- Senden schreibt in den Mangel: `ZustaendigName`, `ZustaendigEmail`, `AufgabeGesendetAm` = jetzt, `AufgabeAntwort` leer, **Status „In Arbeit“**, Frist +7 Tage falls leer, „Verantwortlich“ = Name falls leer. Ist der Mangel schon erledigt, wird nichts gesendet.
- **Flow** (baut Josias nach Schritt 3): Auslöser „Element erstellt oder geändert“ auf `RG_Maengel` mit Triggerbedingung. Er sendet eine **Adaptive Karte im Teams-Chat mit dem Flow-Bot** (Frage, Ort, Wert, Kommentar, Maßnahme, Frist, Fotos, Kommentarfeld) mit den Knöpfen **„Erledigt“** und **„Geht nicht“** und wartet auf die Antwort.
- „Erledigt“ → Status Erledigt, `ErledigtVon`/`ErledigtVonEmail` = wer geantwortet hat, `ErledigtAm`, `ErledigtKommentar`. „Geht nicht“ → Status zurück auf **Offen**, Grund in `AufgabeAntwort`. Beides steht im Builder-Fenster („Antwort: …“).
- **Zweimal senden:** Nur die neueste Karte zählt (der Flow vergleicht `AufgabeGesendetAm`). Eine alte Karte ändert nichts mehr. **Schon erledigt** (im Builder erledigt, bevor die Karte beantwortet wurde): Der Flow überschreibt nichts.
- **Testmodus:** Im Flow steht die Variable `Testempfaenger`. Ist sie gefüllt (Josias' Adresse), gehen **alle** Karten nur an diese Adresse. Leer = Echtbetrieb.
- Der Flow läuft mit Josias' Verbindungen. Die zuständige Person braucht **keine** App- und keine Listenrechte, nur Teams.
- Vorhandene P29-Felder werden weiter benutzt (`ErledigtVon`, `ErledigtVonEmail`, `ErledigtKommentar`, `ErledigtAm`), es werden keine doppelt angelegt. Neu sind 5 Spalten.
- Umfang: Rundgang DEV 0 Properties, Builder 0 Properties, neu `btnMgDAufgabe`, `conMgAuf`, `btnMgAufSperre`, `conMgAufKarte`, `lblMgAufTitel`, `lblMgAufFrage`, `lblMgAufStand`, `lblMgAufSuchT`, `txtMgAufSuche`, `galMgAufSuche`, `btnMgAufTreffer`, `lblMgAufWahl`, `btnMgAufNein`, `btnMgAufJa`. Generator 0 Fehler. Mutationstest 10/10 (`werkzeuge/mutation_abschluss.py`). Unabhängig geprüft (`arbeit/2026-12-14_Abschlussplan/pruefung_unabhaengig_37_41.md`, Befunde eingearbeitet) → **zum Einfügen freigegeben**. **Nicht in Studio getestet.**

## Schritt 1 – SharePoint und Daten (zuerst)

SharePoint → Liste **`RG_Maengel`** → Spalten hinzufügen (nicht erforderlich, ohne Standardwert):

| Spalte | Typ | schreibt |
|---|---|---|
| `ZustaendigName` | Eine Textzeile | Builder |
| `ZustaendigEmail` | Eine Textzeile | Builder |
| `AufgabeGesendetAm` | Datum und Uhrzeit (**mit Uhrzeit**) | Builder |
| `AufgabeKarteAm` | Datum und Uhrzeit (**mit Uhrzeit**) | nur Flow (Sperre gegen Doppelversand) |
| `AufgabeAntwort` | Mehrere Textzeilen (Nur-Text) | nur Flow |

Danach im **Builder**: Daten → `RG_Maengel` → **Aktualisieren**. Die DEV-App braucht nichts.

## Schritt 2 – Rundgang Builder: Knopf in der Mängel-Vollansicht

### 2.1 · neues Steuerelement `btnMgDAufgabe`

**Wo hin:** in der Strukturansicht **`scrMaengel › conMgDetail`** markieren → Strg+V.

```yaml
- btnMgDAufgabe:
    Control: Classic/Button@2.2.0
    Properties:
      BorderColor: =clrPrimaer
      BorderThickness: =1
      Color: =clrPrimaer
      DisabledBorderColor: =clrGesperrtHell
      DisabledColor: =clrGesperrt
      DisabledFill: =clrGesperrtHell
      DisplayMode: =If(varIsLoading || LookUp(colMg, ID = varMgID).Status.Value = mgErledigt, DisplayMode.Disabled, DisplayMode.Edit)
      Fill: =clrKarte
      Font: =Font.'Segoe UI'
      Height: =32
      HoverColor: =clrPrimaer
      HoverFill: =clrPrimaerHell
      OnSelect: |-
        =If(!varIsLoading && varMgID > 0,
            With({m: LookUp(colMg, ID = varMgID)},
                Set(varMgAufPerson, If(Coalesce(m.ZustaendigEmail, "") = "", {Name: "", Email: ""}, {Name: Coalesce(m.ZustaendigName, m.ZustaendigEmail), Email: Lower(m.ZustaendigEmail)}))
            );
            Reset(txtMgAufSuche);
            Set(varMgAufOffen, true)
        )
      PressedColor: =clrPrimaer
      PressedFill: =clrPrimaerHell
      RadiusBottomLeft: =6
      RadiusBottomRight: =6
      RadiusTopLeft: =6
      RadiusTopRight: =6
      Size: =12
      Text: =If(IsBlank(LookUp(colMg, ID = varMgID).AufgabeGesendetAm), "👥 Teams-Aufgabe ›", "👥 Aufgabe gesendet")
      Width: =196
      X: =Parent.Width - 212
      Y: =200
```

**Kurz erklärt:** Rechts unter „Protokoll (PDF) ›“ (Y 200, Fotos und Status-Zeile bleiben frei). Gesperrt, wenn der Mangel erledigt ist.

**Nachprüfen:** `OnSelect` endet auf `Set(varMgAufOffen; true))`.

## Schritt 3 – Rundgang Builder: Fenster „Mangel als Teams-Aufgabe senden“

### 3.1 · neues Steuerelement `conMgAuf`

**Wo hin:** in der Strukturansicht **`scrMaengel`** markieren → Strg+V.

```yaml
- conMgAuf:
    Control: GroupContainer@1.5.0
    Variant: ManualLayout
    Properties:
      Fill: =RGBA(0, 0, 0, 0.45)
      Height: =Parent.Height
      Visible: =varMgAufOffen && varMgID > 0
      Width: =Parent.Width
    Children:
    - btnMgAufSperre:
        Control: Classic/Button@2.2.0
        Properties:
          BorderThickness: =0
          Fill: =RGBA(0, 0, 0, 0)
          Height: =Parent.Height
          HoverFill: =RGBA(0, 0, 0, 0)
          PressedFill: =RGBA(0, 0, 0, 0)
          Text: =""
          Width: =Parent.Width
    - conMgAufKarte:
        Control: GroupContainer@1.5.0
        Variant: ManualLayout
        Properties:
          Fill: =clrKarte
          Height: =560
          RadiusBottomLeft: =12
          RadiusBottomRight: =12
          RadiusTopLeft: =12
          RadiusTopRight: =12
          Width: =560
          X: =(Parent.Width - Self.Width) / 2
          Y: =(Parent.Height - Self.Height) / 2
        Children:
        - lblMgAufTitel:
            Control: Label@2.5.1
            Properties:
              Color: =clrText
              Font: =Font.'Segoe UI'
              FontWeight: =FontWeight.Semibold
              Height: =32
              Size: =18
              Text: ="Mangel als Teams-Aufgabe senden"
              Width: =512
              X: =24
              Y: =16
        - lblMgAufFrage:
            Control: Label@2.5.1
            Properties:
              Color: =clrTextGrau
              Font: =Font.'Segoe UI'
              Height: =44
              Size: =13
              Text: =LookUp(colMg, ID = varMgID).Frage
              VerticalAlign: =VerticalAlign.Top
              Width: =512
              X: =24
              Y: =52
        - lblMgAufStand:
            Control: Label@2.5.1
            Properties:
              Color: =clrWarnung
              Font: =Font.'Segoe UI'
              Height: =44
              Overflow: =Overflow.Scroll
              Size: =12
              Text: |-
                =With({m: LookUp(colMg, ID = varMgID)},
                    If(IsBlank(m.AufgabeGesendetAm), "Noch nicht als Aufgabe gesendet.",
                        "Gesendet am " & Text(m.AufgabeGesendetAm, "dd.mm.yyyy hh:mm") & " an " & Coalesce(m.ZustaendigName, m.ZustaendigEmail) & If(Trim(Coalesce(m.AufgabeAntwort, "")) = "", " · noch keine Antwort", " · Antwort: " & m.AufgabeAntwort)
                    )
                )
              VerticalAlign: =VerticalAlign.Top
              Width: =512
              X: =24
              Y: =100
        - lblMgAufSuchT:
            Control: Label@2.5.1
            Properties:
              Color: =clrTextGrau
              Font: =Font.'Segoe UI'
              Height: =20
              Size: =12
              Text: ="Zuständige Person suchen"
              Width: =300
              X: =24
              Y: =150
        - txtMgAufSuche:
            Control: Classic/TextInput@2.3.2
            Properties:
              AccessibleLabel: ="Zuständige Person suchen"
              BorderColor: =clrRahmen
              Color: =clrText
              Default: =""
              DelayOutput: =true
              DisplayMode: =If(varIsLoading, DisplayMode.View, DisplayMode.Edit)
              Fill: =clrKarte
              FocusedBorderColor: =clrPrimaer
              Font: =Font.'Segoe UI'
              Height: =40
              HintText: ="Name eingeben (mind. 3 Buchstaben)"
              HoverBorderColor: =clrPrimaer
              Size: =14
              Width: =512
              X: =24
              Y: =172
        - galMgAufSuche:
            Control: Gallery@2.15.0
            Variant: Vertical
            Properties:
              AccessibleLabel: ="Suchergebnisse"
              Height: =200
              Items: |-
                =If(varMgAufOffen && Len(Trim(txtMgAufSuche.Text)) >= 3, Filter('Office365-Benutzer'.SearchUserV2({searchTerm: Trim(txtMgAufSuche.Text), top: 15, isSearchTermRequired: true}).value, !IsBlank(Mail) && AccountEnabled))
              TemplatePadding: =0
              TemplateSize: =44
              Width: =512
              X: =24
              Y: =218
            Children:
            - btnMgAufTreffer:
                Control: Classic/Button@2.2.0
                Properties:
                  Align: =Align.Left
                  BorderColor: =clrPrimaer
                  BorderThickness: =If(Lower(ThisItem.Mail) = varMgAufPerson.Email, 2, 1)
                  Color: =clrPrimaer
                  DisabledBorderColor: =clrGesperrtHell
                  DisabledColor: =clrGesperrt
                  DisabledFill: =clrGesperrtHell
                  DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
                  Fill: =If(Lower(ThisItem.Mail) = varMgAufPerson.Email, clrPrimaerHell, clrKarte)
                  Font: =Font.'Segoe UI'
                  Height: =40
                  HoverColor: =clrPrimaer
                  HoverFill: =clrPrimaerHell
                  OnSelect: |-
                    =Set(varMgAufPerson, {Name: Coalesce(ThisItem.DisplayName, ThisItem.Mail), Email: Lower(ThisItem.Mail)})
                  PaddingLeft: =12
                  PressedColor: =clrPrimaer
                  PressedFill: =clrPrimaerHell
                  RadiusBottomLeft: =6
                  RadiusBottomRight: =6
                  RadiusTopLeft: =6
                  RadiusTopRight: =6
                  Size: =13
                  Text: =Coalesce(ThisItem.DisplayName, ThisItem.Mail) & If(Coalesce(ThisItem.Department, "") = "", "", "  ·  " & ThisItem.Department)
                  Width: =Parent.TemplateWidth
                  X: =0
                  Y: =2
        - lblMgAufWahl:
            Control: Label@2.5.1
            Properties:
              Color: =clrText
              Font: =Font.'Segoe UI'
              FontWeight: =FontWeight.Semibold
              Height: =44
              Size: =13
              Text: |-
                =If(varMgAufPerson.Email = "", "Noch niemand gewählt.", "Zuständig: " & varMgAufPerson.Name & " (" & varMgAufPerson.Email & ")")
              VerticalAlign: =VerticalAlign.Top
              Width: =512
              X: =24
              Y: =426
        - btnMgAufNein:
            Control: Classic/Button@2.2.0
            Properties:
              BorderColor: =clrPrimaer
              BorderThickness: =1
              Color: =clrPrimaer
              DisabledBorderColor: =clrGesperrtHell
              DisabledColor: =clrGesperrt
              DisabledFill: =clrGesperrtHell
              DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
              Fill: =clrKarte
              Font: =Font.'Segoe UI'
              Height: =44
              HoverColor: =clrPrimaer
              HoverFill: =clrPrimaerHell
              OnSelect: =Set(varMgAufOffen, false)
              PressedColor: =clrPrimaer
              PressedFill: =clrPrimaerHell
              RadiusBottomLeft: =6
              RadiusBottomRight: =6
              RadiusTopLeft: =6
              RadiusTopRight: =6
              Size: =14
              Text: ="Abbrechen"
              Width: =160
              X: =24
              Y: =492
        - btnMgAufJa:
            Control: Classic/Button@2.2.0
            Properties:
              BorderThickness: =0
              Color: =Color.White
              DisabledBorderColor: =clrGesperrtHell
              DisabledColor: =clrGesperrt
              DisabledFill: =clrGesperrtHell
              DisplayMode: =If(varIsLoading || varMgAufPerson.Email = "", DisplayMode.Disabled, DisplayMode.Edit)
              Fill: =clrPrimaer
              Font: =Font.'Segoe UI'
              Height: =44
              HoverColor: =Color.White
              HoverFill: =ColorFade(clrPrimaer, -20%)
              OnSelect: |-
                =If(!varIsLoading && Now() >= varSperreBis && varMgID > 0 && varMgAufPerson.Email <> "",
                    Set(varSperreBis, DateAdd(Now(), 2, TimeUnit.Seconds));
                    Set(varIsLoading, true);
                    Set(varPatchFehler, false);
                    Set(varMgAufOk, false);
                    Refresh(RG_Maengel);
                    With({m: LookUp(RG_Maengel, ID = varMgID), t: Now()},
                        If(IsBlank(m.ID),
                            Set(varPatchFehler, true),
                            m.Status.Value = mgErledigt,
                            Notify("Der Mangel ist schon erledigt. Es wurde nichts gesendet.", NotificationType.Warning),
                            If(IsError(Patch(RG_Maengel, m, {ZustaendigName: varMgAufPerson.Name, ZustaendigEmail: varMgAufPerson.Email, AufgabeGesendetAm: t, AufgabeAntwort: "", Status: {Value: mgInArbeit}, Frist: If(IsBlank(m.Frist), DateAdd(Today(), 7, TimeUnit.Days), m.Frist), Verantwortlich: If(Trim(Coalesce(m.Verantwortlich, "")) = "", varMgAufPerson.Name, m.Verantwortlich)})), Set(varPatchFehler, true));
                            Refresh(RG_Maengel);
                            With({n: LookUp(RG_Maengel, ID = varMgID)},
                                If(!varPatchFehler && n.ZustaendigEmail = varMgAufPerson.Email && !IsBlank(n.AufgabeGesendetAm) && Abs(DateDiff(n.AufgabeGesendetAm, t, TimeUnit.Seconds)) <= 1, Set(varMgAufOk, true), Set(varPatchFehler, true))
                            )
                        )
                    );
                    Patch(colMg, LookUp(colMg, ID = varMgID), LookUp(RG_Maengel, ID = varMgID));
                    If(varPatchFehler, Notify("Nicht gesendet. Bitte erneut versuchen.", NotificationType.Error));
                    If(varMgAufOk, Notify("Aufgabe an " & varMgAufPerson.Name & " gesendet. Die Karte kommt in Teams in 1–2 Minuten.", NotificationType.Success); Set(varMgAufOffen, false));
                    Set(varIsLoading, false);
                    Reset(dpMgDFrist);
                    Reset(txtMgDVerantw)
                )
              PressedColor: =Color.White
              PressedFill: =ColorFade(clrPrimaer, -35%)
              RadiusBottomLeft: =6
              RadiusBottomRight: =6
              RadiusTopLeft: =6
              RadiusTopRight: =6
              Size: =14
              Text: =If(IsBlank(LookUp(colMg, ID = varMgID).AufgabeGesendetAm), "Als Aufgabe senden", "Erneut senden")
              Width: =240
              X: =296
              Y: =492
```

**Kurz erklärt:** Halbdunkler Hintergrund (sperrt die Seite), Karte mit Frage, Stand der Aufgabe, Personensuche, Auswahl und den Knöpfen. Wird zuletzt eingefügt, liegt also über allem, auch über dem Ladehinweis.

**Nachprüfen:** `galMgAufSuche.Items` beginnt mit `If(varMgAufOffen && Len(Trim(txtMgAufSuche.Text)) >= 3; Filter('Office365-Benutzer'.SearchUserV2(`; `btnMgAufJa.OnSelect` endet auf `Reset(txtMgDVerantw))`. Steht dort ein anderer Connector-Name (z. B. `Office365Users`), den Namen aus `galPfSuche.Items` übernehmen.

## Schritt 4 – Flow „RG Mangel Teams-Aufgabe“ (Josias, Power Automate)

Neuer **automatisierter Cloud-Flow**. Die Namen der Schritte genau so umbenennen (die Ausdrücke beziehen sich darauf).

1. **Auslöser** SharePoint „Wenn ein Element erstellt oder geändert wird“: Website `IMSKonzept`, Liste `RG_Maengel`. Danach … → **Einstellungen → Triggerbedingungen → Hinzufügen**:
   ```
   @and(not(empty(triggerOutputs()?['body/ZustaendigEmail'])), not(empty(triggerOutputs()?['body/AufgabeGesendetAm'])), not(equals(triggerOutputs()?['body/AufgabeGesendetAm'], triggerOutputs()?['body/AufgabeKarteAm'])))
   ```
   Damit läuft der Flow nur, wenn eine Aufgabe gesendet wurde, die noch keine Karte hat. Seine eigenen Änderungen lösen ihn nicht noch einmal aus.
2. **Variable initialisieren** `Testempfaenger` (Zeichenfolge), Wert = **Josias' Adresse** (Testmodus). Für den Echtbetrieb leeren.
3. **Element aktualisieren** (Name `Merken`): Liste `RG_Maengel`, ID = Auslöser-ID, Titel = Auslöser-Titel, `AufgabeKarteAm` = Ausdruck `triggerOutputs()?['body/AufgabeGesendetAm']`. Alle anderen Felder leer lassen (bleiben unverändert).
4. **Verfassen** (Name `KarteJSON`), Eingabe = der JSON-Text unten (die `@{…}`-Stellen sind Ausdrücke. Werden sie als Text eingefügt, beim Einfügen in die Codeansicht wechseln oder die Felder einzeln über „Ausdruck“ setzen). „Verfassen“ macht aus Anführungszeichen in Fragen und Kommentaren gültiges JSON.
5. Teams **„Adaptive Karte in einem Chat oder Kanal posten und auf eine Antwort warten“** (Name `Karte`): Posten als **Flowbot**, Posten in **Chat mit Flowbot**, Empfänger = Ausdruck `if(empty(variables('Testempfaenger')), triggerOutputs()?['body/ZustaendigEmail'], variables('Testempfaenger'))`, Nachricht = Ausdruck `string(outputs('KarteJSON'))`, Aktualisierungsnachricht = `Danke, Antwort ist angekommen.`, **Zeitlimit** (Einstellungen der Aktion) z. B. `P14D`
6. **Element abrufen** (Name `Jetzt`): Liste `RG_Maengel`, ID = Auslöser-ID.
7. **Bedingung** (Name `NochAktuell`), beide müssen gelten:
   - `body('Jetzt')?['AufgabeGesendetAm']` **ist gleich** `triggerOutputs()?['body/AufgabeGesendetAm']` (sonst wurde inzwischen neu gesendet → diese Antwort verfällt)
   - `body('Jetzt')?['Status']?['Value']` **ist ungleich** `Erledigt`
   **Wenn nein:** nichts tun.
   **Wenn ja:** zweite **Bedingung** `body('Karte')?['data']?['aktion']` **ist gleich** `erledigt`:
   - **Ja → Element aktualisieren**: ID = Auslöser-ID, Titel = Auslöser-Titel, Status Value = `Erledigt` (benutzerdefinierter Wert), `ErledigtAm` = `convertFromUtc(utcNow(), 'W. Europe Standard Time', 'yyyy-MM-dd')`, `ErledigtVon` = `body('Karte')?['responder']?['displayName']`, `ErledigtVonEmail` = `toLower(coalesce(body('Karte')?['responder']?['email'], body('Karte')?['responder']?['userPrincipalName']))`, `ErledigtKommentar` = `body('Karte')?['data']?['kommentar']`, `AufgabeAntwort` = `concat('Erledigt (', body('Karte')?['responder']?['displayName'], ', ', convertFromUtc(utcNow(), 'W. Europe Standard Time', 'dd.MM.yyyy HH:mm'), ')')`
   - **Nein → Element aktualisieren**: ID, Titel wie oben, Status Value = `Offen`, `AufgabeAntwort` = `concat('Geht nicht (', body('Karte')?['responder']?['displayName'], ', ', convertFromUtc(utcNow(), 'W. Europe Standard Time', 'dd.MM.yyyy HH:mm'), '): ', coalesce(body('Karte')?['data']?['kommentar'], '-'))`
8. Hinweise: Bleibt eine Karte unbeantwortet, endet der Lauf nach dem Zeitlimit, der Mangel bleibt „In Arbeit“ (im Builder neu senden oder von Hand erledigen). Löscht Paket 37 einen Test-Mangel mit wartender Karte, schlägt dieser Lauf beim Rückschreiben fehl (kein Schaden). Schlägt `Merken` fehl, kommt keine Karte → im Ausführungsverlauf sichtbar, erneut senden.
9. Speichern. **UNSICHER:** Die Felder `responder/displayName`, `responder/userPrincipalName` und `data/…` der Antwort stammen aus der Dokumentation, nicht aus einem Lauf hier. Beim ersten Test im Ausführungsverlauf die Ausgabe von `Karte` ansehen (T3) und die Pfade bei Bedarf anpassen. Ebenso beim ersten echten Versand prüfen, ob der Empfänger über die Mail-Adresse (`Mail`) gefunden wird.

**JSON für `KarteJSON`:**

```json
{
  "type": "AdaptiveCard",
  "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
  "version": "1.2",
  "body": [
    { "type": "TextBlock", "text": "Mangel aus dem Rundgang", "weight": "Bolder", "size": "Medium" },
    { "type": "TextBlock", "text": "@{triggerOutputs()?['body/Frage']}", "wrap": true },
    { "type": "FactSet", "facts": [
      { "title": "Ort", "value": "@{triggerOutputs()?['body/RundgangName']} › @{triggerOutputs()?['body/KategorieName']}" },
      { "title": "Wert", "value": "@{triggerOutputs()?['body/Wert']}" },
      { "title": "Kommentar", "value": "@{triggerOutputs()?['body/Kommentar']}" },
      { "title": "Maßnahme", "value": "@{triggerOutputs()?['body/Massnahme']}" },
      { "title": "Frist", "value": "@{if(empty(triggerOutputs()?['body/Frist']), '-', formatDateTime(triggerOutputs()?['body/Frist'], 'dd.MM.yyyy'))}" },
      { "title": "Fotos", "value": "@{coalesce(triggerOutputs()?['body/FotoUrls'], '-')}" }
    ] },
    { "type": "Input.Text", "id": "kommentar", "placeholder": "Kommentar (bei „Geht nicht“ bitte Grund)", "isMultiline": true }
  ],
  "actions": [
    { "type": "Action.Submit", "title": "Erledigt", "data": { "aktion": "erledigt" } },
    { "type": "Action.Submit", "title": "Geht nicht", "data": { "aktion": "gehtnicht" } }
  ]
}
```

## Test

| # | Schritt | erwartet |
|---|---|---|
| T1 | Builder → Mängel → einen **Test**-Mangel öffnen → „👥 Teams-Aufgabe ›“ | Fenster, Stand „Noch nicht als Aufgabe gesendet.“, Senden gesperrt |
| T2 | „Jos“ suchen, Josias wählen, „Als Aufgabe senden“ (Flow im Testmodus) | grüne Meldung, Status „In Arbeit“, Knopf zeigt „👥 Aufgabe gesendet“, Frist gesetzt |
| T3 | Teams öffnen (1–2 Min.) | Karte vom Flowbot mit Frage, Ort, Fotos-Link; im Flow-Verlauf: `Merken` lief, Auslöser genau **einmal** |
| T4 | Auf der Karte Kommentar „Test ok“ + „Erledigt“, im Builder „↻ Neu laden“ | Status Erledigt, Erledigt von = Josias, Kommentar „Test ok“, Fenster zeigt „Antwort: Erledigt (…)“ |
| T5 | Zweiten Test-Mangel senden, auf der Karte „Geht nicht“ mit Grund | Status wieder „Offen“, Antwort „Geht nicht (…): Grund“ |
| T6 | Dritten Test-Mangel senden, **warten bis die erste Karte in Teams da ist**, dann „Erneut senden“; nach der zweiten Karte auf der **ersten** „Erledigt“ | nichts ändert sich (veraltete Karte). Auf der **zweiten** Karte „Erledigt“ → erledigt |
| T7 | Test-Mangel senden, im Builder auf „Erledigt“ setzen, dann auf der Karte „Geht nicht“ | Status bleibt Erledigt, nichts überschrieben |
| T8 | Erledigten Mangel öffnen | „👥 …“-Knopf gesperrt |
| T9 | Testmodus: Mangel an eine andere Person senden | Karte kommt trotzdem nur bei Josias an |
| T10 | „Als Aufgabe senden“ doppelt schnell tippen | eine Meldung, ein Flow-Lauf |

## Nachprüf-Liste (nach dem Einsetzen)

- `scrMaengel` enthält als letztes Element `conMgAuf` (darin `btnMgAufSperre`, `conMgAufKarte` mit 9 Elementen, `galMgAufSuche` mit `btnMgAufTreffer`).
- `conMgDetail` enthält `btnMgDAufgabe` (X `Parent.Width - 212`, Y 200).
- Keine roten Fehler. Sonst: `RG_Maengel` aktualisieren, Connector-Name prüfen (siehe 3.1).
- Flow: Triggerbedingung eingetragen, Variable `Testempfaenger` gefüllt (Testmodus), Schrittnamen `Merken`, `KarteJSON`, `Karte`, `Jetzt`.

## Rückweg

Builder: `btnMgDAufgabe` und `conMgAuf` löschen. Flow ausschalten. Die Spalten können bleiben.

## Anhang – Vorher-Fassungen


## Nachtrag 15.12. – Karte abgelaufen (mit Josias eingesetzt)
Ohne Antwort endet `Karte` nach dem Zeitlimit (P14D) mit Timeout; `Jetzt`/`NochAktuell` werden übersprungen. Neu am Ende des Flows:
- `JetztAbgelaufen` (Get item, `RG_Maengel`, Id = `triggerOutputs()?['body/ID']`), **Run after: NochAktuell = Is skipped**.
- `Abgelaufen` (Update item): Id/Title aus dem Auslöser, AufgabeAntwort = `concat('Keine Antwort – Karte abgelaufen (', convertFromUtc(utcNow(), 'W. Europe Standard Time', 'dd.MM.yyyy'), ')')`, Verlauf = `concat(coalesce(body('JetztAbgelaufen')?['Verlauf'], ''), decodeUriComponent('%0A'), convertFromUtc(utcNow(), 'W. Europe Standard Time', 'dd.MM.yyyy HH:mm'), ' · Flow · Teams-Karte ohne Antwort abgelaufen (an ', triggerOutputs()?['body/ZustaendigName'], ')')`.
- Status bleibt „In Arbeit“; Mangel erscheint über die Frist (+7 Tage) unter „überfällig“. Test mit Timeout PT5M, danach wieder P14D.
