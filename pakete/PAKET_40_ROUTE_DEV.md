# Paket 40 – Route Raum für Raum (Rundgang DEV)
Gebaut vom Einsetz-Chat am 14.12.2026 auf Wunsch von Josias („ich will eine route … jetzt einbauen“). Entscheidung Josias: **Raum für Raum** (Variante ohne Teil-Speichern), punktgenaue Mischung über Rundgänge nach Go-live.
**Grundlage (gemessen 14.12.):** Jede Kategorie mit Station liegt komplett in genau einer Station (18 Kategorie-Namen, 0 mit mehreren Stationen). Deshalb reicht eine Route auf Kategorie-Ebene: Stationen nach `Reihenfolge`, darin Kategorien nach kleinster `RoutenNr`, dann Position. Kategorien ohne Station (Bemerkungen, Test) „Zum Schluss“.
**Vorher-Fassungen** aus Export 14.12. 08:21 (`quellen/2026-12-14_RundgangApp`): btnKaZurueck.OnSelect/Text, btnKaSpeichern.Text, lblStartListeTitel.Width (`Parent.Width - 232`); `Navigate(scrRundgang, ScreenTransition.None)` kommt in btnKaSpeichern.OnSelect genau einmal vor.
**Prüfung:** YAML mit PyYAML geladen, Klammern je Formel ausgeglichen. **Nicht in Studio getestet.** UNSICHER: Zeilenlimit – `colLwPP` lädt alle aktiven Prüfpunkte mit Station (heute 397, Limit der App vermutlich 500); Start-Logik in `btnStartLaufweg` ist aus `btnRgAktion` übernommen (ForAll statt Set).

## Worum es geht

Rundgang DEV. Neuer Knopf „🧭 Route gehen“ auf der Startseite. Er startet alle heute noch offenen Rundgänge und öffnet die Route: die Räume in Laufweg-Reihenfolge, in jedem Raum die fälligen Kategorien aller Rundgänge. „Speichern & weiter“ springt zur nächsten Kategorie der Route. Am Ende „Fertige Rundgänge melden“, danach wie bisher „Tag abschließen“.Speichern, Berichte und die Einzel-Rundgänge bleiben unverändert. Die bisherige Liste bleibt als Rückfall.Reihenfolge einhalten: 1 Daten → 2 Bildschirm → 3 Kategorie-Bildschirm → 4 Startseite.

## 1 · 🟨 Daten (Rundgang DEV)

Links Daten (Zylinder):+ Daten hinzufügen → SharePoint → Website IMSKonzept → Liste RG_Stationen anhaken → Verbinden.Bei RG_Pruefpunkte → … → Aktualisieren (damit StationID und RoutenNr bekannt sind).

## 2 · 🟩 Neuer Bildschirm scrLaufweg

In der Strukturansicht irgendeinen Bildschirm markieren (z. B. scrStart) → Strg+V. Es entsteht scrLaufweg.🟥 Danach prüfen: galLwListe Y = 136, Height = Parent.Height - 136 - 104 (Studio verschiebt Galerien manchmal). conLwLaden muss im Baum ganz oben unter scrLaufweg stehen (sonst Rechtsklick → Ganz nach oben). Rote Fehler zu varRoute/scrKategorie sind hier noch nicht zu erwarten.

**scrLaufweg (YAML)**

