# Paket 32 – Tagesrundgang Teil B: „Tag abschließen“ mit einer Unterschrift und Gesamtbericht

Stand 01.12.2026. Erzeugt mit `werkzeuge/baukasten.py` (paket32) und `werkzeuge/doc_paket32.py`. **Voraussetzung: Paket 31 eingesetzt.** Entscheidungen: `arbeit/2026-11-30_Tagesrundgang/ENTSCHEIDUNGEN.md`.

## Kurzfassung

- **Startseite:** unten großer grüner Knopf **„Tag abschließen ✓ (n Rundgänge) ›“** – aktiv, sobald jeder Rundgang des Tages fertig, abgeschlossen oder ausgelassen ist (sonst grau: „noch n offen“). Nach dem Abschluss: **„✓ Tag abgeschlossen · Bericht öffnen ›“** (öffnet das Gesamt-PDF).
- **Fenster „Tag abschließen“:** Liste der Rundgänge (✓ fertig / ⊘ ausgelassen mit Grund), Hinweis, **eine Unterschrift**, Knopf „Unterschreiben und Tag abschließen“.
- **Ablauf danach (automatisch, Rundgang für Rundgang):** die bestehende Abschluss-Logik (Mängel anlegen, Status „Abgeschlossen“, Unterschrift in `RG_Unterschriften`) → Einzel-PDF ins Archiv (wie bisher) → nächster Rundgang. Am Ende ein **Gesamt-PDF „Tagesbericht …“** (Deckblatt mit Übersicht, Ausgelassenen und Unterschrift, danach alle Protokolle) im Tagesordner; Link in **`RG_Tage.GesamtUrl`**.
- **Fortsetzbar:** Bricht der Ablauf ab (Verbindung, Fehler, Zurück, Neustart), steht eine Meldung da bzw. ist der Ablauf beendet. Auf der Startseite heißt der Knopf dann **„Tag abschließen fortsetzen ›“** (auch wenn schon alle Rundgänge abgeschlossen sind); er macht dort weiter, schon Abgeschlossenes wird nicht doppelt angelegt, der Gesamtbericht enthält alle. Während des Ablaufs ist der Bildschirm gesperrt (Ladefenster).
- **Grenze:** Der Archiv-Flow `RG_Protokoll_archivieren` gibt keine Antwort zurück. Die App erkennt nur, wenn er sich nicht starten lässt (ausgeschaltet, Verbindung). Scheitert er später in Power Automate, steht der Link trotzdem in der Liste und zeigt ins Leere. Deshalb in T6 die Dateien im Ordner prüfen und in Power Automate den Ausführungsverlauf ansehen.
- **Erneuter Abschluss** (z. B. später noch ein Rundgang fertig): neuer Gesamtbericht, `GesendetAm` wird geleert, damit die Wochenmail ihn wieder mitnimmt.
- **„Einzeln abschließen“ ist weg** (der Knopf bleibt unsichtbar für den Ablauf). „Rundgang fertig“ über die ganze Breite.
- **Mails:** Heute verschickt kein Flow eine Mail je Rundgang (Protokoll-Mail wurde nie gebaut, belegt). Die **Wochenmail an Eduard** ist Teil C unten (Flow, baut Josias).
- Umfang: 1 Liste, 14 Properties, neue Steuerelemente `btnStartTag`, `conTag` (mit Stifteingabe), `tmrRuTag`, `tmrPrTag`. Generator 0 Fehler, Mutation 13/13 + 9/9. Unabhängig geprüft in zwei Runden (`arbeit/2026-11-30_Tagesrundgang/pruefung_paket32.md`, `pruefung_paket32_2.md`, Befunde eingearbeitet) → **zum Einfügen freigegeben. Nicht in Studio getestet.**

## Einsetzen – Rundgang DEV

### A1 – SharePoint und Daten (zuerst)

1. **Neue SharePoint-Liste `RG_Tage`** mit Spalten: `TagText` (Text), `PrueferName` (Text), `PrueferEmail` (Text), `Status` (Text), `UnterschriftName` (Text), `UnterschriftZeit` (Datum und Uhrzeit), `GesamtUrl` (Mehrere Textzeilen), `AnzahlMaengel` (Zahl), `Ausgelassen` (Mehrere Textzeilen, nur Text), `GesendetAm` (Datum und Uhrzeit), `TestDatensatz` (Ja/Nein, Standard Nein). `Title` bleibt.
2. Rundgang DEV: Daten → Daten hinzufügen → SharePoint → IMS+ → **`RG_Tage`**.
3. **Test V1 nach dem Einsetzen (vor allen anderen Tests):** einen Testrundgang „fertig“ machen, auf der Startseite „Tag abschließen“, unterschreiben. Die App muss selbst zu „Rundgang“ → „Protokoll“ springen, das Ladefenster auf „Rundgang“ verschwindet nach höchstens 2 s. Bleibt sie mit Ladefenster auf „Rundgang“ stehen: App schließen (beendet den Ablauf), `conRuLaden.Visible` auf die Vorher-Fassung `varIsLoading || varWeiter` zurücksetzen, Stand notieren und dem Analyse-Chat melden (`Select` auf einen unsichtbaren Knopf ist in der App belegt: `scrStart.OnVisible` ruft so `btnStartTagLaden` auf).
**Reihenfolge:** A3 `App.OnStart` zuerst (danach OnStart ausführen), dann die YAML-Blöcke A2 (`btnStartTag` und `conTag` auf `scrStart`, `tmrRuTag` auf `scrRundgang`, `tmrPrTag` in `conPrKopf`), dann der Rest von A3. Vorher kurz rot: `varTag…`, `colTagHeute`, `colTagHtml`.

### A2.1 – neues Steuerelement `btnStartTag`

**Wo hin:** in der Strukturansicht **`scrStart`** markieren → Strg+V.

```yaml
- btnStartTag:
    Control: Classic/Button@2.2.0
    Properties:
      BorderColor: =clrErfolg
      BorderThickness: =2
      Color: =If((!IsBlank(LookUp(colTagHeute, Status = stAbgeschlossen && TagText = varTagText && !IsBlank(GesamtUrl))) && !(!IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "fertig"))) && IsBlank(LookUp(colTagHeute, Status = stInArbeit && TagText = varTagText))), clrErfolg, Color.White)
      DisabledBorderColor: =clrGesperrtHell
      DisabledColor: =clrGesperrt
      DisabledFill: =clrGesperrtHell
      DisplayMode: =If(varIsLoading || (!(!IsEmpty(galStartRundgaenge.AllItems) && IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "offen" || Zustand = "inarbeit")) && !IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "fertig" || Zustand = "abgeschlossen"))) && !(!IsBlank(LookUp(colTagHeute, Status = stAbgeschlossen && TagText = varTagText && !IsBlank(GesamtUrl))) && !(!IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "fertig"))) && IsBlank(LookUp(colTagHeute, Status = stInArbeit && TagText = varTagText)))), DisplayMode.Disabled, DisplayMode.Edit)
      Fill: =If((!IsBlank(LookUp(colTagHeute, Status = stAbgeschlossen && TagText = varTagText && !IsBlank(GesamtUrl))) && !(!IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "fertig"))) && IsBlank(LookUp(colTagHeute, Status = stInArbeit && TagText = varTagText))), clrKarte, clrErfolg)
      Font: =Font.'Segoe UI'
      FontWeight: =FontWeight.Semibold
      Height: =64
      HoverColor: =Color.White
      HoverFill: =ColorFade(clrErfolg, -20%)
      OnSelect: |-
        =If((!IsBlank(LookUp(colTagHeute, Status = stAbgeschlossen && TagText = varTagText && !IsBlank(GesamtUrl))) && !(!IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "fertig"))) && IsBlank(LookUp(colTagHeute, Status = stInArbeit && TagText = varTagText))),
            Launch(LookUp(colTagHeute, Status = stAbgeschlossen && TagText = varTagText && !IsBlank(GesamtUrl)).GesamtUrl),
            (!IsEmpty(galStartRundgaenge.AllItems) && IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "offen" || Zustand = "inarbeit")) && !IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "fertig" || Zustand = "abgeschlossen"))) && !varIsLoading,
            Set(varTagDa, false);
            Reset(penTagUnterschrift);
            Set(varTagOffen, true)
        )
      PressedColor: =Color.White
      PressedFill: =ColorFade(clrErfolg, -35%)
      RadiusBottomLeft: =8
      RadiusBottomRight: =8
      RadiusTopLeft: =8
      RadiusTopRight: =8
      Size: =18
      Text: =If((!IsBlank(LookUp(colTagHeute, Status = stAbgeschlossen && TagText = varTagText && !IsBlank(GesamtUrl))) && !(!IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "fertig"))) && IsBlank(LookUp(colTagHeute, Status = stInArbeit && TagText = varTagText))), "✓ Tag abgeschlossen · Bericht öffnen ›", (!IsEmpty(galStartRundgaenge.AllItems) && IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "offen" || Zustand = "inarbeit")) && !IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "fertig" || Zustand = "abgeschlossen"))) && !IsBlank(LookUp(colTagHeute, Status = stInArbeit && TagText = varTagText)), "Tag abschließen fortsetzen ›", !IsEmpty(galStartRundgaenge.AllItems) && IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "offen" || Zustand = "inarbeit")) && !IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "fertig" || Zustand = "abgeschlossen")), "Tag abschließen ✓ (" & CountRows(Filter(galStartRundgaenge.AllItems, Zustand = "fertig" || Zustand = "abgeschlossen")) & If(CountRows(Filter(galStartRundgaenge.AllItems, Zustand = "fertig" || Zustand = "abgeschlossen")) = 1, " Rundgang", " Rundgänge") & ") ›", "Tag abschließen – noch " & CountRows(Filter(galStartRundgaenge.AllItems, Zustand = "offen" || Zustand = "inarbeit")) & " offen")
      Visible: =!IsEmpty(galStartRundgaenge.AllItems) && ((!IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "fertig"))) || !IsBlank(LookUp(colTagHeute, Status = stAbgeschlossen && TagText = varTagText && !IsBlank(GesamtUrl))) || !IsBlank(LookUp(colTagHeute, Status = stInArbeit && TagText = varTagText))) && (DateDiff(varTag, varHeute, TimeUnit.Days) >= 0 && DateDiff(varTag, varHeute, TimeUnit.Days) <= cfgNachholTage)
      Width: =Parent.Width - 48
      X: =24
      Y: =Parent.Height - If(conStartOffen.Visible, 96, 0) - 76
```

