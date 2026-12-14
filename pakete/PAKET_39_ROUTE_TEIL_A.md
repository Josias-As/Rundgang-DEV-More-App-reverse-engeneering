# Paket 39 – Route Teil A – Stationen und Laufweg (SharePoint + Builder)

Stand 14.12.2026. Erzeugt mit `werkzeuge/abschluss.py` und `werkzeuge/doc_abschluss.py` direkt aus den Exporten vom 14.12. (DEV 08:21, Builder 08:17). Alle Vorher-Fassungen sind zeichengleich mit diesen Exporten bzw. mit dem Stand nach Paket 38. Auftrag: `arbeit/2026-12-14_Abschlussplan/AUFTRAG_PAKETE_36-41.md`.

## Kurzfassung

- **Daten:** neue Liste **`RG_Stationen`** (Raum/Ort mit Reihenfolge, Aktiv, Hinweis, TestDatensatz). `RG_Pruefpunkte` bekommt **`StationID`** und **`RoutenNr`** (Reihenfolge innerhalb der Station über alle Rundgänge). Rundgänge, Kategorien und Berichte bleiben, wie sie sind.
- **Builder, Übersicht:** neuer Knopf **„🧭 Route ›“** links neben „⚠ Mängel“. Er führt zum neuen Bildschirm **`scrRoute`**.
- **Links Stationen:** in Laufweg-Reihenfolge mit Anzahl Prüfpunkte, ▲/▼ zum Sortieren, „+ Neue Station“, Name und Hinweis direkt ändern, aktiv/inaktiv. Darunter **„Ohne Station (n)“** als Filter.
- **Rechts Prüfpunkte der gewählten Station** aus **allen aktiven Rundgängen** (aktive Fassung), sortiert nach `RoutenNr`, je Zeile Nr., Rundgang-Kennzeichen, Kategorie › Frage. ▲/▼ verschiebt innerhalb der Station, **„→“** schiebt zur oben gewählten Ziel-Station (ans Ende), **„✕“** nimmt aus der Station heraus.
- Jede Änderung schreibt die **aktive Fassung** und, falls ein **Entwurf offen** ist, auch dessen Kopie (über `QuelleID`). So geht beim Aktivieren nichts verloren.
- **Prüfpunkt-Editor:** oben rechts klein „Route: Station · Nr. n“ (nur Anzeige, geändert wird im Route-Bildschirm).
- **Fassungs-Kopie:** `StationID` und `RoutenNr` werden mitkopiert (Zeitgeber `tmrArbeit`), `galAkt` erkennt Änderungen.
- **Startbefüllung** macht der Einsetz-Chat per REST aus `arbeit/2026-12-11_Routenplanung/Pruefpunkte_Laufweg_Vorschlag_2026-12-11.xlsx`, sobald die Spalten da sind. Die 5 „Bemerkungen“-Punkte bleiben **ohne Station**.
- Die DEV-App ändert sich erst mit Paket 40. **39 allein ist harmlos**: Es kommen nur neue Spalten und ein neuer Builder-Bildschirm dazu.
- Umfang: Rundgang DEV 0 Properties, Builder 2 Properties, neu `btnLiRoute`, `scrRoute`, `conRtKopf`, `btnRtZurueck`, `lblRtTitel`, `btnRtNeuLaden`, `lblRtStT`, `galRtSt`, `btnRtStZeile`, `btnRtStHoch`, `btnRtStRunter`, `btnRtOhne`, `lblRtStNameT`, `txtRtStName`, `txtRtStHinweis`, `btnRtStAktiv`, `btnRtStNeu`, `lblRtPpT`, `lblRtZielT`, `ddRtZiel`, `galRtPp`, `lblRtPpNr`, `lblRtPpRg`, `lblRtPpText`, `btnRtPpHoch`, `btnRtPpRunter`, `btnRtPpZu`, `btnRtPpRaus`, `conRtLaden`, `btnRtLadenSperre`, `lblRtLadenText`, `lblPStation`. Generator 0 Fehler. Mutationstest 10/10 (`werkzeuge/mutation_abschluss.py`). Unabhängige Prüfung: nicht gemacht (nur nach Rückfrage). **Nicht in Studio getestet.**

## Schritt 1 – SharePoint und Daten (zuerst)

1. SharePoint → **Neue Liste `RG_Stationen`** (leere Liste). Spalten: `Title` (vorhanden, = Raumname), `Reihenfolge` (**Zahl**), `Aktiv` (**Ja/Nein**, Standard Ja), `Hinweis` (**Eine Textzeile**), `TestDatensatz` (**Ja/Nein**, Standard Nein).
2. Liste **`RG_Pruefpunkte`** → Spalten `StationID` (**Zahl**) und `RoutenNr` (**Zahl**), beide nicht erforderlich, ohne Standardwert.
3. **Builder:** Daten → **Daten hinzufügen** → SharePoint → `RG_Stationen`. Dann `RG_Pruefpunkte` → **Aktualisieren**.
4. Rechte: wie die anderen `RG_`-Listen (Builder-Nutzer bearbeiten, Gerätekonto lesen).

## Schritt 2 – Rundgang Builder: Knopf in der Übersicht

### 2.1 · neues Steuerelement `btnLiRoute`

**Wo hin:** in der Strukturansicht **`scrListe › conLiKopf`** markieren → Strg+V.

```yaml
- btnLiRoute:
    Control: Classic/Button@2.2.0
    Properties:
      BorderThickness: =0
      Color: =Color.White
      DisabledBorderColor: =clrGesperrtHell
      DisabledColor: =clrGesperrt
      DisabledFill: =clrGesperrtHell
      DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
      Fill: =RGBA(255, 255, 255, 0.12)
      Font: =Font.'Segoe UI'
      HoverColor: =Color.White
      HoverFill: =RGBA(255, 255, 255, 0.24)
      OnSelect: =If(!varIsLoading && Now() >= varSperreBis, Set(varFrage, ""); Navigate(scrRoute, ScreenTransition.None))
      PressedColor: =Color.White
      PressedFill: =RGBA(255, 255, 255, 0.32)
      RadiusBottomLeft: =6
      RadiusBottomRight: =6
      RadiusTopLeft: =6
      RadiusTopRight: =6
      Size: =14
      Text: ="🧭 Route  ›"
      Width: =148
      X: =Parent.Width - 864
      Y: =12
```

**Kurz erklärt:** Blauer Kopf der Übersicht, links neben „⚠ Mängel“, gleicher Stil.

## Schritt 3 – Rundgang Builder: Neuer Bildschirm „Route“

### 3.1 · neues Steuerelement `scrRoute`

**Wo hin:** in der Strukturansicht einen Bildschirm markieren → Strg+V (legt einen neuen Bildschirm an).

