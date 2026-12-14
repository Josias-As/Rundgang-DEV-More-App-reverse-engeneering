# Paket 37 – Testläufe heute zurücksetzen (Startseite DEV)

Stand 14.12.2026. Erzeugt mit `werkzeuge/abschluss.py` und `werkzeuge/doc_abschluss.py` direkt aus den Exporten vom 14.12. (DEV 08:21, Builder 08:17). Alle Vorher-Fassungen sind zeichengleich mit diesen Exporten bzw. mit dem Stand nach Paket 36. Auftrag: `arbeit/2026-12-14_Abschlussplan/AUFTRAG_PAKETE_36-41.md`.

## Kurzfassung

- Neuer Knopf **„🧪 Testläufe heute zurücksetzen“** oben rechts auf der Startseite (Zeile „Tag“), **nur für Admins** (`varIstAdmin`, Liste `cfgAdmins`).
- Antippen liest frisch: alle Läufe von **heute** (`TagText`), deren Kategorien, Mängel, Unterschriften und den Tagesabschluss. Ein Fenster zeigt die Zahlen je Liste und die Läufe.
- **Abbruch**, sobald ein Lauf, eine Kategorie, ein Mangel oder ein Tagesabschluss **nicht** `TestDatensatz = true` ist: Das Fenster nennt die Läufe, der Knopf „In den Papierkorb“ ist gesperrt.
- „In den Papierkorb“ liest noch einmal frisch und löscht nur, wenn sich nichts geändert hat (gleiche Zahlen und gleiche Lauf-IDs). Reihenfolge wie im Konsolen-Skript: Unterschriften, Mängel, Tagesabschluss, Kategorien, Läufe. Gelöscht wird nur, wenn alle IDs (Läufe, Kategorien, Mängel, Unterschriften, Tagesabschluss) gleich geblieben sind, und genau diese.
- Danach Nachlese: Bleibt eine der gelöschten IDs übrig (z. B. fehlendes Löschrecht), kommt eine rote Meldung und das Fenster bleibt offen. Die Startseite lädt den Tag neu (`btnStartTagLaden`).
- **Nicht** gelöscht werden Fotos und PDFs in den Bibliotheken (wie im Konsolen-Skript).
- Gilt nur für **heute** (`Today()`), nicht für den oben gewählten Tag. Reste ohne Lauf (Kategorien/Tagesabschluss) werden mit erfasst. Der Knopf ist ausgeblendet, solange ein Fenster der Startseite offen ist (Prüferwahl, Auslassen, Tag abschließen).
- `Remove` legt SharePoint-Elemente in den Papierkorb (**UNSICHER, Test T6 belegt es**). Das Löschrecht des Gerätekontos ist noch offen (T11 aus Paket 31) → Test T7.
- Umfang: Rundgang DEV 0 Properties, neu `btnStartTestReset`, `conTr`, `btnTrSperre`, `conTrKarte`, `lblTrTitel`, `lblTrText`, `btnTrNein`, `btnTrJa`, Builder 0 Properties. Generator 0 Fehler. Mutationstest 10/10 (`werkzeuge/mutation_abschluss.py`). Unabhängig geprüft (`arbeit/2026-12-14_Abschlussplan/pruefung_unabhaengig_37_41.md`, Befunde eingearbeitet) → **zum Einfügen freigegeben**. **Nicht in Studio getestet.**

## Schritt 1 – SharePoint und Daten (zuerst)

Keine neue Spalte. **Rechte prüfen:** Das Konto, mit dem das Tablet angemeldet ist, braucht in `RG_Durchfuehrungen`, `RG_KategorieErgebnisse`, `RG_Maengel`, `RG_Unterschriften` und `RG_Tage` mindestens **Mitwirken** (enthält Löschen). Der Knopf erscheint aber nur, wenn dieses Konto in `cfgAdmins` steht.

## Schritt 2 – Rundgang DEV: Knopf auf der Startseite

### 2.1 · neues Steuerelement `btnStartTestReset`

**Wo hin:** in der Strukturansicht **`scrStart`** markieren → Strg+V.

