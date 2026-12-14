# Paket 42 – Mangel-Verlauf (Builder + Flow)

Wunsch Josias 14.12.: „Es muss nachvollziehbar sein, wer wann was erledigt hat und wie.“ Gebaut vom Einsetz-Chat.

- SP `RG_Maengel`: neue Spalte `Verlauf` (Mehrere Textzeilen, Nur-Text, ohne Anfügen).
- Jede Änderung hängt eine Zeile an: `dd.mm.yyyy hh:mm · Name · Aktion` (Builder: ✓ in Liste, Status-Knöpfe, Speichern mit geänderten Feldern, Sammel-Erledigung, Teams-Aufgabe gesendet; Flow: in Teams erledigt / geht nicht mit Kommentar).
- Anzeige: Link „🕘 Verlauf ›“ in der Detailansicht → Fenster `conMgVerlauf` mit Feststellung (aus FestgestelltAm/-Von), allen Verlaufszeilen und „Stand jetzt“. Alte Mängel ohne Verlauf zeigen Erledigt-Daten aus ErledigtAm/-Von.
- Vorher-Fassungen: Builder-Export 14.12. 08:17 (btnMgHaken, btnMgDStatus, btnMgWahlAlle, btnMgDSpeichern) und Paket 41 (btnMgAufJa). Geprüft: Ersetzungen je genau einmal, Klammern ausgeglichen, YAML geladen. **Nicht in Studio getestet.**

## btnMgHaken.OnSelect (deutsch)

```
If(!varIsLoading && Now() >= varSperreBis;
    If(varFrage <> "mg" & ThisItem.ID;
        Set(varFrage; "mg" & ThisItem.ID);;
        Set(varSperreBis; DateAdd(Now(); 1; TimeUnit.Seconds));
        Set(varFrage; "");;
        Set(varIsLoading; true);;
        Set(varPatchFehler; false);;
        Refresh(RG_Maengel);;
        With({m: LookUp(RG_Maengel; ID = ThisItem.ID); z: mgErledigt};
            If(IsBlank(m.ID);
                Set(varPatchFehler; true);
                z = mgErledigt;
                If(IsError(Patch(RG_Maengel; m; {Status: {Value: z}; ErledigtAm: Today(); ErledigtVon: User().FullName; ErledigtVonEmail: Lower(User().Email); Verlauf: Coalesce(m.Verlauf; "") & Char(10) & Text(Now(); "dd.mm.yyyy hh:mm") & " · " & User().FullName & " · " & "erledigt (✓ in der Liste)"})); Set(varPatchFehler; true));
                If(IsError(Patch(RG_Maengel; m; {Status: {Value: z}; ErledigtAm: Blank(); ErledigtVon: ""; ErledigtVonEmail: ""; Frist: If(z = mgInArbeit && IsBlank(m.Frist); DateAdd(Today(); 7; TimeUnit.Days); m.Frist); Verlauf: Coalesce(m.Verlauf; "") & Char(10) & Text(Now(); "dd.mm.yyyy hh:mm") & " · " & User().FullName & " · " & "Status: " & Switch(z; mgOffen; "offen"; mgInArbeit; "in Arbeit"; z)})); Set(varPatchFehler; true))
            );;
            If(LookUp(RG_Maengel; ID = ThisItem.ID).Status.Value <> z; Set(varPatchFehler; true));;
            Patch(colMg; LookUp(colMg; ID = ThisItem.ID); LookUp(RG_Maengel; ID = ThisItem.ID));;
        );;
        If(varPatchFehler; Notify("Nicht gespeichert. Bitte „↻ Neu laden“ und erneut versuchen."; NotificationType.Error));;
        Set(varIsLoading; false);;
        If(!varPatchFehler; Notify("Mangel erledigt."; NotificationType.Success))
    )
)
```

## btnMgDStatus.OnSelect (deutsch)