### A2.2 – neues Steuerelement `conTag`

**Wo hin:** in der Strukturansicht **`scrStart`** markieren → Strg+V.

```yaml
- conTag:
    Control: GroupContainer@1.5.0
    Variant: ManualLayout
    Properties:
      Fill: =RGBA(0, 0, 0, 0.45)
      Height: =Parent.Height
      Visible: =varTagOffen
      Width: =Parent.Width
    Children:
    - btnTagSperre:
        Control: Classic/Button@2.2.0
        Properties:
          BorderThickness: =0
          Fill: =RGBA(0, 0, 0, 0)
          Height: =Parent.Height
          HoverFill: =RGBA(0, 0, 0, 0)
          PressedFill: =RGBA(0, 0, 0, 0)
          Text: =""
          Width: =Parent.Width
    - conTagKarte:
        Control: GroupContainer@1.5.0
        Variant: ManualLayout
        Properties:
          Fill: =clrKarte
          Height: =760
          RadiusBottomLeft: =16
          RadiusBottomRight: =16
          RadiusTopLeft: =16
          RadiusTopRight: =16
          Width: =Parent.Width - 64
          X: =32
          Y: =(Parent.Height - Self.Height) / 2
        Children:
        - lblTagTitel:
            Control: Label@2.5.1
            Properties:
              Color: =clrPrimaer
              Font: =Font.'Segoe UI'
              FontWeight: =FontWeight.Semibold
              Height: =40
              Size: =20
              Text: |-
                =If(varTag = varHeute, "Tag abschließen", "Tag abschließen: " & Text(varTag, "dd.mm.yyyy"))
              Width: =Parent.Width - 40
              X: =20
              Y: =14
        - lblTagListe:
            Control: Label@2.5.1
            Properties:
              Color: =clrText
              Font: =Font.'Segoe UI'
              Height: =250
              Overflow: =Overflow.Scroll
              Size: =14
              Text: |-
                =If(varTagOffen, Concat(Filter(galStartRundgaenge.AllItems, Zustand = "fertig" || Zustand = "abgeschlossen" || Zustand = "ausgelassen") As g, If(g.Zustand = "ausgelassen", "⊘ " & g.Title & " – ausgelassen: " & Coalesce(g.Durch.AusgelassenGrund, ""), "✓ " & g.Title & " – " & CountRows(Filter(colErgTag, DurchfuehrungID = g.Durch.ID)) & " Kategorien" & If(g.Zustand = "abgeschlossen", " (schon abgeschlossen)", "")), Char(10)), "")
              VerticalAlign: =VerticalAlign.Top
              Width: =Parent.Width - 40
              X: =20
              Y: =60
        - lblTagHinweis:
            Control: Label@2.5.1
            Properties:
              Color: =clrTextGrau
              Font: =Font.'Segoe UI'
              Height: =48
              Size: =13
              Text: ="Mit der Unterschrift werden alle Rundgänge abgeschlossen, die Mängel angelegt und ein Gesamtbericht erstellt. Das dauert etwas – bitte die App offen lassen."
              VerticalAlign: =VerticalAlign.Top
              Width: =Parent.Width - 40
              X: =20
              Y: =316
        - penTagUnterschrift:
            Control: PenInput@2.3.0
            Properties:
              BorderColor: =clrRahmen
              BorderThickness: =1
              Color: =clrText
              Fill: =Color.White
              Height: =240
              OnSelect: =Set(varTagDa, true)
              Width: =Parent.Width - 40
              X: =20
              Y: =370
        - lblTagName:
            Control: Label@2.5.1
            Properties:
              Color: =clrText
              Font: =Font.'Segoe UI'
              Height: =28
              Size: =14
              Text: =varPruefer.Name & "  ·  " & Text(varTag, "dd.mm.yyyy")
              Width: =Parent.Width - 40
              X: =20
              Y: =616
        - btnTagLoeschen:
            Control: Classic/Button@2.2.0
            Properties:
              BorderColor: =clrPrimaer
              BorderThickness: =1
              Color: =clrPrimaer
              DisabledBorderColor: =clrGesperrtHell
              DisabledColor: =clrGesperrt
              DisabledFill: =clrGesperrtHell
              Fill: =clrKarte
              Font: =Font.'Segoe UI'
              Height: =56
              HoverColor: =clrPrimaer
              HoverFill: =clrPrimaerHell
              OnSelect: |-
                =Reset(penTagUnterschrift);
                Set(varTagDa, false)
              PressedColor: =clrPrimaer
              PressedFill: =clrPrimaerHell
              RadiusBottomLeft: =8
              RadiusBottomRight: =8
              RadiusTopLeft: =8
              RadiusTopRight: =8
              Size: =15
              Text: ="Löschen"
              Width: =120
              X: =20
              Y: =Parent.Height - 76
        - btnTagAbbrechen:
            Control: Classic/Button@2.2.0
            Properties:
              BorderColor: =clrPrimaer
              BorderThickness: =1
              Color: =clrPrimaer
              DisabledBorderColor: =clrGesperrtHell
              DisabledColor: =clrGesperrt
              DisabledFill: =clrGesperrtHell
              Fill: =clrKarte
              Font: =Font.'Segoe UI'
              Height: =56
              HoverColor: =clrPrimaer
              HoverFill: =clrPrimaerHell
              OnSelect: =Set(varTagOffen, false)
              PressedColor: =clrPrimaer
              PressedFill: =clrPrimaerHell
              RadiusBottomLeft: =8
              RadiusBottomRight: =8
              RadiusTopLeft: =8
              RadiusTopRight: =8
              Size: =15
              Text: ="Abbrechen"
              Width: =140
              X: =152
              Y: =Parent.Height - 76
        - btnTagOk:
            Control: Classic/Button@2.2.0
            Properties:
              BorderThickness: =0
              Color: =Color.White
              DisabledBorderColor: =clrGesperrtHell
              DisabledColor: =clrGesperrt
              DisabledFill: =clrGesperrtHell
              DisplayMode: =If(varTagDa && !varIsLoading, DisplayMode.Edit, DisplayMode.Disabled)
              Fill: =clrErfolg
              Font: =Font.'Segoe UI'
              FontWeight: =FontWeight.Semibold
              Height: =56
              HoverColor: =Color.White
              HoverFill: =ColorFade(clrErfolg, -20%)
              OnSelect: |-
                =If(varTagDa && !varIsLoading && Now() >= varSperreBis && !(Coalesce(varPruefer.Email, "") = "" || Coalesce(varPruefer.Name, "") = "") && !IsEmpty(galStartRundgaenge.AllItems) && IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "offen" || Zustand = "inarbeit")) && !IsEmpty(Filter(galStartRundgaenge.AllItems, Zustand = "fertig" || Zustand = "abgeschlossen")),
                    Set(varSperreBis, DateAdd(Now(), 2, TimeUnit.Seconds));
                    Set(varIsLoading, true);
                    Set(varPatchFehler, false);
                    ClearCollect(colTagQueue, ForAll(Filter(galStartRundgaenge.AllItems, Zustand = "fertig" || Zustand = "abgeschlossen") As g, {ID: g.Durch.ID, Test: Coalesce(g.Durch.TestDatensatz, false)}));
                    Clear(colTagHtml);
                    Set(varTagTest, IsEmpty(Filter(colTagQueue, !Test)));
                    Set(varUnterschriftBild, With({j: JSON(penTagUnterschrift.Image, JSONFormat.IncludeBinaryData)}, Mid(j, 2, Len(j) - 2)));
                    With({datei: "Unterschrift-Tag-" & varTagText & "-" & Text(Now(), "hhmmss") & ".png", ordner: fnArchivOrdner(varTagText, varTagTest)},
                        Set(varUnterschriftUrl, If(IsError(aRG_Foto_hochladen.Run({contentBytes: penTagUnterschrift.Image, name: datei}, datei, ordner, 0, 0, varTagTest)), "", fnSpUrl("RG_Fotos", ordner & "/" & datei)))
                    );
                    Refresh(RG_Tage);
                    With({t: LookUp(RG_Tage, Title = "T-" & varTagText & If(varTagTest, "-TEST", "")), aus: Concat(Filter(galStartRundgaenge.AllItems, Zustand = "ausgelassen" && Coalesce(Durch.TestDatensatz, false) = varTagTest) As a, a.Title & ": " & Coalesce(a.Durch.AusgelassenGrund, ""), Char(10))},
                        If(IsBlank(t.ID),
                            If(IsError(Patch(RG_Tage, Defaults(RG_Tage), {Title: "T-" & varTagText & If(varTagTest, "-TEST", ""), TagText: varTagText, PrueferName: varPruefer.Name, PrueferEmail: varPruefer.Email, Status: stInArbeit, UnterschriftName: varPruefer.Name, UnterschriftZeit: Now(), Ausgelassen: aus, TestDatensatz: varTagTest})), Set(varPatchFehler, true)),
                            If(IsError(Patch(RG_Tage, t, {PrueferName: varPruefer.Name, PrueferEmail: varPruefer.Email, Status: stInArbeit, UnterschriftName: varPruefer.Name, UnterschriftZeit: Now(), Ausgelassen: aus, GesendetAm: Blank(), GesamtUrl: ""})), Set(varPatchFehler, true))
                        )
                    );
                    Refresh(RG_Tage);
                    Set(varTagID, Coalesce(LookUp(RG_Tage, Title = "T-" & varTagText & If(varTagTest, "-TEST", "")).ID, 0));
                    Set(varIsLoading, false);
                    If(varPatchFehler || varTagID = 0 || IsEmpty(colTagQueue),
                        Notify("Der Tagesabschluss konnte nicht beginnen. Bitte erneut versuchen.", NotificationType.Error),
                        Set(varTagOffen, false);
                        Set(varTagSig, true);
                        Set(varTagLauf, true);
                        Set(varTagErwartet, 0);
                        Set(varDurchID, First(colTagQueue).ID);
                        Notify("Tag wird abgeschlossen: " & CountRows(colTagQueue) & If(CountRows(colTagQueue) = 1, " Rundgang", " Rundgänge") & ", bitte warten …", NotificationType.Information);
                        Navigate(scrRundgang, ScreenTransition.None)
                    )
                )
              PressedColor: =Color.White
              PressedFill: =ColorFade(clrErfolg, -35%)
              RadiusBottomLeft: =8
              RadiusBottomRight: =8
              RadiusTopLeft: =8
              RadiusTopRight: =8
              Size: =15
              Text: ="Unterschreiben und Tag abschließen"
              Width: =Parent.Width - 324
              X: =304
              Y: =Parent.Height - 76
```