```yaml
Screens:
  scrRoute:
    Properties:
      Fill: =clrHintergrund
      OnVisible: |-
        =Set(varFrage, "");
        If(IsBlank(varRtSt), Set(varRtSt, 0));
        Set(varIsLoading, true);
        Set(varLadeText, "Route wird geladen …");
        Concurrent(Refresh(RG_Rundgaenge), Refresh(RG_Stationen), Refresh(RG_Kategorien), Refresh(RG_Pruefpunkte));
        ClearCollect(colRtRg, ForAll(Filter(RG_Rundgaenge, Aktiv = true) As r, {ID: r.ID, Name: r.Title, F: fnAktiveFassung(r.Fassung), EF: Coalesce(r.EntwurfFassung, 0), Vorlage: r.Status = "Vorlage"}));
        RemoveIf(colRtRg, Vorlage);
        ClearCollect(colRtSt, RG_Stationen);
        Clear(colRtK);
        ForAll(colRtRg As r, Collect(colRtK, ShowColumns(Filter(RG_Kategorien, RundgangID = r.ID && Fassung = r.F), ID, Title)));
        Clear(colRtPp);
        ForAll(colRtRg As r,
            Collect(colRtPp, ForAll(Filter(RG_Pruefpunkte, RundgangID = r.ID && Fassung = r.F && Aktiv = true) As p,
                {ID: p.ID, RgID: r.ID, Rg: r.Name, Kat: LookUp(colRtK, ID = p.KategorieID).Title, Frage: p.Title, StationID: Coalesce(p.StationID, 0), RoutenNr: Coalesce(p.RoutenNr, 0), Reihe: Coalesce(p.RgReihenfolge, 0)}))
        );
        If(varRtSt <> 0 && IsBlank(LookUp(colRtSt, ID = varRtSt).ID), Set(varRtSt, 0));
        Reset(txtRtStName);
        Reset(txtRtStHinweis);
        Set(varLadeText, "");
        Set(varIsLoading, false)
    Children:
      - conRtKopf:
          Control: GroupContainer@1.5.0
          Variant: ManualLayout
          Properties:
            Fill: =clrPrimaer
            Height: =64
            Width: =Parent.Width
          Children:
          - btnRtZurueck:
              Control: Classic/Button@2.2.0
              Properties:
                BorderThickness: =0
                Color: =Color.White
                DisabledBorderColor: =clrGesperrtHell
                DisabledColor: =clrGesperrt
                DisabledFill: =clrGesperrtHell
                DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
                Fill: =RGBA(255, 255, 255, 0.12)
                Font: =Font.'Segoe UI'
                HoverColor: =Color.White
                HoverFill: =RGBA(255, 255, 255, 0.24)
                OnSelect: =If(!varIsLoading, Navigate(scrListe, ScreenTransition.None))
                PressedColor: =Color.White
                PressedFill: =RGBA(255, 255, 255, 0.32)
                RadiusBottomLeft: =6
                RadiusBottomRight: =6
                RadiusTopLeft: =6
                RadiusTopRight: =6
                Size: =14
                Text: ="← Übersicht"
                Width: =140
                X: =16
                Y: =12
          - lblRtTitel:
              Control: Label@2.5.1
              Properties:
                Color: =Color.White
                Font: =Font.'Segoe UI'
                FontWeight: =FontWeight.Semibold
                Height: =64
                Size: =20
                Text: ="Route – Laufweg über alle Rundgänge"
                Width: =700
                X: =172
          - btnRtNeuLaden:
              Control: Classic/Button@2.2.0
              Properties:
                BorderThickness: =0
                Color: =Color.White
                DisabledBorderColor: =clrGesperrtHell
                DisabledColor: =clrGesperrt
                DisabledFill: =clrGesperrtHell
                DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
                Fill: =RGBA(255, 255, 255, 0.12)
                Font: =Font.'Segoe UI'
                HoverColor: =Color.White
                HoverFill: =RGBA(255, 255, 255, 0.24)
                OnSelect: |-
                  =If(!varIsLoading,
                      Set(varIsLoading, true);
                      Set(varLadeText, "Route wird geladen …");
                      Concurrent(Refresh(RG_Rundgaenge), Refresh(RG_Stationen), Refresh(RG_Kategorien), Refresh(RG_Pruefpunkte));
                      ClearCollect(colRtRg, ForAll(Filter(RG_Rundgaenge, Aktiv = true) As r, {ID: r.ID, Name: r.Title, F: fnAktiveFassung(r.Fassung), EF: Coalesce(r.EntwurfFassung, 0), Vorlage: r.Status = "Vorlage"}));
                      RemoveIf(colRtRg, Vorlage);
                      ClearCollect(colRtSt, RG_Stationen);
                      Clear(colRtK);
                      ForAll(colRtRg As r, Collect(colRtK, ShowColumns(Filter(RG_Kategorien, RundgangID = r.ID && Fassung = r.F), ID, Title)));
                      Clear(colRtPp);
                      ForAll(colRtRg As r,
                          Collect(colRtPp, ForAll(Filter(RG_Pruefpunkte, RundgangID = r.ID && Fassung = r.F && Aktiv = true) As p,
                              {ID: p.ID, RgID: r.ID, Rg: r.Name, Kat: LookUp(colRtK, ID = p.KategorieID).Title, Frage: p.Title, StationID: Coalesce(p.StationID, 0), RoutenNr: Coalesce(p.RoutenNr, 0), Reihe: Coalesce(p.RgReihenfolge, 0)}))
                      );
                      If(varRtSt <> 0 && IsBlank(LookUp(colRtSt, ID = varRtSt).ID), Set(varRtSt, 0));
                      Reset(txtRtStName);
                      Reset(txtRtStHinweis);
                      Set(varLadeText, "");
                      Set(varIsLoading, false)
                  )
                PressedColor: =Color.White
                PressedFill: =RGBA(255, 255, 255, 0.32)
                RadiusBottomLeft: =6
                RadiusBottomRight: =6
                RadiusTopLeft: =6
                RadiusTopRight: =6
                Size: =14
                Text: ="↻ Neu laden"
                Width: =160
                X: =Parent.Width - 176
                Y: =12
      - lblRtStT:
          Control: Label@2.5.1
          Properties:
            Color: =clrText
            Font: =Font.'Segoe UI'
            FontWeight: =FontWeight.Semibold
            Height: =24
            Size: =14
            Text: ="Stationen (Reihenfolge = Laufweg)"
            Width: =440
            X: =24
            Y: =80
      - galRtSt:
          Control: Gallery@2.15.0
          Variant: Vertical
          Properties:
            AccessibleLabel: ="Stationen"
            Height: =420
            Items: =Sort(colRtSt, Coalesce(Reihenfolge, 0) * 100000 + ID)
            TemplatePadding: =0
            TemplateSize: =48
            Width: =440
            X: =24
            Y: =108
          Children:
          - btnRtStZeile:
              Control: Classic/Button@2.2.0
              Properties:
                Align: =Align.Left
                BorderColor: =clrPrimaer
                BorderThickness: =If(ThisItem.ID = varRtSt, 2, 1)
                Color: =If(Coalesce(ThisItem.Aktiv, false), clrPrimaer, clrTextGrau)
                DisabledBorderColor: =clrGesperrtHell
                DisabledColor: =clrGesperrt
                DisabledFill: =clrGesperrtHell
                DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
                Fill: =If(ThisItem.ID = varRtSt, clrPrimaerHell, clrKarte)
                Font: =Font.'Segoe UI'
                Height: =40
                HoverColor: =clrPrimaer
                HoverFill: =clrPrimaerHell
                OnSelect: |-
                  =Set(varRtSt, ThisItem.ID);
                  Reset(txtRtStName);
                  Reset(txtRtStHinweis)
                PaddingLeft: =12
                PressedColor: =clrPrimaer
                PressedFill: =clrPrimaerHell
                RadiusBottomLeft: =6
                RadiusBottomRight: =6
                RadiusTopLeft: =6
                RadiusTopRight: =6
                Size: =13
                Text: =Coalesce(ThisItem.Reihenfolge, 0) & ".  " & ThisItem.Title & "  (" & CountRows(Filter(colRtPp, StationID = ThisItem.ID)) & ")" & If(Coalesce(ThisItem.Aktiv, false), "", "  · inaktiv")
                Width: =Parent.TemplateWidth - 104
                X: =0
                Y: =4
          - btnRtStHoch:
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
                Height: =40
                HoverColor: =clrPrimaer
                HoverFill: =clrPrimaerHell
                OnSelect: |-
                  =If(!varIsLoading && Now() >= varSperreBis,
                      Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));
                      Set(varIsLoading, true);
                      With({s: Sort(colRtSt, Coalesce(Reihenfolge, 0) * 100000 + ID), w: Coalesce(ThisItem.Reihenfolge, 0) * 100000 + ThisItem.ID},
                          With({k: CountRows(Filter(s, Coalesce(Reihenfolge, 0) * 100000 + ID < w)) + 1},
                              If(k > 1,
                                  ClearCollect(colRtStTmp, Filter(ForAll(Sequence(CountRows(s)) As i, With({x: Index(s, i.Value)}, {ID: x.ID, Alt: Coalesce(x.Reihenfolge, 0), Neu: If(i.Value = k - 1, k, i.Value = k, k - 1, i.Value)})), Alt <> Neu));
                                  ClearCollect(colRtErg, ForAll(colRtStTmp As t, {Ok: !IsError(Patch(RG_Stationen, LookUp(RG_Stationen, ID = t.ID), {Reihenfolge: t.Neu}))}));
                                  ForAll(colRtStTmp As t, Patch(colRtSt, LookUp(colRtSt, ID = t.ID), {Reihenfolge: t.Neu}));
                                  If(!IsEmpty(Filter(colRtErg, !Ok)), Notify("Nicht alles gespeichert. Bitte „↻ Neu laden“.", NotificationType.Error))
                              )
                          )
                      );
                      Set(varIsLoading, false)
                  )
                PressedColor: =clrPrimaer
                PressedFill: =clrPrimaerHell
                RadiusBottomLeft: =6
                RadiusBottomRight: =6
                RadiusTopLeft: =6
                RadiusTopRight: =6
                Size: =12
                Text: ="▲"
                Width: =44
                X: =Parent.TemplateWidth - 96
                Y: =4
          - btnRtStRunter:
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
                Height: =40
                HoverColor: =clrPrimaer
                HoverFill: =clrPrimaerHell
                OnSelect: |-
                  =If(!varIsLoading && Now() >= varSperreBis,
                      Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));
                      Set(varIsLoading, true);
                      With({s: Sort(colRtSt, Coalesce(Reihenfolge, 0) * 100000 + ID), w: Coalesce(ThisItem.Reihenfolge, 0) * 100000 + ThisItem.ID},
                          With({k: CountRows(Filter(s, Coalesce(Reihenfolge, 0) * 100000 + ID < w)) + 1},
                              If(k < CountRows(s),
                                  ClearCollect(colRtStTmp, Filter(ForAll(Sequence(CountRows(s)) As i, With({x: Index(s, i.Value)}, {ID: x.ID, Alt: Coalesce(x.Reihenfolge, 0), Neu: If(i.Value = k, k + 1, i.Value = k + 1, k, i.Value)})), Alt <> Neu));
                                  ClearCollect(colRtErg, ForAll(colRtStTmp As t, {Ok: !IsError(Patch(RG_Stationen, LookUp(RG_Stationen, ID = t.ID), {Reihenfolge: t.Neu}))}));
                                  ForAll(colRtStTmp As t, Patch(colRtSt, LookUp(colRtSt, ID = t.ID), {Reihenfolge: t.Neu}));
                                  If(!IsEmpty(Filter(colRtErg, !Ok)), Notify("Nicht alles gespeichert. Bitte „↻ Neu laden“.", NotificationType.Error))
                              )
                          )
                      );
                      Set(varIsLoading, false)
                  )
                PressedColor: =clrPrimaer
                PressedFill: =clrPrimaerHell
                RadiusBottomLeft: =6
                RadiusBottomRight: =6
                RadiusTopLeft: =6
                RadiusTopRight: =6
                Size: =12
                Text: ="▼"
                Width: =44
                X: =Parent.TemplateWidth - 48
                Y: =4
      - btnRtOhne:
          Control: Classic/Button@2.2.0
          Properties:
            Align: =Align.Left
            BorderColor: =clrPrimaer
            BorderThickness: =If(varRtSt = 0, 2, 1)
            Color: =clrPrimaer
            DisabledBorderColor: =clrGesperrtHell
            DisabledColor: =clrGesperrt
            DisabledFill: =clrGesperrtHell
            DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
            Fill: =If(varRtSt = 0, clrPrimaerHell, clrKarte)
            Font: =Font.'Segoe UI'
            Height: =40
            HoverColor: =clrPrimaer
            HoverFill: =clrPrimaerHell
            OnSelect: =Set(varRtSt, 0)
            PaddingLeft: =12
            PressedColor: =clrPrimaer
            PressedFill: =clrPrimaerHell
            RadiusBottomLeft: =6
            RadiusBottomRight: =6
            RadiusTopLeft: =6
            RadiusTopRight: =6
            Size: =13
            Text: ="Ohne Station  (" & CountRows(Filter(colRtPp, StationID = 0)) & ")"
            Width: =440
            X: =24
            Y: =540
      - lblRtStNameT:
          Control: Label@2.5.1
          Properties:
            Color: =clrTextGrau
            Font: =Font.'Segoe UI'
            Height: =20
            Size: =12
            Text: |-
              =If(varRtSt = 0, "Station oben auswählen, um sie zu bearbeiten", "Gewählte Station: Name und Hinweis")
            Width: =440
            X: =24
            Y: =590
      - txtRtStName:
          Control: Classic/TextInput@2.3.2
          Properties:
            AccessibleLabel: ="Name der Station"
            BorderColor: =clrRahmen
            Color: =clrText
            Default: =If(varRtSt = 0, "", LookUp(colRtSt, ID = varRtSt).Title)
            DisplayMode: =If(varRtSt <> 0 && !varIsLoading, DisplayMode.Edit, DisplayMode.View)
            Fill: =clrKarte
            FocusedBorderColor: =clrPrimaer
            Font: =Font.'Segoe UI'
            Height: =36
            HintText: ="Name, z. B. Infrastrukturraum"
            HoverBorderColor: =clrPrimaer
            OnChange: |-
              =If(varRtSt <> 0 && Trim(Self.Text) <> Trim(Coalesce(LookUp(colRtSt, ID = varRtSt).Title, "")) && (Trim(Self.Text) <> "" || "Title" = "Hinweis"),
                  If(IsError(Patch(RG_Stationen, LookUp(RG_Stationen, ID = varRtSt), {Title: Left(Trim(Self.Text), 255)})),
                      Notify("Nicht gespeichert. Bitte erneut versuchen.", NotificationType.Error),
                      Patch(colRtSt, LookUp(colRtSt, ID = varRtSt), {Title: Left(Trim(Self.Text), 255)})
                  )
              )
            Size: =14
            Width: =440
            X: =24
            Y: =610
      - txtRtStHinweis:
          Control: Classic/TextInput@2.3.2
          Properties:
            AccessibleLabel: ="Hinweis zur Station"
            BorderColor: =clrRahmen
            Color: =clrText
            Default: =If(varRtSt = 0, "", Coalesce(LookUp(colRtSt, ID = varRtSt).Hinweis, ""))
            DisplayMode: =If(varRtSt <> 0 && !varIsLoading, DisplayMode.Edit, DisplayMode.View)
            Fill: =clrKarte
            FocusedBorderColor: =clrPrimaer
            Font: =Font.'Segoe UI'
            Height: =36
            HintText: ="Hinweis, z. B. Schlüssel beim Pförtner"
            HoverBorderColor: =clrPrimaer
            OnChange: |-
              =If(varRtSt <> 0 && Trim(Self.Text) <> Trim(Coalesce(LookUp(colRtSt, ID = varRtSt).Hinweis, "")) && (Trim(Self.Text) <> "" || "Hinweis" = "Hinweis"),
                  If(IsError(Patch(RG_Stationen, LookUp(RG_Stationen, ID = varRtSt), {Hinweis: Left(Trim(Self.Text), 255)})),
                      Notify("Nicht gespeichert. Bitte erneut versuchen.", NotificationType.Error),
                      Patch(colRtSt, LookUp(colRtSt, ID = varRtSt), {Hinweis: Left(Trim(Self.Text), 255)})
                  )
              )
            Size: =14
            Width: =440
            X: =24
            Y: =652
      - btnRtStAktiv:
          Control: Classic/Button@2.2.0
          Properties:
            BorderColor: =clrPrimaer
            BorderThickness: =1
            Color: =clrPrimaer
            DisabledBorderColor: =clrGesperrtHell
            DisabledColor: =clrGesperrt
            DisabledFill: =clrGesperrtHell
            DisplayMode: =If(varRtSt <> 0 && !varIsLoading, DisplayMode.Edit, DisplayMode.Disabled)
            Fill: =clrKarte
            Font: =Font.'Segoe UI'
            Height: =40
            HoverColor: =clrPrimaer
            HoverFill: =clrPrimaerHell
            OnSelect: |-
              =If(!varIsLoading && varRtSt <> 0,
                  With({neu: !Coalesce(LookUp(colRtSt, ID = varRtSt).Aktiv, false)},
                      If(IsError(Patch(RG_Stationen, LookUp(RG_Stationen, ID = varRtSt), {Aktiv: neu})),
                          Notify("Nicht gespeichert. Bitte erneut versuchen.", NotificationType.Error),
                          Patch(colRtSt, LookUp(colRtSt, ID = varRtSt), {Aktiv: neu})
                      )
                  )
              )
            PressedColor: =clrPrimaer
            PressedFill: =clrPrimaerHell
            RadiusBottomLeft: =6
            RadiusBottomRight: =6
            RadiusTopLeft: =6
            RadiusTopRight: =6
            Size: =13
            Text: =If(varRtSt = 0, "Aktiv / inaktiv", Coalesce(LookUp(colRtSt, ID = varRtSt).Aktiv, false), "✓ aktiv (ausschalten)", "inaktiv (einschalten)")
            Width: =210
            X: =24
            Y: =700
      - btnRtStNeu:
          Control: Classic/Button@2.2.0
          Properties:
            BorderThickness: =0
            Color: =Color.White
            DisabledBorderColor: =clrGesperrtHell
            DisabledColor: =clrGesperrt
            DisabledFill: =clrGesperrtHell
            DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
            Fill: =clrPrimaer
            Font: =Font.'Segoe UI'
            Height: =40
            HoverColor: =Color.White
            HoverFill: =ColorFade(clrPrimaer, -20%)
            OnSelect: |-
              =If(!varIsLoading && Now() >= varSperreBis,
                  Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));
                  With({n: Patch(RG_Stationen, Defaults(RG_Stationen), {Title: "Neue Station", Reihenfolge: Coalesce(Max(colRtSt, Reihenfolge), 0) + 1, Aktiv: true, TestDatensatz: false})},
                      If(IsBlank(n.ID),
                          Notify("Station konnte nicht angelegt werden.", NotificationType.Error),
                          Collect(colRtSt, n);
                          Set(varRtSt, n.ID);
                          Reset(txtRtStName);
                          Reset(txtRtStHinweis);
                          SetFocus(txtRtStName)
                      )
                  )
              )
            PressedColor: =Color.White
            PressedFill: =ColorFade(clrPrimaer, -35%)
            RadiusBottomLeft: =6
            RadiusBottomRight: =6
            RadiusTopLeft: =6
            RadiusTopRight: =6
            Size: =13
            Text: ="+ Neue Station"
            Width: =210
            X: =254
            Y: =700
      - lblRtPpT:
          Control: Label@2.5.1
          Properties:
            Color: =clrText
            Font: =Font.'Segoe UI'
            FontWeight: =FontWeight.Semibold
            Height: =24
            Size: =14
            Text: |-
              =If(varRtSt = 0, "Ohne Station", "Station: " & LookUp(colRtSt, ID = varRtSt).Title) & "  –  " & CountRows(galRtPp.AllItems) & " Prüfpunkte" & If(varRtSt = 0, "", " in Laufweg-Reihenfolge")
            Width: =Parent.Width - 512
            X: =488
            Y: =80
      - lblRtZielT:
          Control: Label@2.5.1
          Properties:
            Color: =clrTextGrau
            Font: =Font.'Segoe UI'
            Height: =36
            Size: =12
            Text: ="„→“ schiebt nach:"
            Width: =160
            X: =488
            Y: =112
      - ddRtZiel:
          Control: Classic/DropDown@2.3.1
          Properties:
            AccessibleLabel: ="Ziel-Station"
            BorderColor: =clrRahmen
            BorderThickness: =1
            ChevronBackground: =clrPrimaer
            ChevronFill: =Color.White
            ChevronHoverBackground: =ColorFade(clrPrimaer, -20%)
            ChevronHoverFill: =Color.White
            Color: =clrText
            DisplayMode: =If(varIsLoading, DisplayMode.View, DisplayMode.Edit)
            Fill: =clrKarte
            Font: =Font.'Segoe UI'
            Height: =36
            HoverFill: =clrPrimaerHell
            Items: =Sort(Filter(colRtSt, Coalesce(Aktiv, false)), Coalesce(Reihenfolge, 0) * 100000 + ID)
            Items.Value: =Title
            PressedColor: =Color.White
            PressedFill: =clrPrimaer
            SelectionColor: =Color.White
            SelectionFill: =clrPrimaer
            Width: =400
            X: =652
            Y: =112
      - galRtPp:
          Control: Gallery@2.15.0
          Variant: Vertical
          Properties:
            AccessibleLabel: ="Prüfpunkte der Station"
            Height: =Parent.Height - 172
            Items: =Sort(Filter(colRtPp, StationID = varRtSt), RoutenNr * 10000000 + RgID * 10000 + Reihe)
            TemplatePadding: =0
            TemplateSize: =52
            Width: =Parent.Width - 512
            X: =488
            Y: =156
          Children:
          - lblRtPpNr:
              Control: Label@2.5.1
              Properties:
                Align: =Align.Right
                Color: =clrText
                Font: =Font.'Segoe UI'
                FontWeight: =FontWeight.Semibold
                Height: =52
                Size: =14
                Text: =If(ThisItem.StationID = 0 || ThisItem.RoutenNr = 0, "–", Text(ThisItem.RoutenNr))
                Width: =44
                X: =0
                Y: =0
          - lblRtPpRg:
              Control: Label@2.5.1
              Properties:
                Color: =clrPrimaer
                Fill: =clrPrimaerHell
                Font: =Font.'Segoe UI'
                Height: =40
                PaddingLeft: =6
                PaddingRight: =6
                Size: =10
                Text: =ThisItem.Rg
                VerticalAlign: =VerticalAlign.Middle
                Width: =150
                X: =52
                Y: =6
          - lblRtPpText:
              Control: Label@2.5.1
              Properties:
                Color: =clrText
                Font: =Font.'Segoe UI'
                Height: =48
                Size: =12
                Text: =Coalesce(ThisItem.Kat, "?") & "  ›  " & ThisItem.Frage
                VerticalAlign: =VerticalAlign.Middle
                Width: =Parent.TemplateWidth - 412
                X: =212
                Y: =2
          - btnRtPpHoch:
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
                Height: =40
                HoverColor: =clrPrimaer
                HoverFill: =clrPrimaerHell
                OnSelect: |-
                  =If(!varIsLoading && Now() >= varSperreBis && varRtSt <> 0,
                      Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));
                      Set(varIsLoading, true);
                      With({s: Sort(Filter(colRtPp, StationID = varRtSt), RoutenNr * 10000000 + RgID * 10000 + Reihe), w: ThisItem.RoutenNr * 10000000 + ThisItem.RgID * 10000 + ThisItem.Reihe},
                          With({k: CountRows(Filter(s, RoutenNr * 10000000 + RgID * 10000 + Reihe < w)) + 1},
                              If(k > 1,
                                  ClearCollect(colRtTmp, Filter(ForAll(Sequence(CountRows(s)) As i, With({x: Index(s, i.Value)}, {ID: x.ID, RgID: x.RgID, St: varRtSt, Alt: x.RoutenNr, Neu: If(i.Value = k - 1, k, i.Value = k, k - 1, i.Value)})), Alt <> Neu))
                              )
                          )
                      );
                      If(!IsEmpty(colRtTmp),
                          ClearCollect(colRtErg, ForAll(colRtTmp As t, {Ok: !IsError(Patch(RG_Pruefpunkte, LookUp(RG_Pruefpunkte, ID = t.ID), {StationID: t.St, RoutenNr: t.Neu}))}));
                          ForAll(colRtTmp As t,
                              With({r: LookUp(colRtRg, ID = t.RgID)},
                                  If(r.EF > r.F,
                                      With({e: LookUp(RG_Pruefpunkte, QuelleID = t.ID && RundgangID = r.ID && Fassung = r.EF)},
                                          If(!IsBlank(e.ID), Patch(RG_Pruefpunkte, e, {StationID: t.St, RoutenNr: t.Neu}))
                                      )
                                  )
                              );
                              Patch(colRtPp, LookUp(colRtPp, ID = t.ID), {StationID: t.St, RoutenNr: t.Neu})
                          );
                          If(!IsEmpty(Filter(colRtErg, !Ok)), Notify("Nicht alles gespeichert. Bitte „↻ Neu laden“ und erneut versuchen.", NotificationType.Error))
                      );
                      Clear(colRtTmp);
                      Set(varIsLoading, false)
                  )
                PressedColor: =clrPrimaer
                PressedFill: =clrPrimaerHell
                RadiusBottomLeft: =6
                RadiusBottomRight: =6
                RadiusTopLeft: =6
                RadiusTopRight: =6
                Size: =12
                Text: ="▲"
                Visible: =varRtSt <> 0
                Width: =44
                X: =Parent.TemplateWidth - 196
                Y: =6
          - btnRtPpRunter:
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
                Height: =40
                HoverColor: =clrPrimaer
                HoverFill: =clrPrimaerHell
                OnSelect: |-
                  =If(!varIsLoading && Now() >= varSperreBis && varRtSt <> 0,
                      Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));
                      Set(varIsLoading, true);
                      With({s: Sort(Filter(colRtPp, StationID = varRtSt), RoutenNr * 10000000 + RgID * 10000 + Reihe), w: ThisItem.RoutenNr * 10000000 + ThisItem.RgID * 10000 + ThisItem.Reihe},
                          With({k: CountRows(Filter(s, RoutenNr * 10000000 + RgID * 10000 + Reihe < w)) + 1},
                              If(k < CountRows(s),
                                  ClearCollect(colRtTmp, Filter(ForAll(Sequence(CountRows(s)) As i, With({x: Index(s, i.Value)}, {ID: x.ID, RgID: x.RgID, St: varRtSt, Alt: x.RoutenNr, Neu: If(i.Value = k, k + 1, i.Value = k + 1, k, i.Value)})), Alt <> Neu))
                              )
                          )
                      );
                      If(!IsEmpty(colRtTmp),
                          ClearCollect(colRtErg, ForAll(colRtTmp As t, {Ok: !IsError(Patch(RG_Pruefpunkte, LookUp(RG_Pruefpunkte, ID = t.ID), {StationID: t.St, RoutenNr: t.Neu}))}));
                          ForAll(colRtTmp As t,
                              With({r: LookUp(colRtRg, ID = t.RgID)},
                                  If(r.EF > r.F,
                                      With({e: LookUp(RG_Pruefpunkte, QuelleID = t.ID && RundgangID = r.ID && Fassung = r.EF)},
                                          If(!IsBlank(e.ID), Patch(RG_Pruefpunkte, e, {StationID: t.St, RoutenNr: t.Neu}))
                                      )
                                  )
                              );
                              Patch(colRtPp, LookUp(colRtPp, ID = t.ID), {StationID: t.St, RoutenNr: t.Neu})
                          );
                          If(!IsEmpty(Filter(colRtErg, !Ok)), Notify("Nicht alles gespeichert. Bitte „↻ Neu laden“ und erneut versuchen.", NotificationType.Error))
                      );
                      Clear(colRtTmp);
                      Set(varIsLoading, false)
                  )
                PressedColor: =clrPrimaer
                PressedFill: =clrPrimaerHell
                RadiusBottomLeft: =6
                RadiusBottomRight: =6
                RadiusTopLeft: =6
                RadiusTopRight: =6
                Size: =12
                Text: ="▼"
                Visible: =varRtSt <> 0
                Width: =44
                X: =Parent.TemplateWidth - 148
                Y: =6
          - btnRtPpZu:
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
                Height: =40
                HoverColor: =clrPrimaer
                HoverFill: =clrPrimaerHell
                OnSelect: |-
                  =If(!varIsLoading && Now() >= varSperreBis && Coalesce(ddRtZiel.Selected.ID, 0) <> ThisItem.StationID,
                      Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));
                      Set(varIsLoading, true);
                      With({z: Coalesce(ddRtZiel.Selected.ID, 0)},
                          ClearCollect(colRtTmp, Table({ID: ThisItem.ID, RgID: ThisItem.RgID, St: z, Neu: If(z = 0, 0, Coalesce(Max(Filter(colRtPp, StationID = z), RoutenNr), 0) + 1)}))
                      );
                      ClearCollect(colRtErg, ForAll(colRtTmp As t, {Ok: !IsError(Patch(RG_Pruefpunkte, LookUp(RG_Pruefpunkte, ID = t.ID), {StationID: t.St, RoutenNr: t.Neu}))}));
                      ForAll(colRtTmp As t,
                          With({r: LookUp(colRtRg, ID = t.RgID)},
                              If(r.EF > r.F,
                                  With({e: LookUp(RG_Pruefpunkte, QuelleID = t.ID && RundgangID = r.ID && Fassung = r.EF)},
                                      If(!IsBlank(e.ID), Patch(RG_Pruefpunkte, e, {StationID: t.St, RoutenNr: t.Neu}))
                                  )
                              )
                          );
                          Patch(colRtPp, LookUp(colRtPp, ID = t.ID), {StationID: t.St, RoutenNr: t.Neu})
                      );
                      If(!IsEmpty(Filter(colRtErg, !Ok)), Notify("Nicht alles gespeichert. Bitte „↻ Neu laden“ und erneut versuchen.", NotificationType.Error));
                      Clear(colRtTmp);
                      Set(varIsLoading, false)
                  )
                PressedColor: =clrPrimaer
                PressedFill: =clrPrimaerHell
                RadiusBottomLeft: =6
                RadiusBottomRight: =6
                RadiusTopLeft: =6
                RadiusTopRight: =6
                Size: =12
                Text: ="→"
                Visible: =true
                Width: =44
                X: =Parent.TemplateWidth - 100
                Y: =6
          - btnRtPpRaus:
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
                Height: =40
                HoverColor: =clrPrimaer
                HoverFill: =clrPrimaerHell
                OnSelect: |-
                  =If(!varIsLoading && Now() >= varSperreBis && 0 <> ThisItem.StationID,
                      Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));
                      Set(varIsLoading, true);
                      With({z: 0},
                          ClearCollect(colRtTmp, Table({ID: ThisItem.ID, RgID: ThisItem.RgID, St: z, Neu: If(z = 0, 0, Coalesce(Max(Filter(colRtPp, StationID = z), RoutenNr), 0) + 1)}))
                      );
                      ClearCollect(colRtErg, ForAll(colRtTmp As t, {Ok: !IsError(Patch(RG_Pruefpunkte, LookUp(RG_Pruefpunkte, ID = t.ID), {StationID: t.St, RoutenNr: t.Neu}))}));
                      ForAll(colRtTmp As t,
                          With({r: LookUp(colRtRg, ID = t.RgID)},
                              If(r.EF > r.F,
                                  With({e: LookUp(RG_Pruefpunkte, QuelleID = t.ID && RundgangID = r.ID && Fassung = r.EF)},
                                      If(!IsBlank(e.ID), Patch(RG_Pruefpunkte, e, {StationID: t.St, RoutenNr: t.Neu}))
                                  )
                              )
                          );
                          Patch(colRtPp, LookUp(colRtPp, ID = t.ID), {StationID: t.St, RoutenNr: t.Neu})
                      );
                      If(!IsEmpty(Filter(colRtErg, !Ok)), Notify("Nicht alles gespeichert. Bitte „↻ Neu laden“ und erneut versuchen.", NotificationType.Error));
                      Clear(colRtTmp);
                      Set(varIsLoading, false)
                  )
                PressedColor: =clrPrimaer
                PressedFill: =clrPrimaerHell
                RadiusBottomLeft: =6
                RadiusBottomRight: =6
                RadiusTopLeft: =6
                RadiusTopRight: =6
                Size: =12
                Text: ="✕"
                Visible: =varRtSt <> 0
                Width: =44
                X: =Parent.TemplateWidth - 52
                Y: =6
      - conRtLaden:
          Control: GroupContainer@1.5.0
          Variant: ManualLayout
          Properties:
            Fill: =RGBA(255, 255, 255, 0.7)
            Height: =Parent.Height
            Visible: =varIsLoading
            Width: =Parent.Width
          Children:
          - btnRtLadenSperre:
              Control: Classic/Button@2.2.0
              Properties:
                BorderThickness: =0
                Color: =Color.White
                DisabledBorderColor: =clrGesperrtHell
                DisabledColor: =clrGesperrt
                DisabledFill: =RGBA(0, 0, 0, 0)
                Fill: =RGBA(0, 0, 0, 0)
                Font: =Font.'Segoe UI'
                Height: =Parent.Height
                HoverColor: =Color.White
                HoverFill: =RGBA(0, 0, 0, 0)
                PressedColor: =Color.White
                PressedFill: =RGBA(0, 0, 0, 0)
                RadiusBottomLeft: =0
                RadiusBottomRight: =0
                RadiusTopLeft: =0
                RadiusTopRight: =0
                Size: =14
                Text: =""
                Width: =Parent.Width
          - lblRtLadenText:
              Control: Label@2.5.1
              Properties:
                Align: =Align.Center
                Color: =clrPrimaer
                Font: =Font.'Segoe UI'
                FontWeight: =FontWeight.Semibold
                Height: =60
                Size: =18
                Text: =If(varLadeText = "", "Bitte warten …", varLadeText)
                Width: =Parent.Width
                Y: =(Parent.Height - 60) / 2
```