```
Screens:
  scrLaufweg:
    Properties:
      Fill: =clrHintergrund
      LoadingSpinner: =LoadingSpinner.Data
      LoadingSpinnerColor: =clrPrimaer
      OnVisible: |-
        =Set(varIsLoading, true);
        Set(varRoute, true);
        Concurrent(Refresh(RG_Durchfuehrungen), Refresh(RG_KategorieErgebnisse), Refresh(RG_Stationen));
        Concurrent(
            ClearCollect(colLwDurch, Filter(RG_Durchfuehrungen, TagText = varTagText && Status = stInArbeit)),
            ClearCollect(colLwErg, ShowColumns(Filter(RG_KategorieErgebnisse, TagText = varTagText), DurchfuehrungID, KategorieID)),
            ClearCollect(colLwSt, Filter(RG_Stationen, Aktiv = true)),
            ClearCollect(colLwPP, ShowColumns(Filter(RG_Pruefpunkte, Aktiv = true && StationID > 0), KategorieID, StationID, RoutenNr))
        );
        IfError(
            ClearCollect(colLwKat, Ungroup(ForAll(colLwDurch As d, {K: ForAll(Table(ParseJSON(d.KategorieListe)) As j, {DurchID: d.ID, RundgangName: d.RundgangName, KategorieID: Value(j.Value.KategorieID), Position: Value(j.Value.Position), BereichName: Text(j.Value.BereichName), KategorieName: Text(j.Value.KategorieName)})}), K)),
            Clear(colLwKat);
            Notify("Die Route konnte nicht vollständig geladen werden. Bitte zurück und erneut öffnen.", NotificationType.Error)
        );
        ClearCollect(colLwListe, ForAll(colLwKat As k,
            With({s: LookUp(colLwSt As s0, s0.ID = Coalesce(LookUp(colLwPP As q, q.KategorieID = k.KategorieID).StationID, 0)), rn: Min(Filter(colLwPP As q2, q2.KategorieID = k.KategorieID), RoutenNr)},
                {DurchID: k.DurchID, RundgangName: k.RundgangName, KategorieID: k.KategorieID, Position: k.Position, BereichName: k.BereichName, KategorieName: k.KategorieName,
                 StationID: If(IsBlank(s.ID), 0, s.ID),
                 StationName: If(IsBlank(s.ID), "Zum Schluss (ohne Raum)", s.Title),
                 StationHinweis: If(IsBlank(s.ID), "", Coalesce(s.Hinweis, "")),
                 Sortier: If(IsBlank(s.ID), 99999, Coalesce(s.Reihenfolge, 9999)) * 100000 + Coalesce(rn, 999) * 100 + k.Position,
                 Erledigt: !IsBlank(LookUp(colLwErg As e, e.DurchfuehrungID = k.DurchID && e.KategorieID = k.KategorieID)),
                 Kopf: false}
            )
        ));
        ClearCollect(colLwKopf, ForAll(Distinct(colLwListe, StationID) As g, {StationID: g.Value, Erster: Min(Filter(colLwListe As r, r.StationID = g.Value), Sortier)}));
        UpdateIf(colLwListe, Sortier = LookUp(colLwKopf As h, h.StationID = StationID).Erster, {Kopf: true});
        Set(varLwNaechst, Min(Filter(colLwListe, !Erledigt), Sortier));
        Set(varLwBereit, CountRows(Filter(colLwDurch As d1, !Coalesce(d1.Fertig, false) && !IsEmpty(Filter(colLwListe As r1, r1.DurchID = d1.ID)) && IsEmpty(Filter(colLwListe As r2, r2.DurchID = d1.ID && !r2.Erledigt)))));
        Set(varIsLoading, false);
        If(varWeiter,
            Set(varWeiter, false);
            If(IsEmpty(Filter(colLwListe, !Erledigt)),
                Notify("Route fertig: alle Kategorien gespeichert. Jetzt unten „Fertige Rundgänge melden“ tippen.", NotificationType.Success),
                Set(varLwWahl, First(Sort(Filter(colLwListe, !Erledigt), Sortier)));
                Set(varLwAuto, true)
            )
        )
    Children:
      - conLwKopf:
          Control: GroupContainer@1.5.0
          Variant: ManualLayout
          Properties:
            Fill: =clrPrimaer
            Height: =136
            Width: =Parent.Width
          Children:
            - btnLwZurueck:
                Control: Classic/Button@2.2.0
                Properties:
                  Align: =Align.Left
                  BorderThickness: =0
                  Color: =Color.White
                  DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
                  Fill: =RGBA(0, 0, 0, 0)
                  Font: =Font.'Segoe UI'
                  Height: =48
                  HoverColor: =Color.White
                  HoverFill: =RGBA(255, 255, 255, 0.12)
                  OnSelect: |-
                    =Set(varRoute, false);
                    Navigate(scrStart, ScreenTransition.None)
                  PressedColor: =Color.White
                  PressedFill: =RGBA(255, 255, 255, 0.2)
                  Text: ="‹  Übersicht"
                  Width: =180
                  X: =8
                  Y: =8
            - lblLwTitel:
                Control: Label@2.5.1
                Properties:
                  Color: =Color.White
                  Font: =Font.'Segoe UI'
                  FontWeight: =FontWeight.Semibold
                  Size: =24
                  Text: ="🧭 Route heute"
                  Width: =Parent.Width - 48
                  X: =24
                  Y: =56
            - lblLwUnter:
                Control: Label@2.5.1
                Properties:
                  Color: =RGBA(255, 255, 255, 0.85)
                  Font: =Font.'Segoe UI'
                  Height: =28
                  Size: =14
                  Text: =CountRows(Filter(colLwListe, Erledigt)) & " von " & CountRows(colLwListe) & " Kategorien erledigt  ·  " & CountRows(colLwDurch) & If(CountRows(colLwDurch) = 1, " Rundgang", " Rundgänge") & "  ·  Raum für Raum nach Laufweg"
                  Width: =Parent.Width - 48
                  X: =24
                  Y: =96
      - galLwListe:
          Control: Gallery@2.15.0
          Variant: VariableHeight
          Properties:
            AccessibleLabel: ="Route heute"
            Height: =Parent.Height - 136 - 104
            Items: =Sort(colLwListe, Sortier)
            ShowScrollbar: =false
            TemplatePadding: =0
            TemplateSize: =100
            Width: =Parent.Width
            Y: =136
          Children:
            - lblLwStation:
                Control: Label@2.5.1
                Properties:
                  Color: =clrPrimaer
                  Font: =Font.'Segoe UI'
                  FontWeight: =FontWeight.Semibold
                  Height: =If(ThisItem.Kopf, 44, 0)
                  Text: =Upper(ThisItem.StationName) & If(ThisItem.StationHinweis <> "", "  ·  " & ThisItem.StationHinweis, "")
                  VerticalAlign: =VerticalAlign.Bottom
                  Visible: =ThisItem.Kopf
                  Width: =Parent.TemplateWidth - 56
                  X: =28
            - conLwKarte:
                Control: GroupContainer@1.5.0
                Variant: ManualLayout
                Properties:
                  BorderColor: =If(ThisItem.Erledigt, clrErfolg, ThisItem.Sortier = varLwNaechst, clrPrimaer, clrRahmen)
                  BorderThickness: =If(!ThisItem.Erledigt && ThisItem.Sortier = varLwNaechst, 2, 1)
                  DropShadow: =DropShadow.Light
                  Fill: =clrKarte
                  Height: =84
                  RadiusBottomLeft: =12
                  RadiusBottomRight: =12
                  RadiusTopLeft: =12
                  RadiusTopRight: =12
                  Width: =Parent.TemplateWidth - 48
                  X: =24
                  Y: =If(ThisItem.Kopf, 44, 0) + 8
                Children:
                  - lblLwSymbol:
                      Control: Label@2.5.1
                      Properties:
                        Align: =Align.Center
                        Color: =If(ThisItem.Erledigt, clrErfolg, ThisItem.Sortier = varLwNaechst, clrPrimaer, clrTextGrau)
                        Font: =Font.'Segoe UI'
                        Height: =Parent.Height
                        Size: =22
                        Text: =If(ThisItem.Erledigt, "✓", ThisItem.Sortier = varLwNaechst, "▶", "○")
                        Width: =48
                        X: =8
                  - lblLwKatName:
                      Control: Label@2.5.1
                      Properties:
                        Color: =clrText
                        Font: =Font.'Segoe UI'
                        FontWeight: =FontWeight.Semibold
                        Height: =32
                        Size: =18
                        Text: =ThisItem.KategorieName
                        Width: =Parent.Width - 260
                        X: =60
                        Y: =12
                  - lblLwRundgang:
                      Control: Label@2.5.1
                      Properties:
                        Color: =clrTextGrau
                        Font: =Font.'Segoe UI'
                        Height: =26
                        Text: =ThisItem.RundgangName & "  ·  " & If(ThisItem.Erledigt, "Erledigt", ThisItem.Sortier = varLwNaechst, "Als Nächstes", "Offen")
                        Width: =Parent.Width - 260
                        X: =60
                        Y: =44
                  - btnLwKatOeffnen:
                      Control: Classic/Button@2.2.0
                      Properties:
                        BorderColor: =clrPrimaer
                        BorderThickness: =If(!ThisItem.Erledigt && ThisItem.Sortier = varLwNaechst, 0, 2)
                        Color: =If(!ThisItem.Erledigt && ThisItem.Sortier = varLwNaechst, Color.White, clrPrimaer)
                        DisabledBorderColor: =clrRahmen
                        DisabledColor: =clrGesperrt
                        DisabledFill: =clrGesperrtHell
                        DisplayMode: =If(varIsLoading || varLwAuto, DisplayMode.Disabled, DisplayMode.Edit)
                        Fill: =If(!ThisItem.Erledigt && ThisItem.Sortier = varLwNaechst, clrPrimaer, clrKarte)
                        Font: =Font.'Segoe UI'
                        Height: =52
                        HoverColor: =Self.Color
                        HoverFill: =If(!ThisItem.Erledigt && ThisItem.Sortier = varLwNaechst, ColorFade(clrPrimaer, -20%), clrPrimaerHell)
                        OnSelect: |-
                          =If(!varIsLoading && !varLwAuto,
                              Set(varLwWahl, ThisItem);
                              Set(varLwAuto, true)
                          )
                        PressedColor: =Color.White
                        PressedFill: =ColorFade(clrPrimaer, -35%)
                        RadiusBottomLeft: =8
                        RadiusBottomRight: =8
                        RadiusTopLeft: =8
                        RadiusTopRight: =8
                        Text: =If(ThisItem.Erledigt, "Bearbeiten", "Öffnen")
                        Width: =168
                        X: =Parent.Width - 184
                        Y: =(Parent.Height - 52) / 2
            - lblLwAbstand:
                Control: Label@2.5.1
                Properties:
                  Height: =8
                  Text: =""
                  Width: =10
                  Y: =If(ThisItem.Kopf, 44, 0) + 100
      - lblLwLeer:
          Control: Label@2.5.1
          Properties:
            Align: =Align.Center
            Color: =clrTextGrau
            Font: =Font.'Segoe UI'
            Height: =60
            Size: =16
            Text: ="Heute ist kein Rundgang in Arbeit."
            Visible: =!varIsLoading && IsEmpty(colLwListe)
            Width: =Parent.Width - 48
            X: =24
            Y: =176
      - conLwFuss:
          Control: GroupContainer@1.5.0
          Variant: ManualLayout
          Properties:
            BorderColor: =clrRahmen
            BorderThickness: =1
            Fill: =clrKarte
            Height: =104
            Width: =Parent.Width
            Y: =Parent.Height - 104
          Children:
            - btnLwFertig:
                Control: Classic/Button@2.2.0
                Properties:
                  BorderThickness: =0
                  Color: =Color.White
                  DisabledBorderColor: =clrGesperrtHell
                  DisabledColor: =clrGesperrt
                  DisabledFill: =clrGesperrtHell
                  DisplayMode: =If(varIsLoading || varLwAuto || varLwBereit = 0, DisplayMode.Disabled, DisplayMode.Edit)
                  Fill: =clrErfolg
                  Font: =Font.'Segoe UI'
                  Height: =64
                  HoverColor: =Color.White
                  HoverFill: =ColorFade(clrErfolg, -20%)
                  OnSelect: |-
                    =If(!varIsLoading && Now() >= varSperreBis && varLwBereit > 0,
                        Set(varSperreBis, DateAdd(Now(), 2, TimeUnit.Seconds));
                        Set(varIsLoading, true);
                        Clear(colLwFehler);
                        Concurrent(Refresh(RG_Durchfuehrungen), Refresh(RG_KategorieErgebnisse));
                        ForAll(Filter(colLwDurch As d, !Coalesce(d.Fertig, false) && !IsEmpty(Filter(colLwListe As r, r.DurchID = d.ID)) && IsEmpty(Filter(colLwListe As r1, r1.DurchID = d.ID && !r1.Erledigt))) As f,
                            With({x: LookUp(RG_Durchfuehrungen, ID = f.ID)},
                                If(IsBlank(x.ID) || x.Status <> stInArbeit || CountRows(Filter(RG_KategorieErgebnisse, DurchfuehrungID = f.ID)) < x.AnzahlKategorien,
                                    Collect(colLwFehler, {Name: f.RundgangName}),
                                    IfError(Patch(RG_Durchfuehrungen, x, {Fertig: true}), Collect(colLwFehler, {Name: f.RundgangName}))
                                )
                            )
                        );
                        Set(varIsLoading, false);
                        If(IsEmpty(colLwFehler),
                            Notify("Rundgänge fertig gemeldet. Unterschrieben wird am Ende mit „Tag abschließen“.", NotificationType.Success);
                            Set(varRoute, false);
                            Navigate(scrStart, ScreenTransition.None),
                            Notify("Nicht fertig gemeldet: " & Concat(colLwFehler, Name, ", ") & ". Bitte diesen Rundgang auf der Startseite öffnen und prüfen.", NotificationType.Error)
                        )
                    )
                  PressedColor: =Color.White
                  PressedFill: =ColorFade(clrErfolg, -35%)
                  RadiusBottomLeft: =8
                  RadiusBottomRight: =8
                  RadiusTopLeft: =8
                  RadiusTopRight: =8
                  Size: =17
                  Text: =If(varLwBereit > 0, "✓ Fertige Rundgänge melden (" & varLwBereit & ") · zur Tagesliste", IsEmpty(colLwListe), "Keine Route für heute", "Rundgänge fertig melden (noch " & CountRows(Filter(colLwListe, !Erledigt)) & " Kategorien offen)")
                  Width: =Parent.Width - 48
                  X: =24
                  Y: =20
      - btnLwOeffnen:
          Control: Classic/Button@2.2.0
          Properties:
            Height: =10
            OnSelect: |-
              =Set(varDurchID, varLwWahl.DurchID);
              Set(varDurch, LookUp(colLwDurch, ID = varLwWahl.DurchID));
              Set(varRgID, varDurch.RundgangID);
              Set(varSchluessel, varDurch.Title);
              Set(varKatID, varLwWahl.KategorieID);
              Set(varKatPos, varLwWahl.Position);
              Set(varKatName, varLwWahl.KategorieName);
              Set(varBereichName, varLwWahl.BereichName);
              ClearCollect(colKatListe, ShowColumns(Filter(colLwListe, DurchID = varLwWahl.DurchID), KategorieID, Position, BereichName, KategorieName));
              ClearCollect(colErledigt, ShowColumns(Filter(RG_KategorieErgebnisse, DurchfuehrungID = varDurchID), ID, KategorieID, AnzahlNIO, GespeichertAm, PrueferName));
              Set(varRoute, true);
              Navigate(scrKategorie, ScreenTransition.None)
            Text: ="öffnen"
            Visible: =false
            Width: =10
      - tmrLwWeiter:
          Control: Timer@2.1.0
          Properties:
            Duration: =100
            Height: =10
            OnTimerEnd: |-
              =Set(varLwAuto, false);
              If(!IsBlank(varLwWahl.KategorieID), Select(btnLwOeffnen))
            Start: =varLwAuto
            Visible: =false
            Width: =10
      - conLwLaden:
          Control: GroupContainer@1.5.0
          Variant: ManualLayout
          Properties:
            Fill: =If(varLwAuto, RGBA(244, 245, 249, 1), RGBA(244, 245, 249, 0.75))
            Height: =Parent.Height
            Visible: =varIsLoading || varLwAuto
            Width: =Parent.Width
          Children:
            - btnLwLadenSperre:
                Control: Classic/Button@2.2.0
                Properties:
                  BorderThickness: =0
                  Fill: =RGBA(0, 0, 0, 0)
                  Height: =Parent.Height
                  HoverFill: =RGBA(0, 0, 0, 0)
                  PressedFill: =RGBA(0, 0, 0, 0)
                  Text: =""
                  Width: =Parent.Width
            - lblLwLaden:
                Control: Label@2.5.1
                Properties:
                  Align: =Align.Center
                  Color: =clrPrimaer
                  Font: =Font.'Segoe UI'
                  FontWeight: =FontWeight.Semibold
                  Size: =18
                  Text: =If(varLwAuto, "Kategorie wird geöffnet …", "Route wird geladen …")
                  Width: =Parent.Width
                  Y: =(Parent.Height - 40) / 2

```