Stifteingabe `penTagUnterschrift` ist im YAML enthalten (klassische Stifteingabe `PenInput`, wie `penRuUnterschrift`). Falls Studio sie nicht annimmt: wie bei Paket 11 über **Einfügen → Suche „Stift“ → Klassisch** in `conTagKarte` einfügen, umbenennen und die Properties aus dem YAML setzen.

### A2.3 – neues Steuerelement `tmrRuTag`

**Wo hin:** in der Strukturansicht **`scrRundgang`** markieren → Strg+V.

```yaml
- tmrRuTag:
    Control: Timer@2.1.0
    Properties:
      Duration: =700
      Height: =10
      OnTimerEnd: |-
        =Set(varTagStart, false);
        If(varTagLauf,
            If(varDurch.Status = stAbgeschlossen,
                Set(varTagErwartet, varDurchID);
                Set(varTagLauf, false);
                Navigate(scrProtokoll, ScreenTransition.None),
                (varDurch.Status = stInArbeit && Coalesce(varDurch.Fertig, false)) || varDurch.Status = stAbschluss,
                Set(varTagErwartet, varDurchID);
                Set(varTagLauf, false);
                Set(varAbschlussFrage, true);
                Set(varSperreBis, Now());
                Select(btnRuAbschluss),
                Set(varTagLauf, false);
                Set(varTagSig, false);
                Notify("Tagesabschluss angehalten bei „" & varDurch.RundgangName & "“: Rundgang ist nicht fertig.", NotificationType.Warning)
            )
        )
      Start: =varTagStart
      Visible: =false
      Width: =10
```

### A2.4 – neues Steuerelement `tmrPrTag`

**Wo hin:** in der Strukturansicht **`conPrKopf`** markieren → Strg+V.

```yaml
- tmrPrTag:
    Control: Timer@2.1.0
    Properties:
      Duration: =1500
      Height: =10
      OnTimerEnd: |-
        =If(varTagLauf && !varIsLoading && !varArchivStart && DateDiff(varProtokollZeit, Now(), TimeUnit.Seconds) >= 3,
            If(IsBlank(varDurch.ProtokollUrl) && varTagLeer < 2,
                Set(varTagLeer, varTagLeer + 1),
                IsBlank(varDurch.ProtokollUrl),
                Set(varTagLauf, false);
                Set(varTagErwartet, 0);
                Set(varTagSig, false);
                Notify("Tagesabschluss angehalten: Das Protokoll „" & varDurch.RundgangName & "“ wurde nicht archiviert. Bitte „Archivieren“ tippen und danach auf der Startseite erneut „Tag abschließen“.", NotificationType.Error),
                If(Coalesce(varDurch.TestDatensatz, false) = varTagTest, Collect(colTagHtml, {ID: varDurchID, Name: varDurch.RundgangName, NIO: Coalesce(varDurch.AnzahlNIO, 0), Html: htmProtokoll.HtmlText}));
                RemoveIf(colTagQueue, ID = varDurchID);
                Set(varTagErwartet, 0);
                If(!IsEmpty(colTagQueue),
                    Set(varDurchID, First(colTagQueue).ID);
                    Navigate(scrRundgang, ScreenTransition.None),
                    Set(varTagLauf, false);
                    Set(varIsLoading, true);
                    Set(varPatchFehler, false);
                    With({datei: "Tagesbericht " & varTagText & If(varTagTest, " TEST", "") & " " & Text(Now(), "hhmmss") & ".pdf", ordner: fnArchivOrdner(varTagText, varTagTest)},
                        If(IsError(RG_Protokoll_archivieren.Run("<div style='font-family:Segoe UI,Arial,sans-serif;font-size:14px;color:#1B1B1F'>" &
                            "<div style='border-bottom:3px solid #171496;color:#171496;padding:14px 16px'>" &
                                "<div style='font-size:22px;font-weight:600'>Rundgangbericht " & fnTagAnzeige(DateValue(varTagText)) & "</div>" &
                                "<div>Prüfer: " & fnHtml(varPruefer.Name) & " · " & CountRows(colTagHtml) & If(CountRows(colTagHtml) = 1, " Rundgang", " Rundgänge") & " · <b>" & Sum(colTagHtml, NIO) & " n.i.O.</b></div>" &
                            "</div>" &
                            "<ul>" & Concat(colTagHtml, "<li>" & fnHtml(Name) & ": " & NIO & " n.i.O.</li>") & "</ul>" &
                            With({aus: LookUp(RG_Tage, ID = varTagID).Ausgelassen}, If(Trim(Coalesce(aus, "")) = "", "", "<p><b>Ausgelassen:</b><br>" & Substitute(fnHtml(aus), Char(10), "<br>") & "</p>")) &
                            If(varUnterschriftBild = "", "", "<div style='margin-top:18px'><img src='" & varUnterschriftBild & "' style='height:90px'></div>") &
                            "<div style='border-top:1px solid #1B1B1F;width:300px;padding-top:4px;font-size:12px'>" & fnHtml(varPruefer.Name) & " · " & Text(Now(), "dd.mm.yyyy hh:mm") & "</div>" &
                            "<p style='color:#5F6370;font-size:12px'>Erstellt mit der Rundgang-App" & If(varTagTest, " · TESTDATEN", "") & "</p></div>" &
                            Concat(colTagHtml, "<div style='page-break-before:always'></div>" & Substitute(Html, "background:#171496;color:#ffffff", "border-bottom:3px solid #171496;color:#171496")), datei, ordner, 0, varTagTest)),
                            Set(varPatchFehler, true),
                            Refresh(RG_Tage);
                            If(IsError(Patch(RG_Tage, LookUp(RG_Tage, ID = varTagID), {Status: stAbgeschlossen, GesamtUrl: fnSpUrl("RG_Protokolle", ordner & "/" & datei), AnzahlMaengel: Sum(colTagHtml, NIO)})), Set(varPatchFehler, true))
                        )
                    );
                    Set(varTagSig, false);
                    Set(varIsLoading, false);
                    If(varPatchFehler,
                        Notify("Alle Rundgänge sind abgeschlossen, aber der Gesamtbericht konnte nicht erstellt werden. Bitte auf der Startseite erneut „Tag abschließen“.", NotificationType.Error),
                        Notify("Tag abgeschlossen · " & CountRows(colTagHtml) & If(CountRows(colTagHtml) = 1, " Rundgang · ", " Rundgänge · ") & Sum(colTagHtml, NIO) & " Mängel. Gesamtbericht erstellt.", NotificationType.Success)
                    );
                    Navigate(scrStart, ScreenTransition.None)
                )
            )
        )
      Repeat: =true
      Start: =varTagLauf
      Visible: =false
      Width: =10
```

### A3 – geänderte Properties

### A3.1 · `App.OnStart`

**Pfad:** `App` → OnStart

```
Set(varHeute; Today());;
Set(varTag; Today());;
Set(varTagText; Text(Today(); "yyyy-mm-dd"));;
Set(varIsLoading; false);;
Set(varSperreBis; Now());;
Set(varPatchFehler; false);;
Set(varRgID; 0);;
Set(varSchluessel; "");;
Set(varDurchID; 0);;
Set(varDurch; Defaults(RG_Durchfuehrungen));;
Set(varKatID; 0);;
Set(varKatPos; 0);;
Set(varKatName; "");;
Set(varBereichName; "");;
Set(varSchluesselK; "");;
Set(varErgebnis; Defaults(RG_KategorieErgebnisse));;
Set(varNachlese; Defaults(RG_KategorieErgebnisse));;
Set(varGespeichertBeimOeffnen; Defaults(RG_KategorieErgebnisse).GespeichertAm);;
Set(varAntwortJSON; "");;
Set(varNurLesen; false);;
Set(varAbschlussFrage; false);;
Set(varZurueckFrage; false);;
Set(varGeaendert; false);;
Set(varAlleIOFrage; false);;
Set(varProtokollZeit; Now());;
Set(varIstAdmin; CountRows(Filter(Split(Lower(cfgAdmins); ";") As a; Trim(a.Value) = Lower(User().Email))) > 0);;
Set(varZuruecksetzenFrage; false);;
Set(varWeiter; false);;
Set(varZeigeFehlend; false);;
Set(varFotoPP; 0);;
Set(varArchivStart; false);;
Set(varPruefer; {Name: ""; Email: ""});;
Set(varPrWahl; true);;
Set(varAuslassOffen; false);;
Set(varAuslassID; 0);;
Set(varAuslassName; "");;
Set(varAuslassTest; false);;
Set(varTagOffen; false);;
Set(varTagDa; false);;
Set(varTagLauf; false);;
Set(varTagStart; false);;
Set(varTagSig; false);;
Set(varTagErwartet; 0);;
Set(varTagID; 0);;
Set(varTagTest; false);;
Set(varTagLeer; 0);;
Set(varUnterschriftOffen; false);;
Set(varUnterschriftDa; false);;
Set(varUnterschriftBild; "");;
Set(varUnterschriftUrl; "")
```