```yaml
- btnStartTestReset:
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
      Height: =36
      HoverColor: =clrPrimaer
      HoverFill: =clrPrimaerHell
      OnSelect: |-
        =If(!varIsLoading && varIstAdmin && Now() >= varSperreBis,
            Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));
            Set(varIsLoading, true);
            Set(varTrTag, Text(Today(), "yyyy-mm-dd"));
            Concurrent(Refresh(RG_Durchfuehrungen), Refresh(RG_KategorieErgebnisse), Refresh(RG_Maengel), Refresh(RG_Unterschriften), Refresh(RG_Tage));
            Concurrent(
                ClearCollect(colTrDurch, ShowColumns(Filter(RG_Durchfuehrungen, TagText = varTrTag), ID, RundgangName, Status, TestDatensatz)),
                ClearCollect(colTrErg, ShowColumns(Filter(RG_KategorieErgebnisse, TagText = varTrTag), ID, TestDatensatz)),
                ClearCollect(colTrTage, ShowColumns(Filter(RG_Tage, TagText = varTrTag), ID, TestDatensatz)),
                ClearCollect(colTrMg, ShowColumns(Filter(RG_Maengel, DurchfuehrungID = -1), ID, TestDatensatz)),
                ClearCollect(colTrUs, ShowColumns(Filter(RG_Unterschriften, DurchfuehrungID = -1), ID))
            );
            ForAll(colTrDurch As d,
                Collect(colTrMg, ShowColumns(Filter(RG_Maengel, DurchfuehrungID = d.ID), ID, TestDatensatz));
                Collect(colTrUs, ShowColumns(Filter(RG_Unterschriften, DurchfuehrungID = d.ID), ID))
            );
            Set(varTrSig, CountRows(colTrDurch) & "/" & CountRows(colTrErg) & "/" & CountRows(colTrMg) & "/" & CountRows(colTrUs) & "/" & CountRows(colTrTage) & "/" & Concat(colTrDurch, ID, ",") & "/" & Concat(colTrErg, ID, ",") & "/" & Concat(colTrMg, ID, ",") & "/" & Concat(colTrUs, ID, ",") & "/" & Concat(colTrTage, ID, ","));
            Set(varIsLoading, false);
            Set(varTrOffen, true)
        )
      PressedColor: =clrPrimaer
      PressedFill: =clrPrimaerHell
      RadiusBottomLeft: =8
      RadiusBottomRight: =8
      RadiusTopLeft: =8
      RadiusTopRight: =8
      Size: =12
      Text: ="🧪 Testläufe heute zurücksetzen"
      Visible: =varIstAdmin && !varTagOffen && !varAuslassOffen && !conPwWahl.Visible
      Width: =320
      X: =Parent.Width - 344
      Y: =104
```

**Kurz erklärt:** Sichtbar nur für Admins. Liest die heutigen Daten frisch und öffnet das Fenster. Er liegt rechts neben „Tag“ über der Tagesauswahl.

**Nachprüfen:** `Visible` = `varIstAdmin`; `OnSelect` endet auf `Set(varTrOffen; true))`.

## Schritt 3 – Rundgang DEV: Bestätigungsfenster

### 3.1 · neues Steuerelement `conTr`

**Wo hin:** in der Strukturansicht **`scrStart`** markieren → Strg+V.