**Kurz erklärt:** Lädt beim Öffnen alle aktiven Rundgänge (ohne Vorlage), ihre aktive Fassung, die Kategorien und Prüfpunkte, je Rundgang eine Abfrage (delegierbar, keine 2000er-Grenze). Ladeanzeige wie im Mängel-Bildschirm.

**Nachprüfen:** `scrRoute.OnVisible` endet auf `Set(varIsLoading; false)`; `galRtPp.Items` = `Sort(Filter(colRtPp; StationID = varRtSt); RoutenNr * 10000000 + RgID * 10000 + Reihe)`; `conRtLaden` ist das letzte Element.

## Schritt 4 – Rundgang Builder: Anzeige im Prüfpunkt-Editor

### 4.1 · neues Steuerelement `lblPStation`

**Wo hin:** in der Strukturansicht **`scrEditor › conEdMitte › conEdP`** markieren → Strg+V.

```yaml
- lblPStation:
    Control: Label@2.5.1
    Properties:
      Align: =Align.Right
      Color: =clrTextGrau
      Font: =Font.'Segoe UI'
      Height: =20
      Size: =11
      Text: |-
        =With({p: LookUp(colP, ID = varAuswahlID)}, If(Coalesce(p.StationID, 0) = 0, "Route: ohne Station", "Route: " & LookUp(RG_Stationen, ID = p.StationID).Title & " · Nr. " & Coalesce(p.RoutenNr, 0)))
      Width: =328
      X: =200
      Y: =0
```

