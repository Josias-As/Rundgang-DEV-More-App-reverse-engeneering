# Paket 29 – Mängel im Builder abarbeiten

Stand 30.11.2026. Erzeugt mit `werkzeuge/builder.py` (`scr_maengel`, Prüfung `pruefe_maengel`) und `werkzeuge/doc_paket29.py`. Konzept und Entscheidungen: `arbeit/2026-11-30_Paket29_Maengel/KONZEPT_Maengel_Builder.md`. Nur Builder, Rundgang DEV ändert sich nicht.

## Kurzfassung

- **Knopf „⚠ Mängel (n offen) ›“** in der Übersicht → neuer Bildschirm **Mängel** mit zwei Reitern **„Mängel“** und **„PDF-Berichte“** (umschalten wie Dashboard/Buchungen in der Tischbuchung).
- **Filter:** Ansicht (Nicht erledigt / Nur in Arbeit / Überfällig / Erledigt / Von mir erledigt / Alle), Zeitraum (Heute, 7 Tage, 30 Tage, Dieses Jahr, Alles, Eigener mit Von/Bis), Rundgang, Suche, Testläufe ein/aus.
- **Kennzahlen oben:** nicht erledigt · überfällig · erledigt in 30 Tagen · ø Tage bis erledigt. Antippen setzt die passende Ansicht.
- **Liste:** Status-Punkt (rot offen, orange in Arbeit, grün erledigt), Frage, Rundgang › Bereich › Kategorie, Wert, Frist (rot wenn überfällig), Fotos. **„✓ Erledigt“** mit zweitem Tippen („Wirklich?“). Kästchen + **„Ausgewählte erledigen“** für mehrere.
- **Vollansicht rechts:** alles zum Mangel, Verlauf „festgestellt … von …, erledigt … von …“, Fotos öffnen, **Protokoll (PDF)** des Laufs, Status Offen / In Arbeit / Erledigt, Maßnahme, Verantwortlich, Frist (bei „In Arbeit“ automatisch +7 Tage, wenn leer), Kommentar zur Erledigung, Speichern.
- **Gespeichert beim Erledigen:** `ErledigtAm` (heute), `ErledigtVon` (Name), `ErledigtVonEmail` – vom angemeldeten Builder-Konto. „Wieder öffnen“ löscht diese drei.
- **Reiter „PDF-Berichte“:** abgeschlossene Läufe im Zeitraum mit Datum, Rundgang, Prüfer, Zahl der Mängel (davon offen) und „PDF öffnen ›“. Filter: alle / mit Mängeln / mit offenen Mängeln.
- **Wie oft und wie lange (Ergänzung 30.11.):** Orange Marke in der Zeile, z. B. „3× · seit 21 Tagen“, wenn derselbe Mangel (gleicher Rundgang + gleiche Frage) mehrfach festgestellt wurde oder seit mindestens 7 Tagen offen ist. In der Vollansicht: „Kam 3× vor: 09.11., 16.11., 23.11. · zuerst vor 21 Tagen“. Gezählt wird im geladenen Zeitraum (Standard „Alles“), Testläufe nur wenn eingeschaltet.
- **Später (kleines Paket, ohne neue Spalten):** „vermutlich behoben“.
- Jede Schreibstelle liest den Mangel frisch (`Refresh` + `LookUp`), sperrt Doppelklick und liest nach (Generator-Prüfung `pruefe_maengel`, 4 Schreibstellen). Umfang: 1 Bildschirm + 1 Knopf, 7 Properties. Generator 0 Fehler, Mutation 22/22. Unabhängig geprüft (`arbeit/2026-11-30_Paket29_Maengel/pruefung_unabhaengig.md`, Befunde 1–9 eingearbeitet) → **zum Einfügen freigegeben. Nicht in Studio getestet.**
- **Zeitraum** bezieht sich auf das Datum, an dem der Mangel **festgestellt** wurde (steht oben rechts dabei). Hängt das Laden, führt „Zur Übersicht“ im Ladefenster zurück.

## Teil B – Builder

### B0 – Daten

**Voraussetzung: Paket 28 im Builder** (Datenquelle `RG_Pruefer`, für die Namen „festgestellt von“).
1. SharePoint-Liste **`RG_Maengel`** → drei neue Spalten: **`ErledigtVon`** (Eine Textzeile), **`ErledigtVonEmail`** (Eine Textzeile), **`ErledigtKommentar`** (Mehrere Textzeilen, nur Text).
2. Builder: Daten → Daten hinzufügen → SharePoint → IMS+ → **`RG_Maengel`**. Steht sie schon drin: ⋯ → **Aktualisieren**.
3. **Vorab-Test V1:** In SharePoint `RG_Maengel` → Listeneinstellungen → Spalte `Status`: Die Auswahlwerte müssen genau **`Offen`**, **`InArbeit`**, **`Erledigt`** heißen, **Standardwert `Offen`** (sonst zählen Mängel ohne Status in der Liste als offen, auf dem Knopf aber nicht). Heißt einer anders (z. B. „In Arbeit“ mit Leerzeichen), in B2 `App.Formulas` nur die Zeile `mgInArbeit = "InArbeit";` anpassen.
4. **Vorab-Test V2:** Einstellungen → Allgemein → **Datenzeilenlimit** nachsehen (Standard 500). Mehr als so viele Mängel lädt ein Zeitraum nicht; die App zeigt dann oben rechts einen roten Hinweis.
**Reihenfolge (wichtig):** 1. B2 `App.Formulas` und `App.OnStart` (danach App.OnStart einmal ausführen: ⋯ → „OnStart ausführen“). 2. B1.2 **`scrMaengel`** (Bildschirm). 3. B2 `scrListe.OnVisible`. 4. B1.1 `btnLiMaengel`. So bleibt nichts rot.

### B1.1 – neues Steuerelement `btnLiMaengel`

**Wo hin:** **`conLiKopf`** markieren → Strg+V.

```yaml
- btnLiMaengel:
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
      Height: =40
      HoverColor: =Color.White
      HoverFill: =RGBA(255, 255, 255, 0.24)
      OnSelect: |-
        =If(!varIsLoading && Now() >= varSperreBis,
            Set(varFrage, "");
            Navigate(scrMaengel, ScreenTransition.None)
        )
      PressedColor: =Color.White
      PressedFill: =RGBA(255, 255, 255, 0.32)
      RadiusBottomLeft: =6
      RadiusBottomRight: =6
      RadiusTopLeft: =6
      RadiusTopRight: =6
      Size: =14
      Text: ="⚠ Mängel (" & CountRows(Filter(colMgZahl, !Coalesce(TestDatensatz, false))) & " offen)  ›"
      Width: =260
      X: =Parent.Width - 704
      Y: =12
```

Liegt im blauen Kopf der Übersicht links neben dem Namen. Die Zahl zählt nicht erledigte Mängel ohne Testläufe.

### B1.2 – neuer Bildschirm `scrMaengel`

**Wo hin:** einen Bildschirm markieren → Strg+V.