## 3 · 🟦 scrKategorie · btnKaZurueck

btnKaZurueck markieren → OnSelect komplett ersetzen, danach Text komplett ersetzen.

**btnKaZurueck.OnSelect**

```
If(varGeaendert && !varNurLesen && !varZurueckFrage;
    Set(varZurueckFrage; true);
    Set(varZurueckFrage; false);;
    If(varRoute; Navigate(scrLaufweg; ScreenTransition.None); Navigate(scrRundgang; ScreenTransition.None))
)
```

**btnKaZurueck.Text**

```
If(varZurueckFrage; "‹  Verwerfen? Erneut tippen"; varRoute; "‹  Route"; "‹  Kategorien")
```

## 3b · 🟦 scrKategorie · btnKaSpeichern

btnKaSpeichern markieren.Text komplett ersetzen (Block 1).OnSelect: nicht komplett ersetzen! In der Formel mit Strg+F nach Block 2 suchen (kommt genau einmal vor, ganz unten nach Set(varWeiter; true);;) und genau diese Stelle durch Block 3 ersetzen.

**btnKaSpeichern.Text**

```
If(Value(lblKaFehlendAnzahl.Text) > 0; "Offene Punkte ↓"; varRoute; "Speichern & weiter"; CountRows(Filter(colKatListe As k; k.KategorieID <> varKatID && IsBlank(LookUp(colErledigt As e; e.KategorieID = k.KategorieID)))) > 0; "Speichern & weiter"; "Speichern")
```