```yaml
- conTr:
    Control: GroupContainer@1.5.0
    Variant: ManualLayout
    Properties:
      Fill: =RGBA(0, 0, 0, 0.45)
      Height: =Parent.Height
      Visible: =varTrOffen
      Width: =Parent.Width
    Children:
    - btnTrSperre:
        Control: Classic/Button@2.2.0
        Properties:
          BorderThickness: =0
          Fill: =RGBA(0, 0, 0, 0)
          Height: =Parent.Height
          HoverFill: =RGBA(0, 0, 0, 0)
          PressedFill: =RGBA(0, 0, 0, 0)
          Text: =""
          Width: =Parent.Width
    - conTrKarte:
        Control: GroupContainer@1.5.0
        Variant: ManualLayout
        Properties:
          Fill: =clrKarte
          Height: =520
          RadiusBottomLeft: =16
          RadiusBottomRight: =16
          RadiusTopLeft: =16
          RadiusTopRight: =16
          Width: =Parent.Width - 96
          X: =48
          Y: =(Parent.Height - Self.Height) / 2
        Children:
        - lblTrTitel:
            Control: Label@2.5.1
            Properties:
              Color: =clrPrimaer
              Font: =Font.'Segoe UI'
              FontWeight: =FontWeight.Semibold
              Height: =40
              Size: =19
              Text: ="Testläufe heute zurücksetzen"
              Width: =Parent.Width - 40
              X: =20
              Y: =14
        - lblTrText:
            Control: Label@2.5.1
            Properties:
              Color: =clrTextGrau
              Font: =Font.'Segoe UI'
              Height: =Parent.Height - 158
              Overflow: =Overflow.Scroll
              Size: =14
              Text: |-
                =If((IsEmpty(colTrDurch) && IsEmpty(colTrErg) && IsEmpty(colTrTage)),
                    "Für heute (" & Text(Today(), "dd.mm.yyyy") & ") gibt es keine Testdaten. Nichts zu tun.",
                    (CountRows(Filter(colTrDurch, !Coalesce(TestDatensatz, false))) + CountRows(Filter(colTrErg, !Coalesce(TestDatensatz, false))) + CountRows(Filter(colTrMg, !Coalesce(TestDatensatz, false))) + CountRows(Filter(colTrTage, !Coalesce(TestDatensatz, false)))) > 0,
                    "Abbruch – heute gibt es Daten, die keine Testdaten sind. Es wird nichts gelöscht." & Char(10) & Char(10) & Concat(Filter(colTrDurch, !Coalesce(TestDatensatz, false)), "• " & RundgangName & " (" & Status & ")", Char(10)),
                    "Heute (" & Text(Today(), "dd.mm.yyyy") & "): " & CountRows(colTrDurch) & " Läufe, " & CountRows(colTrErg) & " Kategorien, " & CountRows(colTrMg) & " Mängel, " & CountRows(colTrUs) & " Unterschriften, " & CountRows(colTrTage) & " Tagesabschluss." & Char(10) & "Alles in den SharePoint-Papierkorb legen? Fotos und PDFs in den Bibliotheken bleiben." & Char(10) & Char(10) & Concat(colTrDurch, "• " & RundgangName & " (" & Status & ")", Char(10))
                )
              VerticalAlign: =VerticalAlign.Top
              Width: =Parent.Width - 40
              X: =20
              Y: =58
        - btnTrNein:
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
              Height: =56
              HoverColor: =clrPrimaer
              HoverFill: =clrPrimaerHell
              OnSelect: =Set(varTrOffen, false)
              PressedColor: =clrPrimaer
              PressedFill: =clrPrimaerHell
              RadiusBottomLeft: =8
              RadiusBottomRight: =8
              RadiusTopLeft: =8
              RadiusTopRight: =8
              Text: ="Abbrechen"
              Width: =180
              X: =20
              Y: =Parent.Height - 80
        - btnTrJa:
            Control: Classic/Button@2.2.0
            Properties:
              BorderThickness: =0
              Color: =Color.White
              DisabledBorderColor: =clrGesperrtHell
              DisabledColor: =clrGesperrt
              DisabledFill: =clrGesperrtHell
              DisplayMode: =If(varIsLoading || (IsEmpty(colTrDurch) && IsEmpty(colTrErg) && IsEmpty(colTrTage)) || (CountRows(Filter(colTrDurch, !Coalesce(TestDatensatz, false))) + CountRows(Filter(colTrErg, !Coalesce(TestDatensatz, false))) + CountRows(Filter(colTrMg, !Coalesce(TestDatensatz, false))) + CountRows(Filter(colTrTage, !Coalesce(TestDatensatz, false)))) > 0, DisplayMode.Disabled, DisplayMode.Edit)
              Fill: =clrPrimaer
              Font: =Font.'Segoe UI'
              Height: =56
              HoverColor: =Color.White
              HoverFill: =ColorFade(clrPrimaer, -20%)
              OnSelect: |-
                =If(!varIsLoading && Now() >= varSperreBis && varIstAdmin,
                    Set(varSperreBis, DateAdd(Now(), 2, TimeUnit.Seconds));
                    Set(varIsLoading, true);
                    Set(varTrSigAlt, varTrSig);
                    Set(varTrTag, Text(Today(), "yyyy-mm-dd"));
                    Concurrent(Refresh(RG_Durchfuehrungen), Refresh(RG_KategorieErgebnisse), Refresh(RG_Maengel), Refresh(RG_Unterschriften), Refresh(RG_Tage));
                    Concurrent(
                        ClearCollect(colTrDurch, ShowColumns(Filter(RG_Durchfuehrungen, TagText = varTrTag), ID, RundgangName, Status, TestDatensatz)),
                        ClearCollect(colTrErg, ShowColumns(Filter(RG_KategorieErgebnisse, TagText = varTrTag), ID, TestDatensatz)),
                        ClearCollect(colTrTage, ShowColumns(Filter(RG_Tage, TagText = varTrTag), ID, TestDatensatz)),
                        ClearCollect(colTrMg, ShowColumns(Filter(RG_Maengel, DurchfuehrungID = -1), ID, TestDatensatz)),
                        ClearCollect(colTrUs, ShowColumns(Filter(RG_Unterschriften, DurchfuehrungID = -1), ID))
                    );
                    ForAll(colTrDurch As d,
                        Collect(colTrMg, ShowColumns(Filter(RG_Maengel, DurchfuehrungID = d.ID), ID, TestDatensatz));
                        Collect(colTrUs, ShowColumns(Filter(RG_Unterschriften, DurchfuehrungID = d.ID), ID))
                    );
                    Set(varTrSig, CountRows(colTrDurch) & "/" & CountRows(colTrErg) & "/" & CountRows(colTrMg) & "/" & CountRows(colTrUs) & "/" & CountRows(colTrTage) & "/" & Concat(colTrDurch, ID, ",") & "/" & Concat(colTrErg, ID, ",") & "/" & Concat(colTrMg, ID, ",") & "/" & Concat(colTrUs, ID, ",") & "/" & Concat(colTrTage, ID, ","));
                    If((IsEmpty(colTrDurch) && IsEmpty(colTrErg) && IsEmpty(colTrTage)) || (CountRows(Filter(colTrDurch, !Coalesce(TestDatensatz, false))) + CountRows(Filter(colTrErg, !Coalesce(TestDatensatz, false))) + CountRows(Filter(colTrMg, !Coalesce(TestDatensatz, false))) + CountRows(Filter(colTrTage, !Coalesce(TestDatensatz, false)))) > 0 || varTrSig <> varTrSigAlt,
                        Notify("Der Stand hat sich geändert – nichts gelöscht. Bitte die Zahlen prüfen und erneut bestätigen.", NotificationType.Warning),
                        ForAll(colTrUs As u, Remove(RG_Unterschriften, LookUp(RG_Unterschriften, ID = u.ID)));
                        ForAll(colTrMg As m, Remove(RG_Maengel, LookUp(RG_Maengel, ID = m.ID)));
                        ForAll(colTrTage As t, Remove(RG_Tage, LookUp(RG_Tage, ID = t.ID)));
                        ForAll(colTrErg As e, Remove(RG_KategorieErgebnisse, LookUp(RG_KategorieErgebnisse, ID = e.ID)));
                        ForAll(colTrDurch As d, Remove(RG_Durchfuehrungen, LookUp(RG_Durchfuehrungen, ID = d.ID)));
                        Concurrent(Refresh(RG_Durchfuehrungen), Refresh(RG_KategorieErgebnisse), Refresh(RG_Maengel), Refresh(RG_Unterschriften), Refresh(RG_Tage));
                        Set(varTrRest,
                            !IsEmpty(Filter(ForAll(colTrDurch As d, {w: !IsBlank(LookUp(RG_Durchfuehrungen, ID = d.ID).ID)}), w)) ||
                            !IsEmpty(Filter(ForAll(colTrErg As e, {w: !IsBlank(LookUp(RG_KategorieErgebnisse, ID = e.ID).ID)}), w)) ||
                            !IsEmpty(Filter(ForAll(colTrTage As t, {w: !IsBlank(LookUp(RG_Tage, ID = t.ID).ID)}), w)) ||
                            !IsEmpty(Filter(ForAll(colTrMg As m, {w: !IsBlank(LookUp(RG_Maengel, ID = m.ID).ID)}), w)) ||
                            !IsEmpty(Filter(ForAll(colTrUs As u, {w: !IsBlank(LookUp(RG_Unterschriften, ID = u.ID).ID)}), w))
                        );
                        If(varTrRest,
                            Notify("Nicht alles gelöscht. Löschrecht des Kontos prüfen oder später erneut versuchen.", NotificationType.Error),
                            Notify("Fertig – " & CountRows(colTrDurch) & " Testläufe und ihre Daten im Papierkorb.", NotificationType.Success);
                            Set(varTrOffen, false)
                        )
                    );
                    Set(varIsLoading, false);
                    Select(btnStartTagLaden)
                )
              PressedColor: =Color.White
              PressedFill: =ColorFade(clrPrimaer, -35%)
              RadiusBottomLeft: =8
              RadiusBottomRight: =8
              RadiusTopLeft: =8
              RadiusTopRight: =8
              Text: ="In den Papierkorb"
              Width: =280
              X: =Parent.Width - 300
              Y: =Parent.Height - 80
```