```diff
+Set(varTagOffen; false);;
+Set(varTagDa; false);;
+Set(varTagLauf; false);;
+Set(varTagStart; false);;
+Set(varTagSig; false);;
+Set(varTagErwartet; 0);;
+Set(varTagID; 0);;
+Set(varTagTest; false);;
+Set(varTagLeer; 0);;
```

**Kurz erklärt:** Startwerte für „Tag abschließen“ (`varTagOffen`, `varTagDa`, `varTagLauf`, `varTagStart`, `varTagSig`, `varTagErwartet`, `varTagID`, `varTagTest`, `varTagLeer`).

**Nachprüfen:** endet auf `Set(varUnterschriftUrl; "")`

### A3.2 · `btnStartTagLaden.OnSelect`

**Pfad:** `scrStart › btnStartTagLaden` → OnSelect

```
Set(varIsLoading; true);;
Concurrent(Refresh(RG_Durchfuehrungen); Refresh(RG_KategorieErgebnisse); Refresh(RG_Tage));;
Concurrent(
    ClearCollect(colDurchTag; Filter(RG_Durchfuehrungen; TagText = varTagText));
    ClearCollect(colErgTag; ShowColumns(Filter(RG_KategorieErgebnisse; TagText = varTagText); DurchfuehrungID; KategorieID));
    ClearCollect(colOffenAlt; ShowColumns(Filter(RG_Durchfuehrungen; Status = stInArbeit || Status = stAbschluss); ID; Title; RundgangID; RundgangName; TagText; TestDatensatz));
    ClearCollect(colTagHeute; Filter(RG_Tage; TagText = varTagText))
);;
Set(varOffenNr; 1);;
Set(varIsLoading; false)
```

```diff
-Concurrent(Refresh(RG_Durchfuehrungen); Refresh(RG_KategorieErgebnisse));;
+Concurrent(Refresh(RG_Durchfuehrungen); Refresh(RG_KategorieErgebnisse); Refresh(RG_Tage));;
-    ClearCollect(colOffenAlt; ShowColumns(Filter(RG_Durchfuehrungen; Status = stInArbeit || Status = stAbschluss); ID; Title; RundgangID; RundgangName; TagText; TestDatensatz))
+    ClearCollect(colOffenAlt; ShowColumns(Filter(RG_Durchfuehrungen; Status = stInArbeit || Status = stAbschluss); ID; Title; RundgangID; RundgangName; TagText; TestDatensatz));
+    ClearCollect(colTagHeute; Filter(RG_Tage; TagText = varTagText))
```

**Kurz erklärt:** Lädt zusätzlich den Tageseintrag aus `RG_Tage` (für „✓ Tag abgeschlossen · Bericht öffnen“ und „fortsetzen“).

**Nachprüfen:** endet auf `Set(varIsLoading; false)`

### A3.3 · `scrStart.OnVisible`

**Pfad:** `scrStart` → OnVisible

```
Set(varIsLoading; true);;
Set(varAusArchiv; false);;
Set(varTagLauf; false);;
Set(varTagStart; false);;
Set(varTagErwartet; 0);;
Set(varTagSig; false);;
If(IsBlank(varHeute) || varHeute <> Today(); Set(varHeute; Today());; Set(varTag; Today()));;
Set(varTagText; Text(varTag; "yyyy-mm-dd"));;
Concurrent(
    ClearCollect(colRundgaenge; Filter(RG_Rundgaenge; Aktiv = true));
    ClearCollect(colPlan; Filter(RG_Plan; Aktiv = true));
    ClearCollect(colPrueferAlle; ShowColumns(RG_Pruefer; ID; Title; Email; Aktiv))
);;
Select(btnStartTagLaden)
```

```diff
+Set(varTagLauf; false);;
+Set(varTagStart; false);;
+Set(varTagErwartet; 0);;
+Set(varTagSig; false);;
```

**Kurz erklärt:** Neu nach `Set(varAusArchiv, false);`: beendet einen laufenden Tagesablauf. Der Ablauf kommt erst am Ende auf die Startseite; wer vorher dorthin kommt (Zurück, Neustart), hat ihn abgebrochen.

**Nachprüfen:** endet auf `Select(btnStartTagLaden)`

### A3.4 · `galStartRundgaenge.Height`

**Pfad:** `scrStart › galStartRundgaenge` → Height

```
Parent.Height - 256 - If(conStartOffen.Visible; 96; 0) - If(btnStartTag.Visible; 84; 0)
```

```diff
-Parent.Height - 256 - If(conStartOffen.Visible; 96; 0)
+Parent.Height - 256 - If(conStartOffen.Visible; 96; 0) - If(btnStartTag.Visible; 84; 0)
```

**Kurz erklärt:** Platz für den neuen Knopf „Tag abschließen“ unten.

**Nachprüfen:** endet auf `Height - 256 - If(conStartOffen.Visible; 96; 0) - If(btnStartTag.Visible; 84; 0)`

### A3.5 · `scrRundgang.OnVisible`

**Pfad:** `scrRundgang` → OnVisible

```
If(!varWeiter;
    Set(varIsLoading; true);;
    Set(varAbschlussFrage; false);;
    Set(varZuruecksetzenFrage; false);;
    Concurrent(Refresh(RG_Durchfuehrungen); Refresh(RG_KategorieErgebnisse));;
    Concurrent(
        Set(varDurch; LookUp(RG_Durchfuehrungen; ID = varDurchID));
        ClearCollect(colErledigt; ShowColumns(Filter(RG_KategorieErgebnisse; DurchfuehrungID = varDurchID); ID; KategorieID; AnzahlNIO; GespeichertAm; PrueferName))
    );;
    IfError(ClearCollect(colKatListe; ForAll(Table(ParseJSON(varDurch.KategorieListe)) As j; {KategorieID: Value(j.Value.KategorieID); Position: Value(j.Value.Position); BereichName: Text(j.Value.BereichName); KategorieName: Text(j.Value.KategorieName)})); Clear(colKatListe));;
    If(CountRows(colKatListe) = 0 || CountRows(colKatListe) <> varDurch.AnzahlKategorien; Notify("Die Kategorienliste dieses Rundgangs konnte nicht geladen werden. Bitte zurück und erneut öffnen."; NotificationType.Error));;
    Set(varIsLoading; false)
);;
Set(varTagStart; varTagLauf)
```

```diff
-)
+);;
+Set(varTagStart; varTagLauf)
```

**Kurz erklärt:** Am Ende: startet im Tagesablauf den Zeitgeber `tmrRuTag`.

**Nachprüfen:** endet auf `Set(varTagStart; varTagLauf)`

### A3.6 · `btnRuAbschluss.Visible`

**Pfad:** `scrRundgang › conRuFuss › btnRuAbschluss` → Visible

```
false
```

```diff
-true
+false
```

**Kurz erklärt:** „Einzeln abschließen“ ist weg. Der Knopf bleibt unsichtbar bestehen, weil der Tagesablauf seine Abschluss-Logik benutzt (`Select`).

**Nachprüfen:** endet auf `false`

### A3.7 · `btnRuFertig.Width`

**Pfad:** `scrRundgang › conRuFuss › btnRuFertig` → Width

```
Parent.Width - 48
```

```diff
-(Parent.Width - 60) * 0,62
+Parent.Width - 48
```

**Kurz erklärt:** „Rundgang fertig“ jetzt über die ganze Breite.

**Nachprüfen:** endet auf `Parent.Width - 48`

### A3.8 · `conRuLaden.Visible`

**Pfad:** `scrRundgang › conRuLaden` → Visible

```
varIsLoading || varWeiter || varTagStart
```

```diff
-varIsLoading || varWeiter
+varIsLoading || varWeiter || varTagStart
```

**Kurz erklärt:** Das Ladefenster deckt die Rundgang-Übersicht auch in der kurzen Wartezeit des Tagesablaufs ab (nichts antippbar).

**Nachprüfen:** endet auf `varIsLoading || varWeiter || varTagStart`

### A3.9 · `btnRuZurueck.OnSelect`

**Pfad:** `scrRundgang › conRuKopf › btnRuZurueck` → OnSelect

```
Set(varTagErwartet; 0);;
Set(varTagSig; false);;
If(varAusArchiv; Navigate(scrArchiv; ScreenTransition.None); Navigate(scrStart; ScreenTransition.None))
```

```diff
+Set(varTagErwartet; 0);;
+Set(varTagSig; false);;
```

**Kurz erklärt:** Vorn: Wer selbst zurück tippt, beendet den Tagesablauf (sonst würde er beim nächsten Öffnen eines Rundgangs ungefragt weiterlaufen).

**Nachprüfen:** endet auf `te(scrArchiv; ScreenTransition.None); Navigate(scrStart; ScreenTransition.None))`

### A3.10 · `btnRuProtokoll.OnSelect`