**Suchen (OnSelect)**

```
Navigate(scrRundgang; ScreenTransition.None)
```

**Ersetzen durch**

```
If(varRoute; Navigate(scrLaufweg; ScreenTransition.None); Navigate(scrRundgang; ScreenTransition.None))
```

## 4 · 🟦🟩 scrStart

scrStart markieren → OnVisible: ganz an den Anfang der Formel klicken und Block 1 davor einfügen.lblStartListeTitel → Width = Block 2.scrStart markieren → Strg+V mit Block 3 (neuer Knopf links neben „🗂 Archiv“).🟥 Danach: keine roten Fehler in der App. Speichern.

**scrStart.OnVisible (Anfang)**

```
Set(varRoute; false);; 
```

**lblStartListeTitel.Width**

```
Parent.Width - 432
```

**btnStartLaufweg (YAML)**

```
- btnStartLaufweg:
    Control: Classic/Button@2.2.0
    Properties:
      BorderColor: =clrPrimaer
      BorderThickness: =0
      Color: =Color.White
      DisabledBorderColor: =clrGesperrtHell
      DisabledColor: =clrGesperrt
      DisabledFill: =clrGesperrtHell
      DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
      Fill: =clrPrimaer
      Font: =Font.'Segoe UI'
      HoverColor: =Color.White
      HoverFill: =ColorFade(clrPrimaer, -20%)
      OnSelect: |-
        =If(Coalesce(varPruefer.Email, "") = "" || Coalesce(varPruefer.Name, "") = "",
            Set(varPrWahl, true),
            !varIsLoading && Now() >= varSperreBis && varTag = varHeute,
            Set(varSperreBis, DateAdd(Now(), 2, TimeUnit.Seconds));
            Set(varIsLoading, true);
            Clear(colLwFehler);
            Refresh(RG_Durchfuehrungen);
            ForAll(Filter(galStartRundgaenge.AllItems, Zustand = "offen") As r,
                If(IsBlank(LookUp(RG_Durchfuehrungen, Title = "R" & r.ID & "-" & varTagText)),
                    With({b: Filter(RG_Bereiche, RundgangID = r.ID && Aktiv = true), k1: Filter(RG_Kategorien, RundgangID = r.ID && Aktiv = true), p1: ShowColumns(Filter(RG_Pruefpunkte, RundgangID = r.ID && Aktiv = true), KategorieID)},
                    With({k: If(IsEmpty(k1), Filter(RG_Kategorien, Aktiv = true), k1)},
                    With({kk: Sort(AddColumns(Filter(k As kat, CountRows(Filter(b As be, be.ID = kat.BereichID)) > 0 && (IsEmpty(p1) || !IsBlank(LookUp(p1 As pp, pp.KategorieID = kat.ID)))), BReihe, LookUp(b As be2, be2.ID = BereichID).RgReihenfolge, BName, If(Coalesce(LookUp(b As be3, be3.ID = BereichID).Ausblenden, false), "", LookUp(b As be4, be4.ID = BereichID).Title)), BReihe * 10000 + RgReihenfolge)},
                        If(CountRows(kk) = 0,
                            Collect(colLwFehler, {Name: r.Title}),
                            IfError(
                                Patch(RG_Durchfuehrungen, Defaults(RG_Durchfuehrungen), {Title: "R" & r.ID & "-" & varTagText, RundgangID: r.ID, RundgangName: r.Title, TagText: varTagText, KW: ISOWeekNum(varTag), Wochentag: Weekday(varTag, StartOfWeek.Monday), Status: stInArbeit, AnzahlKategorien: CountRows(kk), KategorieListe: JSON(ForAll(Sequence(CountRows(kk)) As s, With({z: Index(kk, s.Value)}, {KategorieID: z.ID, Position: s.Value, BereichName: z.BName, KategorieName: z.Title})), JSONFormat.Compact), PrueferEmail: varPruefer.Email, PrueferName: varPruefer.Name, Geraetekonto: User().Email, StartZeit: Now(), TestDatensatz: Coalesce(r.Testrundgang, false)}),
                                Collect(colLwFehler, {Name: r.Title})
                            )
                        )
                    )
                    )
                    )
                )
            );
            Set(varIsLoading, false);
            If(!IsEmpty(colLwFehler), Notify("Nicht gestartet: " & Concat(colLwFehler, Name, ", ") & ". Bitte diese Rundgänge einzeln starten.", NotificationType.Error));
            Navigate(scrLaufweg, ScreenTransition.None)
        )
      PressedColor: =Color.White
      PressedFill: =ColorFade(clrPrimaer, -35%)
      RadiusBottomLeft: =8
      RadiusBottomRight: =8
      RadiusTopLeft: =8
      RadiusTopRight: =8
      Text: ="🧭 Route gehen"
      Visible: =varTag = varHeute && !IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "offen" || Zustand = "inarbeit"))
      Width: =184
      X: =Parent.Width - 408
      Y: =216

```