**Kurz erklärt:** Rechts in der Zeile der Überschrift „Frage“ (überdeckt nichts, „Frage“ steht links). Liest die Station direkt aus `RG_Stationen`.

## Schritt 5 – Rundgang Builder: Fassungs-Kopie und Änderungsliste

### 5.1 · `tmrArbeit.OnTimerEnd`

**Pfad:** `scrEditor › tmrArbeit` → OnTimerEnd

```
Set(varArbeitStart; false);;
Set(varIsLoading; true);;
If(varJob = "vorbereiten";
    Set(varLadeText; "Rundgang wird für den Builder vorbereitet …");;
    Concurrent(Refresh(RG_Rundgaenge); Refresh(RG_Bereiche); Refresh(RG_Kategorien); Refresh(RG_Pruefpunkte));;
    Set(varRg; LookUp(RG_Rundgaenge; ID = varRgID));;
    ClearCollect(colVbB; Filter(RG_Bereiche; RundgangID = varRgID));;
    Clear(colVbK);;
    ForAll(colVbB As b; Collect(colVbK; Filter(RG_Kategorien; BereichID = b.ID)));;
    Clear(colVbP);;
    ForAll(colVbK As k; Collect(colVbP; Filter(RG_Pruefpunkte; KategorieID = k.ID)));;
    ClearCollect(colVbErg; ForAll(Filter(colVbB; IsBlank(Fassung)) As b; {Ok: !IsError(Patch(RG_Bereiche; LookUp(RG_Bereiche; ID = b.ID); {Fassung: 1; QuelleID: 0}))}));;
    Collect(colVbErg; ForAll(Filter(colVbK; IsBlank(Fassung) || IsBlank(RundgangID)) As k; {Ok: !IsError(Patch(RG_Kategorien; LookUp(RG_Kategorien; ID = k.ID); {Fassung: 1; RundgangID: varRgID; QuelleID: 0}))}));;
    Collect(colVbErg; ForAll(Filter(colVbP; IsBlank(Fassung) || IsBlank(RundgangID)) As p; {Ok: !IsError(Patch(RG_Pruefpunkte; LookUp(RG_Pruefpunkte; ID = p.ID); {Fassung: 1; RundgangID: varRgID; QuelleID: 0}))}));;
    Set(varPatchFehler; CountRows(Filter(colVbErg; !Ok)) > 0);;
    If(!varPatchFehler;
        If(IsError(Patch(RG_Rundgaenge; LookUp(RG_Rundgaenge; ID = varRgID); {Fassung: 1; EntwurfFassung: 0; EntwurfVon: ""; Status: If(Coalesce(varRg.Aktiv; false); "Aktiv"; "Archiviert")})); Set(varPatchFehler; true))
    );;
    If(varPatchFehler;
        Notify("Vorbereiten unvollständig. Bitte den Rundgang erneut öffnen (das ist gefahrlos)."; NotificationType.Error);;
        Set(varJob; "zurueck");
        Set(varFassung; 1);;
        Set(varJob; varNach);;
        Set(varNach; "")
    )
);;
If(varJob = "neueFassung";
    Set(varLadeText; "Neue Fassung wird angelegt …");;
    Concurrent(Refresh(RG_Rundgaenge); Refresh(RG_Bereiche); Refresh(RG_Kategorien); Refresh(RG_Pruefpunkte));;
    Set(varRg; LookUp(RG_Rundgaenge; ID = varRgID));;
    If(Coalesce(varRg.EntwurfFassung; 0) > 0;
        Set(varFassung; varRg.EntwurfFassung);;
        Set(varSchreibbar; true);;
        Notify("Es gibt schon einen Entwurf – er wird geöffnet."; NotificationType.Information);;
        Set(varJob; "laden");
        ClearCollect(colAlleB; Filter(RG_Bereiche; RundgangID = varRgID));;
        Set(varZielF; Max(Coalesce(Max(colAlleB; Coalesce(Fassung; 0)); 0); Coalesce(First(Sort(Filter(RG_Kategorien; RundgangID = varRgID); Fassung; SortOrder.Descending)).Fassung; 0); Coalesce(First(Sort(Filter(RG_Pruefpunkte; RundgangID = varRgID); Fassung; SortOrder.Descending)).Fassung; 0); fnAktiveFassung(varRg.Fassung)) + 1);;
        Set(varPatchFehler; false);;
        IfError(Patch(RG_Rundgaenge; LookUp(RG_Rundgaenge; ID = varRgID); {EntwurfFassung: varZielF; EntwurfVon: User().FullName}); Set(varPatchFehler; true));;
        If(varPatchFehler;
            Notify("Die neue Fassung konnte nicht angelegt werden. Bitte erneut versuchen."; NotificationType.Error);;
            Set(varJob; "zurueck");
            ClearCollect(colQB; Filter(colAlleB; Coalesce(Fassung; 0) = fnAktiveFassung(varRg.Fassung)));;
            ClearCollect(colQK; Filter(RG_Kategorien; RundgangID = varRgID && Fassung = fnAktiveFassung(varRg.Fassung)));;
            ClearCollect(colQP; Filter(RG_Pruefpunkte; RundgangID = varRgID && Fassung = fnAktiveFassung(varRg.Fassung)));;
            RemoveIf(colQB; !Coalesce(Aktiv; false));;
            RemoveIf(colQK; !Coalesce(Aktiv; false));;
            RemoveIf(colQP; !Coalesce(Aktiv; false));;
            RemoveIf(colQK; IsBlank(LookUp(colQB As b0; b0.ID = BereichID)));;
            RemoveIf(colQP; IsBlank(LookUp(colQK As k0; k0.ID = KategorieID)));;
            Set(varZielR; varRgID);;
            Set(varZielB; 0);;
            Set(varZielK; 0);;
            Set(varZielBAktiv; false);;
            Set(varKopieBehalteR; true);;
            Set(varKopieZusatz; "");;
            Set(varFassung; varZielF);;
            Set(varSchreibbar; true);;
            Set(varKopieNach; "laden");;
            Set(varJob; "kopie")
        )
    )
);;
If(varJob = "quelle";
    Set(varLadeText; "Rundgang wird kopiert …");;
    Concurrent(
        ClearCollect(colQB; Filter(RG_Bereiche; RundgangID = varQuelleR && Fassung = varQuelleF));
        ClearCollect(colQK; Filter(RG_Kategorien; RundgangID = varQuelleR && Fassung = varQuelleF));
        ClearCollect(colQP; Filter(RG_Pruefpunkte; RundgangID = varQuelleR && Fassung = varQuelleF))
    );;
    If(varQuelleNurAktiv;
        RemoveIf(colQB; !Coalesce(Aktiv; false));;
        RemoveIf(colQK; !Coalesce(Aktiv; false));;
        RemoveIf(colQP; !Coalesce(Aktiv; false));;
        RemoveIf(colQK; IsBlank(LookUp(colQB As b0; b0.ID = BereichID)));;
        RemoveIf(colQP; IsBlank(LookUp(colQK As k0; k0.ID = KategorieID)))
    );;
    Set(varZielB; 0);;
    Set(varZielK; 0);;
    Set(varZielBAktiv; false);;
    Set(varKopieBehalteR; true);;
    Set(varKopieZusatz; "");;
    Set(varKopieNach; "laden");;
    Set(varJob; "kopie")
);;
If(varJob = "kopie";
    Set(varLadeText; "Wird kopiert …");;
    ClearCollect(colMapB;
        With({qs: Sort(colQB; RgReihenfolge * 1000000 + ID)};
            ForAll(Sequence(CountRows(qs)) As i;
                With({q: Index(qs; i.Value)};
                    {Alt: q.ID;
                     Neu: IfError(Patch(RG_Bereiche; Defaults(RG_Bereiche); {Title: Left(q.Title & varKopieZusatz; 255); RundgangID: varZielR; Fassung: varZielF; RgReihenfolge: If(varKopieBehalteR; q.RgReihenfolge; Coalesce(Max(colB; RgReihenfolge); 0) + i.Value * 10); Hinweis: q.Hinweis; Aktiv: varZielBAktiv; QuelleID: q.ID; Ausblenden: Coalesce(q.Ausblenden; false)}).ID; 0)}
                )
            )
        )
    );;
    ClearCollect(colMapK;
        With({qs: Sort(colQK; RgReihenfolge * 1000000 + ID)};
            ForAll(Sequence(CountRows(qs)) As i;
                With({q: Index(qs; i.Value)};
                    With({ziel: If(IsEmpty(colQB); varZielB; Coalesce(LookUp(colMapB; Alt = q.BereichID).Neu; 0))};
                        {Alt: q.ID;
                         Neu: If(ziel = 0; 0; IfError(Patch(RG_Kategorien; Defaults(RG_Kategorien); {Title: Left(q.Title & If(IsEmpty(colQB); varKopieZusatz; ""); 255); BereichID: ziel; RundgangID: varZielR; Fassung: varZielF; RgReihenfolge: If(!IsEmpty(colQB) || varKopieBehalteR; q.RgReihenfolge; Coalesce(Max(Filter(colK; BereichID = varZielB); RgReihenfolge); 0) + i.Value * 10); Hinweis: q.Hinweis; Aktiv: true; QuelleID: q.ID}).ID; 0))}
                    )
                )
            )
        )
    );;
    ClearCollect(colMapP;
        With({qs: Sort(colQP; RgReihenfolge * 1000000 + ID)};
            ForAll(Sequence(CountRows(qs)) As i;
                With({q: Index(qs; i.Value)};
                    With({ziel: If(IsEmpty(colQK); varZielK; Coalesce(LookUp(colMapK; Alt = q.KategorieID).Neu; 0))};
                        {Alt: q.ID; BedAlt: Coalesce(q.BedingungPunkt; 0); BedWert: Coalesce(q.BedingungWert; ""); VglAlt: Coalesce(q.VergleichPunkt; 0); Ziel: ziel;
                         Neu: If(ziel = 0; 0; IfError(Patch(RG_Pruefpunkte; Defaults(RG_Pruefpunkte); {Title: Left(q.Title & If(IsEmpty(colQK); varKopieZusatz; ""); 255); KategorieID: ziel; RundgangID: varZielR; Fassung: varZielF; RgReihenfolge: If(!IsEmpty(colQK) || varKopieBehalteR; q.RgReihenfolge; Coalesce(Max(Filter(colP; KategorieID = varZielK); RgReihenfolge); 0) + i.Value * 10); Aktiv: true; QuelleID: q.ID; Eingabetyp: {Value: Coalesce(q.Eingabetyp.Value; "IONIO")}; Pflicht: Coalesce(q.Pflicht; false); Auswahlwerte: q.Auswahlwerte; Einheit: q.Einheit; MinWert: q.MinWert; MaxWert: q.MaxWert; Hinweis: q.Hinweis; FotoMoeglich: Coalesce(q.FotoMoeglich; false); Foto: {Value: fnFotoWert(q.Foto.Value; Coalesce(q.FotoMoeglich; false))}; KommentarPflicht: Coalesce(q.KommentarPflicht; false); Grenzmodus: {Value: fnGrenzmodus(q.Grenzmodus.Value)}; BedingungPunkt: 0; BedingungWert: ""; HinweisBildID: Coalesce(q.HinweisBildID; 0); Abschnitt: Coalesce(q.Abschnitt; ""); Kritisch: Coalesce(q.Kritisch; false); KritischText: Coalesce(q.KritischText; ""); Ansprechpartner: Coalesce(q.Ansprechpartner; ""); Rueckfrage: Coalesce(q.Rueckfrage; false); RueckfrageText: Coalesce(q.RueckfrageText; ""); TextIO: Coalesce(q.TextIO; ""); TextNIO: Coalesce(q.TextNIO; ""); TextAusserhalb: Coalesce(q.TextAusserhalb; ""); TextBegruendet: Coalesce(q.TextBegruendet; ""); TextUnzulaessig: Coalesce(q.TextUnzulaessig; ""); StationID: Coalesce(q.StationID; 0); RoutenNr: Coalesce(q.RoutenNr; 0); NichtMessbar: Coalesce(q.NichtMessbar; false); AbwMax: q.AbwMax; AbwProzent: Coalesce(q.AbwProzent; false); NurSteigend: Coalesce(q.NurSteigend; false); VergleichPunkt: 0; VergleichTol: q.VergleichTol; AnleitungID: Coalesce(q.AnleitungID; 0); ZugangscodeID: Coalesce(q.ZugangscodeID; 0)}).ID; 0))}
                    )
                )
            )
        )
    );;
    ClearCollect(colBedErg;
        ForAll(Filter(colMapP; BedAlt <> 0 && Neu <> 0) As m;
            With({a: LookUp(colMapP As m2; m2.Alt = m.BedAlt)};
                With({neuA: If(!IsBlank(a) && a.Ziel = m.Ziel; a.Neu; IsBlank(a) && LookUp(colP As p0; p0.ID = m.BedAlt).KategorieID = m.Ziel; m.BedAlt; 0)};
                    {Ok: If(neuA = 0; true; !IsError(Patch(RG_Pruefpunkte; LookUp(RG_Pruefpunkte; ID = m.Neu); {BedingungPunkt: neuA; BedingungWert: m.BedWert})))}
                )
            )
        )
    );;
    ClearCollect(colVglErg;
        ForAll(Filter(colMapP; VglAlt <> 0 && Neu <> 0) As m;
            With({a: LookUp(colMapP As m2; m2.Alt = m.VglAlt)};
                With({neuA: If(!IsBlank(a) && a.Ziel = m.Ziel; a.Neu; IsBlank(a) && LookUp(colP As p0; p0.ID = m.VglAlt).KategorieID = m.Ziel; m.VglAlt; 0)};
                    {Ok: If(neuA = 0; true; !IsError(Patch(RG_Pruefpunkte; LookUp(RG_Pruefpunkte; ID = m.Neu); {VergleichPunkt: neuA})))}
                )
            )
        )
    );;
    Set(varKopieFehler; CountRows(Filter(colMapB; Neu = 0)) + CountRows(Filter(colMapK; Neu = 0)) + CountRows(Filter(colMapP; Neu = 0)) + CountRows(Filter(colBedErg; !Ok)) + CountRows(Filter(colVglErg; !Ok)));;
    If(varKopieFehler > 0 && varKopieNach = "laden";
        If(Coalesce(LookUp(RG_Rundgaenge; ID = varZielR).Fassung; 0) = 0 || varZielF <> fnAktiveFassung(LookUp(RG_Rundgaenge; ID = varZielR).Fassung);
            Remove(RG_Pruefpunkte; Filter(RG_Pruefpunkte; RundgangID = varZielR && Fassung = varZielF));;
            Remove(RG_Kategorien; Filter(RG_Kategorien; RundgangID = varZielR && Fassung = varZielF));;
            Remove(RG_Bereiche; Filter(RG_Bereiche; RundgangID = varZielR && Fassung = varZielF))
        );;
        If(Coalesce(LookUp(RG_Rundgaenge; ID = varZielR).Fassung; 0) > 0 && varZielF <> fnAktiveFassung(LookUp(RG_Rundgaenge; ID = varZielR).Fassung);
            If(IsError(Patch(RG_Rundgaenge; LookUp(RG_Rundgaenge; ID = varZielR); {EntwurfFassung: 0; EntwurfVon: ""})); Set(varPatchFehler; true))
        );;
        Notify("Kopieren fehlgeschlagen (" & varKopieFehler & " Teile fehlen). Der Entwurf wurde zurückgenommen. Bitte erneut versuchen."; NotificationType.Error);;
        Set(varJob; "zurueck");
        varKopieFehler > 0;
        Notify("Kopieren unvollständig: " & varKopieFehler & " Teile fehlen. Bitte die Gliederung prüfen."; NotificationType.Error);;
        Set(varJob; varKopieNach);
        Notify("Kopiert: " & CountRows(colMapP) & " Prüfpunkte."; NotificationType.Success);;
        Set(varJob; varKopieNach)
    )
);;
If(varJob = "laden";
    Set(varLadeText; "Rundgang wird geladen …");;
    Concurrent(Refresh(RG_Rundgaenge); Refresh(RG_Bereiche); Refresh(RG_Kategorien); Refresh(RG_Pruefpunkte); Refresh(RG_Plan));;
    Set(varRg; LookUp(RG_Rundgaenge; ID = varRgID));;
    Set(varIstVorlage; fnStatus(varRg.Status; varRg.Aktiv) = "Vorlage");;
    Concurrent(
        ClearCollect(colB; Filter(RG_Bereiche; RundgangID = varRgID && Fassung = varFassung));
        ClearCollect(colK; Filter(RG_Kategorien; RundgangID = varRgID && Fassung = varFassung));
        ClearCollect(colP; Filter(RG_Pruefpunkte; RundgangID = varRgID && Fassung = varFassung))
    );;
    ClearCollect(colPlanR; Filter(RG_Plan; RundgangID = varRgID));;
    Refresh(RG_Anleitungen);;
    ClearCollect(colAnlAktiv; ShowColumns(Filter(RG_Anleitungen; Aktiv = true); ID));;
    Set(varAktivRest; false);;
    If(varSchreibbar && !varIstVorlage && Coalesce(varRg.EntwurfFassung; 0) <> varFassung;
        Set(varSchreibbar; false);;
        Notify("Dieser Entwurf ist nicht mehr offen. Er wird nur zum Lesen gezeigt."; NotificationType.Warning)
    );;
    If(varSchreibbar && !varIstVorlage && CountRows(Filter(colB; Coalesce(Aktiv; false))) > 0;
        Set(varSchreibbar; false);;
        Set(varAktivRest; true);;
        Notify("Das Aktivieren dieser Fassung ist unvollständig. Bitte oben „Aktivieren …“ erneut tippen."; NotificationType.Error)
    );;
    If(!varSchreibbar && !varAktivRest;
        RemoveIf(colB; !Coalesce(Aktiv; false));;
        RemoveIf(colK; !Coalesce(Aktiv; false));;
        RemoveIf(colP; !Coalesce(Aktiv; false));;
        RemoveIf(colK; IsBlank(LookUp(colB As b0; b0.ID = BereichID)));;
        RemoveIf(colP; IsBlank(LookUp(colK As k0; k0.ID = KategorieID)))
    );;
    Set(varGespeichertText; "");;
    With({b1: First(Sort(colB; RgReihenfolge * 1000000 + ID))};
        If(IsBlank(b1);
            Set(varAuswahlEbene; 0);;
            Set(varAuswahlID; 0);;
            Set(varCtxB; 0);;
            Set(varCtxK; 0);;
            Set(varFrage; "");;
            Reset(txtBName);;
            Reset(txtKName);;
            Reset(ddKBereich);;
            Reset(txtPFrage);;
            Reset(txtPEinheit);;
            Reset(txtPMin);;
            Reset(txtPMax);;
            Reset(txtPWerte);;
            Reset(txtPHinweis);;
            Reset(ddPKategorie);;
            Reset(ddPBedA);;
            Reset(ddPBedW);;
            Reset(txtPAbschnitt);;
            Reset(txtPTextIO);;
            Reset(txtPTextNIO);
            Set(varAuswahlEbene; 1);;
            Set(varAuswahlID; b1.ID);;
            Set(varCtxB; b1.ID);;
            Set(varCtxK; 0);;
            Set(varFrage; "");;
            Reset(txtBName);;
            Reset(txtKName);;
            Reset(ddKBereich);;
            Reset(txtPFrage);;
            Reset(txtPEinheit);;
            Reset(txtPMin);;
            Reset(txtPMax);;
            Reset(txtPWerte);;
            Reset(txtPHinweis);;
            Reset(ddPKategorie);;
            Reset(ddPBedA);;
            Reset(ddPBedW);;
            Reset(txtPAbschnitt);;
            Reset(txtPTextIO);;
            Reset(txtPTextNIO)
        )
    );;
    Set(varJob; "")
);;
If(varJob = "auswahl";
    Concurrent(
        ClearCollect(colB; Filter(RG_Bereiche; RundgangID = varRgID && Fassung = varFassung));
        ClearCollect(colK; Filter(RG_Kategorien; RundgangID = varRgID && Fassung = varFassung));
        ClearCollect(colP; Filter(RG_Pruefpunkte; RundgangID = varRgID && Fassung = varFassung))
    );;
    If(!IsEmpty(colQB);
        With({n: First(colMapB).Neu}; If(n > 0; Set(varAuswahlEbene; 1);; Set(varAuswahlID; n);; Set(varCtxB; n);; Set(varCtxK; 0);; Set(varFrage; "");; Reset(txtBName);; Reset(txtKName);; Reset(ddKBereich);; Reset(txtPFrage);; Reset(txtPEinheit);; Reset(txtPMin);; Reset(txtPMax);; Reset(txtPWerte);; Reset(txtPHinweis);; Reset(ddPKategorie);; Reset(ddPBedA);; Reset(ddPBedW);; Reset(txtPAbschnitt);; Reset(txtPTextIO);; Reset(txtPTextNIO)));
        !IsEmpty(colQK);
        With({n: First(colMapK).Neu}; If(n > 0; Set(varAuswahlEbene; 2);; Set(varAuswahlID; n);; Set(varCtxB; varZielB);; Set(varCtxK; n);; Set(varFrage; "");; Reset(txtBName);; Reset(txtKName);; Reset(ddKBereich);; Reset(txtPFrage);; Reset(txtPEinheit);; Reset(txtPMin);; Reset(txtPMax);; Reset(txtPWerte);; Reset(txtPHinweis);; Reset(ddPKategorie);; Reset(ddPBedA);; Reset(ddPBedW);; Reset(txtPAbschnitt);; Reset(txtPTextIO);; Reset(txtPTextNIO)));
        With({n: First(colMapP).Neu}; If(n > 0; Set(varAuswahlEbene; 3);; Set(varAuswahlID; n);; Set(varCtxB; LookUp(colK; ID = varZielK).BereichID);; Set(varCtxK; varZielK);; Set(varFrage; "");; Reset(txtBName);; Reset(txtKName);; Reset(ddKBereich);; Reset(txtPFrage);; Reset(txtPEinheit);; Reset(txtPMin);; Reset(txtPMax);; Reset(txtPWerte);; Reset(txtPHinweis);; Reset(ddPKategorie);; Reset(ddPBedA);; Reset(ddPBedW);; Reset(txtPAbschnitt);; Reset(txtPTextIO);; Reset(txtPTextNIO)))
    );;
    Set(varJob; "")
);;
If(varJob = "aktivieren";
    Set(varLadeText; "Fassung wird aktiviert …");;
    Concurrent(Refresh(RG_Rundgaenge); Refresh(RG_Bereiche); Refresh(RG_Kategorien));;
    Set(varRg; LookUp(RG_Rundgaenge; ID = varRgID));;
    If(Coalesce(varRg.EntwurfFassung; 0) <> varFassung;
        Notify("Dieser Entwurf wurde inzwischen schon aktiviert oder verworfen. Die Übersicht wird neu geladen."; NotificationType.Error);;
        Set(varJob; "zurueck");
        ClearCollect(colAktB; Filter(RG_Bereiche; RundgangID = varRgID));;
        ClearCollect(colAktK; Filter(RG_Kategorien; RundgangID = varRgID));;
        ClearCollect(colAltB; Filter(colAktB; Coalesce(Aktiv; false) && Coalesce(Fassung; 0) <> varFassung));;
        ClearCollect(colAltK; Filter(colAktK; Coalesce(Aktiv; false) && Coalesce(Fassung; 0) <> varFassung));;
        ClearCollect(colNeuB; Filter(colAktB; Coalesce(Fassung; 0) = varFassung));;
        ClearCollect(colAktErg; ForAll(colAltB As b; {Ok: !IsError(Patch(RG_Bereiche; LookUp(RG_Bereiche; ID = b.ID); {Aktiv: false}))}));;
        Collect(colAktErg; ForAll(colAltK As k; {Ok: !IsError(Patch(RG_Kategorien; LookUp(RG_Kategorien; ID = k.ID); {Aktiv: false}))}));;
        Set(varPatchFehler; CountRows(Filter(colAktErg; !Ok)) > 0);;
        If(!varPatchFehler;
            Collect(colAktErg; ForAll(colNeuB As b; {Ok: !IsError(Patch(RG_Bereiche; LookUp(RG_Bereiche; ID = b.ID); {Aktiv: true}))}));;
            Set(varPatchFehler; CountRows(Filter(colAktErg; !Ok)) > 0)
        );;
        Refresh(RG_Bereiche);;
        ClearCollect(colAktB; Filter(RG_Bereiche; RundgangID = varRgID));;
        If(!varPatchFehler && CountRows(Filter(colAktB; Coalesce(Aktiv; false) && Coalesce(Fassung; 0) <> varFassung)) = 0 && CountRows(Filter(colAktB; Coalesce(Aktiv; false) && Coalesce(Fassung; 0) = varFassung)) = CountRows(colNeuB);
            If(IsError(Patch(RG_Rundgaenge; LookUp(RG_Rundgaenge; ID = varRgID); {Fassung: varFassung; EntwurfFassung: 0; EntwurfVon: ""; Status: "Aktiv"; Aktiv: true})); Set(varPatchFehler; true));
            Set(varPatchFehler; true)
        );;
        If(varPatchFehler;
            Notify("Aktivieren unvollständig. Bitte noch einmal „Aktivieren …“ tippen – das ist gefahrlos."; NotificationType.Error);;
            Set(varSchreibbar; false);;
            Set(varAktivRest; true);;
            Set(varJob; "");
            Notify("Fassung " & varFassung & " ist aktiv. Laufende Rundgänge von heute werden mit der alten Fassung beendet."; NotificationType.Success);;
            Set(varJob; "zurueck")
        )
    )
);;
If(varJob = "zurueck";
    Set(varJob; "");;
    Set(varIsLoading; false);;
    Navigate(scrListe; ScreenTransition.None)
);;
Set(varIsLoading; false)
```