**Pfad:** `scrRundgang › conRuKopf › btnRuProtokoll` → OnSelect

```
Set(varTagErwartet; 0);;
Set(varTagSig; false);;
Navigate(scrProtokoll; ScreenTransition.None)
```

```diff
+Set(varTagErwartet; 0);;
+Set(varTagSig; false);;
```

**Kurz erklärt:** Vorn: Ein von Hand geöffnetes Protokoll setzt keinen Tagesablauf fort.

**Nachprüfen:** endet auf `Navigate(scrProtokoll; ScreenTransition.None)`

### A3.11 · `btnRuAbschluss.OnSelect`

**Pfad:** `scrRundgang › conRuFuss › btnRuAbschluss` → OnSelect

```
If(!varIsLoading && Now() >= varSperreBis;
    If(!varAbschlussFrage && (Coalesce(varPruefer.Email; "") = "" || Coalesce(varPruefer.Name; "") = "");
        Notify("Kein Prüfer gewählt. Bitte auf der Startseite oben rechts den Prüfer wählen."; NotificationType.Warning);
        !varAbschlussFrage;
        Set(varUnterschriftDa; false);;
        Reset(penRuUnterschrift);;
        Set(varUnterschriftOffen; true);;
        Set(varSperreBis; DateAdd(Now(); 1; TimeUnit.Seconds));
        Set(varAbschlussFrage; false);;
        Set(varIsLoading; true);;
        Set(varPatchFehler; false);;
        Concurrent(Refresh(RG_Durchfuehrungen); Refresh(RG_KategorieErgebnisse));;
        Concurrent(
            Set(varDurch; LookUp(RG_Durchfuehrungen; ID = varDurchID));
            ClearCollect(colErgAlle; Filter(RG_KategorieErgebnisse; DurchfuehrungID = varDurchID))
        );;
        If(IsError(ClearCollect(colKatListe; ForAll(Table(ParseJSON(varDurch.KategorieListe)) As j; {KategorieID: Value(j.Value.KategorieID); Position: Value(j.Value.Position); BereichName: Text(j.Value.BereichName); KategorieName: Text(j.Value.KategorieName)}))); Clear(colKatListe));;
        If(
            !(varDurch.Status in [stInArbeit; stAbschluss]);
                Notify("Dieser Rundgang ist bereits abgeschlossen."; NotificationType.Information);
            CountRows(colKatListe) = 0 || CountRows(colKatListe) <> varDurch.AnzahlKategorien;
                Notify("Die Kategorienliste dieses Rundgangs ist unvollständig. Bitte zurück und erneut öffnen."; NotificationType.Error);
            CountRows(Filter(colKatListe As kl; IsBlank(LookUp(colErgAlle As e; e.KategorieID = kl.KategorieID)))) > 0;
                Notify("Es sind noch nicht alle Kategorien gespeichert."; NotificationType.Warning);
            If(varDurch.Status = stInArbeit && IsError(Patch(RG_Durchfuehrungen; LookUp(RG_Durchfuehrungen; ID = varDurchID); {Status: stAbschluss})); Set(varPatchFehler; true));;
            Refresh(RG_Durchfuehrungen);;
            Set(varDurch; LookUp(RG_Durchfuehrungen; ID = varDurchID));;
            If(varDurch.Status <> stAbschluss;
                Notify("Der Rundgang konnte nicht in den Abschluss gesetzt werden. Bitte erneut tippen." & If(varPatchFehler; " (SharePoint hat einen Schreibfehler gemeldet – Verbindung prüfen.)"; ""); NotificationType.Error);
                Refresh(RG_KategorieErgebnisse);;
                ClearCollect(colErgAlle; Filter(RG_KategorieErgebnisse; DurchfuehrungID = varDurchID));;
                If(IsError(
                    ClearCollect(colMaengelSoll;
                        Filter(Ungroup(
                            ForAll(Filter(colErgAlle; AnzahlNIO > 0) As e3;
                                {Zeilen: ForAll(Filter(Table(ParseJSON(e3.Antworten)) As a; Text(a.Value.Bewertung) = "NIO") As n;
                                    {Title: "D" & varDurchID & "-P" & Value(n.Value.PruefpunktID);
                                     PruefpunktID: Value(n.Value.PruefpunktID);
                                     BereichName: e3.BereichName;
                                     KategorieName: e3.KategorieName;
                                     Frage: Left(If(Coalesce(Text(n.Value.Abschnitt); "") = ""; ""; Text(n.Value.Abschnitt) & " › ") & Text(n.Value.Frage); 255);
                                     Wert: Left(Coalesce(Text(n.Value.WertText); "") & If(IsBlank(n.Value.WertZahl); ""; Text(Value(n.Value.WertZahl)) & " " & Coalesce(Text(n.Value.Einheit); "")); 255);
                                     Kommentar: If(Coalesce(IfError(Boolean(n.Value.Kritisch); false); false); "KRITISCH – Bescheid gegeben " & Coalesce(Text(n.Value.KritischZeit); "") & ". "; "") & Coalesce(Text(n.Value.Kommentar); "");
                             FotoUrls: Coalesce(Text(n.Value.Fotos); "")})}
                            );
                            Zeilen
                        ); !IsBlank(PruefpunktID))
                    ));
                    Clear(colMaengelSoll)
                );;
                If(Sum(colErgAlle; AnzahlNIO) <> CountRows(colMaengelSoll);
                    Notify("Die Mängel ließen sich nicht vollständig aus den Antworten ermitteln (" & CountRows(colMaengelSoll) & " von " & Sum(colErgAlle; AnzahlNIO) & "). Bitte den Rundgang melden."; NotificationType.Error);
                    Refresh(RG_Maengel);;
                    ClearCollect(colMaengelIst; ShowColumns(Filter(RG_Maengel; DurchfuehrungID = varDurchID); Title));;
                    IfError(
                        Collect(RG_Maengel;
                            ForAll(Filter(colMaengelSoll As s; IsBlank(LookUp(colMaengelIst As i; i.Title = s.Title))) As m;
                                {Title: m.Title; DurchfuehrungID: varDurchID; PruefpunktID: m.PruefpunktID; RundgangName: varDurch.RundgangName; BereichName: m.BereichName; KategorieName: m.KategorieName; Frage: m.Frage; Wert: m.Wert; Kommentar: m.Kommentar; FotoUrls: m.FotoUrls; FestgestelltAm: Now(); FestgestelltVon: varPruefer.Email; Status: {Value: "Offen"}; TestDatensatz: varDurch.TestDatensatz})
                        );
                        Set(varPatchFehler; true)
                    );;
                    Concurrent(Refresh(RG_Maengel); Refresh(RG_KategorieErgebnisse); Refresh(RG_Durchfuehrungen));;
                    Concurrent(
                        ClearCollect(colMaengelIst; ShowColumns(Filter(RG_Maengel; DurchfuehrungID = varDurchID); Title));
                        ClearCollect(colErgJetzt; ShowColumns(Filter(RG_KategorieErgebnisse; DurchfuehrungID = varDurchID); ID; GespeichertAm))
                    );;
                    If(
                        CountRows(Filter(colMaengelSoll As s2; IsBlank(LookUp(colMaengelIst As i2; i2.Title = s2.Title)))) > 0;
                            Notify("Die Mängel konnten nicht vollständig gespeichert werden. Bitte „Rundgang abschließen“ erneut tippen." & If(varPatchFehler; " (SharePoint hat einen Schreibfehler gemeldet – Verbindung prüfen.)"; ""); NotificationType.Error);
                        Concat(Sort(colErgJetzt; ID); ID & "@" & Text(GespeichertAm; "yyyy-mm-dd hh:mm:ss"); ";") <> Concat(Sort(colErgAlle; ID); ID & "@" & Text(GespeichertAm; "yyyy-mm-dd hh:mm:ss"); ";");
                            Notify("Während des Abschlusses wurde eine Kategorie gespeichert. Bitte „Rundgang abschließen“ erneut tippen."; NotificationType.Warning);
                        LookUp(RG_Durchfuehrungen; ID = varDurchID).Status <> stAbschluss;
                    Notify("Der Abschluss wurde inzwischen zurückgesetzt. Bitte die Übersicht neu öffnen."; NotificationType.Warning);
                        With({datei: "Unterschrift-D" & varDurchID & "-" & Text(Now(); "yyyymmdd-hhmmss") & ".png"; ordner: fnArchivOrdner(varDurch.TagText; varDurch.TestDatensatz) & "/" & varDurch.Title};
                            If(!varTagSig; Set(varUnterschriftUrl; If(IsError(aRG_Foto_hochladen.Run({contentBytes: penRuUnterschrift.Image; name: datei}; datei; ordner; varDurchID; 0; varDurch.TestDatensatz)); ""; fnSpUrl("RG_Fotos"; ordner & "/" & datei))))
                        );;
                        IfError(Patch(RG_Durchfuehrungen; LookUp(RG_Durchfuehrungen; ID = varDurchID); {Status: stAbgeschlossen; EndeZeit: Now(); AnzahlNIO: CountRows(colMaengelSoll); UnterschriftUrl: varUnterschriftUrl; UnterschriftName: varPruefer.Name; UnterschriftZeit: Now()}); Set(varPatchFehler; true));;
                        If(!varPatchFehler && IsBlank(LookUp(RG_Unterschriften; DurchfuehrungID = varDurchID).ID);
                            If(IsError(Patch(RG_Unterschriften; Defaults(RG_Unterschriften); {Title: "D" & varDurchID; DurchfuehrungID: varDurchID; Bild: varUnterschriftBild})); Set(varPatchFehler; true))
                        );;
                        Refresh(RG_Durchfuehrungen);;
                        Set(varDurch; LookUp(RG_Durchfuehrungen; ID = varDurchID));;
                        If(varDurch.Status = stAbgeschlossen;
                            Notify("Rundgang abgeschlossen · " & CountRows(colMaengelSoll) & " Mängel erfasst. Protokoll wird archiviert …" & If(varUnterschriftUrl = ""; " (Unterschrift-Datei nicht hochgeladen, steht aber im Protokoll.)"; ""); NotificationType.Success);;
                                Set(varUnterschriftOffen; false);;
                                Set(varArchivStart; false);;
                                Navigate(scrProtokoll; ScreenTransition.None);
                            Notify("Der Abschluss wurde nicht bestätigt. Bitte erneut versuchen." & If(varPatchFehler; " (SharePoint hat einen Schreibfehler gemeldet – Verbindung prüfen.)"; ""); NotificationType.Error)
                        )
                    )
                )
            )
        );;
        Set(varUnterschriftOffen; false);;
        Set(varSperreBis; DateAdd(Now(); 2; TimeUnit.Seconds));;
        Set(varIsLoading; false)
    )
);;
If(varTagSig && varTagErwartet = varDurchID && varDurch.Status <> stAbgeschlossen;
    Set(varTagSig; false);;
    Set(varTagErwartet; 0);;
    Notify("Tagesabschluss angehalten bei „" & varDurch.RundgangName & "“. Bitte zur Startseite und „Tag abschließen fortsetzen ›“."; NotificationType.Warning)
)
```