```yaml
Screens:
  scrMaengel:
    Properties:
      Fill: =clrHintergrund
      OnVisible: |-
        =Set(varFrage, "");
        If(varMgZeitraum <> "eigen", Set(varMgBis, DateAdd(Today(), 1, TimeUnit.Days)));
        Reset(ddMgAnsicht);
        Reset(ddMgPdfAnsicht);
        Reset(ddMgZeitraum);
        Reset(ddMgRg);
        Set(varIsLoading, true);
        Set(varLadeText, "Mängel werden geladen …");
        Concurrent(Refresh(RG_Maengel), Refresh(RG_Durchfuehrungen), Refresh(RG_Pruefer));
        Concurrent(
            ClearCollect(colMg, Sort(Filter(RG_Maengel, FestgestelltAm >= varMgVon && FestgestelltAm < varMgBis), FestgestelltAm, SortOrder.Descending)),
            ClearCollect(colMgDurch, Sort(Filter(RG_Durchfuehrungen, StartZeit >= varMgVon && StartZeit < varMgBis), StartZeit, SortOrder.Descending)),
            ClearCollect(colMgPruefer, ShowColumns(RG_Pruefer, Title, Email))
        );
        Clear(colMgWahl);
        Set(varFrage, "");
        If(IsBlank(LookUp(colMg, ID = varMgID).ID), Set(varMgID, 0));
        Set(varLadeText, "");
        Set(varIsLoading, false)
    Children:
      - conMgKopf:
          Control: GroupContainer@1.5.0
          Variant: ManualLayout
          Properties:
            BorderThickness: =0
            Fill: =clrPrimaer
            Height: =64
            Width: =Parent.Width
          Children:
            - btnMgZurueck:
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
                  Height: =40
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
            - lblMgTitel:
                Control: Label@2.5.1
                Properties:
                  Color: =Color.White
                  Font: =Font.'Segoe UI'
                  FontWeight: =FontWeight.Semibold
                  Height: =64
                  Size: =20
                  Text: ="Mängel"
                  Width: =300
                  X: =172
                  Y: =0
            - btnMgNeuLaden:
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
                  Height: =40
                  HoverColor: =Color.White
                  HoverFill: =RGBA(255, 255, 255, 0.24)
                  OnSelect: |-
                    =If(!varIsLoading,
                        Set(varIsLoading, true);
                        Set(varLadeText, "Mängel werden geladen …");
                        Concurrent(Refresh(RG_Maengel), Refresh(RG_Durchfuehrungen), Refresh(RG_Pruefer));
                        Concurrent(
                            ClearCollect(colMg, Sort(Filter(RG_Maengel, FestgestelltAm >= varMgVon && FestgestelltAm < varMgBis), FestgestelltAm, SortOrder.Descending)),
                            ClearCollect(colMgDurch, Sort(Filter(RG_Durchfuehrungen, StartZeit >= varMgVon && StartZeit < varMgBis), StartZeit, SortOrder.Descending)),
                            ClearCollect(colMgPruefer, ShowColumns(RG_Pruefer, Title, Email))
                        );
                        Clear(colMgWahl);
                        Set(varFrage, "");
                        If(IsBlank(LookUp(colMg, ID = varMgID).ID), Set(varMgID, 0));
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
      - galMgTab:
          Control: Gallery@2.15.0
          Variant: Vertical
          Properties:
            AccessibleLabel: ="Ansicht"
            Height: =40
            Items: |-
              =Table({W: "liste", N: "Mängel"}, {W: "pdf", N: "PDF-Berichte"})
            ShowScrollbar: =false
            TemplatePadding: =0
            TemplateSize: =40
            Width: =360
            WrapCount: =2
            X: =24
            Y: =72
          Children:
            - btnMgTab:
                Control: Classic/Button@2.2.0
                Properties:
                  BorderColor: =If(ThisItem.W = varMgTab, clrPrimaer, clrRahmen)
                  BorderThickness: =1
                  Color: =If(ThisItem.W = varMgTab, Color.White, clrText)
                  DisabledBorderColor: =If(ThisItem.W = varMgTab, clrPrimaer, clrRahmen)
                  DisabledColor: =If(ThisItem.W = varMgTab, clrPrimaer, clrTextGrau)
                  DisabledFill: =If(ThisItem.W = varMgTab, clrPrimaerHell, clrKarte)
                  DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
                  Fill: =If(ThisItem.W = varMgTab, clrPrimaer, clrKarte)
                  Font: =Font.'Segoe UI'
                  Height: =36
                  HoverColor: =If(ThisItem.W = varMgTab, Color.White, clrText)
                  HoverFill: =If(ThisItem.W = varMgTab, ColorFade(clrPrimaer, -20%), clrPrimaerHell)
                  OnSelect: |-
                    =Set(varMgTab, ThisItem.W);
                    Set(varFrage, "");
                    Clear(colMgWahl)
                  PressedColor: =Color.White
                  PressedFill: =ColorFade(clrPrimaer, -35%)
                  RadiusBottomLeft: =6
                  RadiusBottomRight: =6
                  RadiusTopLeft: =6
                  RadiusTopRight: =6
                  Size: =14
                  Text: =ThisItem.N
                  Width: =Parent.TemplateWidth - 6
                  X: =0
                  Y: =0
      - lblMgStand:
          Control: Label@2.5.1
          Properties:
            Align: =Align.Right
            Color: =If(CountRows(colMg) >= 500 || CountRows(colMgDurch) >= 500, clrFehler, clrTextGrau)
            Font: =Font.'Segoe UI'
            Height: =40
            Size: =12
            Text: |-
              ="festgestellt im Zeitraum: " & CountRows(colMg) & " Mängel, " & CountRows(colMgDurch) & " Rundgänge" & If(CountRows(colMg) >= 500 || CountRows(colMgDurch) >= 500, "  ·  Es werden höchstens 500 geladen – Zeitraum verkleinern.", "")
            Width: =Parent.Width - 584
            X: =560
            Y: =72
      - ddMgAnsicht:
          Control: Classic/DropDown@2.3.1
          Properties:
            AccessibleLabel: ="Ansicht"
            BorderColor: =clrRahmen
            BorderThickness: =1
            ChevronBackground: =clrPrimaer
            ChevronFill: =Color.White
            ChevronHoverBackground: =ColorFade(clrPrimaer, -20%)
            ChevronHoverFill: =Color.White
            Color: =clrText
            Default: |-
              =LookUp(Table({W: "offen", N: "Nicht erledigt"}, {W: "inarbeit", N: "Nur in Arbeit"}, {W: "ueber", N: "Überfällig"}, {W: "erledigt", N: "Erledigt"}, {W: "mir", N: "Von mir erledigt"}, {W: "alle", N: "Alle"}), W = varMgAnsicht).N
            DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
            Fill: =clrKarte
            Font: =Font.'Segoe UI'
            Height: =40
            HoverFill: =clrPrimaerHell
            Items: |-
              =Table({W: "offen", N: "Nicht erledigt"}, {W: "inarbeit", N: "Nur in Arbeit"}, {W: "ueber", N: "Überfällig"}, {W: "erledigt", N: "Erledigt"}, {W: "mir", N: "Von mir erledigt"}, {W: "alle", N: "Alle"})
            Items.Value: =N
            OnChange: |-
              =Set(varMgAnsicht, Self.Selected.W);
              Set(varFrage, "");
              Clear(colMgWahl)
            PaddingLeft: =10
            PressedColor: =Color.White
            PressedFill: =clrPrimaer
            SelectionColor: =Color.White
            SelectionFill: =clrPrimaer
            Size: =13
            Visible: =varMgTab = "liste"
            Width: =210
            X: =24
            Y: =120
      - ddMgPdfAnsicht:
          Control: Classic/DropDown@2.3.1
          Properties:
            AccessibleLabel: ="Ansicht der Berichte"
            BorderColor: =clrRahmen
            BorderThickness: =1
            ChevronBackground: =clrPrimaer
            ChevronFill: =Color.White
            ChevronHoverBackground: =ColorFade(clrPrimaer, -20%)
            ChevronHoverFill: =Color.White
            Color: =clrText
            Default: |-
              =LookUp(Table({W: "alle", N: "Alle Berichte"}, {W: "mit", N: "Mit Mängeln"}, {W: "offen", N: "Mit offenen Mängeln"}), W = varMgPdfAnsicht).N
            DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
            Fill: =clrKarte
            Font: =Font.'Segoe UI'
            Height: =40
            HoverFill: =clrPrimaerHell
            Items: |-
              =Table({W: "alle", N: "Alle Berichte"}, {W: "mit", N: "Mit Mängeln"}, {W: "offen", N: "Mit offenen Mängeln"})
            Items.Value: =N
            OnChange: =Set(varMgPdfAnsicht, Self.Selected.W)
            PaddingLeft: =10
            PressedColor: =Color.White
            PressedFill: =clrPrimaer
            SelectionColor: =Color.White
            SelectionFill: =clrPrimaer
            Size: =13
            Visible: =varMgTab = "pdf"
            Width: =210
            X: =24
            Y: =120
      - ddMgZeitraum:
          Control: Classic/DropDown@2.3.1
          Properties:
            AccessibleLabel: ="Zeitraum"
            BorderColor: =clrRahmen
            BorderThickness: =1
            ChevronBackground: =clrPrimaer
            ChevronFill: =Color.White
            ChevronHoverBackground: =ColorFade(clrPrimaer, -20%)
            ChevronHoverFill: =Color.White
            Color: =clrText
            Default: |-
              =LookUp(Table({W: "heute", N: "Heute"}, {W: "7", N: "Letzte 7 Tage"}, {W: "30", N: "Letzte 30 Tage"}, {W: "jahr", N: "Dieses Jahr"}, {W: "alles", N: "Alles"}, {W: "eigen", N: "Eigener Zeitraum"}), W = varMgZeitraum).N
            DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
            Fill: =clrKarte
            Font: =Font.'Segoe UI'
            Height: =40
            HoverFill: =clrPrimaerHell
            Items: |-
              =Table({W: "heute", N: "Heute"}, {W: "7", N: "Letzte 7 Tage"}, {W: "30", N: "Letzte 30 Tage"}, {W: "jahr", N: "Dieses Jahr"}, {W: "alles", N: "Alles"}, {W: "eigen", N: "Eigener Zeitraum"})
            Items.Value: =N
            OnChange: |-
              =Set(varMgZeitraum, Self.Selected.W);
              If(Self.Selected.W <> "eigen",
                  Set(varMgVon, Switch(Self.Selected.W, "heute", Today(), "7", DateAdd(Today(), -6, TimeUnit.Days), "30", DateAdd(Today(), -29, TimeUnit.Days), "jahr", Date(Year(Today()), 1, 1), Date(2000, 1, 1)));
                  Set(varMgBis, DateAdd(Today(), 1, TimeUnit.Days));
                  Select(btnMgNeuLaden),
                  Set(varMgVon, DateAdd(Today(), -29, TimeUnit.Days));
                  Set(varMgBis, DateAdd(Today(), 1, TimeUnit.Days));
                  Reset(dpMgVon);
                  Reset(dpMgBis);
                  Select(btnMgNeuLaden)
              )
            PaddingLeft: =10
            PressedColor: =Color.White
            PressedFill: =clrPrimaer
            SelectionColor: =Color.White
            SelectionFill: =clrPrimaer
            Size: =13
            Width: =210
            X: =246
            Y: =120
      - dpMgVon:
          Control: Classic/DatePicker@2.6.0
          Properties:
            AccessibleLabel: ="Von"
            BorderColor: =clrRahmen
            Color: =clrText
            DefaultDate: =If(varMgZeitraum = "eigen", varMgVon, DateAdd(Today(), -29, TimeUnit.Days))
            DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
            Font: =Font.'Segoe UI'
            Format: =DateTimeFormat.ShortDate
            Height: =40
            IconBackground: =clrPrimaer
            IconFill: =Color.White
            OnChange: |-
              =If(varMgZeitraum = "eigen" && !IsBlank(dpMgVon.SelectedDate) && !IsBlank(dpMgBis.SelectedDate),
                  Set(varMgVon, dpMgVon.SelectedDate);
                  Set(varMgBis, DateAdd(dpMgBis.SelectedDate, 1, TimeUnit.Days));
                  Select(btnMgNeuLaden)
              )
            Size: =14
            StartOfWeek: =StartOfWeek.Monday
            Visible: =varMgZeitraum = "eigen"
            Width: =140
            X: =468
            Y: =120
      - dpMgBis:
          Control: Classic/DatePicker@2.6.0
          Properties:
            AccessibleLabel: ="Bis"
            BorderColor: =clrRahmen
            Color: =clrText
            DefaultDate: =If(varMgZeitraum = "eigen", DateAdd(varMgBis, -1, TimeUnit.Days), Today())
            DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
            Font: =Font.'Segoe UI'
            Format: =DateTimeFormat.ShortDate
            Height: =40
            IconBackground: =clrPrimaer
            IconFill: =Color.White
            OnChange: |-
              =If(varMgZeitraum = "eigen" && !IsBlank(dpMgVon.SelectedDate) && !IsBlank(dpMgBis.SelectedDate),
                  Set(varMgVon, dpMgVon.SelectedDate);
                  Set(varMgBis, DateAdd(dpMgBis.SelectedDate, 1, TimeUnit.Days));
                  Select(btnMgNeuLaden)
              )
            Size: =14
            StartOfWeek: =StartOfWeek.Monday
            Visible: =varMgZeitraum = "eigen"
            Width: =140
            X: =620
            Y: =120
      - ddMgRg:
          Control: Classic/DropDown@2.3.1
          Properties:
            AccessibleLabel: ="Rundgang"
            BorderColor: =clrRahmen
            BorderThickness: =1
            ChevronBackground: =clrPrimaer
            ChevronFill: =Color.White
            ChevronHoverBackground: =ColorFade(clrPrimaer, -20%)
            ChevronHoverFill: =Color.White
            Color: =clrText
            Default: =If(varMgRg = "", "Alle Rundgänge", varMgRg)
            DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
            Fill: =clrKarte
            Font: =Font.'Segoe UI'
            Height: =40
            HoverFill: =clrPrimaerHell
            Items: |-
              =Filter(Ungroup(Table({T: Table({N: "Alle Rundgänge"})}, {T: ForAll(Sort(Filter(colRg, fnStatus(Status, Aktiv) <> "Vorlage"), Lower(Title)) As r, {N: r.Title})}), T), !IsBlank(N))
            Items.Value: =N
            OnChange: |-
              =Set(varMgRg, If(Self.Selected.N = "Alle Rundgänge", "", Self.Selected.N));
              Clear(colMgWahl)
            PaddingLeft: =10
            PressedColor: =Color.White
            PressedFill: =clrPrimaer
            SelectionColor: =Color.White
            SelectionFill: =clrPrimaer
            Size: =12
            Width: =310
            X: =772
            Y: =120
      - txtMgSuche:
          Control: Classic/TextInput@2.3.2
          Properties:
            AccessibleLabel: ="Suchen"
            BorderColor: =clrRahmen
            Color: =clrText
            Default: =""
            DelayOutput: =true
            DisplayMode: =If(varIsLoading, DisplayMode.View, DisplayMode.Edit)
            Fill: =clrKarte
            FocusedBorderColor: =clrPrimaer
            Font: =Font.'Segoe UI'
            Height: =40
            HintText: ="Suchen …"
            HoverBorderColor: =clrPrimaer
            OnChange: =false
            Size: =14
            Width: =Parent.Width - 1118
            X: =1094
            Y: =120
      - btnMgTest:
          Control: Classic/Button@2.2.0
          Properties:
            BorderColor: =clrPrimaer
            BorderThickness: =1
            Color: =clrPrimaer
            DisabledBorderColor: =clrGesperrtHell
            DisabledColor: =clrGesperrt
            DisabledFill: =clrGesperrtHell
            DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
            Fill: =If(varMgTest, clrPrimaerHell, clrKarte)
            Font: =Font.'Segoe UI'
            Height: =40
            HoverColor: =clrPrimaer
            HoverFill: =clrPrimaerHell
            OnSelect: |-
              =Set(varMgTest, !varMgTest);
              Clear(colMgWahl)
            PressedColor: =clrPrimaer
            PressedFill: =clrPrimaerHell
            RadiusBottomLeft: =6
            RadiusBottomRight: =6
            RadiusTopLeft: =6
            RadiusTopRight: =6
            Size: =13
            Text: =If(varMgTest, "✓ Testläufe", "Testläufe")
            Width: =152
            X: =396
            Y: =72
      - lblMgK0Zahl:
          Control: Label@2.5.1
          Properties:
            Color: =clrFehler
            Fill: =clrKarte
            Font: =Font.'Segoe UI'
            FontWeight: =FontWeight.Semibold
            Height: =64
            PaddingLeft: =16
            PaddingTop: =4
            Size: =20
            Text: =CountRows(Filter(Filter(colMg, (varMgTest || !Coalesce(TestDatensatz, false)) && (varMgRg = "" || RundgangName = varMgRg)), Status.Value <> mgErledigt))
            VerticalAlign: =VerticalAlign.Top
            Visible: =varMgTab = "liste"
            Width: =(Parent.Width - 84) / 4
            X: =24 + 0 * ((Parent.Width - 84) / 4 + 12)
            Y: =172
      - lblMgK0Text:
          Control: Label@2.5.1
          Properties:
            Color: =clrTextGrau
            Font: =Font.'Segoe UI'
            Height: =22
            PaddingLeft: =16
            Size: =12
            Text: ="nicht erledigt"
            Visible: =varMgTab = "liste"
            Width: =(Parent.Width - 84) / 4
            X: =24 + 0 * ((Parent.Width - 84) / 4 + 12)
            Y: =212
      - btnMgK0:
          Control: Classic/Button@2.2.0
          Properties:
            BorderColor: =clrRahmen
            BorderThickness: =1
            Color: =clrText
            DisabledBorderColor: =clrGesperrtHell
            DisabledColor: =clrGesperrt
            DisabledFill: =RGBA(0, 0, 0, 0)
            DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
            Fill: =RGBA(0, 0, 0, 0)
            Font: =Font.'Segoe UI'
            Height: =64
            HoverColor: =Color.White
            HoverFill: =RGBA(23, 20, 150, 0.06)
            OnSelect: |-
              =Set(varMgAnsicht, "offen");
              Reset(ddMgAnsicht);
              Clear(colMgWahl)
            PressedColor: =Color.White
            PressedFill: =RGBA(23, 20, 150, 0.12)
            RadiusBottomLeft: =8
            RadiusBottomRight: =8
            RadiusTopLeft: =8
            RadiusTopRight: =8
            Size: =14
            Text: =""
            Visible: =varMgTab = "liste"
            Width: =(Parent.Width - 84) / 4
            X: =24 + 0 * ((Parent.Width - 84) / 4 + 12)
            Y: =172
      - lblMgK1Zahl:
          Control: Label@2.5.1
          Properties:
            Color: =clrWarnung
            Fill: =clrKarte
            Font: =Font.'Segoe UI'
            FontWeight: =FontWeight.Semibold
            Height: =64
            PaddingLeft: =16
            PaddingTop: =4
            Size: =20
            Text: =CountRows(Filter(Filter(colMg, (varMgTest || !Coalesce(TestDatensatz, false)) && (varMgRg = "" || RundgangName = varMgRg)), (Status.Value <> mgErledigt && !IsBlank(Frist) && Frist < Today())))
            VerticalAlign: =VerticalAlign.Top
            Visible: =varMgTab = "liste"
            Width: =(Parent.Width - 84) / 4
            X: =24 + 1 * ((Parent.Width - 84) / 4 + 12)
            Y: =172
      - lblMgK1Text:
          Control: Label@2.5.1
          Properties:
            Color: =clrTextGrau
            Font: =Font.'Segoe UI'
            Height: =22
            PaddingLeft: =16
            Size: =12
            Text: ="überfällig (Frist vorbei)"
            Visible: =varMgTab = "liste"
            Width: =(Parent.Width - 84) / 4
            X: =24 + 1 * ((Parent.Width - 84) / 4 + 12)
            Y: =212
      - btnMgK1:
          Control: Classic/Button@2.2.0
          Properties:
            BorderColor: =clrRahmen
            BorderThickness: =1
            Color: =clrText
            DisabledBorderColor: =clrGesperrtHell
            DisabledColor: =clrGesperrt
            DisabledFill: =RGBA(0, 0, 0, 0)
            DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
            Fill: =RGBA(0, 0, 0, 0)
            Font: =Font.'Segoe UI'
            Height: =64
            HoverColor: =Color.White
            HoverFill: =RGBA(23, 20, 150, 0.06)
            OnSelect: |-
              =Set(varMgAnsicht, "ueber");
              Reset(ddMgAnsicht);
              Clear(colMgWahl)
            PressedColor: =Color.White
            PressedFill: =RGBA(23, 20, 150, 0.12)
            RadiusBottomLeft: =8
            RadiusBottomRight: =8
            RadiusTopLeft: =8
            RadiusTopRight: =8
            Size: =14
            Text: =""
            Visible: =varMgTab = "liste"
            Width: =(Parent.Width - 84) / 4
            X: =24 + 1 * ((Parent.Width - 84) / 4 + 12)
            Y: =172
      - lblMgK2Zahl:
          Control: Label@2.5.1
          Properties:
            Color: =clrErfolg
            Fill: =clrKarte
            Font: =Font.'Segoe UI'
            FontWeight: =FontWeight.Semibold
            Height: =64
            PaddingLeft: =16
            PaddingTop: =4
            Size: =20
            Text: =CountRows(Filter(Filter(colMg, (varMgTest || !Coalesce(TestDatensatz, false)) && (varMgRg = "" || RundgangName = varMgRg)), Status.Value = mgErledigt && ErledigtAm >= DateAdd(Today(), -30, TimeUnit.Days)))
            VerticalAlign: =VerticalAlign.Top
            Visible: =varMgTab = "liste"
            Width: =(Parent.Width - 84) / 4
            X: =24 + 2 * ((Parent.Width - 84) / 4 + 12)
            Y: =172
      - lblMgK2Text:
          Control: Label@2.5.1
          Properties:
            Color: =clrTextGrau
            Font: =Font.'Segoe UI'
            Height: =22
            PaddingLeft: =16
            Size: =12
            Text: ="in den letzten 30 Tagen erledigt"
            Visible: =varMgTab = "liste"
            Width: =(Parent.Width - 84) / 4
            X: =24 + 2 * ((Parent.Width - 84) / 4 + 12)
            Y: =212
      - btnMgK2:
          Control: Classic/Button@2.2.0
          Properties:
            BorderColor: =clrRahmen
            BorderThickness: =1
            Color: =clrText
            DisabledBorderColor: =clrGesperrtHell
            DisabledColor: =clrGesperrt
            DisabledFill: =RGBA(0, 0, 0, 0)
            DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
            Fill: =RGBA(0, 0, 0, 0)
            Font: =Font.'Segoe UI'
            Height: =64
            HoverColor: =Color.White
            HoverFill: =RGBA(23, 20, 150, 0.06)
            OnSelect: |-
              =Set(varMgAnsicht, "erledigt");
              Reset(ddMgAnsicht);
              Clear(colMgWahl)
            PressedColor: =Color.White
            PressedFill: =RGBA(23, 20, 150, 0.12)
            RadiusBottomLeft: =8
            RadiusBottomRight: =8
            RadiusTopLeft: =8
            RadiusTopRight: =8
            Size: =14
            Text: =""
            Visible: =varMgTab = "liste"
            Width: =(Parent.Width - 84) / 4
            X: =24 + 2 * ((Parent.Width - 84) / 4 + 12)
            Y: =172
      - lblMgK3Zahl:
          Control: Label@2.5.1
          Properties:
            Color: =clrPrimaer
            Fill: =clrKarte
            Font: =Font.'Segoe UI'
            FontWeight: =FontWeight.Semibold
            Height: =64
            PaddingLeft: =16
            PaddingTop: =4
            Size: =20
            Text: |-
              =With({e: Filter(Filter(colMg, (varMgTest || !Coalesce(TestDatensatz, false)) && (varMgRg = "" || RundgangName = varMgRg)), Status.Value = mgErledigt && !IsBlank(ErledigtAm))}, If(IsEmpty(e), "–", Text(Round(Average(e, DateDiff(FestgestelltAm, ErledigtAm, TimeUnit.Days)), 1)) & " Tage"))
            VerticalAlign: =VerticalAlign.Top
            Visible: =varMgTab = "liste"
            Width: =(Parent.Width - 84) / 4
            X: =24 + 3 * ((Parent.Width - 84) / 4 + 12)
            Y: =172
      - lblMgK3Text:
          Control: Label@2.5.1
          Properties:
            Color: =clrTextGrau
            Font: =Font.'Segoe UI'
            Height: =22
            PaddingLeft: =16
            Size: =12
            Text: ="ø bis erledigt"
            Visible: =varMgTab = "liste"
            Width: =(Parent.Width - 84) / 4
            X: =24 + 3 * ((Parent.Width - 84) / 4 + 12)
            Y: =212
      - btnMgK3:
          Control: Classic/Button@2.2.0
          Properties:
            BorderColor: =clrRahmen
            BorderThickness: =1
            Color: =clrText
            DisabledBorderColor: =clrGesperrtHell
            DisabledColor: =clrGesperrt
            DisabledFill: =RGBA(0, 0, 0, 0)
            DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
            Fill: =RGBA(0, 0, 0, 0)
            Font: =Font.'Segoe UI'
            Height: =64
            HoverColor: =Color.White
            HoverFill: =RGBA(23, 20, 150, 0.06)
            OnSelect: |-
              =Set(varMgAnsicht, "erledigt");
              Reset(ddMgAnsicht);
              Clear(colMgWahl)
            PressedColor: =Color.White
            PressedFill: =RGBA(23, 20, 150, 0.12)
            RadiusBottomLeft: =8
            RadiusBottomRight: =8
            RadiusTopLeft: =8
            RadiusTopRight: =8
            Size: =14
            Text: =""
            Visible: =varMgTab = "liste"
            Width: =(Parent.Width - 84) / 4
            X: =24 + 3 * ((Parent.Width - 84) / 4 + 12)
            Y: =172
      - galMg:
          Control: Gallery@2.15.0
          Variant: Vertical
          Properties:
            AccessibleLabel: ="Mängel"
            Height: =Parent.Height - 248 - 72
            Items: =Sort(Filter(Filter(colMg, (varMgTest || !Coalesce(TestDatensatz, false)) && (varMgRg = "" || RundgangName = varMgRg)), (Len(Trim(txtMgSuche.Text)) = 0 || Lower(Trim(txtMgSuche.Text)) in Lower(Coalesce(Frage, "") & " " & Coalesce(BereichName, "") & " " & Coalesce(KategorieName, "") & " " & Coalesce(Kommentar, "") & " " & Coalesce(Massnahme, "") & " " & Coalesce(Verantwortlich, ""))) && Switch(varMgAnsicht, "offen", Status.Value <> mgErledigt, "inarbeit", Status.Value = mgInArbeit, "ueber", (Status.Value <> mgErledigt && !IsBlank(Frist) && Frist < Today()), "erledigt", Status.Value = mgErledigt, "mir", Status.Value = mgErledigt && Lower(Coalesce(ErledigtVonEmail, "")) = Lower(User().Email), true)), If((Status.Value <> mgErledigt && !IsBlank(Frist) && Frist < Today()), 0, Status.Value <> mgErledigt, 1, 2) * 10000000000000 + If(Status.Value = mgErledigt, -If(IsBlank(ErledigtAm), Value(FestgestelltAm), Value(ErledigtAm)), Value(FestgestelltAm)))
            ShowScrollbar: =true
            TemplatePadding: =0
            TemplateSize: =80
            Visible: =varMgTab = "liste"
            Width: =712
            X: =24
            Y: =248
          Children:
            - lblMgHinter:
                Control: Label@2.5.1
                Properties:
                  Color: =clrText
                  Fill: =If(ThisItem.ID = varMgID, clrPrimaerHell, clrKarte)
                  Font: =Font.'Segoe UI'
                  Height: =Parent.TemplateHeight - 4
                  Size: =14
                  Text: =""
                  Width: =Parent.TemplateWidth
                  X: =0
                  Y: =0
            - btnMgWahl:
                Control: Classic/Button@2.2.0
                Properties:
                  BorderColor: =clrPrimaer
                  BorderThickness: =0
                  Color: =clrPrimaer
                  DisabledBorderColor: =clrGesperrtHell
                  DisabledColor: =clrGesperrt
                  DisabledFill: =clrGesperrtHell
                  DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
                  Fill: =RGBA(0, 0, 0, 0)
                  Font: =Font.'Segoe UI'
                  Height: =40
                  HoverColor: =clrPrimaer
                  HoverFill: =clrPrimaerHell
                  OnSelect: |-
                    =If(ThisItem.ID in colMgWahl.ID, RemoveIf(colMgWahl, ID = ThisItem.ID), Collect(colMgWahl, {ID: ThisItem.ID}));
                    Set(varFrage, "")
                  PaddingLeft: =0
                  PaddingRight: =0
                  PressedColor: =clrPrimaer
                  PressedFill: =clrPrimaerHell
                  RadiusBottomLeft: =6
                  RadiusBottomRight: =6
                  RadiusTopLeft: =6
                  RadiusTopRight: =6
                  Size: =18
                  Text: =If(ThisItem.ID in colMgWahl.ID, "☑", "☐")
                  Visible: =ThisItem.Status.Value <> mgErledigt
                  Width: =40
                  X: =6
                  Y: =18
            - lblMgPunkt:
                Control: Label@2.5.1
                Properties:
                  Color: =If(ThisItem.Status.Value = mgErledigt, clrErfolg, ThisItem.Status.Value = mgInArbeit, clrWarnung, clrFehler)
                  Font: =Font.'Segoe UI'
                  Height: =Parent.TemplateHeight - 4
                  Size: =14
                  Text: ="●"
                  Width: =18
                  X: =50
                  Y: =0
            - lblMgFrage:
                Control: Label@2.5.1
                Properties:
                  Color: =clrText
                  Font: =Font.'Segoe UI'
                  FontWeight: =FontWeight.Semibold
                  Height: =24
                  Size: =14
                  Text: =ThisItem.Frage
                  Width: =Parent.TemplateWidth - 364
                  Wrap: =false
                  X: =70
                  Y: =6
            - lblMgWdh:
                Control: Label@2.5.1
                Properties:
                  Align: =Align.Center
                  Color: =clrWarnung
                  Fill: =clrWarnungHell
                  Font: =Font.'Segoe UI'
                  FontWeight: =FontWeight.Semibold
                  Height: =22
                  Size: =11
                  Text: |-
                    =With({w: Filter(colMg As o, o.RundgangName = ThisItem.RundgangName && o.Frage = ThisItem.Frage && (varMgTest || !Coalesce(o.TestDatensatz, false)))}, If(CountRows(w) > 1, CountRows(w) & "× · ", "") & "seit " & DateDiff(Min(w, FestgestelltAm), Now(), TimeUnit.Days) & " Tagen")
                  Visible: |-
                    =With({w: Filter(colMg As o, o.RundgangName = ThisItem.RundgangName && o.Frage = ThisItem.Frage && (varMgTest || !Coalesce(o.TestDatensatz, false)))}, CountRows(w) > 1 || (ThisItem.Status.Value <> mgErledigt && DateDiff(ThisItem.FestgestelltAm, Now(), TimeUnit.Days) >= 7))
                  Width: =160
                  X: =Parent.TemplateWidth - 288
                  Y: =6
            - lblMgOrt:
                Control: Label@2.5.1
                Properties:
                  Color: =clrTextGrau
                  Font: =Font.'Segoe UI'
                  Height: =20
                  Size: =12
                  Text: |-
                    =Coalesce(ThisItem.RundgangName, "") & "  ›  " & Coalesce(ThisItem.BereichName, "") & "  ›  " & Coalesce(ThisItem.KategorieName, "") & If(Trim(Coalesce(ThisItem.Wert, "")) = "", "", "  ·  Wert: " & ThisItem.Wert)
                  Width: =Parent.TemplateWidth - 200
                  Wrap: =false
                  X: =70
                  Y: =30
            - lblMgInfo:
                Control: Label@2.5.1
                Properties:
                  Color: =If(ThisItem.Status.Value <> mgErledigt && !IsBlank(ThisItem.Frist) && ThisItem.Frist < Today(), clrFehler, clrTextGrau)
                  Font: =Font.'Segoe UI'
                  Height: =20
                  Size: =12
                  Text: ="festgestellt " & Text(ThisItem.FestgestelltAm, "dd.mm.yyyy") & If(ThisItem.Status.Value = mgInArbeit, "  ·  in Arbeit", "") & If(ThisItem.Status.Value <> mgErledigt && !IsBlank(ThisItem.Frist), "  ·  Frist " & Text(ThisItem.Frist, "dd.mm.yyyy") & If(ThisItem.Frist < Today(), " (überfällig)", ""), "") & If(ThisItem.Status.Value = mgErledigt, "  ·  erledigt" & If(IsBlank(ThisItem.ErledigtAm), "", " " & Text(ThisItem.ErledigtAm, "dd.mm.yyyy")) & If(Coalesce(ThisItem.ErledigtVon, "") = "", "", " von " & ThisItem.ErledigtVon), "") & If(fnLinkAnzahlMg(ThisItem.FotoUrls) > 0, "  ·  📷 " & fnLinkAnzahlMg(ThisItem.FotoUrls), "")
                  Width: =Parent.TemplateWidth - 200
                  Wrap: =false
                  X: =70
                  Y: =50
            - btnMgZeile:
                Control: Classic/Button@2.2.0
                Properties:
                  BorderThickness: =0
                  Color: =Color.White
                  DisabledBorderColor: =clrGesperrtHell
                  DisabledColor: =clrGesperrt
                  DisabledFill: =RGBA(0, 0, 0, 0)
                  DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
                  Fill: =RGBA(0, 0, 0, 0)
                  Font: =Font.'Segoe UI'
                  Height: =Parent.TemplateHeight - 4
                  HoverColor: =Color.White
                  HoverFill: =RGBA(23, 20, 150, 0.06)
                  OnSelect: |-
                    =Set(varMgID, ThisItem.ID);
                    Set(varFrage, "");
                    Reset(txtMgDMassnahme);
                    Reset(txtMgDVerantw);
                    Reset(dpMgDFrist);
                    Reset(txtMgDErlKom)
                  PressedColor: =Color.White
                  PressedFill: =RGBA(23, 20, 150, 0.12)
                  RadiusBottomLeft: =0
                  RadiusBottomRight: =0
                  RadiusTopLeft: =0
                  RadiusTopRight: =0
                  Size: =14
                  Text: =""
                  Width: =Parent.TemplateWidth - 176
                  X: =50
                  Y: =0
            - btnMgHaken:
                Control: Classic/Button@2.2.0
                Properties:
                  BorderThickness: =0
                  Color: =Color.White
                  DisabledBorderColor: =clrGesperrtHell
                  DisabledColor: =clrGesperrt
                  DisabledFill: =clrGesperrtHell
                  DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
                  Fill: =clrErfolg
                  Font: =Font.'Segoe UI'
                  Height: =40
                  HoverColor: =Color.White
                  HoverFill: =ColorFade(clrErfolg, -20%)
                  OnSelect: |-
                    =If(!varIsLoading && Now() >= varSperreBis,
                        If(varFrage <> "mg" & ThisItem.ID,
                            Set(varFrage, "mg" & ThisItem.ID);
                            Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds)),
                            Set(varFrage, "");
                            Set(varIsLoading, true);
                            Set(varPatchFehler, false);
                            Refresh(RG_Maengel);
                            With({m: LookUp(RG_Maengel, ID = ThisItem.ID), z: mgErledigt},
                                If(IsBlank(m.ID),
                                    Set(varPatchFehler, true),
                                    z = mgErledigt,
                                    If(IsError(Patch(RG_Maengel, m, {Status: {Value: z}, ErledigtAm: Today(), ErledigtVon: User().FullName, ErledigtVonEmail: Lower(User().Email)})), Set(varPatchFehler, true)),
                                    If(IsError(Patch(RG_Maengel, m, {Status: {Value: z}, ErledigtAm: Blank(), ErledigtVon: "", ErledigtVonEmail: "", Frist: If(z = mgInArbeit && IsBlank(m.Frist), DateAdd(Today(), 7, TimeUnit.Days), m.Frist)})), Set(varPatchFehler, true))
                                );
                                If(LookUp(RG_Maengel, ID = ThisItem.ID).Status.Value <> z, Set(varPatchFehler, true));
                                Patch(colMg, LookUp(colMg, ID = ThisItem.ID), LookUp(RG_Maengel, ID = ThisItem.ID));
                            );
                            If(varPatchFehler, Notify("Nicht gespeichert. Bitte „↻ Neu laden“ und erneut versuchen.", NotificationType.Error));
                            Set(varIsLoading, false);
                            If(!varPatchFehler, Notify("Mangel erledigt.", NotificationType.Success))
                        )
                    )
                  PaddingLeft: =4
                  PaddingRight: =4
                  PressedColor: =Color.White
                  PressedFill: =ColorFade(clrErfolg, -35%)
                  RadiusBottomLeft: =6
                  RadiusBottomRight: =6
                  RadiusTopLeft: =6
                  RadiusTopRight: =6
                  Size: =13
                  Text: =If(varFrage = "mg" & ThisItem.ID, "Wirklich?", "✓ Erledigt")
                  Visible: =ThisItem.Status.Value <> mgErledigt
                  Width: =112
                  X: =Parent.TemplateWidth - 122
                  Y: =16
            - lblMgErl:
                Control: Label@2.5.1
                Properties:
                  Align: =Align.Center
                  Color: =clrErfolg
                  Font: =Font.'Segoe UI'
                  FontWeight: =FontWeight.Semibold
                  Height: =40
                  Size: =13
                  Text: ="✓ erledigt"
                  Visible: =ThisItem.Status.Value = mgErledigt
                  Width: =112
                  X: =Parent.TemplateWidth - 122
                  Y: =16
      - lblMgLeer:
          Control: Label@2.5.1
          Properties:
            Color: =clrTextGrau
            Font: =Font.'Segoe UI'
            Height: =40
            Size: =14
            Text: =If(varIsLoading, "", "Keine Mängel in dieser Ansicht.")
            Visible: =varMgTab = "liste" && IsEmpty(galMg.AllItems)
            Width: =712
            X: =24
            Y: =260
      - lblMgDetailLeer:
          Control: Label@2.5.1
          Properties:
            Color: =clrTextGrau
            Font: =Font.'Segoe UI'
            Height: =60
            Size: =13
            Text: |-
              ="Links einen Mangel antippen: Hier stehen dann alle Angaben, Fotos, Maßnahme, Frist und Verlauf."
            Visible: =varMgTab = "liste" && (varMgID = 0 || IsBlank(LookUp(colMg, ID = varMgID).ID))
            Width: =Parent.Width - 784
            X: =760
            Y: =260
      - conMgDetail:
          Control: GroupContainer@1.5.0
          Variant: ManualLayout
          Properties:
            BorderThickness: =0
            Fill: =clrKarte
            Height: =Parent.Height - 264
            RadiusBottomLeft: =8
            RadiusBottomRight: =8
            RadiusTopLeft: =8
            RadiusTopRight: =8
            Visible: =varMgTab = "liste" && varMgID > 0 && !IsBlank(LookUp(colMg, ID = varMgID).ID)
            Width: =Parent.Width - 772
            X: =748
            Y: =248
          Children:
            - lblMgDFrage:
                Control: Label@2.5.1
                Properties:
                  Color: =clrText
                  Font: =Font.'Segoe UI'
                  FontWeight: =FontWeight.Semibold
                  Height: =48
                  Size: =16
                  Text: =LookUp(colMg, ID = varMgID).Frage
                  VerticalAlign: =VerticalAlign.Top
                  Width: =Parent.Width - 32
                  X: =16
                  Y: =8
            - lblMgDOrt:
                Control: Label@2.5.1
                Properties:
                  Color: =clrTextGrau
                  Font: =Font.'Segoe UI'
                  Height: =20
                  Size: =12
                  Text: =Coalesce(LookUp(colMg, ID = varMgID).RundgangName, "") & "  ›  " & Coalesce(LookUp(colMg, ID = varMgID).BereichName, "") & "  ›  " & Coalesce(LookUp(colMg, ID = varMgID).KategorieName, "")
                  Width: =Parent.Width - 32
                  Wrap: =false
                  X: =16
                  Y: =56
            - lblMgDVerlauf:
                Control: Label@2.5.1
                Properties:
                  Color: =clrText
                  Font: =Font.'Segoe UI'
                  Height: =20
                  Size: =12
                  Text: ="Festgestellt " & Text(LookUp(colMg, ID = varMgID).FestgestelltAm, "dd.mm.yyyy hh:mm") & " von " & Coalesce(LookUp(colMgPruefer As q, Lower(q.Email) = Lower(Coalesce(LookUp(colMg, ID = varMgID).FestgestelltVon, ""))).Title, LookUp(colMg, ID = varMgID).FestgestelltVon, "") & If(LookUp(colMg, ID = varMgID).Status.Value = mgErledigt, "  ·  erledigt" & If(IsBlank(LookUp(colMg, ID = varMgID).ErledigtAm), "", " " & Text(LookUp(colMg, ID = varMgID).ErledigtAm, "dd.mm.yyyy")) & If(Coalesce(LookUp(colMg, ID = varMgID).ErledigtVon, "") = "", "", " von " & LookUp(colMg, ID = varMgID).ErledigtVon), "")
                  Width: =Parent.Width - 32
                  Wrap: =false
                  X: =16
                  Y: =78
            - lblMgDWdh:
                Control: Label@2.5.1
                Properties:
                  Color: =If(CountRows(Filter(colMg As o, o.RundgangName = LookUp(colMg, ID = varMgID).RundgangName && o.Frage = LookUp(colMg, ID = varMgID).Frage && (varMgTest || !Coalesce(o.TestDatensatz, false)))) > 1, clrWarnung, clrTextGrau)
                  Font: =Font.'Segoe UI'
                  Height: =20
                  Size: =12
                  Text: |-
                    =With({w: Filter(colMg As o, o.RundgangName = LookUp(colMg, ID = varMgID).RundgangName && o.Frage = LookUp(colMg, ID = varMgID).Frage && (varMgTest || !Coalesce(o.TestDatensatz, false)))}, If(CountRows(w) > 1, "Kam " & CountRows(w) & "× vor: " & Concat(Sort(w, FestgestelltAm) As q, Text(q.FestgestelltAm, "dd.mm."), ", ") & "  ·  zuerst vor " & DateDiff(Min(w, FestgestelltAm), Now(), TimeUnit.Days) & " Tagen", "Bisher nur einmal festgestellt (im geladenen Zeitraum)."))
                  Width: =Parent.Width - 32
                  Wrap: =false
                  X: =16
                  Y: =98
            - lblMgDWert:
                Control: Label@2.5.1
                Properties:
                  Color: =clrText
                  Font: =Font.'Segoe UI'
                  Height: =26
                  Overflow: =Overflow.Scroll
                  Size: =13
                  Text: |-
                    =If(Trim(Coalesce(LookUp(colMg, ID = varMgID).Wert, "")) = "", "", "Wert: " & LookUp(colMg, ID = varMgID).Wert & Char(10)) & "Kommentar: " & Coalesce(LookUp(colMg, ID = varMgID).Kommentar, "–")
                  VerticalAlign: =VerticalAlign.Top
                  Width: =Parent.Width - 32
                  X: =16
                  Y: =118
            - galMgFotos:
                Control: Gallery@2.15.0
                Variant: Vertical
                Properties:
                  AccessibleLabel: ="Fotos"
                  Height: =72
                  Items: =Filter(Split(Coalesce(LookUp(colMg, ID = varMgID).FotoUrls, ""), " | "), Trim(Value) <> "")
                  ShowScrollbar: =false
                  TemplatePadding: =0
                  TemplateSize: =36
                  Width: =Parent.Width - 236
                  WrapCount: =3
                  X: =16
                  Y: =148
                Children:
                  - btnMgFoto:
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
                        Height: =32
                        HoverColor: =clrPrimaer
                        HoverFill: =clrPrimaerHell
                        OnSelect: =Launch(Trim(ThisItem.Value))
                        PaddingLeft: =2
                        PaddingRight: =2
                        PressedColor: =clrPrimaer
                        PressedFill: =clrPrimaerHell
                        RadiusBottomLeft: =6
                        RadiusBottomRight: =6
                        RadiusTopLeft: =6
                        RadiusTopRight: =6
                        Size: =12
                        Text: ="📷 öffnen"
                        Width: =Parent.TemplateWidth - 6
                        X: =0
                        Y: =0
            - btnMgDPdf:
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
                  Height: =32
                  HoverColor: =clrPrimaer
                  HoverFill: =clrPrimaerHell
                  OnSelect: |-
                    =With({d: LookUp(RG_Durchfuehrungen, ID = LookUp(colMg, ID = varMgID).DurchfuehrungID)},
                        If(IsBlank(d.ProtokollUrl), Notify("Zu diesem Rundgang gibt es noch kein archiviertes Protokoll.", NotificationType.Warning), Launch(d.ProtokollUrl))
                    )
                  PressedColor: =clrPrimaer
                  PressedFill: =clrPrimaerHell
                  RadiusBottomLeft: =6
                  RadiusBottomRight: =6
                  RadiusTopLeft: =6
                  RadiusTopRight: =6
                  Size: =12
                  Text: ="Protokoll (PDF) ›"
                  Width: =196
                  X: =Parent.Width - 212
                  Y: =148
            - lblMgDStatusT:
                Control: Label@2.5.1
                Properties:
                  Color: =clrTextGrau
                  Font: =Font.'Segoe UI'
                  Height: =20
                  Size: =12
                  Text: ="Status"
                  Width: =300
                  X: =16
                  Y: =226
            - galMgDStatus:
                Control: Gallery@2.15.0
                Variant: Vertical
                Properties:
                  AccessibleLabel: ="Status"
                  Height: =40
                  Items: |-
                    =Table({W: mgOffen, N: "Offen"}, {W: mgInArbeit, N: "In Arbeit"}, {W: mgErledigt, N: "Erledigt"})
                  ShowScrollbar: =false
                  TemplatePadding: =0
                  TemplateSize: =40
                  Width: =420
                  WrapCount: =3
                  X: =16
                  Y: =246
                Children:
                  - btnMgDStatus:
                      Control: Classic/Button@2.2.0
                      Properties:
                        BorderColor: =If(ThisItem.W = LookUp(colMg, ID = varMgID).Status.Value, clrPrimaer, clrRahmen)
                        BorderThickness: =1
                        Color: =If(ThisItem.W = LookUp(colMg, ID = varMgID).Status.Value, Color.White, clrText)
                        DisabledBorderColor: =If(ThisItem.W = LookUp(colMg, ID = varMgID).Status.Value, clrPrimaer, clrRahmen)
                        DisabledColor: =If(ThisItem.W = LookUp(colMg, ID = varMgID).Status.Value, clrPrimaer, clrTextGrau)
                        DisabledFill: =If(ThisItem.W = LookUp(colMg, ID = varMgID).Status.Value, clrPrimaerHell, clrKarte)
                        DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
                        Fill: =If(ThisItem.W = LookUp(colMg, ID = varMgID).Status.Value, clrPrimaer, clrKarte)
                        Font: =Font.'Segoe UI'
                        Height: =36
                        HoverColor: =If(ThisItem.W = LookUp(colMg, ID = varMgID).Status.Value, Color.White, clrText)
                        HoverFill: =If(ThisItem.W = LookUp(colMg, ID = varMgID).Status.Value, ColorFade(clrPrimaer, -20%), clrPrimaerHell)
                        OnSelect: |-
                          =If(!varIsLoading && Now() >= varSperreBis && ThisItem.W <> LookUp(colMg, ID = varMgID).Status.Value,
                              Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));
                              Set(varIsLoading, true);
                              Set(varPatchFehler, false);
                              Refresh(RG_Maengel);
                              With({m: LookUp(RG_Maengel, ID = varMgID), z: ThisItem.W},
                                  If(IsBlank(m.ID),
                                      Set(varPatchFehler, true),
                                      z = mgErledigt,
                                      If(IsError(Patch(RG_Maengel, m, {Status: {Value: z}, ErledigtAm: Today(), ErledigtVon: User().FullName, ErledigtVonEmail: Lower(User().Email)})), Set(varPatchFehler, true)),
                                      If(IsError(Patch(RG_Maengel, m, {Status: {Value: z}, ErledigtAm: Blank(), ErledigtVon: "", ErledigtVonEmail: "", Frist: If(z = mgInArbeit && IsBlank(m.Frist), DateAdd(Today(), 7, TimeUnit.Days), m.Frist)})), Set(varPatchFehler, true))
                                  );
                                  If(LookUp(RG_Maengel, ID = varMgID).Status.Value <> z, Set(varPatchFehler, true));
                                  Patch(colMg, LookUp(colMg, ID = varMgID), LookUp(RG_Maengel, ID = varMgID));
                              );
                              If(varPatchFehler, Notify("Nicht gespeichert. Bitte „↻ Neu laden“ und erneut versuchen.", NotificationType.Error));
                              Set(varIsLoading, false);
                              Reset(dpMgDFrist)
                          )
                        PressedColor: =Color.White
                        PressedFill: =ColorFade(clrPrimaer, -35%)
                        RadiusBottomLeft: =6
                        RadiusBottomRight: =6
                        RadiusTopLeft: =6
                        RadiusTopRight: =6
                        Size: =13
                        Text: =ThisItem.N
                        Width: =Parent.TemplateWidth - 6
                        X: =0
                        Y: =0
            - lblMgDMassT:
                Control: Label@2.5.1
                Properties:
                  Color: =clrTextGrau
                  Font: =Font.'Segoe UI'
                  Height: =20
                  Size: =12
                  Text: ="Maßnahme"
                  Width: =300
                  X: =16
                  Y: =292
            - txtMgDMassnahme:
                Control: Classic/TextInput@2.3.2
                Properties:
                  AccessibleLabel: ="Maßnahme"
                  BorderColor: =clrRahmen
                  Color: =clrText
                  Default: =Coalesce(LookUp(colMg, ID = varMgID).Massnahme, "")
                  DisplayMode: =If(varIsLoading, DisplayMode.View, DisplayMode.Edit)
                  Fill: =clrKarte
                  FocusedBorderColor: =clrPrimaer
                  Font: =Font.'Segoe UI'
                  Height: =44
                  HintText: ="Was wird getan?"
                  HoverBorderColor: =clrPrimaer
                  Mode: =TextMode.MultiLine
                  OnChange: =false
                  Size: =13
                  Width: =Parent.Width - 32
                  X: =16
                  Y: =312
            - lblMgDVerT:
                Control: Label@2.5.1
                Properties:
                  Color: =clrTextGrau
                  Font: =Font.'Segoe UI'
                  Height: =20
                  Size: =12
                  Text: ="Verantwortlich"
                  Width: =(Parent.Width - 48) / 2
                  X: =16
                  Y: =362
            - txtMgDVerantw:
                Control: Classic/TextInput@2.3.2
                Properties:
                  AccessibleLabel: ="Verantwortlich"
                  BorderColor: =clrRahmen
                  Color: =clrText
                  Default: =Coalesce(LookUp(colMg, ID = varMgID).Verantwortlich, "")
                  DisplayMode: =If(varIsLoading, DisplayMode.View, DisplayMode.Edit)
                  Fill: =clrKarte
                  FocusedBorderColor: =clrPrimaer
                  Font: =Font.'Segoe UI'
                  Height: =40
                  HintText: ="z. B. Haustechnik"
                  HoverBorderColor: =clrPrimaer
                  OnChange: =false
                  Size: =13
                  Width: =(Parent.Width - 48) / 2
                  X: =16
                  Y: =382
            - lblMgDFristT:
                Control: Label@2.5.1
                Properties:
                  Color: =clrTextGrau
                  Font: =Font.'Segoe UI'
                  Height: =20
                  Size: =12
                  Text: ="Frist"
                  Width: =200
                  X: =(Parent.Width - 48) / 2 + 32
                  Y: =362
            - dpMgDFrist:
                Control: Classic/DatePicker@2.6.0
                Properties:
                  AccessibleLabel: ="Frist"
                  BorderColor: =clrRahmen
                  Color: =clrText
                  DefaultDate: =LookUp(colMg, ID = varMgID).Frist
                  DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
                  Font: =Font.'Segoe UI'
                  Format: =DateTimeFormat.ShortDate
                  Height: =40
                  IconBackground: =clrPrimaer
                  IconFill: =Color.White
                  OnChange: =false
                  Size: =14
                  StartOfWeek: =StartOfWeek.Monday
                  Width: =(Parent.Width - 48) / 2
                  X: =(Parent.Width - 48) / 2 + 32
                  Y: =382
            - lblMgDErlT:
                Control: Label@2.5.1
                Properties:
                  Color: =clrTextGrau
                  Font: =Font.'Segoe UI'
                  Height: =20
                  Size: =12
                  Text: ="Kommentar zur Erledigung (optional)"
                  Width: =400
                  X: =16
                  Y: =428
            - txtMgDErlKom:
                Control: Classic/TextInput@2.3.2
                Properties:
                  AccessibleLabel: ="Kommentar zur Erledigung"
                  BorderColor: =clrRahmen
                  Color: =clrText
                  Default: =Coalesce(LookUp(colMg, ID = varMgID).ErledigtKommentar, "")
                  DisplayMode: =If(varIsLoading, DisplayMode.View, DisplayMode.Edit)
                  Fill: =clrKarte
                  FocusedBorderColor: =clrPrimaer
                  Font: =Font.'Segoe UI'
                  Height: =44
                  HintText: ="z. B. Filter getauscht"
                  HoverBorderColor: =clrPrimaer
                  Mode: =TextMode.MultiLine
                  OnChange: =false
                  Size: =13
                  Width: =Parent.Width - 196
                  X: =16
                  Y: =448
            - btnMgDSpeichern:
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
                  Height: =44
                  HoverColor: =Color.White
                  HoverFill: =ColorFade(clrPrimaer, -20%)
                  OnSelect: |-
                    =If(!varIsLoading && Now() >= varSperreBis && varMgID > 0,
                        Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));
                        Set(varIsLoading, true);
                        Set(varPatchFehler, false);
                        Refresh(RG_Maengel);
                        With({m: LookUp(RG_Maengel, ID = varMgID)},
                            If(IsBlank(m.ID),
                                Set(varPatchFehler, true),
                                If(IsError(Patch(RG_Maengel, m, {Massnahme: Trim(txtMgDMassnahme.Text), Verantwortlich: Trim(txtMgDVerantw.Text), Frist: dpMgDFrist.SelectedDate, ErledigtKommentar: Trim(txtMgDErlKom.Text)})), Set(varPatchFehler, true))
                            )
                        );
                        Patch(colMg, LookUp(colMg, ID = varMgID), LookUp(RG_Maengel, ID = varMgID));
                        If(varPatchFehler, Notify("Nicht gespeichert. Bitte erneut versuchen.", NotificationType.Error), Notify("Gespeichert.", NotificationType.Success));
                        Set(varIsLoading, false)
                    )
                  PressedColor: =Color.White
                  PressedFill: =ColorFade(clrPrimaer, -35%)
                  RadiusBottomLeft: =6
                  RadiusBottomRight: =6
                  RadiusTopLeft: =6
                  RadiusTopRight: =6
                  Size: =14
                  Text: ="Speichern"
                  Width: =152
                  X: =Parent.Width - 168
                  Y: =448
      - lblMgWahl:
          Control: Label@2.5.1
          Properties:
            Color: =clrText
            Font: =Font.'Segoe UI'
            FontWeight: =FontWeight.Semibold
            Height: =44
            Size: =14
            Text: =CountRows(colMgWahl) & " ausgewählt"
            Visible: =varMgTab = "liste" && !IsEmpty(colMgWahl)
            Width: =180
            X: =24
            Y: =Parent.Height - 60
      - btnMgWahlAlle:
          Control: Classic/Button@2.2.0
          Properties:
            BorderThickness: =0
            Color: =Color.White
            DisabledBorderColor: =clrGesperrtHell
            DisabledColor: =clrGesperrt
            DisabledFill: =clrGesperrtHell
            DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
            Fill: =clrErfolg
            Font: =Font.'Segoe UI'
            Height: =44
            HoverColor: =Color.White
            HoverFill: =ColorFade(clrErfolg, -20%)
            OnSelect: |-
              =If(!varIsLoading && Now() >= varSperreBis,
                  If(varFrage <> "mgalle",
                      Set(varFrage, "mgalle");
                      Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds)),
                      Set(varFrage, "");
                      Set(varIsLoading, true);
                      Clear(colMgFehler);
                      Refresh(RG_Maengel);
                      ForAll(colMgWahl As w,
                          With({m: LookUp(RG_Maengel, ID = w.ID)},
                              If(IsBlank(m.ID),
                                  Collect(colMgFehler, {ID: w.ID}),
                                  m.Status.Value <> mgErledigt,
                                  If(IsError(Patch(RG_Maengel, m, {Status: {Value: mgErledigt}, ErledigtAm: Today(), ErledigtVon: User().FullName, ErledigtVonEmail: Lower(User().Email)})), Collect(colMgFehler, {ID: w.ID}))
                              )
                          )
                      );
                      Refresh(RG_Maengel);
                      ForAll(colMgWahl As w, If(LookUp(RG_Maengel, ID = w.ID).Status.Value <> mgErledigt && IsBlank(LookUp(colMgFehler, ID = w.ID).ID), Collect(colMgFehler, {ID: w.ID})));
                      ClearCollect(colMg, Sort(Filter(RG_Maengel, FestgestelltAm >= varMgVon && FestgestelltAm < varMgBis), FestgestelltAm, SortOrder.Descending));
                      If(IsEmpty(colMgFehler),
                          Notify(CountRows(colMgWahl) & " Mängel erledigt.", NotificationType.Success);
                          Clear(colMgWahl),
                          Notify(CountRows(colMgFehler) & " von " & CountRows(colMgWahl) & " Mängeln konnten nicht gespeichert werden. Sie bleiben ausgewählt.", NotificationType.Error);
                          ClearCollect(colMgWahl, colMgFehler)
                      );
                      Set(varIsLoading, false)
                  )
              )
            PressedColor: =Color.White
            PressedFill: =ColorFade(clrErfolg, -35%)
            RadiusBottomLeft: =6
            RadiusBottomRight: =6
            RadiusTopLeft: =6
            RadiusTopRight: =6
            Size: =14
            Text: =If(varFrage = "mgalle", "Wirklich " & CountRows(colMgWahl) & " erledigen?", "✓ Ausgewählte erledigen")
            Visible: =varMgTab = "liste" && !IsEmpty(colMgWahl)
            Width: =300
            X: =212
            Y: =Parent.Height - 60
      - btnMgWahlLeer:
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
            OnSelect: |-
              =Clear(colMgWahl);
              Set(varFrage, "")
            PressedColor: =clrPrimaer
            PressedFill: =clrPrimaerHell
            RadiusBottomLeft: =6
            RadiusBottomRight: =6
            RadiusTopLeft: =6
            RadiusTopRight: =6
            Size: =14
            Text: ="Auswahl aufheben"
            Visible: =varMgTab = "liste" && !IsEmpty(colMgWahl)
            Width: =200
            X: =524
            Y: =Parent.Height - 60
      - galMgPdf:
          Control: Gallery@2.15.0
          Variant: Vertical
          Properties:
            AccessibleLabel: ="PDF-Berichte"
            Height: =Parent.Height - 192
            Items: =Sort(Filter(colMgDurch As d, (varMgTest || !Coalesce(d.TestDatensatz, false)) && (varMgRg = "" || d.RundgangName = varMgRg) && (!IsBlank(d.ProtokollUrl) || !IsBlank(d.EndeZeit)) && (Len(Trim(txtMgSuche.Text)) = 0 || Lower(Trim(txtMgSuche.Text)) in Lower(Coalesce(d.RundgangName, "") & " " & Coalesce(d.PrueferName, ""))) && Switch(varMgPdfAnsicht, "mit", CountRows(Filter(colMg, DurchfuehrungID = d.ID)) > 0, "offen", CountRows(Filter(colMg, DurchfuehrungID = d.ID && Status.Value <> mgErledigt)) > 0, true)), Value(StartZeit), SortOrder.Descending)
            ShowScrollbar: =true
            TemplatePadding: =0
            TemplateSize: =64
            Visible: =varMgTab = "pdf"
            Width: =Parent.Width - 48
            X: =24
            Y: =176
          Children:
            - lblMgPHinter:
                Control: Label@2.5.1
                Properties:
                  Color: =clrText
                  Fill: =clrKarte
                  Font: =Font.'Segoe UI'
                  Height: =Parent.TemplateHeight - 4
                  Size: =14
                  Text: =""
                  Width: =Parent.TemplateWidth
                  X: =0
                  Y: =0
            - lblMgPTitel:
                Control: Label@2.5.1
                Properties:
                  Color: =clrText
                  Font: =Font.'Segoe UI'
                  FontWeight: =FontWeight.Semibold
                  Height: =28
                  Size: =14
                  Text: =Text(ThisItem.StartZeit, "dd.mm.yyyy") & "  ·  " & Coalesce(ThisItem.RundgangName, "") & If(Coalesce(ThisItem.TestDatensatz, false), "  ·  Test", "")
                  Width: =Parent.TemplateWidth - 260
                  Wrap: =false
                  X: =16
                  Y: =4
            - lblMgPInfo:
                Control: Label@2.5.1
                Properties:
                  Color: =clrTextGrau
                  Font: =Font.'Segoe UI'
                  Height: =24
                  Size: =12
                  Text: |-
                    ="Prüfer: " & Coalesce(ThisItem.PrueferName, "") & "  ·  " & CountRows(Filter(colMg, DurchfuehrungID = ThisItem.ID)) & " Mängel" & If(CountRows(Filter(colMg, DurchfuehrungID = ThisItem.ID && Status.Value <> mgErledigt)) > 0, " (davon " & CountRows(Filter(colMg, DurchfuehrungID = ThisItem.ID && Status.Value <> mgErledigt)) & " offen)", "")
                  Width: =Parent.TemplateWidth - 260
                  Wrap: =false
                  X: =16
                  Y: =32
            - btnMgPOeffnen:
                Control: Classic/Button@2.2.0
                Properties:
                  BorderColor: =clrPrimaer
                  BorderThickness: =1
                  Color: =clrPrimaer
                  DisabledBorderColor: =clrGesperrtHell
                  DisabledColor: =clrGesperrt
                  DisabledFill: =clrGesperrtHell
                  DisplayMode: =If(IsBlank(ThisItem.ProtokollUrl), DisplayMode.Disabled, DisplayMode.Edit)
                  Fill: =clrKarte
                  Font: =Font.'Segoe UI'
                  Height: =40
                  HoverColor: =clrPrimaer
                  HoverFill: =clrPrimaerHell
                  OnSelect: =If(!IsBlank(ThisItem.ProtokollUrl), Launch(ThisItem.ProtokollUrl))
                  PressedColor: =clrPrimaer
                  PressedFill: =clrPrimaerHell
                  RadiusBottomLeft: =6
                  RadiusBottomRight: =6
                  RadiusTopLeft: =6
                  RadiusTopRight: =6
                  Size: =13
                  Text: =If(IsBlank(ThisItem.ProtokollUrl), "noch nicht archiviert", "PDF öffnen ›")
                  Width: =220
                  X: =Parent.TemplateWidth - 236
                  Y: =10
      - lblMgPLeer:
          Control: Label@2.5.1
          Properties:
            Color: =clrTextGrau
            Font: =Font.'Segoe UI'
            Height: =40
            Size: =14
            Text: =If(varIsLoading, "", "Keine Berichte in diesem Zeitraum.")
            Visible: =varMgTab = "pdf" && IsEmpty(galMgPdf.AllItems)
            Width: =Parent.Width - 48
            X: =24
            Y: =186
      - conMgLaden:
          Control: GroupContainer@1.5.0
          Variant: ManualLayout
          Properties:
            BorderThickness: =0
            Fill: =RGBA(255, 255, 255, 0.7)
            Height: =Parent.Height
            Visible: =varIsLoading
            Width: =Parent.Width
          Children:
            - btnMgLadenSperre:
                Control: Classic/Button@2.2.0
                Properties:
                  BorderThickness: =0
                  Color: =Color.White
                  DisabledBorderColor: =clrGesperrtHell
                  DisabledColor: =clrGesperrt
                  DisabledFill: =RGBA(0, 0, 0, 0)
                  DisplayMode: =DisplayMode.Edit
                  Fill: =RGBA(0, 0, 0, 0)
                  Font: =Font.'Segoe UI'
                  Height: =Parent.Height
                  HoverColor: =Color.White
                  HoverFill: =RGBA(0, 0, 0, 0)
                  OnSelect: =false
                  PressedColor: =Color.White
                  PressedFill: =RGBA(0, 0, 0, 0)
                  RadiusBottomLeft: =0
                  RadiusBottomRight: =0
                  RadiusTopLeft: =0
                  RadiusTopRight: =0
                  Size: =14
                  Text: =""
                  Width: =Parent.Width
                  X: =0
                  Y: =0
            - lblMgLadenText:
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
                  X: =0
                  Y: =(Parent.Height - 60) / 2
            - lblMgLadenHinweis:
                Control: Label@2.5.1
                Properties:
                  Align: =Align.Center
                  Color: =clrTextGrau
                  Font: =Font.'Segoe UI'
                  Height: =24
                  Size: =12
                  Text: ="Hängt das länger als eine Minute? Dann:"
                  Width: =Parent.Width
                  X: =0
                  Y: =(Parent.Height - 60) / 2 + 80
            - btnMgLadenAusweg:
                Control: Classic/Button@2.2.0
                Properties:
                  BorderColor: =clrPrimaer
                  BorderThickness: =1
                  Color: =clrPrimaer
                  DisabledBorderColor: =clrGesperrtHell
                  DisabledColor: =clrGesperrt
                  DisabledFill: =clrGesperrtHell
                  DisplayMode: =DisplayMode.Edit
                  Fill: =clrKarte
                  Font: =Font.'Segoe UI'
                  Height: =40
                  HoverColor: =clrPrimaer
                  HoverFill: =clrPrimaerHell
                  OnSelect: |-
                    =Set(varJob, "");
                    Set(varArbeitStart, false);
                    Set(varIsLoading, false);
                    Navigate(scrListe, ScreenTransition.None)
                  PressedColor: =clrPrimaer
                  PressedFill: =clrPrimaerHell
                  RadiusBottomLeft: =6
                  RadiusBottomRight: =6
                  RadiusTopLeft: =6
                  RadiusTopRight: =6
                  Size: =13
                  Text: ="Zur Übersicht"
                  Width: =200
                  X: =(Parent.Width - 200) / 2
                  Y: =(Parent.Height - 60) / 2 + 108
```