```
If(!varIsLoading && Now() >= varSperreBis && ThisItem.W <> LookUp(colMg; ID = varMgID).Status.Value;
    Set(varSperreBis; DateAdd(Now(); 1; TimeUnit.Seconds));;
    Set(varIsLoading; true);;
    Set(varPatchFehler; false);;
    Refresh(RG_Maengel);;
    With({m: LookUp(RG_Maengel; ID = varMgID); z: ThisItem.W};
        If(IsBlank(m.ID);
            Set(varPatchFehler; true);
            z = mgErledigt;
            If(IsError(Patch(RG_Maengel; m; {Status: {Value: z}; ErledigtAm: Today(); ErledigtVon: User().FullName; ErledigtVonEmail: Lower(User().Email); Verlauf: Coalesce(m.Verlauf; "") & Char(10) & Text(Now(); "dd.mm.yyyy hh:mm") & " · " & User().FullName & " · " & "Status: erledigt"})); Set(varPatchFehler; true));
            If(IsError(Patch(RG_Maengel; m; {Status: {Value: z}; ErledigtAm: Blank(); ErledigtVon: ""; ErledigtVonEmail: ""; Frist: If(z = mgInArbeit && IsBlank(m.Frist); DateAdd(Today(); 7; TimeUnit.Days); m.Frist); Verlauf: Coalesce(m.Verlauf; "") & Char(10) & Text(Now(); "dd.mm.yyyy hh:mm") & " · " & User().FullName & " · " & "Status: " & Switch(z; mgOffen; "offen"; mgInArbeit; "in Arbeit"; z)})); Set(varPatchFehler; true))
        );;
        If(LookUp(RG_Maengel; ID = varMgID).Status.Value <> z; Set(varPatchFehler; true));;
        Patch(colMg; LookUp(colMg; ID = varMgID); LookUp(RG_Maengel; ID = varMgID));;
    );;
    If(varPatchFehler; Notify("Nicht gespeichert. Bitte „↻ Neu laden“ und erneut versuchen."; NotificationType.Error));;
    Set(varIsLoading; false);;
    Reset(dpMgDFrist)
)
```

## btnMgWahlAlle.OnSelect (deutsch)

```
If(!varIsLoading && Now() >= varSperreBis;
    If(varFrage <> "mgalle";
        Set(varFrage; "mgalle");;
        Set(varSperreBis; DateAdd(Now(); 1; TimeUnit.Seconds));
        Set(varFrage; "");;
        Set(varIsLoading; true);;
        Clear(colMgFehler);;
        Refresh(RG_Maengel);;
        ForAll(colMgWahl As w;
            With({m: LookUp(RG_Maengel; ID = w.ID)};
                If(IsBlank(m.ID);
                    Collect(colMgFehler; {ID: w.ID});
                    m.Status.Value <> mgErledigt;
                    If(IsError(Patch(RG_Maengel; m; {Status: {Value: mgErledigt}; ErledigtAm: Today(); ErledigtVon: User().FullName; ErledigtVonEmail: Lower(User().Email); Verlauf: Coalesce(m.Verlauf; "") & Char(10) & Text(Now(); "dd.mm.yyyy hh:mm") & " · " & User().FullName & " · " & "erledigt (mehrere ausgewählt)"})); Collect(colMgFehler; {ID: w.ID}))
                )
            )
        );;
        Refresh(RG_Maengel);;
        ForAll(colMgWahl As w; If(LookUp(RG_Maengel; ID = w.ID).Status.Value <> mgErledigt && IsBlank(LookUp(colMgFehler; ID = w.ID).ID); Collect(colMgFehler; {ID: w.ID})));;
        ClearCollect(colMg; Sort(Filter(RG_Maengel; FestgestelltAm >= varMgVon && FestgestelltAm < varMgBis); FestgestelltAm; SortOrder.Descending));;
        If(IsEmpty(colMgFehler);
            Notify(CountRows(colMgWahl) & " Mängel erledigt."; NotificationType.Success);;
            Clear(colMgWahl);
            Notify(CountRows(colMgFehler) & " von " & CountRows(colMgWahl) & " Mängeln konnten nicht gespeichert werden. Sie bleiben ausgewählt."; NotificationType.Error);;
            ClearCollect(colMgWahl; colMgFehler)
        );;
        Set(varIsLoading; false)
    )
)
```

## btnMgDSpeichern.OnSelect (deutsch)