```diff
- … det; ""); TextUnzulaessig: Coalesce(q.TextUnzulaessig; ""); NichtMessbar: Coalesce(q.NichtMessbar; false); AbwMax: q.AbwMax; AbwProzent: Coalesce(q.AbwProzent; false); NurSteigend: …
+ … det; ""); TextUnzulaessig: Coalesce(q.TextUnzulaessig; ""); StationID: Coalesce(q.StationID; 0); RoutenNr: Coalesce(q.RoutenNr; 0); NichtMessbar: Coalesce(q.NichtMessbar; false); A …
```

**Kurz erklärt:** Neue Fassung/Kopie übernimmt `StationID` und `RoutenNr` (sonst fiele die Route bei jeder neuen Fassung weg).

**Nachprüfen:** endet auf `Set(varIsLoading; false)`

### 5.2 · `galAkt.Items`

**Pfad:** `scrEditor › conAkt › conAktKarte › galAkt` → Items

```
Ungroup(
    Table(
        {T: ForAll(Filter(colP As p; IsBlank(LookUp(colAltP As a; a.ID = p.QuelleID))) As p; {Art: "neu"; Text: p.Title})};
        {T: ForAll(Filter(colP As p; With({a: LookUp(colAltP As a0; a0.ID = p.QuelleID)}; !IsBlank(a) && (p.Title <> a.Title || Coalesce(p.Eingabetyp.Value; "") <> Coalesce(a.Eingabetyp.Value; "") || Coalesce(p.Pflicht; false) <> Coalesce(a.Pflicht; false) || Coalesce(p.Auswahlwerte; "") <> Coalesce(a.Auswahlwerte; "") || Coalesce(p.Einheit; "") <> Coalesce(a.Einheit; "") || Coalesce(p.MinWert; -999999) <> Coalesce(a.MinWert; -999999) || Coalesce(p.MaxWert; -999999) <> Coalesce(a.MaxWert; -999999) || Coalesce(p.Hinweis; "") <> Coalesce(a.Hinweis; "") || fnFotoWert(p.Foto.Value; Coalesce(p.FotoMoeglich; false)) <> fnFotoWert(a.Foto.Value; Coalesce(a.FotoMoeglich; false)) || Coalesce(p.KommentarPflicht; false) <> Coalesce(a.KommentarPflicht; false) || fnGrenzmodus(p.Grenzmodus.Value) <> fnGrenzmodus(a.Grenzmodus.Value) || Coalesce(p.BedingungWert; "") <> Coalesce(a.BedingungWert; "") || Coalesce(LookUp(colP As b0; b0.ID = p.BedingungPunkt).QuelleID; 0) <> Coalesce(a.BedingungPunkt; 0) || Coalesce(p.HinweisBildID; 0) <> Coalesce(a.HinweisBildID; 0) || Coalesce(LookUp(colK As k0; k0.ID = p.KategorieID).QuelleID; 0) <> a.KategorieID || Trim(Coalesce(p.Abschnitt; "")) <> Trim(Coalesce(a.Abschnitt; "")) || Coalesce(p.Kritisch; false) <> Coalesce(a.Kritisch; false) || Coalesce(p.KritischText; "") <> Coalesce(a.KritischText; "") || Coalesce(p.Ansprechpartner; "") <> Coalesce(a.Ansprechpartner; "") || Coalesce(p.Rueckfrage; false) <> Coalesce(a.Rueckfrage; false) || Coalesce(p.RueckfrageText; "") <> Coalesce(a.RueckfrageText; "") || Coalesce(p.TextIO; "") <> Coalesce(a.TextIO; "") || Coalesce(p.TextNIO; "") <> Coalesce(a.TextNIO; "") || Coalesce(p.TextAusserhalb; "") <> Coalesce(a.TextAusserhalb; "") || Coalesce(p.TextBegruendet; "") <> Coalesce(a.TextBegruendet; "") || Coalesce(p.TextUnzulaessig; "") <> Coalesce(a.TextUnzulaessig; "") || Coalesce(p.StationID; 0) <> Coalesce(a.StationID; 0) || Coalesce(p.RoutenNr; 0) <> Coalesce(a.RoutenNr; 0) || Coalesce(p.NichtMessbar; false) <> Coalesce(a.NichtMessbar; false) || Coalesce(p.AbwMax; -999999) <> Coalesce(a.AbwMax; -999999) || Coalesce(p.AbwProzent; false) <> Coalesce(a.AbwProzent; false) || Coalesce(p.NurSteigend; false) <> Coalesce(a.NurSteigend; false) || Coalesce(p.VergleichTol; 0) <> Coalesce(a.VergleichTol; 0) || Coalesce(LookUp(colP As v0; v0.ID = p.VergleichPunkt).QuelleID; 0) <> Coalesce(a.VergleichPunkt; 0) || Coalesce(p.AnleitungID; 0) <> Coalesce(a.AnleitungID; 0) || Coalesce(p.ZugangscodeID; 0) <> Coalesce(a.ZugangscodeID; 0)))) As p; {Art: "geändert"; Text: p.Title})};
        {T: ForAll(Filter(colAltP As a; IsBlank(LookUp(colP As p; p.QuelleID = a.ID))) As a; {Art: "entfernt"; Text: a.Title})}
    );
    T
)
```