```diff
- Set(varUnterschriftUrl; If(IsError(aRG_Foto_hochladen.Run({contentBytes: penRuUnterschrift.Image; name: datei}; datei; ordner; varDurchID; 0; varDurch.T …
+ If(!varTagSig; Set(varUnterschriftUrl; If(IsError(aRG_Foto_hochladen.Run({contentBytes: penRuUnterschrift.Image; name: datei}; datei; ordner; varDurchID …
+);;
+If(varTagSig && varTagErwartet = varDurchID && varDurch.Status <> stAbgeschlossen;
+    Set(varTagSig; false);;
+    Set(varTagErwartet; 0);;
+    Notify("Tagesabschluss angehalten bei „" & varDurch.RundgangName & "“. Bitte zur Startseite und „Tag abschließen fortsetzen ›“."; NotificationType.Warning)
```

**Kurz erklärt:** Einzige Änderung: Im Tagesablauf (`varTagSig`) wird die Unterschrift nicht erneut hochgeladen – es gilt die eine Unterschrift vom Tagesende. Am Ende neu: Klappt der Abschluss im Tagesablauf nicht, wird der Ablauf beendet und es erscheint „Tagesabschluss angehalten … fortsetzen“. Sonst unverändert (Mängel, Status, `RG_Unterschriften`).

**Nachprüfen:** endet auf `)`

### A3.12 · `btnRuUOk.OnSelect`

**Pfad:** `scrRundgang › conRuUnterschrift › conRuUKarte › btnRuUOk` → OnSelect

```
If(varUnterschriftDa && !varIsLoading;
    Set(varTagSig; false);;
    Set(varUnterschriftBild; With({j: JSON(penRuUnterschrift.Image; JSONFormat.IncludeBinaryData)}; Mid(j; 2; Len(j) - 2)));;
    Set(varUnterschriftUrl; "");;
    Set(varAbschlussFrage; true);;
    Set(varSperreBis; Now());;
    Select(btnRuAbschluss)
)
```

```diff
+    Set(varTagSig; false);;
```

**Kurz erklärt:** Der alte Einzelweg setzt `varTagSig` zurück (falls er je wieder benutzt wird).

**Nachprüfen:** endet auf `)`

### A3.13 · `scrProtokoll.OnVisible`

**Pfad:** `scrProtokoll` → OnVisible

```
Set(varIsLoading; true);;
Set(varArchivStart; false);;
Set(varProtokollZeit; Now());;
Concurrent(Refresh(RG_KategorieErgebnisse); Refresh(RG_Durchfuehrungen));;
Concurrent(
    Set(varDurch; LookUp(RG_Durchfuehrungen; ID = varDurchID));
    ClearCollect(colErgProt; Filter(RG_KategorieErgebnisse; DurchfuehrungID = varDurchID))
);;
Set(varIsLoading; false);;
Set(varArchivStart; !varAusArchiv && varDurch.Status = stAbgeschlossen && IsBlank(varDurch.ProtokollUrl));;
Set(varTagLeer; 0);;
Set(varTagLauf; varTagErwartet > 0 && varTagErwartet = varDurchID)
```

```diff
-Set(varArchivStart; !varAusArchiv && varDurch.Status = stAbgeschlossen && IsBlank(varDurch.ProtokollUrl))
+Set(varArchivStart; !varAusArchiv && varDurch.Status = stAbgeschlossen && IsBlank(varDurch.ProtokollUrl));;
+Set(varTagLeer; 0);;
+Set(varTagLauf; varTagErwartet > 0 && varTagErwartet = varDurchID)
```

**Kurz erklärt:** Am Ende: setzt den Tagesablauf fort, wenn dieses Protokoll gerade dran ist. `varTagLeer` zählt, wie oft der Link noch fehlt (erst beim dritten Mal Abbruch).

**Nachprüfen:** endet auf `Set(varTagLauf; varTagErwartet > 0 && varTagErwartet = varDurchID)`

### A3.14 · `conPrLaden.Visible`

**Pfad:** `scrProtokoll › conPrLaden` → Visible

```
varIsLoading || varTagLauf
```

```diff
-varIsLoading
+varIsLoading || varTagLauf
```

**Kurz erklärt:** Ebenso auf dem Protokoll, solange der Tagesablauf dort wartet.

**Nachprüfen:** endet auf `varIsLoading || varTagLauf`

## Teil C – Flow „RG_Wochenbericht“ (Power Automate, Josias)

1. Neuer Flow **„Geplanter Cloud-Flow“**, Name `RG_Wochenbericht`, Wiederholung **1 Woche, Freitag 14:00** (Zeitzone Berlin).
2. **SharePoint › Elemente abrufen:** Website IMS+, Liste `RG_Tage`, Filterabfrage: `Status eq 'Abgeschlossen' and TestDatensatz eq 0 and GesendetAm eq null`.
3. **Bedingung:** `length(body('Elemente_abrufen')?['value'])` ist größer als 0 (sonst nichts tun).
4. **HTML-Tabelle erstellen** aus dem Wert, Spalten benutzerdefiniert: Datum = `TagText`, Prüfer = `PrueferName`, Mängel = `AnzahlMaengel`, Ausgelassen = Ausdruck `replace(coalesce(item()?['Ausgelassen'], ''), decodeUriComponent('%0A'), ' · ')` (die Tabelle zeigt keine Zeilenumbrüche), Bericht = `GesamtUrl` (Outlook macht den Link meist klickbar).
5. **Office 365 Outlook › E-Mail senden (V2)** an Eduard, Betreff als Ausdruck: `concat('Rundgänge bis ', formatDateTime(convertFromUtc(utcNow(), 'W. Europe Standard Time'), 'dd.MM.yyyy'))`, Text: kurzer Satz + die Tabelle.
6. **Auf alle anwenden** (Wert aus Schritt 2): **SharePoint › Element aktualisieren** `RG_Tage`, ID = ID, `GesendetAm` = `utcNow()`.
7. Zum Testen: einmal manuell auslösen, Mail prüfen; danach `GesendetAm` der Testzeilen wieder leeren.

Offen bei Josias/Eduard: Wochentag und ob zusätzlich Mails je Tag gewünscht sind.

## Test

| # | Schritt | erwartet |
|---|---|---|
| T1 | Testtag: 2 Testrundgänge, einer fertig, einer offen | unten grau „Tag abschließen – noch 1 offen“ |
| T2 | zweiten auslassen (Grund) | Knopf grün „Tag abschließen ✓ (1 Rundgang) ›“ |
| T3 | Knopf → Fenster | Liste: „✓ … – n Kategorien“, „⊘ … – ausgelassen: Grund“; „Unterschreiben …“ gesperrt bis gezeichnet |
| T4 | unterschreiben → „Unterschreiben und Tag abschließen“ | App wechselt selbst Rundgang → Protokoll → (nächster) → Startseite; Meldung „Tag abgeschlossen · …“ |
| T5 | SharePoint prüfen | Durchführung `Abgeschlossen`, Mängel angelegt, `RG_Unterschriften` je Rundgang, Einzel-PDF im Tagesordner, beim Rundgang mit einer **n.i.O.-Antwort** (vorher in T1 eintragen) ein Mangel in `RG_Maengel`, `RG_Tage`-Zeile `Abgeschlossen` mit `GesamtUrl`, `Ausgelassen` = „Name: Grund“ |
| T6 | Startseite: „✓ Tag abgeschlossen · Bericht öffnen ›“ | Gesamt-PDF: Deckblatt (Übersicht, Ausgelassene, Unterschrift), dann jedes Protokoll auf eigener Seite; im Tagesordner liegen alle Einzel-PDFs und der Tagesbericht; Power Automate: alle Läufe von `RG_Protokoll_archivieren` erfolgreich |
| T7 | Flow `RG_Protokoll_archivieren` in Power Automate **ausschalten**, Tag mit 2 fertigen Rundgängen abschließen | Meldung „Tagesabschluss angehalten …“ (entweder sofort „nicht archiviert“ oder nach einigen Sekunden; beides richtig); Startseite: „Tag abschließen fortsetzen ›“. Flow einschalten, fortsetzen, unterschreiben → läuft durch, keine doppelten Mängel, Gesamtbericht mit beiden |
| T7b | Während des Ablaufs (Ladefenster) nichts antippbar; App mitten im Ablauf schließen und neu öffnen | Ablauf beendet; Knopf „Tag abschließen fortsetzen ›“ oder „Tag abschließen ✓“; fortsetzen läuft durch |
| T7c | Danach einen schon abgeschlossenen Rundgang von Hand öffnen → „Protokoll“ → zurück | nichts läuft von selbst weiter, keine Meldung „Tag …“ |
| T7d | Tag, an dem alle Rundgänge ausgelassen sind | kein Knopf „Tag abschließen“ (Entscheidung Josias 01.12.: kein Abschluss) |
| T7f | Gemischter Tag: ein echter und ein Testrundgang fertig → Tag abschließen | beide abgeschlossen, Einzel-PDF des Tests im Testordner; Gesamtbericht und `RG_Tage` (ohne „-TEST“) enthalten nur den echten |
| T7e | Vortag (innerhalb `cfgNachholTage`) auf der Startseite wählen, fertigen Rundgang abschließen | Fenstertitel „Tag abschließen: <Datum>“, Name-Zeile mit dem Vortag, `RG_Tage.TagText` = Vortag |
| T8 | Nach dem Tagesabschluss einen ausgelassenen Rundgang „Doch machen“ und fertig machen | Knopf wieder „Tag abschließen ✓“; erneuter Abschluss erstellt einen neuen Gesamtbericht mit allen Rundgängen |
| T9 | „Rundgang fertig“ in der Rundgang-Übersicht | ganze Breite, kein „Einzeln abschließen“ mehr |
| T10 | Flow einmal manuell | Mail an Eduard mit Tabelle und Links; `GesendetAm` gefüllt; nach T8 erneuter Abschluss → `GesendetAm` wieder leer |