## 5 · 🟥 Test (Testrundgänge, Vorschau oder Tablet)

Startseite: „🧭 Route gehen“ sichtbar (nur bei heute, wenn noch etwas offen ist).Antippen → alle offenen Rundgänge stehen danach auf „In Arbeit“, Route-Seite zeigt Räume (Überschriften) in Laufweg-Reihenfolge, „Zum Schluss (ohne Raum)“ am Ende (u. a. Bemerkungen).Erste Kategorie „Öffnen“ → Kategorie wie gewohnt, Zurück-Knopf heißt „‹ Route“ und führt zur Route.Ausfüllen → „Speichern & weiter“ → nächste Kategorie der Route öffnet sich (auch aus einem anderen Rundgang).Zurück zur Route: gespeicherte Kategorie hat ✓, Zähler oben stimmt.Über die normale Liste denselben Rundgang öffnen: dort ist die Kategorie auch erledigt (beide Wege mischbar).Alle Kategorien eines Rundgangs fertig → unten „✓ Fertige Rundgänge melden (1)“ → zur Startseite, Rundgang „Fertig ✓“, „Tag abschließen“ wie bisher.

## Nachträge 14.12. (mit Josias eingesetzt)

1. Fehler `IfError(Patch…; Collect…)` (Typ Table/Record) → `If(IsError(Patch(…)); Collect(…))` in `btnStartLaufweg.OnSelect` und `btnLwFertig.OnSelect`; `scrLaufweg.OnVisible`: IfError-Zweig nur `Clear(colLwKat)`, Meldung als eigene Zeile. `KategorieListe` als Text per `Concat` statt `JSON(ForAll(…))`.
2. `btnKaSpeichern.OnSelect` als ganze Formel (Export 14.12. + `If(varRoute; Navigate(scrLaufweg…); Navigate(scrRundgang…))`), weil Strg+F-Ersetzen die Formel beschädigt hatte.
3. Durchgehender Ablauf: `btnStartLaufweg` setzt vor dem Navigieren `varWeiter` → erste offene Kategorie öffnet sofort. `lblKaTitel.Text` = Raum im Route-Modus, `lblKaUnter.Text` = „Schritt x von n · Kategorie“ (Rundgang nur bei „ohne Raum“), `lblLwRundgang.Text` ohne Rundgangname.
4. Startseite: Rundgang-Karten heute ausgeblendet (`galStartRundgaenge.Visible = varTag <> varHeute || varListeZeigen`), neu `conStartRoute` (großer Knopf „Route starten/fortsetzen“ → `Select(btnStartLaufweg)`, Liste der heutigen Rundgänge, Link „Einzeln öffnen, auslassen oder ansehen“), `btnStartLaufweg.Visible = varTag = varHeute && varListeZeigen`, `scrStart.OnVisible` beginnt mit `Set(varListeZeigen; false);;`. YAML: `arbeit/2026-12-14_Abschlussplan/P40_conStartRoute.yaml`.
- UNSICHER: `galStartRundgaenge.AllItems` bei `Visible = false` – im Test prüfen.