```diff
- … essig; "") <> Coalesce(a.TextUnzulaessig; "") || Coalesce(p.NichtMessbar; false) <> Coalesce(a.NichtMessbar; false) || Coalesce(p.AbwMax; -999999) <> Coalesce(a.AbwMax; -999999) || …
+ … essig; "") <> Coalesce(a.TextUnzulaessig; "") || Coalesce(p.StationID; 0) <> Coalesce(a.StationID; 0) || Coalesce(p.RoutenNr; 0) <> Coalesce(a.RoutenNr; 0) || Coalesce(p.NichtMessb …
```

**Kurz erklärt:** Geänderte Station/Nr. zählt als Änderung vor dem Aktivieren.

**Nachprüfen:** endet auf `)`

## Hinweise

- **Sortier-Schlüssel:** innerhalb einer Station `RoutenNr`, bei gleicher Nr. Rundgang-ID und Reihenfolge im Rundgang. ▲/▼ nummeriert die Station dabei 1…n durch, geschrieben werden nur geänderte Zeilen (meist 2).
- Ein Prüfpunkt, der erst im Entwurf neu angelegt wurde, erscheint hier erst nach dem Aktivieren (die Route zeigt aktive Fassungen).
- Inaktive Stationen bleiben in der Liste (grau), sind aber kein Ziel für „→“. Paket 40 blendet sie in der App aus.

## Test

| # | Schritt | erwartet |
|---|---|---|
| T1 | Builder → Übersicht → „🧭 Route ›“ | Bildschirm lädt, links „Ohne Station (n)“ mit allen Prüfpunkten (vor der Startbefüllung) |
| T2 | „+ Neue Station“, Name „Test Raum A“, Hinweis eintragen | Station oben in der Liste, Name/Hinweis gespeichert (nach „↻ Neu laden“ noch da) |
| T3 | Zweite Station „Test Raum B“, ▲/▼ an beiden | Reihenfolge tauscht, Nummern 1., 2. … |
| T4 | „Ohne Station“ → Ziel „Test Raum A“ → bei 3 Prüfpunkten aus 2 Rundgängen „→“ | Zähler „Test Raum A (3)“, rechts Nr. 1–3 mit Rundgang-Kennzeichen |
| T5 | In „Test Raum A“ ▲/▼ | Nr. tauschen, nach „↻ Neu laden“ gleich |
| T6 | „✕“ an einem Punkt | Punkt wieder unter „Ohne Station“ |
| T7 | Prüfpunkt aus T4 im Editor öffnen | oben rechts „Route: Test Raum A · Nr. …“ |
| T8 | Rundgang aus T4 bearbeiten (Entwurf anlegen), in Route einen seiner Punkte verschieben, Entwurf aktivieren, Route neu laden | Verschiebung bleibt erhalten |
| T9 | Neue Fassung anlegen (ohne Route-Änderung) | Station/Nr. in der neuen Fassung gleich |
| T10 | Station inaktiv schalten | grau „· inaktiv“, nicht mehr in „schiebt nach“ |
| T11 | Aufräumen: Test-Stationen inaktiv setzen und Punkte mit „✕“ herausnehmen (oder in SharePoint löschen) | – |

## Nachprüf-Liste (nach dem Einsetzen)

- Builder hat den Bildschirm **`scrRoute`** mit 29 Elementen (Kopf, Stationsliste, Bearbeiten, Prüfpunkt-Liste, Ladeanzeige).
- `conLiKopf` enthält `btnLiRoute`. `conEdP` enthält `lblPStation`.
- `tmrArbeit.OnTimerEnd` enthält `StationID: Coalesce(q.StationID; 0); RoutenNr: Coalesce(q.RoutenNr; 0)`.
- Keine roten Fehler. Sonst: `RG_Stationen` hinzugefügt? `RG_Pruefpunkte` aktualisiert?

## Rückweg

`scrRoute`, `btnLiRoute`, `lblPStation` löschen, die beiden Properties aus dem Anhang zurücksetzen. Liste und Spalten können bleiben.

## Anhang – Vorher-Fassungen

**Rundgang Builder `tmrArbeit.OnTimerEnd` vorher**