### B2.1 · `App.Formulas`

**Pfad:** `App` → Formulas

```
clrPrimaer = ColorValue("#171496");;
clrPrimaerHell = ColorValue("#E8E8F7");;
clrHintergrund = ColorValue("#F4F5F9");;
clrKarte = Color.White;;
clrRahmen = ColorValue("#DADCE5");;
clrText = ColorValue("#1B1B1F");;
clrTextGrau = ColorValue("#5F6370");;
clrErfolg = ColorValue("#0F7B3F");;
clrErfolgHell = ColorValue("#E3F4EA");;
clrFehler = ColorValue("#B3261E");;
clrFehlerHell = ColorValue("#FCE8E6");;
clrWarnung = ColorValue("#9A5B00");;
clrWarnungHell = ColorValue("#FFF4E0");;
clrGesperrt = ColorValue("#9AA0A6");;
clrGesperrtHell = ColorValue("#EEF0F3");;
mgOffen = "Offen";;
mgInArbeit = "InArbeit";;
mgErledigt = "Erledigt";;
cfgBildBibliothek = "https://technoformgroup.sharepoint.com/sites/IMSKonzept/RG_Hinweisbilder";;
fnStatus(s: Text; aktiv: Boolean): Text = If(s = "Vorlage"; "Vorlage"; aktiv; "Aktiv"; s = "Entwurf"; "Entwurf"; "Archiviert");;
fnAktiveFassung(f: Number): Number = If(Coalesce(f; 0) > 0; f; 1);;
fnTypName(t: Text): Text = Switch(t; "IONIO"; "i.O. / n.i.O."; "ZAHL"; "Zahl"; "AUSWAHL"; "Auswahl"; "MEHRFACH"; "Mehrfachauswahl"; "TEXT"; "Text"; "DATUM"; "Datum"; "DATUMZEIT"; "Datum + Uhrzeit"; t);;
fnTypKurz(t: Text): Text = Switch(t; "IONIO"; "i.O./n.i.O."; "ZAHL"; "Zahl"; "AUSWAHL"; "Auswahl"; "MEHRFACH"; "Mehrfach"; "TEXT"; "Text"; "DATUM"; "Datum"; "DATUMZEIT"; "Datum+Zeit"; t);;
fnFotoWert(f: Text; alt: Boolean): Text = If(f = "Aus" || f = "Optional" || f = "Pflicht" || f = "Bei Mangel Pflicht"; f; alt; "Optional"; "Aus");;
fnFotoText(f: Text): Text = Switch(f; "Optional"; "Foto freiwillig"; "Pflicht"; "Foto immer Pflicht"; "Bei Mangel Pflicht"; "Foto Pflicht bei Mangel"; "kein Foto (bei n.i.O. möglich)");;
fnGrenzmodus(g: Text): Text = If(g = "Warnen" || g = "Sperren"; g; "Mangel");;
fnGrenzText(mi: Number; ma: Number; einheit: Text): Text = If(IsBlank(mi) && IsBlank(ma); "keine Grenzen"; "i.O. " & If(IsBlank(mi); ""; "ab " & Text(mi)) & If(IsBlank(mi) || IsBlank(ma); ""; " ") & If(IsBlank(ma); ""; "bis " & Text(ma)) & If(Trim(Coalesce(einheit; "")) = ""; ""; " " & einheit));;
fnWerte(t: Text): Number = CountRows(Filter(Split(Coalesce(t; ""); ";") As s; Trim(s.Value) <> ""));;
fnWerteDoppelt(t: Text): Boolean = CountRows(Distinct(Filter(Split(Coalesce(t; ""); ";") As s; Trim(s.Value) <> ""); Lower(Trim(Value)))) < fnWerte(t);;
fnBedNorm(w: Text): Text = Lower(Substitute(Substitute(Trim(Coalesce(w; "")); "."; ""); " "; ""));;
fnBedGueltig(w: Text; typ: Text; auswahl: Text): Boolean = With({n: fnBedNorm(w)}; n = "*" || ((typ = "IONIO" || typ = "ZAHL") && (n = "io" || n = "nio")) || ((typ = "AUSWAHL" || typ = "MEHRFACH") && CountRows(Filter(Split(auswahl; ";") As s; fnBedNorm(s.Value) = n)) > 0));;
fnBedText(w: Text): Text = Switch(fnBedNorm(w); "nio"; "n.i.O. (Mangel)"; "io"; "i.O."; "*"; "beantwortet"; Trim(Coalesce(w; "")));;
fnWochentag(n: Number): Text = Switch(n; 1; "Montag"; 2; "Dienstag"; 3; "Mittwoch"; 4; "Donnerstag"; 5; "Freitag"; 6; "Samstag"; 7; "Sonntag"; "?");;
fnLinkAnzahlMg(t: Text): Number = CountRows(Filter(Split(Coalesce(t; ""); " | ") As s; Trim(s.Value) <> ""));;
fnZyklus(z: Number): Text = If(Coalesce(z; 1) <= 1; "jede Woche"; "alle " & z & " Wochen");;
fnMontag(d: Date): DateTime = DateAdd(d; 1 - Weekday(d; StartOfWeek.Monday); TimeUnit.Days);;
fnPlanPasst(start: DateTime; bis: DateTime; wt: Number; zyklus: Number; d: Date): Boolean = With({t0: DateDiff(start; d; TimeUnit.Days); t: DateDiff(DateAdd(start; 1 - Weekday(start; StartOfWeek.Monday); TimeUnit.Days); d; TimeUnit.Days)}; !IsBlank(start) && Weekday(d; StartOfWeek.Monday) = wt && t0 >= 0 && (IsBlank(bis) || DateDiff(d; bis; TimeUnit.Days) >= 0) && Mod(RoundDown(t / 7; 0); Max(1; zyklus)) = 0);;
```