Entscheidungen Josias 01.12.: Tag nur mit ausgelassenen Rundgängen wird **nicht** abgeschlossen. Gemischter Tag: Testrundgänge werden abgeschlossen und einzeln archiviert, aber **nicht** in den echten Tagesbericht übernommen (auch nicht unter „Ausgelassen“). Offen: Vortage über `cfgNachholTage` hinaus.

## Rückweg

1. Zuerst die Vorher-Fassungen aus dem Anhang einsetzen (dann ist „Einzeln abschließen“ wieder da). 2. Danach `btnStartTag`, `conTag`, `tmrRuTag`, `tmrPrTag` löschen (umgekehrt würden die alten Verweise kurz rot). Liste `RG_Tage` darf bleiben.

## Anhang – Vorher-Fassungen

**Rundgang DEV `App.OnStart` vorher**

```
Set(varHeute; Today());;
Set(varTag; Today());;
Set(varTagText; Text(Today(); "yyyy-mm-dd"));;
Set(varIsLoading; false);;
Set(varSperreBis; Now());;
Set(varPatchFehler; false);;
Set(varRgID; 0);;
Set(varSchluessel; "");;
Set(varDurchID; 0);;
Set(varDurch; Defaults(RG_Durchfuehrungen));;
Set(varKatID; 0);;
Set(varKatPos; 0);;
Set(varKatName; "");;
Set(varBereichName; "");;
Set(varSchluesselK; "");;
Set(varErgebnis; Defaults(RG_KategorieErgebnisse));;
Set(varNachlese; Defaults(RG_KategorieErgebnisse));;
Set(varGespeichertBeimOeffnen; Defaults(RG_KategorieErgebnisse).GespeichertAm);;
Set(varAntwortJSON; "");;
Set(varNurLesen; false);;
Set(varAbschlussFrage; false);;
Set(varZurueckFrage; false);;
Set(varGeaendert; false);;
Set(varAlleIOFrage; false);;
Set(varProtokollZeit; Now());;
Set(varIstAdmin; CountRows(Filter(Split(Lower(cfgAdmins); ";") As a; Trim(a.Value) = Lower(User().Email))) > 0);;
Set(varZuruecksetzenFrage; false);;
Set(varWeiter; false);;
Set(varZeigeFehlend; false);;
Set(varFotoPP; 0);;
Set(varArchivStart; false);;
Set(varPruefer; {Name: ""; Email: ""});;
Set(varPrWahl; true);;
Set(varAuslassOffen; false);;
Set(varAuslassID; 0);;
Set(varAuslassName; "");;
Set(varAuslassTest; false);;
Set(varUnterschriftOffen; false);;
Set(varUnterschriftDa; false);;
Set(varUnterschriftBild; "");;
Set(varUnterschriftUrl; "")
```

**Rundgang DEV `btnStartTagLaden.OnSelect` vorher**

```
Set(varIsLoading; true);;
Concurrent(Refresh(RG_Durchfuehrungen); Refresh(RG_KategorieErgebnisse));;
Concurrent(
    ClearCollect(colDurchTag; Filter(RG_Durchfuehrungen; TagText = varTagText));
    ClearCollect(colErgTag; ShowColumns(Filter(RG_KategorieErgebnisse; TagText = varTagText); DurchfuehrungID; KategorieID));
    ClearCollect(colOffenAlt; ShowColumns(Filter(RG_Durchfuehrungen; Status = stInArbeit || Status = stAbschluss); ID; Title; RundgangID; RundgangName; TagText; TestDatensatz))
);;
Set(varOffenNr; 1);;
Set(varIsLoading; false)
```

**Rundgang DEV `scrStart.OnVisible` vorher**

```
Set(varIsLoading; true);;
Set(varAusArchiv; false);;
If(IsBlank(varHeute) || varHeute <> Today(); Set(varHeute; Today());; Set(varTag; Today()));;
Set(varTagText; Text(varTag; "yyyy-mm-dd"));;
Concurrent(
    ClearCollect(colRundgaenge; Filter(RG_Rundgaenge; Aktiv = true));
    ClearCollect(colPlan; Filter(RG_Plan; Aktiv = true));
    ClearCollect(colPrueferAlle; ShowColumns(RG_Pruefer; ID; Title; Email; Aktiv))
);;
Select(btnStartTagLaden)
```

**Rundgang DEV `galStartRundgaenge.Height` vorher**

```
Parent.Height - 256 - If(conStartOffen.Visible; 96; 0)
```

**Rundgang DEV `scrRundgang.OnVisible` vorher**

```
If(!varWeiter;
    Set(varIsLoading; true);;
    Set(varAbschlussFrage; false);;
    Set(varZuruecksetzenFrage; false);;
    Concurrent(Refresh(RG_Durchfuehrungen); Refresh(RG_KategorieErgebnisse));;
    Concurrent(
        Set(varDurch; LookUp(RG_Durchfuehrungen; ID = varDurchID));
        ClearCollect(colErledigt; ShowColumns(Filter(RG_KategorieErgebnisse; DurchfuehrungID = varDurchID); ID; KategorieID; AnzahlNIO; GespeichertAm; PrueferName))
    );;
    IfError(ClearCollect(colKatListe; ForAll(Table(ParseJSON(varDurch.KategorieListe)) As j; {KategorieID: Value(j.Value.KategorieID); Position: Value(j.Value.Position); BereichName: Text(j.Value.BereichName); KategorieName: Text(j.Value.KategorieName)})); Clear(colKatListe));;
    If(CountRows(colKatListe) = 0 || CountRows(colKatListe) <> varDurch.AnzahlKategorien; Notify("Die Kategorienliste dieses Rundgangs konnte nicht geladen werden. Bitte zurück und erneut öffnen."; NotificationType.Error));;
    Set(varIsLoading; false)
)
```

**Rundgang DEV `btnRuAbschluss.Visible` vorher**

```
true
```

**Rundgang DEV `btnRuFertig.Width` vorher**

```
(Parent.Width - 60) * 0,62
```

**Rundgang DEV `conRuLaden.Visible` vorher**

```
varIsLoading || varWeiter
```

**Rundgang DEV `btnRuZurueck.OnSelect` vorher**

```
If(varAusArchiv; Navigate(scrArchiv; ScreenTransition.None); Navigate(scrStart; ScreenTransition.None))
```

**Rundgang DEV `btnRuProtokoll.OnSelect` vorher**

```
Navigate(scrProtokoll; ScreenTransition.None)
```

**Rundgang DEV `btnRuAbschluss.OnSelect` vorher**