**Kurz erklärt:** Abgedunkelter Hintergrund (sperrt die Startseite) und Karte mit Titel, Zahlen, „Abbrechen“ und „In den Papierkorb“. Liegt über allem, weil es zuletzt eingefügt wird.

**Nachprüfen:** `conTr.Visible` = `varTrOffen`; `btnTrJa.OnSelect` endet auf `Select(btnStartTagLaden))`; `lblTrText.Overflow` = `Overflow.Scroll`.

## Test

| # | Schritt | erwartet |
|---|---|---|
| T1 | Mit einem Konto, das **nicht** in `cfgAdmins` steht, Startseite öffnen | kein Knopf „Testläufe heute zurücksetzen“ |
| T2 | Admin, heute kein Lauf → Knopf | Fenster: „gibt es keinen Lauf. Nichts zu tun.“, „In den Papierkorb“ gesperrt |
| T3 | An einem Tag, an dem **nur Testrundgänge** fällig sind (z. B. Haustechnik als Testrundgang): zwei Testrundgänge durchgehen, einen mit n.i.O., „Tag abschließen“ mit Unterschrift, dann Knopf | Fenster zeigt 2 Läufe, Kategorien, Mängel, Unterschrift(en), 1 Tagesabschluss, Liste der Läufe |
| T4 | „Abbrechen“ | Fenster zu, nichts gelöscht |
| T5 | erneut Knopf → „In den Papierkorb“ | grüne Meldung „Fertig – 2 Testläufe im Papierkorb“, Startseite zeigt beide Rundgänge wieder als offen |
| T6 | SharePoint → Website-Papierkorb | die Elemente aus T5 liegen dort; eins **wiederherstellen** klappt (danach wieder löschen) |
| T7 | T3+T5 mit dem **Gerätekonto** des Tablets (dafür in `cfgAdmins` eintragen) | wie T5. Fehlt das Löschrecht: rote Meldung „Nicht alles gelöscht …“, Fenster bleibt offen |
| T8 | Einen **echten** Rundgang (kein Testrundgang) heute starten, Knopf | Fenster „Abbruch – … keine Testdaten …“ mit dem Namen, Papierkorb-Knopf gesperrt |
| T9 | Fenster offen lassen, auf einem zweiten Gerät einen weiteren Testlauf starten, dann „In den Papierkorb“ | gelbe Meldung „Der Stand hat sich geändert – nichts gelöscht“, Zahlen im Fenster jetzt neu; zweites Tippen löscht |
| T10 | „In den Papierkorb“ zweimal schnell tippen | nur ein Löschlauf (Sperre), keine Fehlermeldung |

## Nachprüf-Liste (nach dem Einsetzen)

- In `scrStart` gibt es oben **`btnStartTestReset`** und als letztes Element **`conTr`** mit `btnTrSperre`, `conTrKarte` (darin `lblTrTitel`, `lblTrText`, `btnTrNein`, `btnTrJa`).
- Formelleiste zeigt `;` (deutsch). Keine roten Fehler in den beiden `OnSelect`.
- `btnTrJa.DisplayMode` enthält `IsEmpty(colTrDurch)` und `> 0`.
- App-Prüfung: höchstens Delegationshinweise zu `ForAll`/`LookUp` (klein, unkritisch).

## Rückweg

`btnStartTestReset` und `conTr` löschen. Sonst wurde nichts geändert.

## Anhang – Vorher-Fassungen