```diff
+mgOffen = "Offen";;
+mgInArbeit = "InArbeit";;
+mgErledigt = "Erledigt";;
+fnLinkAnzahlMg(t: Text): Number = CountRows(Filter(Split(Coalesce(t; ""); " | ") As s; Trim(s.Value) <> ""));;
```

**Kurz erklärt:** Neu: die drei Status-Werte `mgOffen`, `mgInArbeit`, `mgErledigt` (an **einer** Stelle, falls SharePoint andere Schreibweisen hat) und `fnLinkAnzahlMg` (Zahl der Fotos).

**Nachprüfen:** endet auf `(d; bis; TimeUnit.Days) >= 0) && Mod(RoundDown(t / 7; 0); Max(1; zyklus)) = 0);;`

### B2.2 · `App.OnStart`

**Pfad:** `App` → OnStart

```
Set(varIsLoading; false);;
Set(varLadeText; "");;
Set(varSperreBis; Now());;
Set(varPatchFehler; false);;
Set(varJob; "");;
Set(varNach; "");;
Set(varKopieNach; "");;
Set(varArbeitStart; false);;
Set(varRgID; 0);;
Set(varRg; Defaults(RG_Rundgaenge));;
Set(varFassung; 0);;
Set(varSchreibbar; false);;
Set(varIstVorlage; false);;
Set(varAuswahlEbene; 0);;
Set(varAuswahlID; 0);;
Set(varCtxB; 0);;
Set(varCtxK; 0);;
Set(varFrage; "");;
Set(varGespeichertText; "");;
Set(varAlleZeigen; false);;
Set(varNeuOffen; false);;
Set(varNeuLeer; true);;
Set(varNeuRg; Defaults(RG_Rundgaenge));;
Set(varNeuID; 0);;
Set(varHolenOffen; false);;
Set(varHolenEbene; 0);;
Set(varHolenID; 0);;
Set(varMehrereOffen; false);;
Set(varMehrTyp; "IONIO");;
Set(varMehrPflicht; true);;
Set(varBildOffen; false);;
Set(varAktivOffen; false);;
Set(varZielR; 0);;
Set(varZielF; 0);;
Set(varZielB; 0);;
Set(varZielK; 0);;
Set(varZielBAktiv; false);;
Set(varKopieBehalteR; false);;
Set(varKopieZusatz; "");;
Set(varKopieFehler; 0);;
Set(varQuelleR; 0);;
Set(varQuelleF; 0);;
Set(varQuelleNurAktiv; false);;
Set(varHeuteLaeuft; false);;
Set(varPlanRgID; 0);;
Set(varPlanRg; Defaults(RG_Rundgaenge));;
Set(varCodeOffen; false);;
Set(varZcID; 0);;
Set(varEntwurfOk; true);;
Set(varAktivRest; false);;
Set(varVorlageNeu; Defaults(RG_Rundgaenge));;
Set(varNioOffen; false);;
Set(varKoID; 0);;
Set(varZaOffen; false);;
Set(varAnID; 0);;
Set(varMgTab; "liste");;
Set(varMgAnsicht; "offen");;
Set(varMgPdfAnsicht; "alle");;
Set(varMgZeitraum; "alles");;
Set(varMgVon; Date(2000; 1; 1));;
Set(varMgBis; DateAdd(Today(); 1; TimeUnit.Days));;
Set(varMgRg; "");;
Set(varMgTest; false);;
Set(varMgID; 0)
```