```
If(!varIsLoading && Now() >= varSperreBis && varMgID > 0;
    Set(varSperreBis; DateAdd(Now(); 1; TimeUnit.Seconds));;
    Set(varIsLoading; true);;
    Set(varPatchFehler; false);;
    Refresh(RG_Maengel);;
    With({m: LookUp(RG_Maengel; ID = varMgID)};
        If(IsBlank(m.ID);
            Set(varPatchFehler; true);
            With({dd: If(Trim(txtMgDMassnahme.Text) <> Coalesce(m.Massnahme; ""); "Maßnahme: " & Trim(txtMgDMassnahme.Text) & "; "; "") & If(Trim(txtMgDVerantw.Text) <> Coalesce(m.Verantwortlich; ""); "Verantwortlich: " & Trim(txtMgDVerantw.Text) & "; "; "") & If(Text(dpMgDFrist.SelectedDate; "dd.mm.yyyy") <> Text(m.Frist; "dd.mm.yyyy"); "Frist: " & If(IsBlank(dpMgDFrist.SelectedDate); "keine"; Text(dpMgDFrist.SelectedDate; "dd.mm.yyyy")) & "; "; "") & If(Trim(txtMgDErlKom.Text) <> Coalesce(m.ErledigtKommentar; ""); "Kommentar: " & Trim(txtMgDErlKom.Text) & "; "; "")};
                                    If(IsError(Patch(RG_Maengel; m; {Massnahme: Trim(txtMgDMassnahme.Text); Verantwortlich: Trim(txtMgDVerantw.Text); Frist: dpMgDFrist.SelectedDate; ErledigtKommentar: Trim(txtMgDErlKom.Text); Verlauf: If(dd = ""; Coalesce(m.Verlauf; ""); Coalesce(m.Verlauf; "") & Char(10) & Text(Now(); "dd.mm.yyyy hh:mm") & " · " & User().FullName & " · " & Left(dd; Len(dd) - 2))})); Set(varPatchFehler; true))
                                )
        )
    );;
    Patch(colMg; LookUp(colMg; ID = varMgID); LookUp(RG_Maengel; ID = varMgID));;
    If(varPatchFehler; Notify("Nicht gespeichert. Bitte erneut versuchen."; NotificationType.Error); Notify("Gespeichert."; NotificationType.Success));;
    Set(varIsLoading; false)
)
```

## btnMgAufJa.OnSelect (deutsch)

```
If(!varIsLoading && Now() >= varSperreBis && varMgID > 0 && varMgAufPerson.Email <> "";
    Set(varSperreBis; DateAdd(Now(); 2; TimeUnit.Seconds));;
    Set(varIsLoading; true);;
    Set(varPatchFehler; false);;
    Set(varMgAufOk; false);;
    Refresh(RG_Maengel);;
    With({m: LookUp(RG_Maengel; ID = varMgID); t: Now()};
        If(IsBlank(m.ID);
            Set(varPatchFehler; true);
            m.Status.Value = mgErledigt;
            Notify("Der Mangel ist schon erledigt. Es wurde nichts gesendet."; NotificationType.Warning);
            If(IsError(Patch(RG_Maengel; m; {ZustaendigName: varMgAufPerson.Name; ZustaendigEmail: varMgAufPerson.Email; AufgabeGesendetAm: t; AufgabeAntwort: ""; Status: {Value: mgInArbeit}; Frist: If(IsBlank(m.Frist); DateAdd(Today(); 7; TimeUnit.Days); m.Frist); Verantwortlich: If(Trim(Coalesce(m.Verantwortlich; "")) = ""; varMgAufPerson.Name; m.Verantwortlich); Verlauf: Coalesce(m.Verlauf; "") & Char(10) & Text(Now(); "dd.mm.yyyy hh:mm") & " · " & User().FullName & " · " & "Teams-Aufgabe gesendet an " & varMgAufPerson.Name})); Set(varPatchFehler; true));;
            Refresh(RG_Maengel);;
            With({n: LookUp(RG_Maengel; ID = varMgID)};
                If(!varPatchFehler && n.ZustaendigEmail = varMgAufPerson.Email && !IsBlank(n.AufgabeGesendetAm) && Abs(DateDiff(n.AufgabeGesendetAm; t; TimeUnit.Seconds)) <= 1; Set(varMgAufOk; true); Set(varPatchFehler; true))
            )
        )
    );;
    Patch(colMg; LookUp(colMg; ID = varMgID); LookUp(RG_Maengel; ID = varMgID));;
    If(varPatchFehler; Notify("Nicht gesendet. Bitte erneut versuchen."; NotificationType.Error));;
    If(varMgAufOk; Notify("Aufgabe an " & varMgAufPerson.Name & " gesendet. Die Karte kommt in Teams in 1–2 Minuten."; NotificationType.Success);; Set(varMgAufOffen; false));;
    Set(varIsLoading; false);;
    Reset(dpMgDFrist);;
    Reset(txtMgDVerantw)
)
```