## Nachträge 14.12. (Navigation neu, mit Josias eingesetzt)

- `scrLaufweg` neu (YAML `arbeit/2026-12-14_Abschlussplan/scrLaufweg2.yaml`): Kopf „‹ Startseite“, Fortschrittsbalken, unten großer Knopf „Weiter: Raum · Kategorie ›“ bzw. „✓ Route fertig · zur Startseite“. Rundgänge werden beim Laden automatisch als fertig gemeldet, sobald alle Kategorien gespeichert sind; nach dem letzten Schritt automatisch zur Startseite.
- `conStartRoute` neu (`conStartRoute2.yaml`): Karte „Route heute“ mit Balken und Rundgangsliste (✓ ◐ ○), ein großer Knopf (Route starten → fortsetzen → Tag abschließen über `Select(btnStartTag)`), Link „Rundgang einzeln öffnen oder auslassen“. `btnStartTag.Visible` mit `!conStartRoute.Visible && (…)`, `btnStartLaufweg.Text` = „🧭 Zur Route“. `galStartRundgaenge` bleibt sichtbar, Height 0 wenn ausgeblendet (wegen AllItems).
- Wunsch Josias: „Route starten“ führt zur Übersicht, nicht in den ersten Schritt → `Set(varWeiter; true)` aus `btnStartLaufweg.OnSelect` entfernt. „Speichern & weiter“ öffnet weiter direkt den nächsten Schritt.
- Galerie-Karten wachsen mit langen Namen: `lblLwKatName` AutoHeight/Size 17, `lblLwRundgang` AutoHeight + Y unter Name, `conLwKarte.Height = Max(84; …)`, `lblLwAbstand.Y = conLwKarte.Y + conLwKarte.Height`.