```diff
-Set(varAnID; 0)
+Set(varAnID; 0);;
+Set(varMgTab; "liste");;
+Set(varMgAnsicht; "offen");;
+Set(varMgPdfAnsicht; "alle");;
+Set(varMgZeitraum; "alles");;
+Set(varMgVon; Date(2000; 1; 1));;
+Set(varMgBis; DateAdd(Today(); 1; TimeUnit.Days));;
+Set(varMgRg; "");;
+Set(varMgTest; false);;
+Set(varMgID; 0)
```

**Kurz erklärt:** Neu: Startwerte der Mängel-Ansicht (`varMgTab`, `varMgAnsicht`, `varMgPdfAnsicht`, `varMgZeitraum`, `varMgVon`, `varMgBis`, `varMgRg`, `varMgTest`, `varMgID`).

**Nachprüfen:** endet auf `Set(varMgID; 0)`

### B2.3 · `galPr.Height`

**Pfad:** `scrEditor › conEdRechts › galPr` → Height

```
Parent.Height - 52
```

```diff
-Parent.Height - 392
+Parent.Height - 52
```

**Kurz erklärt:** 

**Nachprüfen:** endet auf `Parent.Height - 52`

### B2.4 · `galPr.Y`

**Pfad:** `scrEditor › conEdRechts › galPr` → Y