## btnMgDVerlauf (YAML, in conMgDetail)

```yaml
- btnMgDVerlauf:
    Control: Classic/Button@2.2.0
    Properties:
      BorderColor: =clrPrimaer
      BorderThickness: =0
      Color: =clrPrimaer
      DisabledBorderColor: =clrGesperrtHell
      DisabledColor: =clrGesperrt
      DisabledFill: =clrGesperrtHell
      DisplayMode: =If(varIsLoading || varMgID = 0, DisplayMode.Disabled, DisplayMode.Edit)
      Fill: =RGBA(0, 0, 0, 0)
      Font: =Font.'Segoe UI'
      Height: =24
      HoverColor: =clrPrimaer
      HoverFill: =clrPrimaerHell
      OnSelect: =Set(varMgVerlaufOffen, true)
      PressedColor: =clrPrimaer
      PressedFill: =clrPrimaerHell
      RadiusBottomLeft: =6
      RadiusBottomRight: =6
      RadiusTopLeft: =6
      RadiusTopRight: =6
      Size: =12
      Text: ="🕘 Verlauf ›"
      Width: =116
      X: =Parent.Width - 132
      Y: =78
```

## conMgVerlauf (YAML, in scrMaengel, ganz oben)

```yaml
- conMgVerlauf:
    Control: GroupContainer@1.5.0
    Variant: ManualLayout
    Properties:
      Fill: =RGBA(0, 0, 0, 0.45)
      Height: =Parent.Height
      Visible: =varMgVerlaufOffen
      Width: =Parent.Width
    Children:
      - btnMgVlSperre:
          Control: Classic/Button@2.2.0
          Properties:
            BorderThickness: =0
            Fill: =RGBA(0, 0, 0, 0)
            Height: =Parent.Height
            HoverFill: =RGBA(0, 0, 0, 0)
            OnSelect: =Set(varMgVerlaufOffen, false)
            PressedFill: =RGBA(0, 0, 0, 0)
            Text: =""
            Width: =Parent.Width
      - conMgVlKarte:
          Control: GroupContainer@1.5.0
          Variant: ManualLayout
          Properties:
            Fill: =clrKarte
            Height: =Min(640, Parent.Height - 64)
            RadiusBottomLeft: =16
            RadiusBottomRight: =16
            RadiusTopLeft: =16
            RadiusTopRight: =16
            Width: =Min(880, Parent.Width - 64)
            X: =(Parent.Width - Self.Width) / 2
            Y: =(Parent.Height - Self.Height) / 2
          Children:
            - lblMgVlTitel:
                Control: Label@2.5.1
                Properties:
                  Color: =clrText
                  Font: =Font.'Segoe UI'
                  FontWeight: =FontWeight.Semibold
                  Height: =36
                  Size: =20
                  Text: ="🕘  Verlauf des Mangels"
                  Width: =Parent.Width - 48
                  X: =24
                  Y: =16
            - lblMgVlFrage:
                Control: Label@2.5.1
                Properties:
                  Color: =clrTextGrau
                  Font: =Font.'Segoe UI'
                  Height: =44
                  Overflow: =Overflow.Scroll
                  Size: =13
                  Text: |-
                    =With({m: LookUp(colMg, ID = varMgID)}, m.Frage & "  ·  " & Coalesce(m.RundgangName, "") & "  ›  " & Coalesce(m.KategorieName, ""))
                  VerticalAlign: =VerticalAlign.Top
                  Width: =Parent.Width - 48
                  X: =24
                  Y: =52
            - lblMgVlText:
                Control: Label@2.5.1
                Properties:
                  BorderColor: =clrRahmen
                  BorderThickness: =1
                  Color: =clrText
                  Fill: =clrHintergrund
                  Font: =Font.'Segoe UI'
                  Height: =Parent.Height - 176
                  Overflow: =Overflow.Scroll
                  PaddingBottom: =12
                  PaddingLeft: =16
                  PaddingRight: =16
                  PaddingTop: =12
                  Size: =14
                  Text: |-
                    =With({m: LookUp(colMg, ID = varMgID)},
                        "• " & Text(m.FestgestelltAm, "dd.mm.yyyy hh:mm") & " · " & Coalesce(LookUp(colMgPruefer As q, Lower(q.Email) = Lower(Coalesce(m.FestgestelltVon, ""))).Title, m.FestgestelltVon, "–") & " · Mangel im Rundgang festgestellt" & If(Trim(Coalesce(m.Kommentar, "")) <> "", " – „" & m.Kommentar & "“", "") &
                        Concat(Filter(Split(Coalesce(m.Verlauf, ""), Char(10)), Trim(Value) <> ""), Char(10) & "• " & Value) &
                        If(Trim(Coalesce(m.Verlauf, "")) = "" && m.Status.Value = mgErledigt, Char(10) & "• " & If(IsBlank(m.ErledigtAm), "", Text(m.ErledigtAm, "dd.mm.yyyy")) & " · " & Coalesce(m.ErledigtVon, "–") & " · erledigt" & If(Trim(Coalesce(m.ErledigtKommentar, "")) <> "", " – „" & m.ErledigtKommentar & "“", ""), "") &
                        Char(10) & Char(10) & "STAND JETZT:  " & Switch(m.Status.Value, mgErledigt, "erledigt" & If(IsBlank(m.ErledigtAm), "", " am " & Text(m.ErledigtAm, "dd.mm.yyyy")) & If(Coalesce(m.ErledigtVon, "") = "", "", " von " & m.ErledigtVon), mgInArbeit, "in Arbeit", "offen") &
                        If(Trim(Coalesce(m.Massnahme, "")) <> "", Char(10) & "Maßnahme: " & m.Massnahme, "") &
                        If(Trim(Coalesce(m.Verantwortlich, "")) <> "", Char(10) & "Verantwortlich: " & m.Verantwortlich, "") &
                        If(IsBlank(m.Frist), "", Char(10) & "Frist: " & Text(m.Frist, "dd.mm.yyyy")) &
                        If(Trim(Coalesce(m.ErledigtKommentar, "")) <> "", Char(10) & "Kommentar zur Erledigung: " & m.ErledigtKommentar, "") &
                        If(Trim(Coalesce(m.AufgabeAntwort, "")) <> "", Char(10) & "Letzte Antwort aus Teams: " & m.AufgabeAntwort, "")
                    )
                  VerticalAlign: =VerticalAlign.Top
                  Width: =Parent.Width - 48
                  X: =24
                  Y: =104
            - btnMgVlZu:
                Control: Classic/Button@2.2.0
                Properties:
                  BorderThickness: =0
                  Color: =Color.White
                  Fill: =clrPrimaer
                  Font: =Font.'Segoe UI'
                  Height: =44
                  HoverColor: =Color.White
                  HoverFill: =ColorFade(clrPrimaer, -20%)
                  OnSelect: =Set(varMgVerlaufOffen, false)
                  PressedColor: =Color.White
                  PressedFill: =ColorFade(clrPrimaer, -35%)
                  RadiusBottomLeft: =6
                  RadiusBottomRight: =6
                  RadiusTopLeft: =6
                  RadiusTopRight: =6
                  Size: =14
                  Text: ="Schließen"
                  Width: =160
                  X: =Parent.Width - 184
                  Y: =Parent.Height - 60
```

## Flow: Verlauf in „Element aktualisieren Erledigt“

```
concat(coalesce(body('Jetzt')?['Verlauf'], ''), decodeUriComponent('%0A'), convertFromUtc(utcNow(), 'W. Europe Standard Time', 'dd.MM.yyyy HH:mm'), ' · ', body('Karte')?['responder']?['displayName'], ' · in Teams erledigt', if(empty(body('Karte')?['data']?['kommentar']), '', concat(' – ', body('Karte')?['data']?['kommentar'])))
```

## Flow: Verlauf in „Element aktualisieren Geht nicht“

```
concat(coalesce(body('Jetzt')?['Verlauf'], ''), decodeUriComponent('%0A'), convertFromUtc(utcNow(), 'W. Europe Standard Time', 'dd.MM.yyyy HH:mm'), ' · ', body('Karte')?['responder']?['displayName'], ' · in Teams „geht nicht“ – ', coalesce(body('Karte')?['data']?['kommentar'], '-'))
```

lblMgDVerlauf.Width = `Parent.Width - 160`