```
Set(varArbeitStart; false);;
Set(varIsLoading; true);;
If(varJob = "vorbereiten";
    Set(varLadeText; "Rundgang wird für den Builder vorbereitet …");;
    Concurrent(Refresh(RG_Rundgaenge); Refresh(RG_Bereiche); Refresh(RG_Kategorien); Refresh(RG_Pruefpunkte));;
    Set(varRg; LookUp(RG_Rundgaenge; ID = varRgID));;
    ClearCollect(colVbB; Filter(RG_Bereiche; RundgangID = varRgID));;
    Clear(colVbK);;
    ForAll(colVbB As b; Collect(colVbK; Filter(RG_Kategorien; BereichID = b.ID)));;
    Clear(colVbP);;
    ForAll(colVbK As k; Collect(colVbP; Filter(RG_Pruefpunkte; KategorieID = k.ID)));;
    ClearCollect(colVbErg; ForAll(Filter(colVbB; IsBlank(Fassung)) As b; {Ok: !IsError(Patch(RG_Bereiche; LookUp(RG_Bereiche; ID = b.ID); {Fassung: 1; QuelleID: 0}))}));;
    Collect(colVbErg; ForAll(Filter(colVbK; IsBlank(Fassung) || IsBlank(RundgangID)) As k; {Ok: !IsError(Patch(RG_Kategorien; LookUp(RG_Kategorien; ID = k.ID); {Fassung: 1; RundgangID: varRgID; QuelleID: 0}))}));;
    Collect(colVbErg; ForAll(Filter(colVbP; IsBlank(Fassung) || IsBlank(RundgangID)) As p; {Ok: !IsError(Patch(RG_Pruefpunkte; LookUp(RG_Pruefpunkte; ID = p.ID); {Fassung: 1; RundgangID: varRgID; QuelleID: 0}))}));;
    Set(varPatchFehler; CountRows(Filter(colVbErg; !Ok)) > 0);;
    If(!varPatchFehler;
        If(IsError(Patch(RG_Rundgaenge; LookUp(RG_Rundgaenge; ID = varRgID); {Fassung: 1; EntwurfFassung: 0; EntwurfVon: ""; Status: If(Coalesce(varRg.Aktiv; false); "Aktiv"; "Archiviert")})); Set(varPatchFehler; true))
    );;
    If(varPatchFehler;
        Notify("Vorbereiten unvollständig. Bitte den Rundgang erneut öffnen (das ist gefahrlos)."; NotificationType.Error);;
        Set(varJob; "zurueck");
        Set(varFassung; 1);;
        Set(varJob; varNach);;
        Set(varNach; "")
    )
);;
If(varJob = "neueFassung";
    Set(varLadeText; "Neue Fassung wird angelegt …");;
    Concurrent(Refresh(RG_Rundgaenge); Refresh(RG_Bereiche); Refresh(RG_Kategorien); Refresh(RG_Pruefpunkte));;
    Set(varRg; LookUp(RG_Rundgaenge; ID = varRgID));;
    If(Coalesce(varRg.EntwurfFassung; 0) > 0;
        Set(varFassung; varRg.EntwurfFassung);;
        Set(varSchreibbar; true);;
        Notify("Es gibt schon einen Entwurf – er wird geöffnet."; NotificationType.Information);;
        Set(varJob; "laden");
        ClearCollect(colAlleB; Filter(RG_Bereiche; RundgangID = varRgID));;
        Set(varZielF; Max(Coalesce(Max(colAlleB; Coalesce(Fassung; 0)); 0); Coalesce(First(Sort(Filter(RG_Kategorien; RundgangID = varRgID); Fassung; SortOrder.Descending)).Fassung; 0); Coalesce(First(Sort(Filter(RG_Pruefpunkte; RundgangID = varRgID); Fassung; SortOrder.Descending)).Fassung; 0); fnAktiveFassung(varRg.Fassung)) + 1);;
        Set(varPatchFehler; false);;
        IfError(Patch(RG_Rundgaenge; LookUp(RG_Rundgaenge; ID = varRgID); {EntwurfFassung: varZielF; EntwurfVon: User().FullName}); Set(varPatchFehler; true));;
        If(varPatchFehler;
            Notify("Die neue Fassung konnte nicht angelegt werden. Bitte erneut versuchen."; NotificationType.Error);;
            Set(varJob; "zurueck");
            ClearCollect(colQB; Filter(colAlleB; Coalesce(Fassung; 0) = fnAktiveFassung(varRg.Fassung)));;
            ClearCollect(colQK; Filter(RG_Kategorien; RundgangID = varRgID && Fassung = fnAktiveFassung(varRg.Fassung)));;
            ClearCollect(colQP; Filter(RG_Pruefpunkte; RundgangID = varRgID && Fassung = fnAktiveFassung(varRg.Fassung)));;
            RemoveIf(colQB; !Coalesce(Aktiv; false));;
            RemoveIf(colQK; !Coalesce(Aktiv; false));;
            RemoveIf(colQP; !Coalesce(Aktiv; false));;
            RemoveIf(colQK; IsBlank(LookUp(colQB As b0; b0.ID = BereichID)));;
            RemoveIf(colQP; IsBlank(LookUp(colQK As k0; k0.ID = KategorieID)));;
            Set(varZielR; varRgID);;
            Set(varZielB; 0);;
            Set(varZielK; 0);;
            Set(varZielBAktiv; false);;
            Set(varKopieBehalteR; true);;
            Set(varKopieZusatz; "");;
            Set(varFassung; varZielF);;
            Set(varSchreibbar; true);;
            Set(varKopieNach; "laden");;
            Set(varJob; "kopie")
        )
    )
);;
If(varJob = "quelle";
    Set(varLadeText; "Rundgang wird kopiert …");;
    Concurrent(
        ClearCollect(colQB; Filter(RG_Bereiche; RundgangID = varQuelleR && Fassung = varQuelleF));
        ClearCollect(colQK; Filter(RG_Kategorien; RundgangID = varQuelleR && Fassung = varQuelleF));
        ClearCollect(colQP; Filter(RG_Pruefpunkte; RundgangID = varQuelleR && Fassung = varQuelleF))
    );;
    If(varQuelleNurAktiv;
        RemoveIf(colQB; !Coalesce(Aktiv; false));;
        RemoveIf(colQK; !Coalesce(Aktiv; false));;
        RemoveIf(colQP; !Coalesce(Aktiv; false));;
        RemoveIf(colQK; IsBlank(LookUp(colQB As b0; b0.ID = BereichID)));;
        RemoveIf(colQP; IsBlank(LookUp(colQK As k0; k0.ID = KategorieID)))
    );;
    Set(varZielB; 0);;
    Set(varZielK; 0);;
    Set(varZielBAktiv; false);;
    Set(varKopieBehalteR; true);;
    Set(varKopieZusatz; "");;
    Set(varKopieNach; "laden");;
    Set(varJob; "kopie")
);;
If(varJob = "kopie";
    Set(varLadeText; "Wird kopiert …");;
    ClearCollect(colMapB;
        With({qs: Sort(colQB; RgReihenfolge * 1000000 + ID)};
            ForAll(Sequence(CountRows(qs)) As i;
                With({q: Index(qs; i.Value)};
                    {Alt: q.ID;
                     Neu: IfError(Patch(RG_Bereiche; Defaults(RG_Bereiche); {Title: Left(q.Title & varKopieZusatz; 255); RundgangID: varZielR; Fassung: varZielF; RgReihenfolge: If(varKopieBehalteR; q.RgReihenfolge; Coalesce(Max(colB; RgReihenfolge); 0) + i.Value * 10); Hinweis: q.Hinweis; Aktiv: varZielBAktiv; QuelleID: q.ID; Ausblenden: Coalesce(q.Ausblenden; false)}).ID; 0)}
                )
            )
        )
    );;
    ClearCollect(colMapK;
        With({qs: Sort(colQK; RgReihenfolge * 1000000 + ID)};
            ForAll(Sequence(CountRows(qs)) As i;
                With({q: Index(qs; i.Value)};
                    With({ziel: If(IsEmpty(colQB); varZielB; Coalesce(LookUp(colMapB; Alt = q.BereichID).Neu; 0))};
                        {Alt: q.ID;
                         Neu: If(ziel = 0; 0; IfError(Patch(RG_Kategorien; Defaults(RG_Kategorien); {Title: Left(q.Title & If(IsEmpty(colQB); varKopieZusatz; ""); 255); BereichID: ziel; RundgangID: varZielR; Fassung: varZielF; RgReihenfolge: If(!IsEmpty(colQB) || varKopieBehalteR; q.RgReihenfolge; Coalesce(Max(Filter(colK; BereichID = varZielB); RgReihenfolge); 0) + i.Value * 10); Hinweis: q.Hinweis; Aktiv: true; QuelleID: q.ID}).ID; 0))}
                    )
                )
            )
        )
    );;
    ClearCollect(colMapP;
        With({qs: Sort(colQP; RgReihenfolge * 1000000 + ID)};
            ForAll(Sequence(CountRows(qs)) As i;
                With({q: Index(qs; i.Value)};
                    With({ziel: If(IsEmpty(colQK); varZielK; Coalesce(LookUp(colMapK; Alt = q.KategorieID).Neu; 0))};
                        {Alt: q.ID; BedAlt: Coalesce(q.BedingungPunkt; 0); BedWert: Coalesce(q.BedingungWert; ""); VglAlt: Coalesce(q.VergleichPunkt; 0); Ziel: ziel;
                         Neu: If(ziel = 0; 0; IfError(Patch(RG_Pruefpunkte; Defaults(RG_Pruefpunkte); {Title: Left(q.Title & If(IsEmpty(colQK); varKopieZusatz; ""); 255); KategorieID: ziel; RundgangID: varZielR; Fassung: varZielF; RgReihenfolge: If(!IsEmpty(colQK) || varKopieBehalteR; q.RgReihenfolge; Coalesce(Max(Filter(colP; KategorieID = varZielK); RgReihenfolge); 0) + i.Value * 10); Aktiv: true; QuelleID: q.ID; Eingabetyp: {Value: Coalesce(q.Eingabetyp.Value; "IONIO")}; Pflicht: Coalesce(q.Pflicht; false); Auswahlwerte: q.Auswahlwerte; Einheit: q.Einheit; MinWert: q.MinWert; MaxWert: q.MaxWert; Hinweis: q.Hinweis; FotoMoeglich: Coalesce(q.FotoMoeglich; false); Foto: {Value: fnFotoWert(q.Foto.Value; Coalesce(q.FotoMoeglich; false))}; KommentarPflicht: Coalesce(q.KommentarPflicht; false); Grenzmodus: {Value: fnGrenzmodus(q.Grenzmodus.Value)}; BedingungPunkt: 0; BedingungWert: ""; HinweisBildID: Coalesce(q.HinweisBildID; 0); Abschnitt: Coalesce(q.Abschnitt; ""); Kritisch: Coalesce(q.Kritisch; false); KritischText: Coalesce(q.KritischText; ""); Ansprechpartner: Coalesce(q.Ansprechpartner; ""); Rueckfrage: Coalesce(q.Rueckfrage; false); RueckfrageText: Coalesce(q.RueckfrageText; ""); TextIO: Coalesce(q.TextIO; ""); TextNIO: Coalesce(q.TextNIO; ""); TextAusserhalb: Coalesce(q.TextAusserhalb; ""); TextBegruendet: Coalesce(q.TextBegruendet; ""); TextUnzulaessig: Coalesce(q.TextUnzulaessig; ""); NichtMessbar: Coalesce(q.NichtMessbar; false); AbwMax: q.AbwMax; AbwProzent: Coalesce(q.AbwProzent; false); NurSteigend: Coalesce(q.NurSteigend; false); VergleichPunkt: 0; VergleichTol: q.VergleichTol; AnleitungID: Coalesce(q.AnleitungID; 0); ZugangscodeID: Coalesce(q.ZugangscodeID; 0)}).ID; 0))}
                    )
                )
            )
        )
    );;
    ClearCollect(colBedErg;
        ForAll(Filter(colMapP; BedAlt <> 0 && Neu <> 0) As m;
            With({a: LookUp(colMapP As m2; m2.Alt = m.BedAlt)};
                With({neuA: If(!IsBlank(a) && a.Ziel = m.Ziel; a.Neu; IsBlank(a) && LookUp(colP As p0; p0.ID = m.BedAlt).KategorieID = m.Ziel; m.BedAlt; 0)};
                    {Ok: If(neuA = 0; true; !IsError(Patch(RG_Pruefpunkte; LookUp(RG_Pruefpunkte; ID = m.Neu); {BedingungPunkt: neuA; BedingungWert: m.BedWert})))}
                )
            )
        )
    );;
    ClearCollect(colVglErg;
        ForAll(Filter(colMapP; VglAlt <> 0 && Neu <> 0) As m;
            With({a: LookUp(colMapP As m2; m2.Alt = m.VglAlt)};
                With({neuA: If(!IsBlank(a) && a.Ziel = m.Ziel; a.Neu; IsBlank(a) && LookUp(colP As p0; p0.ID = m.VglAlt).KategorieID = m.Ziel; m.VglAlt; 0)};
                    {Ok: If(neuA = 0; true; !IsError(Patch(RG_Pruefpunkte; LookUp(RG_Pruefpunkte; ID = m.Neu); {VergleichPunkt: neuA})))}
                )
            )
        )
    );;
    Set(varKopieFehler; CountRows(Filter(colMapB; Neu = 0)) + CountRows(Filter(colMapK; Neu = 0)) + CountRows(Filter(colMapP; Neu = 0)) + CountRows(Filter(colBedErg; !Ok)) + CountRows(Filter(colVglErg; !Ok)));;
    If(varKopieFehler > 0 && varKopieNach = "laden";
        If(Coalesce(LookUp(RG_Rundgaenge; ID = varZielR).Fassung; 0) = 0 || varZielF <> fnAktiveFassung(LookUp(RG_Rundgaenge; ID = varZielR).Fassung);
            Remove(RG_Pruefpunkte; Filter(RG_Pruefpunkte; RundgangID = varZielR && Fassung = varZielF));;
            Remove(RG_Kategorien; Filter(RG_Kategorien; RundgangID = varZielR && Fassung = varZielF));;
            Remove(RG_Bereiche; Filter(RG_Bereiche; RundgangID = varZielR && Fassung = varZielF))
        );;
        If(Coalesce(LookUp(RG_Rundgaenge; ID = varZielR).Fassung; 0) > 0 && varZielF <> fnAktiveFassung(LookUp(RG_Rundgaenge; ID = varZielR).Fassung);
            If(IsError(Patch(RG_Rundgaenge; LookUp(RG_Rundgaenge; ID = varZielR); {EntwurfFassung: 0; EntwurfVon: ""})); Set(varPatchFehler; true))
        );;
        Notify("Kopieren fehlgeschlagen (" & varKopieFehler & " Teile fehlen). Der Entwurf wurde zurückgenommen. Bitte erneut versuchen."; NotificationType.Error);;
        Set(varJob; "zurueck");
        varKopieFehler > 0;
        Notify("Kopieren unvollständig: " & varKopieFehler & " Teile fehlen. Bitte die Gliederung prüfen."; NotificationType.Error);;
        Set(varJob; varKopieNach);
        Notify("Kopiert: " & CountRows(colMapP) & " Prüfpunkte."; NotificationType.Success);;
        Set(varJob; varKopieNach)
    )
);;
If(varJob = "laden";
    Set(varLadeText; "Rundgang wird geladen …");;
    Concurrent(Refresh(RG_Rundgaenge); Refresh(RG_Bereiche); Refresh(RG_Kategorien); Refresh(RG_Pruefpunkte); Refresh(RG_Plan));;
    Set(varRg; LookUp(RG_Rundgaenge; ID = varRgID));;
    Set(varIstVorlage; fnStatus(varRg.Status; varRg.Aktiv) = "Vorlage");;
    Concurrent(
        ClearCollect(colB; Filter(RG_Bereiche; RundgangID = varRgID && Fassung = varFassung));
        ClearCollect(colK; Filter(RG_Kategorien; RundgangID = varRgID && Fassung = varFassung));
        ClearCollect(colP; Filter(RG_Pruefpunkte; RundgangID = varRgID && Fassung = varFassung))
    );;
    ClearCollect(colPlanR; Filter(RG_Plan; RundgangID = varRgID));;
    Refresh(RG_Anleitungen);;
    ClearCollect(colAnlAktiv; ShowColumns(Filter(RG_Anleitungen; Aktiv = true); ID));;
    Set(varAktivRest; false);;
    If(varSchreibbar && !varIstVorlage && Coalesce(varRg.EntwurfFassung; 0) <> varFassung;
        Set(varSchreibbar; false);;
        Notify("Dieser Entwurf ist nicht mehr offen. Er wird nur zum Lesen gezeigt."; NotificationType.Warning)
    );;
    If(varSchreibbar && !varIstVorlage && CountRows(Filter(colB; Coalesce(Aktiv; false))) > 0;
        Set(varSchreibbar; false);;
        Set(varAktivRest; true);;
        Notify("Das Aktivieren dieser Fassung ist unvollständig. Bitte oben „Aktivieren …“ erneut tippen."; NotificationType.Error)
    );;
    If(!varSchreibbar && !varAktivRest;
        RemoveIf(colB; !Coalesce(Aktiv; false));;
        RemoveIf(colK; !Coalesce(Aktiv; false));;
        RemoveIf(colP; !Coalesce(Aktiv; false));;
        RemoveIf(colK; IsBlank(LookUp(colB As b0; b0.ID = BereichID)));;
        RemoveIf(colP; IsBlank(LookUp(colK As k0; k0.ID = KategorieID)))
    );;
    Set(varGespeichertText; "");;
    With({b1: First(Sort(colB; RgReihenfolge * 1000000 + ID))};
        If(IsBlank(b1);
            Set(varAuswahlEbene; 0);;
            Set(varAuswahlID; 0);;
            Set(varCtxB; 0);;
            Set(varCtxK; 0);;
            Set(varFrage; "");;
            Reset(txtBName);;
            Reset(txtKName);;
            Reset(ddKBereich);;
            Reset(txtPFrage);;
            Reset(txtPEinheit);;
            Reset(txtPMin);;
            Reset(txtPMax);;
            Reset(txtPWerte);;
            Reset(txtPHinweis);;
            Reset(ddPKategorie);;
            Reset(ddPBedA);;
            Reset(ddPBedW);;
            Reset(txtPAbschnitt);;
            Reset(txtPTextIO);;
            Reset(txtPTextNIO);
            Set(varAuswahlEbene; 1);;
            Set(varAuswahlID; b1.ID);;
            Set(varCtxB; b1.ID);;
            Set(varCtxK; 0);;
            Set(varFrage; "");;
            Reset(txtBName);;
            Reset(txtKName);;
            Reset(ddKBereich);;
            Reset(txtPFrage);;
            Reset(txtPEinheit);;
            Reset(txtPMin);;
            Reset(txtPMax);;
            Reset(txtPWerte);;
            Reset(txtPHinweis);;
            Reset(ddPKategorie);;
            Reset(ddPBedA);;
            Reset(ddPBedW);;
            Reset(txtPAbschnitt);;
            Reset(txtPTextIO);;
            Reset(txtPTextNIO)
        )
    );;
    Set(varJob; "")
);;
If(varJob = "auswahl";
    Concurrent(
        ClearCollect(colB; Filter(RG_Bereiche; RundgangID = varRgID && Fassung = varFassung));
        ClearCollect(colK; Filter(RG_Kategorien; RundgangID = varRgID && Fassung = varFassung));
        ClearCollect(colP; Filter(RG_Pruefpunkte; RundgangID = varRgID && Fassung = varFassung))
    );;
    If(!IsEmpty(colQB);
        With({n: First(colMapB).Neu}; If(n > 0; Set(varAuswahlEbene; 1);; Set(varAuswahlID; n);; Set(varCtxB; n);; Set(varCtxK; 0);; Set(varFrage; "");; Reset(txtBName);; Reset(txtKName);; Reset(ddKBereich);; Reset(txtPFrage);; Reset(txtPEinheit);; Reset(txtPMin);; Reset(txtPMax);; Reset(txtPWerte);; Reset(txtPHinweis);; Reset(ddPKategorie);; Reset(ddPBedA);; Reset(ddPBedW);; Reset(txtPAbschnitt);; Reset(txtPTextIO);; Reset(txtPTextNIO)));
        !IsEmpty(colQK);
        With({n: First(colMapK).Neu}; If(n > 0; Set(varAuswahlEbene; 2);; Set(varAuswahlID; n);; Set(varCtxB; varZielB);; Set(varCtxK; n);; Set(varFrage; "");; Reset(txtBName);; Reset(txtKName);; Reset(ddKBereich);; Reset(txtPFrage);; Reset(txtPEinheit);; Reset(txtPMin);; Reset(txtPMax);; Reset(txtPWerte);; Reset(txtPHinweis);; Reset(ddPKategorie);; Reset(ddPBedA);; Reset(ddPBedW);; Reset(txtPAbschnitt);; Reset(txtPTextIO);; Reset(txtPTextNIO)));
        With({n: First(colMapP).Neu}; If(n > 0; Set(varAuswahlEbene; 3);; Set(varAuswahlID; n);; Set(varCtxB; LookUp(colK; ID = varZielK).BereichID);; Set(varCtxK; varZielK);; Set(varFrage; "");; Reset(txtBName);; Reset(txtKName);; Reset(ddKBereich);; Reset(txtPFrage);; Reset(txtPEinheit);; Reset(txtPMin);; Reset(txtPMax);; Reset(txtPWerte);; Reset(txtPHinweis);; Reset(ddPKategorie);; Reset(ddPBedA);; Reset(ddPBedW);; Reset(txtPAbschnitt);; Reset(txtPTextIO);; Reset(txtPTextNIO)))
    );;
    Set(varJob; "")
);;
If(varJob = "aktivieren";
    Set(varLadeText; "Fassung wird aktiviert …");;
    Concurrent(Refresh(RG_Rundgaenge); Refresh(RG_Bereiche); Refresh(RG_Kategorien));;
    Set(varRg; LookUp(RG_Rundgaenge; ID = varRgID));;
    If(Coalesce(varRg.EntwurfFassung; 0) <> varFassung;
        Notify("Dieser Entwurf wurde inzwischen schon aktiviert oder verworfen. Die Übersicht wird neu geladen."; NotificationType.Error);;
        Set(varJob; "zurueck");
        ClearCollect(colAktB; Filter(RG_Bereiche; RundgangID = varRgID));;
        ClearCollect(colAktK; Filter(RG_Kategorien; RundgangID = varRgID));;
        ClearCollect(colAltB; Filter(colAktB; Coalesce(Aktiv; false) && Coalesce(Fassung; 0) <> varFassung));;
        ClearCollect(colAltK; Filter(colAktK; Coalesce(Aktiv; false) && Coalesce(Fassung; 0) <> varFassung));;
        ClearCollect(colNeuB; Filter(colAktB; Coalesce(Fassung; 0) = varFassung));;
        ClearCollect(colAktErg; ForAll(colAltB As b; {Ok: !IsError(Patch(RG_Bereiche; LookUp(RG_Bereiche; ID = b.ID); {Aktiv: false}))}));;
        Collect(colAktErg; ForAll(colAltK As k; {Ok: !IsError(Patch(RG_Kategorien; LookUp(RG_Kategorien; ID = k.ID); {Aktiv: false}))}));;
        Set(varPatchFehler; CountRows(Filter(colAktErg; !Ok)) > 0);;
        If(!varPatchFehler;
            Collect(colAktErg; ForAll(colNeuB As b; {Ok: !IsError(Patch(RG_Bereiche; LookUp(RG_Bereiche; ID = b.ID); {Aktiv: true}))}));;
            Set(varPatchFehler; CountRows(Filter(colAktErg; !Ok)) > 0)
        );;
        Refresh(RG_Bereiche);;
        ClearCollect(colAktB; Filter(RG_Bereiche; RundgangID = varRgID));;
        If(!varPatchFehler && CountRows(Filter(colAktB; Coalesce(Aktiv; false) && Coalesce(Fassung; 0) <> varFassung)) = 0 && CountRows(Filter(colAktB; Coalesce(Aktiv; false) && Coalesce(Fassung; 0) = varFassung)) = CountRows(colNeuB);
            If(IsError(Patch(RG_Rundgaenge; LookUp(RG_Rundgaenge; ID = varRgID); {Fassung: varFassung; EntwurfFassung: 0; EntwurfVon: ""; Status: "Aktiv"; Aktiv: true})); Set(varPatchFehler; true));
            Set(varPatchFehler; true)
        );;
        If(varPatchFehler;
            Notify("Aktivieren unvollständig. Bitte noch einmal „Aktivieren …“ tippen – das ist gefahrlos."; NotificationType.Error);;
            Set(varSchreibbar; false);;
            Set(varAktivRest; true);;
            Set(varJob; "");
            Notify("Fassung " & varFassung & " ist aktiv. Laufende Rundgänge von heute werden mit der alten Fassung beendet."; NotificationType.Success);;
            Set(varJob; "zurueck")
        )
    )
);;
If(varJob = "zurueck";
    Set(varJob; "");;
    Set(varIsLoading; false);;
    Navigate(scrListe; ScreenTransition.None)
);;
Set(varIsLoading; false)
```