```
44
```

```diff
-384
+44
```

**Kurz erklärt:** 

**Nachprüfen:** endet auf `44`

### B2.5 · `lblPrLeer.Y`

**Pfad:** `scrEditor › conEdRechts › lblPrLeer` → Y

```
44
```

```diff
-384
+44
```

**Kurz erklärt:** 

**Nachprüfen:** endet auf `44`

### B2.6 · `lblPrTitel.Y`

**Pfad:** `scrEditor › conEdRechts › lblPrTitel` → Y

```
8
```

```diff
-350
+8
```

**Kurz erklärt:** 

**Nachprüfen:** endet auf `8`

### B2.7 · `scrListe.OnVisible`

**Pfad:** `scrListe` → OnVisible

```
Set(varIsLoading; true);;
Set(varLadeText; "");;
Set(varFrage; "");;
Set(varNeuOffen; false);;
Concurrent(Refresh(RG_Rundgaenge); Refresh(RG_Plan); Refresh(RG_Maengel));;
Concurrent(ClearCollect(colRg; RG_Rundgaenge); ClearCollect(colPlanAlle; RG_Plan); ClearCollect(colMgZahl; ShowColumns(Filter(RG_Maengel; Status.Value = mgOffen || Status.Value = mgInArbeit); ID; TestDatensatz)));;
Set(varIsLoading; false)
```