```
If(!varIsLoading && Now() >= varSperreBis;
    If(!varAbschlussFrage && (Coalesce(varPruefer.Email; "") = "" || Coalesce(varPruefer.Name; "") = "");
        Notify("Kein Prüfer gewählt. Bitte auf der Startseite oben rechts den Prüfer wählen."; NotificationType.Warning);
        !varAbschlussFrage;
        Set(varUnterschriftDa; false);;
        Reset(penRuUnterschrift);;
        Set(varUnterschriftOffen; true);;
        Set(varSperreBis; DateAdd(Now(); 1; TimeUnit.Seconds));
        Set(varAbschlussFrage; false);;
        Set(varIsLoading; true);;
        Set(varPatchFehler; false);;
        Concurrent(Refresh(RG_Durchfuehrungen); Refresh(RG_KategorieErgebnisse));;
        Concurrent(
            Set(varDurch; LookUp(RG_Durchfuehrungen; ID = varDurchID));
            ClearCollect(colErgAlle; Filter(RG_KategorieErgebnisse; DurchfuehrungID = varDurchID))
        );;
        If(IsError(ClearCollect(colKatListe; ForAll(Table(ParseJSON(varDurch.KategorieListe)) As j; {KategorieID: Value(j.Value.KategorieID); Position: Value(j.Value.Position); BereichName: Text(j.Value.BereichName); KategorieName: Text(j.Value.KategorieName)}))); Clear(colKatListe));;
        If(
            !(varDurch.Status in [stInArbeit; stAbschluss]);
                Notify("Dieser Rundgang ist bereits abgeschlossen."; NotificationType.Information);
            CountRows(colKatListe) = 0 || CountRows(colKatListe) <> varDurch.AnzahlKategorien;
                Notify("Die Kategorienliste dieses Rundgangs ist unvollständig. Bitte zurück und erneut öffnen."; NotificationType.Error);
            CountRows(Filter(colKatListe As kl; IsBlank(LookUp(colErgAlle As e; e.KategorieID = kl.KategorieID)))) > 0;
                Notify("Es sind noch nicht alle Kategorien gespeichert."; NotificationType.Warning);
            If(varDurch.Status = stInArbeit && IsError(Patch(RG_Durchfuehrungen; LookUp(RG_Durchfuehrungen; ID = varDurchID); {Status: stAbschluss})); Set(varPatchFehler; true));;
            Refresh(RG_Durchfuehrungen);;
            Set(varDurch; LookUp(RG_Durchfuehrungen; ID = varDurchID));;
            If(varDurch.Status <> stAbschluss;
                Notify("Der Rundgang konnte nicht in den Abschluss gesetzt werden. Bitte erneut tippen." & If(varPatchFehler; " (SharePoint hat einen Schreibfehler gemeldet – Verbindung prüfen.)"; ""); NotificationType.Error);
                Refresh(RG_KategorieErgebnisse);;
                ClearCollect(colErgAlle; Filter(RG_KategorieErgebnisse; DurchfuehrungID = varDurchID));;
                If(IsError(
                    ClearCollect(colMaengelSoll;
                        Filter(Ungroup(
                            ForAll(Filter(colErgAlle; AnzahlNIO > 0) As e3;
                                {Zeilen: ForAll(Filter(Table(ParseJSON(e3.Antworten)) As a; Text(a.Value.Bewertung) = "NIO") As n;
                                    {Title: "D" & varDurchID & "-P" & Value(n.Value.PruefpunktID);
                                     PruefpunktID: Value(n.Value.PruefpunktID);
                                     BereichName: e3.BereichName;
                                     KategorieName: e3.KategorieName;
                                     Frage: Left(If(Coalesce(Text(n.Value.Abschnitt); "") = ""; ""; Text(n.Value.Abschnitt) & " › ") & Text(n.Value.Frage); 255);
                                     Wert: Left(Coalesce(Text(n.Value.WertText); "") & If(IsBlank(n.Value.WertZahl); ""; Text(Value(n.Value.WertZahl)) & " " & Coalesce(Text(n.Value.Einheit); "")); 255);
                                     Kommentar: If(Coalesce(IfError(Boolean(n.Value.Kritisch); false); false); "KRITISCH – Bescheid gegeben " & Coalesce(Text(n.Value.KritischZeit); "") & ". "; "") & Coalesce(Text(n.Value.Kommentar); "");
                             FotoUrls: Coalesce(Text(n.Value.Fotos); "")})}
                            );
                            Zeilen
                        ); !IsBlank(PruefpunktID))
                    ));
                    Clear(colMaengelSoll)
                );;
                If(Sum(colErgAlle; AnzahlNIO) <> CountRows(colMaengelSoll);
                    Notify("Die Mängel ließen sich nicht vollständig aus den Antworten ermitteln (" & CountRows(colMaengelSoll) & " von " & Sum(colErgAlle; AnzahlNIO) & "). Bitte den Rundgang melden."; NotificationType.Error);
                    Refresh(RG_Maengel);;
                    ClearCollect(colMaengelIst; ShowColumns(Filter(RG_Maengel; DurchfuehrungID = varDurchID); Title));;
                    IfError(
                        Collect(RG_Maengel;
                            ForAll(Filter(colMaengelSoll As s; IsBlank(LookUp(colMaengelIst As i; i.Title = s.Title))) As m;
                                {Title: m.Title; DurchfuehrungID: varDurchID; PruefpunktID: m.PruefpunktID; RundgangName: varDurch.RundgangName; BereichName: m.BereichName; KategorieName: m.KategorieName; Frage: m.Frage; Wert: m.Wert; Kommentar: m.Kommentar; FotoUrls: m.FotoUrls; FestgestelltAm: Now(); FestgestelltVon: varPruefer.Email; Status: {Value: "Offen"}; TestDatensatz: varDurch.TestDatensatz})
                        );
                        Set(varPatchFehler; true)
                    );;
                    Concurrent(Refresh(RG_Maengel); Refresh(RG_KategorieErgebnisse); Refresh(RG_Durchfuehrungen));;
                    Concurrent(
                        ClearCollect(colMaengelIst; ShowColumns(Filter(RG_Maengel; DurchfuehrungID = varDurchID); Title));
                        ClearCollect(colErgJetzt; ShowColumns(Filter(RG_KategorieErgebnisse; DurchfuehrungID = varDurchID); ID; GespeichertAm))
                    );;
                    If(
                        CountRows(Filter(colMaengelSoll As s2; IsBlank(LookUp(colMaengelIst As i2; i2.Title = s2.Title)))) > 0;
                            Notify("Die Mängel konnten nicht vollständig gespeichert werden. Bitte „Rundgang abschließen“ erneut tippen." & If(varPatchFehler; " (SharePoint hat einen Schreibfehler gemeldet – Verbindung prüfen.)"; ""); NotificationType.Error);
                        Concat(Sort(colErgJetzt; ID); ID & "@" & Text(GespeichertAm; "yyyy-mm-dd hh:mm:ss"); ";") <> Concat(Sort(colErgAlle; ID); ID & "@" & Text(GespeichertAm; "yyyy-mm-dd hh:mm:ss"); ";");
                            Notify("Während des Abschlusses wurde eine Kategorie gespeichert. Bitte „Rundgang abschließen“ erneut tippen."; NotificationType.Warning);
                        LookUp(RG_Durchfuehrungen; ID = varDurchID).Status <> stAbschluss;
                    Notify("Der Abschluss wurde inzwischen zurückgesetzt. Bitte die Übersicht neu öffnen."; NotificationType.Warning);
                        With({datei: "Unterschrift-D" & varDurchID & "-" & Text(Now(); "yyyymmdd-hhmmss") & ".png"; ordner: fnArchivOrdner(varDurch.TagText; varDurch.TestDatensatz) & "/" & varDurch.Title};
                            Set(varUnterschriftUrl; If(IsError(aRG_Foto_hochladen.Run({contentBytes: penRuUnterschrift.Image; name: datei}; datei; ordner; varDurchID; 0; varDurch.TestDatensatz)); ""; fnSpUrl("RG_Fotos"; ordner & "/" & datei)))
                        );;
                        IfError(Patch(RG_Durchfuehrungen; LookUp(RG_Durchfuehrungen; ID = varDurchID); {Status: stAbgeschlossen; EndeZeit: Now(); AnzahlNIO: CountRows(colMaengelSoll); UnterschriftUrl: varUnterschriftUrl; UnterschriftName: varPruefer.Name; UnterschriftZeit: Now()}); Set(varPatchFehler; true));;
                        If(!varPatchFehler && IsBlank(LookUp(RG_Unterschriften; DurchfuehrungID = varDurchID).ID);
                            If(IsError(Patch(RG_Unterschriften; Defaults(RG_Unterschriften); {Title: "D" & varDurchID; DurchfuehrungID: varDurchID; Bild: varUnterschriftBild})); Set(varPatchFehler; true))
                        );;
                        Refresh(RG_Durchfuehrungen);;
                        Set(varDurch; LookUp(RG_Durchfuehrungen; ID = varDurchID));;
                        If(varDurch.Status = stAbgeschlossen;
                            Notify("Rundgang abgeschlossen · " & CountRows(colMaengelSoll) & " Mängel erfasst. Protokoll wird archiviert …" & If(varUnterschriftUrl = ""; " (Unterschrift-Datei nicht hochgeladen, steht aber im Protokoll.)"; ""); NotificationType.Success);;
                                Set(varUnterschriftOffen; false);;
                                Set(varArchivStart; false);;
                                Navigate(scrProtokoll; ScreenTransition.None);
                            Notify("Der Abschluss wurde nicht bestätigt. Bitte erneut versuchen." & If(varPatchFehler; " (SharePoint hat einen Schreibfehler gemeldet – Verbindung prüfen.)"; ""); NotificationType.Error)
                        )
                    )
                )
            )
        );;
        Set(varUnterschriftOffen; false);;
        Set(varSperreBis; DateAdd(Now(); 2; TimeUnit.Seconds));;
        Set(varIsLoading; false)
    )
)
```

**Rundgang DEV `btnRuUOk.OnSelect` vorher**

```
If(varUnterschriftDa && !varIsLoading;
    Set(varUnterschriftBild; With({j: JSON(penRuUnterschrift.Image; JSONFormat.IncludeBinaryData)}; Mid(j; 2; Len(j) - 2)));;
    Set(varUnterschriftUrl; "");;
    Set(varAbschlussFrage; true);;
    Set(varSperreBis; Now());;
    Select(btnRuAbschluss)
)
```

**Rundgang DEV `scrProtokoll.OnVisible` vorher**

```
Set(varIsLoading; true);;
Set(varArchivStart; false);;
Set(varProtokollZeit; Now());;
Concurrent(Refresh(RG_KategorieErgebnisse); Refresh(RG_Durchfuehrungen));;
Concurrent(
    Set(varDurch; LookUp(RG_Durchfuehrungen; ID = varDurchID));
    ClearCollect(colErgProt; Filter(RG_KategorieErgebnisse; DurchfuehrungID = varDurchID))
);;
Set(varIsLoading; false);;
Set(varArchivStart; !varAusArchiv && varDurch.Status = stAbgeschlossen && IsBlank(varDurch.ProtokollUrl))
```

**Rundgang DEV `conPrLaden.Visible` vorher**

```
varIsLoading
```