**Rundgang Builder `galAkt.Items` vorher**

```
Ungroup(
    Table(
        {T: ForAll(Filter(colP As p; IsBlank(LookUp(colAltP As a; a.ID = p.QuelleID))) As p; {Art: "neu"; Text: p.Title})};
        {T: ForAll(Filter(colP As p; With({a: LookUp(colAltP As a0; a0.ID = p.QuelleID)}; !IsBlank(a) && (p.Title <> a.Title || Coalesce(p.Eingabetyp.Value; "") <> Coalesce(a.Eingabetyp.Value; "") || Coalesce(p.Pflicht; false) <> Coalesce(a.Pflicht; false) || Coalesce(p.Auswahlwerte; "") <> Coalesce(a.Auswahlwerte; "") || Coalesce(p.Einheit; "") <> Coalesce(a.Einheit; "") || Coalesce(p.MinWert; -999999) <> Coalesce(a.MinWert; -999999) || Coalesce(p.MaxWert; -999999) <> Coalesce(a.MaxWert; -999999) || Coalesce(p.Hinweis; "") <> Coalesce(a.Hinweis; "") || fnFotoWert(p.Foto.Value; Coalesce(p.FotoMoeglich; false)) <> fnFotoWert(a.Foto.Value; Coalesce(a.FotoMoeglich; false)) || Coalesce(p.KommentarPflicht; false) <> Coalesce(a.KommentarPflicht; false) || fnGrenzmodus(p.Grenzmodus.Value) <> fnGrenzmodus(a.Grenzmodus.Value) || Coalesce(p.BedingungWert; "") <> Coalesce(a.BedingungWert; "") || Coalesce(LookUp(colP As b0; b0.ID = p.BedingungPunkt).QuelleID; 0) <> Coalesce(a.BedingungPunkt; 0) || Coalesce(p.HinweisBildID; 0) <> Coalesce(a.HinweisBildID; 0) || Coalesce(LookUp(colK As k0; k0.ID = p.KategorieID).QuelleID; 0) <> a.KategorieID || Trim(Coalesce(p.Abschnitt; "")) <> Trim(Coalesce(a.Abschnitt; "")) || Coalesce(p.Kritisch; false) <> Coalesce(a.Kritisch; false) || Coalesce(p.KritischText; "") <> Coalesce(a.KritischText; "") || Coalesce(p.Ansprechpartner; "") <> Coalesce(a.Ansprechpartner; "") || Coalesce(p.Rueckfrage; false) <> Coalesce(a.Rueckfrage; false) || Coalesce(p.RueckfrageText; "") <> Coalesce(a.RueckfrageText; "") || Coalesce(p.TextIO; "") <> Coalesce(a.TextIO; "") || Coalesce(p.TextNIO; "") <> Coalesce(a.TextNIO; "") || Coalesce(p.TextAusserhalb; "") <> Coalesce(a.TextAusserhalb; "") || Coalesce(p.TextBegruendet; "") <> Coalesce(a.TextBegruendet; "") || Coalesce(p.TextUnzulaessig; "") <> Coalesce(a.TextUnzulaessig; "") || Coalesce(p.NichtMessbar; false) <> Coalesce(a.NichtMessbar; false) || Coalesce(p.AbwMax; -999999) <> Coalesce(a.AbwMax; -999999) || Coalesce(p.AbwProzent; false) <> Coalesce(a.AbwProzent; false) || Coalesce(p.NurSteigend; false) <> Coalesce(a.NurSteigend; false) || Coalesce(p.VergleichTol; 0) <> Coalesce(a.VergleichTol; 0) || Coalesce(LookUp(colP As v0; v0.ID = p.VergleichPunkt).QuelleID; 0) <> Coalesce(a.VergleichPunkt; 0) || Coalesce(p.AnleitungID; 0) <> Coalesce(a.AnleitungID; 0) || Coalesce(p.ZugangscodeID; 0) <> Coalesce(a.ZugangscodeID; 0)))) As p; {Art: "geändert"; Text: p.Title})};
        {T: ForAll(Filter(colAltP As a; IsBlank(LookUp(colP As p; p.QuelleID = a.ID))) As a; {Art: "entfernt"; Text: a.Title})}
    );
    T
)
```