```diff
-Concurrent(Refresh(RG_Rundgaenge); Refresh(RG_Plan));;
-Concurrent(ClearCollect(colRg; RG_Rundgaenge); ClearCollect(colPlanAlle; RG_Plan));;
+Concurrent(Refresh(RG_Rundgaenge); Refresh(RG_Plan); Refresh(RG_Maengel));;
+Concurrent(ClearCollect(colRg; RG_Rundgaenge); ClearCollect(colPlanAlle; RG_Plan); ClearCollect(colMgZahl; ShowColumns(Filter(RG_Maengel; Status.Value = mgOffen || Status.Value = mgInArbeit); ID; TestDatensatz)));;
```

**Kurz erklärt:** Lädt zusätzlich die offenen und in Arbeit befindlichen Mängel (nur ID und Test-Kennzeichen) für die Zahl auf dem Knopf „⚠ Mängel“.

**Nachprüfen:** endet auf `Set(varIsLoading; false)`

## Test

| # | Schritt | erwartet |
|---|---|---|
| T1 | Übersicht öffnen | Knopf „⚠ Mängel (n offen) ›“, n = nicht erledigte Mängel ohne Testläufe |
| T2 | Knopf antippen | Reiter „Mängel“, Ansicht „Nicht erledigt“, Zeitraum „Alles“; Kacheln zeigen Zahlen |
| T3 | Zeitraum „Letzte 7 Tage“, dann „Eigener Zeitraum“ mit Von/Bis | Liste und Zahl oben rechts passen sich an |
| T4 | Rundgang wählen, Suchwort eingeben | nur passende Mängel |
| T5 | Mangel antippen | Vollansicht rechts mit Verlauf, Fotos, Protokoll-Knopf |
| T6 | Status „In Arbeit“ | Punkt orange; Frist = heute + 7 (wenn leer); in SharePoint `Status` = InArbeit |
| T7 | Maßnahme, Verantwortlich, Frist ändern → Speichern | „Gespeichert.“; nach „↻ Neu laden“ noch da |
| T8 | „✓ Erledigt“ einmal tippen | Text „Wirklich?“, nichts gespeichert |
| T9 | nach 1 s noch einmal tippen | Mangel verschwindet aus „Nicht erledigt“; unter „Erledigt“ mit „erledigt <heute> von <dein Name>“; in SharePoint `ErledigtVon`/`ErledigtVonEmail` gefüllt und `ErledigtAm` = **heutiges Datum** (nicht gestern) |
| T10 | „✓ Erledigt“ an einem anderen Mangel doppelt schnell tippen | erster Tipp zeigt „Wirklich?“, der zweite (zu schnell) tut nichts; SharePoint-Versionsverlauf des Mangels: keine neue Version |
| T11 | drei Kästchen ankreuzen → „Ausgewählte erledigen“ → nach 1 s „Wirklich 3 erledigen?“ | alle drei erledigt, Auswahl leer |
| T12 | Erledigten Mangel → Status „Offen“ | `ErledigtAm/Von/VonEmail` leer, wieder in „Nicht erledigt“ |
| T13 | Ansicht „Von mir erledigt“ | nur die in T9/T11 erledigten Mängel; Kachel „überfällig“ antippen → Ansicht springt auf „Überfällig“, nur Mängel mit Frist vor heute |
| T13b | Kommentar zur Erledigung tippen, dann Status „Erledigt“ | Kommentar bleibt im Feld stehen; „Speichern“ speichert ihn |
| T13c | 2 Mängel ankreuzen, dann Ansicht oder Zeitraum wechseln | Auswahl ist leer (nichts Unsichtbares wird mit erledigt) |
| T13e | Denselben Prüfpunkt in zwei Läufen n.i.O. melden (Testlauf, „Testläufe“ an) | beide Zeilen zeigen „2× · seit … Tagen“; Vollansicht „Kam 2× vor: …“ mit beiden Daten |
| T13f | Mangel, der seit 7+ Tagen offen ist und nur einmal vorkam | Marke „seit n Tagen“ (ohne „×“); erledigte Einzelmängel ohne Marke |
| T13d | Mangel mit 4 oder mehr Fotos | alle Fotos als Knöpfe sichtbar (2 Zeilen, darüber scrollen) |
| T14 | Reiter „PDF-Berichte“ → „PDF öffnen ›“ | Protokoll öffnet im Browser; Läufe ohne Archiv zeigen „noch nicht archiviert“ (gesperrt) |
| T15 | „Testläufe“ an/aus | Testläufe erscheinen/verschwinden in beiden Reitern und in den Zahlen |

## Rückweg

1. `btnLiMaengel`, dann `scrMaengel` löschen. 2. B2-Vorher-Fassungen aus dem Anhang einsetzen. Die neuen SharePoint-Spalten dürfen bleiben.

## Anhang – Vorher-Fassungen

**Builder `App.Formulas` vorher**

```
clrPrimaer = ColorValue("#171496");;
clrPrimaerHell = ColorValue("#E8E8F7");;
clrHintergrund = ColorValue("#F4F5F9");;
clrKarte = Color.White;;
clrRahmen = ColorValue("#DADCE5");;
clrText = ColorValue("#1B1B1F");;
clrTextGrau = ColorValue("#5F6370");;
clrErfolg = ColorValue("#0F7B3F");;
clrErfolgHell = ColorValue("#E3F4EA");;
clrFehler = ColorValue("#B3261E");;
clrFehlerHell = ColorValue("#FCE8E6");;
clrWarnung = ColorValue("#9A5B00");;
clrWarnungHell = ColorValue("#FFF4E0");;
clrGesperrt = ColorValue("#9AA0A6");;
clrGesperrtHell = ColorValue("#EEF0F3");;
cfgBildBibliothek = "https://technoformgroup.sharepoint.com/sites/IMSKonzept/RG_Hinweisbilder";;
fnStatus(s: Text; aktiv: Boolean): Text = If(s = "Vorlage"; "Vorlage"; aktiv; "Aktiv"; s = "Entwurf"; "Entwurf"; "Archiviert");;
fnAktiveFassung(f: Number): Number = If(Coalesce(f; 0) > 0; f; 1);;
fnTypName(t: Text): Text = Switch(t; "IONIO"; "i.O. / n.i.O."; "ZAHL"; "Zahl"; "AUSWAHL"; "Auswahl"; "MEHRFACH"; "Mehrfachauswahl"; "TEXT"; "Text"; "DATUM"; "Datum"; "DATUMZEIT"; "Datum + Uhrzeit"; t);;
fnTypKurz(t: Text): Text = Switch(t; "IONIO"; "i.O./n.i.O."; "ZAHL"; "Zahl"; "AUSWAHL"; "Auswahl"; "MEHRFACH"; "Mehrfach"; "TEXT"; "Text"; "DATUM"; "Datum"; "DATUMZEIT"; "Datum+Zeit"; t);;
fnFotoWert(f: Text; alt: Boolean): Text = If(f = "Aus" || f = "Optional" || f = "Pflicht" || f = "Bei Mangel Pflicht"; f; alt; "Optional"; "Aus");;
fnFotoText(f: Text): Text = Switch(f; "Optional"; "Foto freiwillig"; "Pflicht"; "Foto immer Pflicht"; "Bei Mangel Pflicht"; "Foto Pflicht bei Mangel"; "kein Foto (bei n.i.O. möglich)");;
fnGrenzmodus(g: Text): Text = If(g = "Warnen" || g = "Sperren"; g; "Mangel");;
fnGrenzText(mi: Number; ma: Number; einheit: Text): Text = If(IsBlank(mi) && IsBlank(ma); "keine Grenzen"; "i.O. " & If(IsBlank(mi); ""; "ab " & Text(mi)) & If(IsBlank(mi) || IsBlank(ma); ""; " ") & If(IsBlank(ma); ""; "bis " & Text(ma)) & If(Trim(Coalesce(einheit; "")) = ""; ""; " " & einheit));;
fnWerte(t: Text): Number = CountRows(Filter(Split(Coalesce(t; ""); ";") As s; Trim(s.Value) <> ""));;
fnWerteDoppelt(t: Text): Boolean = CountRows(Distinct(Filter(Split(Coalesce(t; ""); ";") As s; Trim(s.Value) <> ""); Lower(Trim(Value)))) < fnWerte(t);;
fnBedNorm(w: Text): Text = Lower(Substitute(Substitute(Trim(Coalesce(w; "")); "."; ""); " "; ""));;
fnBedGueltig(w: Text; typ: Text; auswahl: Text): Boolean = With({n: fnBedNorm(w)}; n = "*" || ((typ = "IONIO" || typ = "ZAHL") && (n = "io" || n = "nio")) || ((typ = "AUSWAHL" || typ = "MEHRFACH") && CountRows(Filter(Split(auswahl; ";") As s; fnBedNorm(s.Value) = n)) > 0));;
fnBedText(w: Text): Text = Switch(fnBedNorm(w); "nio"; "n.i.O. (Mangel)"; "io"; "i.O."; "*"; "beantwortet"; Trim(Coalesce(w; "")));;
fnWochentag(n: Number): Text = Switch(n; 1; "Montag"; 2; "Dienstag"; 3; "Mittwoch"; 4; "Donnerstag"; 5; "Freitag"; 6; "Samstag"; 7; "Sonntag"; "?");;
fnZyklus(z: Number): Text = If(Coalesce(z; 1) <= 1; "jede Woche"; "alle " & z & " Wochen");;
fnMontag(d: Date): DateTime = DateAdd(d; 1 - Weekday(d; StartOfWeek.Monday); TimeUnit.Days);;
fnPlanPasst(start: DateTime; bis: DateTime; wt: Number; zyklus: Number; d: Date): Boolean = With({t0: DateDiff(start; d; TimeUnit.Days); t: DateDiff(DateAdd(start; 1 - Weekday(start; StartOfWeek.Monday); TimeUnit.Days); d; TimeUnit.Days)}; !IsBlank(start) && Weekday(d; StartOfWeek.Monday) = wt && t0 >= 0 && (IsBlank(bis) || DateDiff(d; bis; TimeUnit.Days) >= 0) && Mod(RoundDown(t / 7; 0); Max(1; zyklus)) = 0);;
```

**Builder `App.OnStart` vorher**

```
Set(varIsLoading; false);;
Set(varLadeText; "");;
Set(varSperreBis; Now());;
Set(varPatchFehler; false);;
Set(varJob; "");;
Set(varNach; "");;
Set(varKopieNach; "");;
Set(varArbeitStart; false);;
Set(varRgID; 0);;
Set(varRg; Defaults(RG_Rundgaenge));;
Set(varFassung; 0);;
Set(varSchreibbar; false);;
Set(varIstVorlage; false);;
Set(varAuswahlEbene; 0);;
Set(varAuswahlID; 0);;
Set(varCtxB; 0);;
Set(varCtxK; 0);;
Set(varFrage; "");;
Set(varGespeichertText; "");;
Set(varAlleZeigen; false);;
Set(varNeuOffen; false);;
Set(varNeuLeer; true);;
Set(varNeuRg; Defaults(RG_Rundgaenge));;
Set(varNeuID; 0);;
Set(varHolenOffen; false);;
Set(varHolenEbene; 0);;
Set(varHolenID; 0);;
Set(varMehrereOffen; false);;
Set(varMehrTyp; "IONIO");;
Set(varMehrPflicht; true);;
Set(varBildOffen; false);;
Set(varAktivOffen; false);;
Set(varZielR; 0);;
Set(varZielF; 0);;
Set(varZielB; 0);;
Set(varZielK; 0);;
Set(varZielBAktiv; false);;
Set(varKopieBehalteR; false);;
Set(varKopieZusatz; "");;
Set(varKopieFehler; 0);;
Set(varQuelleR; 0);;
Set(varQuelleF; 0);;
Set(varQuelleNurAktiv; false);;
Set(varHeuteLaeuft; false);;
Set(varPlanRgID; 0);;
Set(varPlanRg; Defaults(RG_Rundgaenge));;
Set(varCodeOffen; false);;
Set(varZcID; 0);;
Set(varEntwurfOk; true);;
Set(varAktivRest; false);;
Set(varVorlageNeu; Defaults(RG_Rundgaenge));;
Set(varNioOffen; false);;
Set(varKoID; 0);;
Set(varZaOffen; false);;
Set(varAnID; 0)
```

**Builder `galPr.Height` vorher**

```
Parent.Height - 392
```

**Builder `galPr.Y` vorher**

```
384
```

**Builder `lblPrLeer.Y` vorher**

```
384
```

**Builder `lblPrTitel.Y` vorher**

```
350
```

**Builder `scrListe.OnVisible` vorher**

```
Set(varIsLoading; true);;
Set(varLadeText; "");;
Set(varFrage; "");;
Set(varNeuOffen; false);;
Concurrent(Refresh(RG_Rundgaenge); Refresh(RG_Plan));;
Concurrent(ClearCollect(colRg; RG_Rundgaenge); ClearCollect(colPlanAlle; RG_Plan));;
Set(varIsLoading; false)
```

