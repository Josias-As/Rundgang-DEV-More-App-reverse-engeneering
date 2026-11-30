# Paket 31 – Tagesrundgang Teil A: „Rundgang fertig“, Auslassen, Tagesfortschritt

Stand 30.11.2026. Erzeugt mit `werkzeuge/baukasten.py` (paket31) und `werkzeuge/doc_paket31.py`. Konzept und Entscheidungen: `arbeit/2026-11-30_Tagesrundgang/`. Vorher = Soll nach Paket 28 (Export 30.11. + P28). Hinweis: `lblStartNutzer`/`btnStartNutzer` werden nicht berührt.

## Kurzfassung

- **Startseite:** Überschrift zeigt den Tagesfortschritt („Rundgänge heute – 2 von 5 fertig“). Jede Karte zeigt offen / in Arbeit / **Fertig ✓** / **Ausgelassen: Grund** / abgeschlossen.
- **„Auslassen …“** unter dem Karten-Knopf: Fenster mit Pflicht-Begründung → Rundgang gilt heute als ausgelassen (Status `Ausgelassen`, Grund in `AusgelassenGrund`). „↩ Doch machen“ nimmt das zurück.
- **Rundgang-Übersicht:** neuer grüner Hauptknopf **„Rundgang fertig ✓ · zur Tagesliste“** (wenn alle Kategorien gespeichert sind): markiert `Fertig = Ja`, ohne Unterschrift, ohne Mängel, ohne PDF, und springt zur Startseite. Ein fertiger Rundgang bleibt änderbar („Ansehen / ändern“).
- **Übergang bis Paket B:** Daneben bleibt der bisherige Abschluss als blauer Nebenknopf **„Einzeln abschließen“** (mit Unterschrift, Mängeln, PDF wie heute). Paket B bringt „Tag abschließen“ (eine Unterschrift, Gesamt-PDF) und nimmt den Nebenknopf heraus.
- **Wichtig: Teil A allein ist nur zum Testen.** Fertige Rundgänge bleiben im Status „In Arbeit“; erst Paket B schließt den Tag ab (Mängel, PDF). Bis dahin echte Läufe weiter mit „Einzeln abschließen“ beenden. Fertige Rundgänge von Vortagen erscheinen bis Paket B im roten Hinweis „nicht abgeschlossen“.
- Umfang: 2 Spalten, 16 Properties, 10 neue Steuerelemente (Fenster `conAuslassen`, Knöpfe `btnRgAuslassen`, `btnRuFertig`). Generator 0 Fehler, Mutation 13/13 + 9/9, Logik 124. Unabhängig geprüft (`arbeit/2026-11-30_Tagesrundgang/pruefung_paket31.md`, M1/M2/N2/N3 behoben, N1/N4 als Test) → **freigegeben. Nicht in Studio getestet.**

## Teil A – Rundgang DEV

### A1 – SharePoint und Daten (zuerst)

1. SharePoint-Liste **`RG_Durchfuehrungen`** → zwei neue Spalten: **`Fertig`** (Ja/Nein, Standard **Nein**) und **`AusgelassenGrund`** (Eine Textzeile).
2. Rundgang DEV: Daten → `RG_Durchfuehrungen` → ⋯ → **Aktualisieren**.
**Reihenfolge:** A3 `App.Formulas` und `App.OnStart` zuerst (danach OnStart ausführen), dann die YAML-Blöcke A2, dann den Rest von A3. Sonst sind `stAusgelassen`/`varAuslass…` kurz rot.

### A2.1 – neues Steuerelement `btnRgAuslassen`

**Wo hin:** in der Strukturansicht **`conRgKarte`** markieren → Strg+V.

```yaml
- btnRgAuslassen:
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
      Height: =26
      HoverColor: =clrPrimaer
      HoverFill: =clrPrimaerHell
      OnSelect: |-
        =If(ThisItem.Zustand = "ausgelassen",
            If(!varIsLoading && Now() >= varSperreBis,
                Set(varSperreBis, DateAdd(Now(), 2, TimeUnit.Seconds));
                Set(varIsLoading, true);
                Set(varPatchFehler, false);
                Refresh(RG_Durchfuehrungen);
                With({d: LookUp(RG_Durchfuehrungen, ID = ThisItem.Durch.ID)},
                    If(IsBlank(d.ID) || d.Status <> stAusgelassen,
                        Set(varPatchFehler, true),
                        Coalesce(d.AnzahlKategorien, 0) > 0,
                        If(IsError(Patch(RG_Durchfuehrungen, d, {Status: stInArbeit, AusgelassenGrund: ""})), Set(varPatchFehler, true)),
                        If(IsError(Remove(RG_Durchfuehrungen, d)), Set(varPatchFehler, true))
                    )
                );
                Set(varIsLoading, false);
                If(varPatchFehler, Notify("Konnte nicht zurückgenommen werden. Bitte neu laden und erneut versuchen.", NotificationType.Error));
                Select(btnStartTagLaden)
            ),
            Set(varAuslassID, ThisItem.ID);
            Set(varAuslassName, ThisItem.Title);
            Set(varAuslassTest, Coalesce(ThisItem.Testrundgang, false));
            Reset(txtAuslassGrund);
            Set(varAuslassOffen, true)
        )
      PressedColor: =clrPrimaer
      PressedFill: =clrPrimaerHell
      RadiusBottomLeft: =8
      RadiusBottomRight: =8
      RadiusTopLeft: =8
      RadiusTopRight: =8
      Size: =12
      Text: =If(ThisItem.Zustand = "ausgelassen", "↩ Doch machen", "Auslassen …")
      Visible: =(ThisItem.Zustand = "offen" || ThisItem.Zustand = "inarbeit" || ThisItem.Zustand = "ausgelassen") && (DateDiff(varTag, varHeute, TimeUnit.Days) >= 0 && DateDiff(varTag, varHeute, TimeUnit.Days) <= cfgNachholTage)
      Width: =176
      X: =Parent.Width - 196
      Y: =Parent.Height - 30
```

Einfügen: in `scrStart › galStartRundgaenge` die **erste Karte** und darin **`conRgKarte`** markieren → Strg+V.

### A2.2 – neues Steuerelement `conAuslassen`

**Wo hin:** in der Strukturansicht **`scrStart`** markieren → Strg+V.

```yaml
- conAuslassen:
    Control: GroupContainer@1.5.0
    Variant: ManualLayout
    Properties:
      Fill: =RGBA(0, 0, 0, 0.45)
      Height: =Parent.Height
      Visible: =varAuslassOffen
      Width: =Parent.Width
    Children:
    - btnAuslassenSperre:
        Control: Classic/Button@2.2.0
        Properties:
          BorderThickness: =0
          Fill: =RGBA(0, 0, 0, 0)
          Height: =Parent.Height
          HoverFill: =RGBA(0, 0, 0, 0)
          PressedFill: =RGBA(0, 0, 0, 0)
          Text: =""
          Width: =Parent.Width
    - conAuslassenKarte:
        Control: GroupContainer@1.5.0
        Variant: ManualLayout
        Properties:
          Fill: =clrKarte
          Height: =380
          RadiusBottomLeft: =16
          RadiusBottomRight: =16
          RadiusTopLeft: =16
          RadiusTopRight: =16
          Width: =Parent.Width - 96
          X: =48
          Y: =(Parent.Height - Self.Height) / 2
        Children:
        - lblAuslassenTitel:
            Control: Label@2.5.1
            Properties:
              Color: =clrPrimaer
              Font: =Font.'Segoe UI'
              FontWeight: =FontWeight.Semibold
              Height: =40
              Size: =19
              Text: ="Rundgang auslassen"
              Width: =Parent.Width - 40
              X: =20
              Y: =14
        - lblAuslassenText:
            Control: Label@2.5.1
            Properties:
              Color: =clrTextGrau
              Font: =Font.'Segoe UI'
              Height: =72
              Size: =14
              Text: ="„" & varAuslassName & "“ wird heute nicht gemacht. Bitte kurz begründen – der Grund steht später im Tagesbericht."
              VerticalAlign: =VerticalAlign.Top
              Width: =Parent.Width - 40
              X: =20
              Y: =58
        - txtAuslassGrund:
            Control: Classic/TextInput@2.3.2
            Properties:
              AccessibleLabel: ="Grund"
              BorderColor: =clrRahmen
              Color: =clrText
              Default: =""
              FocusedBorderColor: =clrPrimaer
              Font: =Font.'Segoe UI'
              Height: =120
              HintText: ="z. B. Raum verschlossen, Anlage außer Betrieb"
              HoverBorderColor: =clrPrimaer
              Mode: =TextMode.MultiLine
              RadiusBottomLeft: =8
              RadiusBottomRight: =8
              RadiusTopLeft: =8
              RadiusTopRight: =8
              Size: =15
              Width: =Parent.Width - 40
              X: =20
              Y: =136
        - btnAuslassenNein:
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
              OnSelect: =Set(varAuslassOffen, false)
              PressedColor: =clrPrimaer
              PressedFill: =clrPrimaerHell
              RadiusBottomLeft: =8
              RadiusBottomRight: =8
              RadiusTopLeft: =8
              RadiusTopRight: =8
              Size: =15
              Text: ="Abbrechen"
              Width: =180
              X: =20
              Y: =Parent.Height - 80
        - btnAuslassenJa:
            Control: Classic/Button@2.2.0
            Properties:
              BorderThickness: =0
              Color: =Color.White
              DisabledBorderColor: =clrGesperrtHell
              DisabledColor: =clrGesperrt
              DisabledFill: =clrGesperrtHell
              DisplayMode: =If(varIsLoading || Len(Trim(txtAuslassGrund.Text)) = 0, DisplayMode.Disabled, DisplayMode.Edit)
              Fill: =clrPrimaer
              Font: =Font.'Segoe UI'
              Height: =56
              HoverColor: =Color.White
              HoverFill: =ColorFade(clrPrimaer, -20%)
              OnSelect: |-
                =If(!varIsLoading && Now() >= varSperreBis && Len(Trim(txtAuslassGrund.Text)) > 0,
                    Set(varSperreBis, DateAdd(Now(), 2, TimeUnit.Seconds));
                    Set(varIsLoading, true);
                    Set(varPatchFehler, false);
                    Refresh(RG_Durchfuehrungen);
                    With({d: LookUp(RG_Durchfuehrungen, Title = "R" & varAuslassID & "-" & varTagText), g: Left(Trim(txtAuslassGrund.Text), 255)},
                        If(IsBlank(d.ID),
                            If(IsError(Patch(RG_Durchfuehrungen, Defaults(RG_Durchfuehrungen), {Title: "R" & varAuslassID & "-" & varTagText, RundgangID: varAuslassID, RundgangName: varAuslassName, TagText: varTagText, KW: ISOWeekNum(varTag), Wochentag: Weekday(varTag, StartOfWeek.Monday), Status: stAusgelassen, AusgelassenGrund: g, AnzahlKategorien: 0, KategorieListe: "[]", PrueferEmail: varPruefer.Email, PrueferName: varPruefer.Name, Geraetekonto: User().Email, StartZeit: Now(), TestDatensatz: varAuslassTest})), Set(varPatchFehler, true)),
                            d.Status = stInArbeit && !Coalesce(d.Fertig, false),
                            If(IsError(Patch(RG_Durchfuehrungen, d, {Status: stAusgelassen, AusgelassenGrund: g})), Set(varPatchFehler, true)),
                            Set(varPatchFehler, true)
                        )
                    );
                    Refresh(RG_Durchfuehrungen);
                    If(LookUp(RG_Durchfuehrungen, Title = "R" & varAuslassID & "-" & varTagText).Status <> stAusgelassen, Set(varPatchFehler, true));
                    Set(varIsLoading, false);
                    If(varPatchFehler,
                        Notify("Konnte nicht ausgelassen werden (schon abgeschlossen oder Verbindung). Bitte neu laden und erneut versuchen.", NotificationType.Error),
                        Set(varAuslassOffen, false);
                        Notify(varAuslassName & " wird heute ausgelassen.", NotificationType.Success)
                    );
                    Select(btnStartTagLaden)
                )
              PressedColor: =Color.White
              PressedFill: =ColorFade(clrPrimaer, -35%)
              RadiusBottomLeft: =8
              RadiusBottomRight: =8
              RadiusTopLeft: =8
              RadiusTopRight: =8
              Size: =15
              Text: ="Auslassen"
              Width: =220
              X: =Parent.Width - 240
              Y: =Parent.Height - 80
```

### A2.3 – neues Steuerelement `btnRuFertig`

**Wo hin:** in der Strukturansicht **`conRuFuss`** markieren → Strg+V.

```yaml
- btnRuFertig:
    Control: Classic/Button@2.2.0
    Properties:
      BorderThickness: =0
      Color: =Color.White
      DisabledBorderColor: =clrGesperrtHell
      DisabledColor: =clrGesperrt
      DisabledFill: =clrGesperrtHell
      DisplayMode: =If(varIsLoading || varDurch.Status <> stInArbeit || CountRows(colKatListe) = 0 || CountRows(colErledigt) < CountRows(colKatListe), DisplayMode.Disabled, DisplayMode.Edit)
      Fill: =clrErfolg
      Font: =Font.'Segoe UI'
      FontWeight: =FontWeight.Semibold
      Height: =64
      HoverColor: =Color.White
      HoverFill: =ColorFade(clrErfolg, -20%)
      OnSelect: |-
        =If(!varIsLoading && Now() >= varSperreBis && CountRows(colKatListe) > 0 && CountRows(colErledigt) >= CountRows(colKatListe),
            Set(varSperreBis, DateAdd(Now(), 2, TimeUnit.Seconds));
            If(Coalesce(varDurch.Fertig, false),
                Navigate(scrStart, ScreenTransition.None),
                Set(varIsLoading, true);
                Set(varPatchFehler, false);
                Refresh(RG_Durchfuehrungen);
                With({d: LookUp(RG_Durchfuehrungen, ID = varDurchID)},
                    If(IsBlank(d.ID) || d.Status <> stInArbeit,
                        Set(varPatchFehler, true),
                        If(IsError(Patch(RG_Durchfuehrungen, d, {Fertig: true})), Set(varPatchFehler, true))
                    )
                );
                Refresh(RG_Durchfuehrungen);
                Set(varDurch, LookUp(RG_Durchfuehrungen, ID = varDurchID));
                Set(varIsLoading, false);
                If(Coalesce(varDurch.Fertig, false),
                    Notify("Rundgang fertig. Weiter mit dem nächsten – unterschrieben wird am Ende des Tages.", NotificationType.Success);
                    Navigate(scrStart, ScreenTransition.None),
                    Notify("Konnte nicht als fertig markiert werden. Bitte erneut versuchen." & If(varPatchFehler, " (Verbindung prüfen.)", ""), NotificationType.Error)
                )
            )
        )
      PressedColor: =Color.White
      PressedFill: =ColorFade(clrErfolg, -35%)
      RadiusBottomLeft: =8
      RadiusBottomRight: =8
      RadiusTopLeft: =8
      RadiusTopRight: =8
      Size: =17
      Text: =If(Coalesce(varDurch.Fertig, false), "✓ Fertig · zurück zur Tagesliste", CountRows(colErledigt) < CountRows(colKatListe), "Rundgang fertig (noch " & (CountRows(colKatListe) - CountRows(colErledigt)) & " offen)", "Rundgang fertig ✓ · zur Tagesliste")
      Width: =(Parent.Width - 60) * 0.62
      X: =24
      Y: =20
```

### A3 – geänderte Properties

### A3.1 · `App.Formulas`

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
clrGesperrt = ColorValue("#9AA0A6");;
clrGesperrtHell = ColorValue("#EEF0F3");;
clrWarnung = ColorValue("#9A5B00");;
stInArbeit = "InArbeit";;
stAbschluss = "Abschluss";;
stAbgeschlossen = "Abgeschlossen";;
stAusgelassen = "Ausgelassen";;
cfgNachholTage = Max(
    0;
    Coalesce(
        Value(
            LookUp(
                RG_Konfiguration;
                Title = "NachholTage"
            ).Wert
        );
        0
    )
);;
cfgTestmodus = Coalesce(
    LookUp(
        RG_Konfiguration;
        Title = "Testmodus"
    ).Wert;
    "Ja"
) <> "Nein";;
cfgTestadresse = Coalesce(
    LookUp(
        RG_Konfiguration;
        Title = "Testadresse"
    ).Wert;
    ""
);;
cfgEmpfaenger = Coalesce(
    LookUp(
        RG_Konfiguration;
        Title = "Empfaenger"
    ).Wert;
    ""
);;
fnTagAnzeige(d: Date): Text = Text(
    d;
    "dddd, dd.mm.yyyy";
    "de-DE"
) & " · KW " & ISOWeekNum(d);;
fnTagLabel(d: Date; heute: Date): Text = Switch(
    DateDiff(
        d;
        heute;
        TimeUnit.Days
    );
    0;
    "Heute – ";
    1;
    "Gestern – ";
    ""
) & fnTagAnzeige(d);;
fnPlanPasst(start: DateTime; bis: DateTime; wt: Number; zyklus: Number; d: Date): Boolean = With(
    {
        t: DateDiff(
            DateAdd(start; 1 - Weekday(start; StartOfWeek.Monday); TimeUnit.Days);
            d;
            TimeUnit.Days
        );
        t0: DateDiff(
            start;
            d;
            TimeUnit.Days
        )
    };
    !IsBlank(start) && Weekday(
        d;
        StartOfWeek.Monday
    ) = wt && t0 >= 0 && (IsBlank(bis) || DateDiff(
        d;
        bis;
        TimeUnit.Days
    ) >= 0) && Mod(
        RoundDown(
            t / 7;
            0
        );
        Max(
            1;
            zyklus
        )
    ) = 0
);;
fnZahlBewertung(z: Number; mi: Number; ma: Number; gmodus: Text): Text = If(
    fnAusserhalb(z; mi; ma);
    Switch(If(gmodus = "Sperren" && !fnSperreGilt(mi; ma); "Mangel"; gmodus); "Warnen"; "IO"; "Sperren"; ""; "NIO");
    "IO"
);;
fnGrenzmodus(g: Text): Text = If(g = "Warnen" || g = "Sperren"; g; "Mangel");;
fnSperreGilt(mi: Number; ma: Number): Boolean = IsBlank(mi) || IsBlank(ma) || mi <= ma;;
fnHtml(t: Text): Text = Substitute(Substitute(Substitute(Substitute(Substitute(t; "&"; "&amp;"); "<"; "&lt;"); ">"; "&gt;"); """"; "&quot;"); "'"; "&#39;");;
cfgAdmins = Coalesce(LookUp(RG_Konfiguration; Title = "Admins").Wert; "");;
fnLinkAnzahl(t: Text): Number = CountRows(Filter(Split(Coalesce(t; ""); " | ") As s; Trim(s.Value) <> ""));;
fnFotoModus(f: Text; alt: Boolean): Text = If(f = "Aus" || f = "Optional" || f = "Pflicht"; f; f = "Bei Mangel Pflicht"; "BeiMangel"; alt; "Optional"; "Aus");;
fnFotoNeuErlaubt(bew: Text; foto: Text): Boolean = bew = "NIO" || foto = "Optional" || foto = "Pflicht";;
fnBeantwortet(bew: Text; wt: Text; wz: Number): Boolean = bew <> "" || Trim(wt) <> "" || !IsBlank(wz);;
fnAusserhalb(z: Number; mi: Number; ma: Number): Boolean = !IsBlank(z) && ((!IsBlank(mi) && z < mi) || (!IsBlank(ma) && z > ma));;
fnKommentarNoetig(typ: Text; bew: Text; wt: Text; wz: Number; kpfl: Boolean; gmodus: Text; mi: Number; ma: Number): Boolean = bew = "NIO" || (typ = "ZAHL" && wt = "nicht messbar") || (kpfl && fnBeantwortet(bew; wt; wz)) || (typ = "ZAHL" && gmodus = "Warnen" && fnAusserhalb(wz; mi; ma));;
fnFehltGrund(typ: Text; pflicht: Boolean; bew: Text; wt: Text; wz: Number; kom: Text; foto: Text; fanz: Number; kpfl: Boolean; gmodus: Text; mi: Number; ma: Number; kritoffen: Boolean): Text = If(
    pflicht && ((typ = "IONIO" && bew = "") || (typ = "AUSWAHL" && wt = "") || (typ = "ZAHL" && IsBlank(wz) && wt = "") || (typ = "TEXT" && Trim(wt) = "") || (typ = "MEHRFACH" && Trim(wt) = "") || ((typ = "DATUM" || typ = "DATUMZEIT") && wt = "")); "Wert";
    typ = "DATUMZEIT" && wt <> "" && (Len(wt) < 16 || "-" in wt); "Uhrzeit";
    typ = "ZAHL" && gmodus = "Sperren" && fnSperreGilt(mi; ma) && fnAusserhalb(wz; mi; ma); "Bereich";
    fnKommentarNoetig(typ; bew; wt; wz; kpfl; gmodus; mi; ma) && Trim(kom) = ""; "Kommentar";
    ((foto = "Pflicht" && (pflicht || bew <> "" || Trim(wt) <> "" || !IsBlank(wz))) || (foto = "BeiMangel" && bew = "NIO")) && fanz < 1; "Foto";
    kritoffen && bew = "NIO"; "Kritisch";
    ""
);;
fnBedNorm(w: Text): Text = Lower(Substitute(Substitute(Trim(Coalesce(w; "")); "."; ""); " "; ""));;
fnBedGueltig(w: Text; typ: Text; auswahl: Text): Boolean = With({n: fnBedNorm(w)}; n = "*" || ((typ = "IONIO" || typ = "ZAHL") && (n = "io" || n = "nio")) || ((typ = "AUSWAHL" || typ = "MEHRFACH") && CountRows(Filter(Split(auswahl; ";") As s; fnBedNorm(s.Value) = n)) > 0));;
fnBedPasst(w: Text; bew: Text; wt: Text; wz: Number): Boolean = With({n: fnBedNorm(w)}; If(n = "*"; fnBeantwortet(bew; wt; wz); n = fnBedNorm(bew) || n = fnBedNorm(wt) || CountRows(Filter(Split(wt; ";") As s; fnBedNorm(s.Value) = n)) > 0));;
fnSichtbar(bid: Number; w: Text; gef: Boolean; bBid: Number; bInaktiv: Boolean; bTyp: Text; bAuswahl: Text; bBew: Text; bWt: Text; bWz: Number): Boolean = bid = 0 || Trim(w) = "" || !gef || bInaktiv || bBid <> 0 || !fnBedGueltig(w; bTyp; bAuswahl) || fnBedPasst(w; bBew; bWt; bWz);;
fnDatumText(d: Date; h: Text; m: Text; mitZeit: Boolean): Text = If(IsBlank(d); ""; Text(d; "dd.mm.yyyy") & If(mitZeit && (h <> "" || m <> ""); " " & If(h = ""; "--"; h) & ":" & If(m = ""; "--"; m); ""));;
fnAbweichung(z: Number; l: Number; mx: Number; proz: Boolean; steig: Boolean): Boolean = !IsBlank(z) && !IsBlank(l) && ((steig && z < l) || (!IsBlank(mx) && Round(Abs(z - l); 6) > Round(If(proz; Abs(l) * mx / 100; mx); 6)));;
fnVergleich(z: Number; w: Number; tol: Number): Boolean = !IsBlank(z) && !IsBlank(w) && Round(Abs(z - w); 6) > Round(Coalesce(tol; 0); 6);;
fnFehlt(typ: Text; pflicht: Boolean; bew: Text; wt: Text; wz: Number; kom: Text; foto: Text; fanz: Number; kpfl: Boolean; gmodus: Text; mi: Number; ma: Number; kritoffen: Boolean): Boolean = fnFehltGrund(typ; pflicht; bew; wt; wz; kom; foto; fanz; kpfl; gmodus; mi; ma; kritoffen) <> "";;
fnDateiname(t: Text): Text = Trim(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(t; "\"; "-"); "/"; "-"); ":"; "-"); "*"; ""); "?"; ""); """"; ""); "<"; ""); ">"; ""); "|"; "-"); "#"; ""); "%"; ""); "'"; ""));;
fnArchivOrdner(tag: Text; test: Boolean): Text = If(test; "TEST/"; "") & Left(tag; 4) & "/" & Mid(tag; 6; 2);;fnSpUrl(bib: Text; pfad: Text): Text = "https://technoformgroup.sharepoint.com/sites/IMSKonzept/" & bib & "/" & Substitute(pfad; " "; "%20");;
```

```diff
+stAusgelassen = "Ausgelassen";;
```

**Kurz erklärt:** Neuer Status-Wert `stAusgelassen = "Ausgelassen"` für ausgelassene Rundgänge.

**Nachprüfen:** endet auf `p.sharepoint.com/sites/IMSKonzept/" & bib & "/" & Substitute(pfad; " "; "%20");;`

### A3.2 · `App.OnStart`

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
Set(varUnterschriftOffen; false);;
Set(varUnterschriftDa; false);;
Set(varUnterschriftBild; "");;
Set(varUnterschriftUrl; "")
```

```diff
+Set(varAuslassOffen; false);;
+Set(varAuslassID; 0);;
+Set(varAuslassName; "");;
+Set(varAuslassTest; false);;
```

**Kurz erklärt:** Startwerte für das Fenster „Rundgang auslassen“.

**Nachprüfen:** endet auf `Set(varUnterschriftUrl; "")`

### A3.3 · `galStartRundgaenge.Items`

**Pfad:** `scrStart › galStartRundgaenge` → Items

```
Sort(
    AddColumns(
        AddColumns(
            Filter(colRundgaenge As r; CountRows(Filter(colPlan As p; p.RundgangID = r.ID && fnPlanPasst(p.StartMontag; p.GueltigBis; p.Wochentag; p.ZyklusWochen; varTag))) > 0 || !IsBlank(LookUp(colDurchTag As d2; d2.RundgangID = r.ID)));
            Durch; LookUp(colDurchTag As d; d.RundgangID = ID)
        );
        Erledigt; If(IsBlank(Durch); 0; CountRows(Filter(colErgTag As e; e.DurchfuehrungID = Durch.ID)));
        Gesamt; If(IsBlank(Durch); 0; Durch.AnzahlKategorien);
        Zustand; If(IsBlank(Durch); "offen"; Durch.Status = stAbgeschlossen; "abgeschlossen"; Durch.Status = stAusgelassen; "ausgelassen"; Coalesce(Durch.Fertig; false); "fertig"; "inarbeit")
    );
    RgReihenfolge
)
```

```diff
-        Zustand; If(IsBlank(Durch); "offen"; Durch.Status = stAbgeschlossen; "abgeschlossen"; "inarbeit")
+        Zustand; If(IsBlank(Durch); "offen"; Durch.Status = stAbgeschlossen; "abgeschlossen"; Durch.Status = stAusgelassen; "ausgelassen"; Coalesce(Durch.Fertig; false); "fertig"; "inarbeit")
```

**Kurz erklärt:** Neue Zustände je Karte: „fertig“ (Spalte `Fertig`) und „ausgelassen“ (Status `Ausgelassen`).

**Nachprüfen:** endet auf `)`

### A3.4 · `lblStartListeTitel.Text`

**Pfad:** `scrStart › lblStartListeTitel` → Text

```
If(varTag = varHeute; "Rundgänge heute"; "Rundgänge am " & Text(varTag; "dd.mm.yyyy")) & If(IsEmpty(galStartRundgaenge.AllItems); ""; " – " & CountRows(Filter(galStartRundgaenge.AllItems; Zustand = "fertig" || Zustand = "abgeschlossen" || Zustand = "ausgelassen")) & " von " & CountRows(galStartRundgaenge.AllItems) & " fertig")
```

```diff
-"Geplante Rundgänge"
+ If(varTag = varHeute; "Rundgänge heute"; "Rundgänge am " & Text(varTag; "dd.mm.yyyy")) & If(IsEmpty(galStartRundgaenge.AllItems); ""; " – " & CountRows(Filter(galStartRundgaenge.Al …
```

**Kurz erklärt:** Überschrift mit Tagesfortschritt: „Rundgänge heute – 2 von 5 fertig“ (fertig, abgeschlossen und ausgelassen zählen).

**Nachprüfen:** endet auf ` "ausgelassen")) & " von " & CountRows(galStartRundgaenge.AllItems) & " fertig")`

### A3.5 · `lblRgStatus.Text`

**Pfad:** `scrStart › galStartRundgaenge › conRgKarte › lblRgStatus` → Text

```
Switch(ThisItem.Zustand;
    "offen"; "Noch nicht begonnen";
    "inarbeit"; "In Arbeit · " & ThisItem.Erledigt & " von " & ThisItem.Gesamt & " Kategorien";
    "fertig"; "Fertig ✓ · Unterschrift am Tagesende";
    "ausgelassen"; "Ausgelassen: " & Coalesce(ThisItem.Durch.AusgelassenGrund; "");
    "Abgeschlossen · " & Coalesce(ThisItem.Durch.AnzahlNIO; 0) & " n.i.O.")
```

```diff
+    "fertig"; "Fertig ✓ · Unterschrift am Tagesende";
+    "ausgelassen"; "Ausgelassen: " & Coalesce(ThisItem.Durch.AusgelassenGrund; "");
```

**Kurz erklärt:** Kartentext für „fertig“ und „ausgelassen“ (mit Grund).

**Nachprüfen:** endet auf `"Abgeschlossen · " & Coalesce(ThisItem.Durch.AnzahlNIO; 0) & " n.i.O.")`

### A3.6 · `lblRgStatus.Color`

**Pfad:** `scrStart › galStartRundgaenge › conRgKarte › lblRgStatus` → Color

```
Switch(ThisItem.Zustand; "abgeschlossen"; clrErfolg; "fertig"; clrErfolg; "ausgelassen"; clrWarnung; clrTextGrau)
```

```diff
-If(ThisItem.Zustand = "abgeschlossen"; clrErfolg; clrTextGrau)
+Switch(ThisItem.Zustand; "abgeschlossen"; clrErfolg; "fertig"; clrErfolg; "ausgelassen"; clrWarnung; clrTextGrau)
```

**Kurz erklärt:** Grün für fertig/abgeschlossen, orange für ausgelassen.

**Nachprüfen:** endet auf `lossen"; clrErfolg; "fertig"; clrErfolg; "ausgelassen"; clrWarnung; clrTextGrau)`

### A3.7 · `btnRgAktion.Text`

**Pfad:** `scrStart › galStartRundgaenge › conRgKarte › btnRgAktion` → Text

```
Switch(ThisItem.Zustand; "offen"; "Starten"; "inarbeit"; "Fortsetzen"; "fertig"; "Ansehen / ändern"; "Ansehen")
```

```diff
-Switch(ThisItem.Zustand; "offen"; "Starten"; "inarbeit"; "Fortsetzen"; "Ansehen")
+Switch(ThisItem.Zustand; "offen"; "Starten"; "inarbeit"; "Fortsetzen"; "fertig"; "Ansehen / ändern"; "Ansehen")
```

**Kurz erklärt:** Bei fertigen Rundgängen „Ansehen / ändern“ (bis zum Tagesabschluss änderbar).

**Nachprüfen:** endet auf `"; "Starten"; "inarbeit"; "Fortsetzen"; "fertig"; "Ansehen / ändern"; "Ansehen")`

### A3.8 · `btnRgAktion.Fill`

**Pfad:** `scrStart › galStartRundgaenge › conRgKarte › btnRgAktion` → Fill

```
If(ThisItem.Zustand = "abgeschlossen" || ThisItem.Zustand = "fertig"; clrKarte; clrPrimaer)
```

```diff
-If(ThisItem.Zustand = "abgeschlossen"; clrKarte; clrPrimaer)
+If(ThisItem.Zustand = "abgeschlossen" || ThisItem.Zustand = "fertig"; clrKarte; clrPrimaer)
```

**Kurz erklärt:** Fertige Rundgänge mit hellem Knopf wie abgeschlossene.

**Nachprüfen:** endet auf `.Zustand = "abgeschlossen" || ThisItem.Zustand = "fertig"; clrKarte; clrPrimaer)`

### A3.9 · `btnRgAktion.Color`

**Pfad:** `scrStart › galStartRundgaenge › conRgKarte › btnRgAktion` → Color

```
If(ThisItem.Zustand = "abgeschlossen" || ThisItem.Zustand = "fertig"; clrPrimaer; Color.White)
```

```diff
-If(ThisItem.Zustand = "abgeschlossen"; clrPrimaer; Color.White)
+If(ThisItem.Zustand = "abgeschlossen" || ThisItem.Zustand = "fertig"; clrPrimaer; Color.White)
```

**Kurz erklärt:** Passend zur Füllung.

**Nachprüfen:** endet auf `stand = "abgeschlossen" || ThisItem.Zustand = "fertig"; clrPrimaer; Color.White)`

### A3.10 · `btnRgAktion.Visible`

**Pfad:** `scrStart › galStartRundgaenge › conRgKarte › btnRgAktion` → Visible

```
ThisItem.Zustand <> "ausgelassen"
```

```diff
-true
+ThisItem.Zustand <> "ausgelassen"
```

**Kurz erklärt:** Bei ausgelassenen Rundgängen kein Start-Knopf (stattdessen „↩ Doch machen“).

**Nachprüfen:** endet auf `ThisItem.Zustand <> "ausgelassen"`

### A3.11 · `galStartRundgaenge.TemplateSize`

**Pfad:** `scrStart › galStartRundgaenge` → TemplateSize

```
152
```

```diff
-136
+152
```

**Kurz erklärt:** Karten 16 px höher, damit „Auslassen …“ mit Abstand unter dem Hauptknopf liegt (kein Fehltippen).

**Nachprüfen:** endet auf `152`

### A3.12 · `btnRuAbschluss.X`

**Pfad:** `scrRundgang › conRuFuss › btnRuAbschluss` → X

```
36 + (Parent.Width - 60) * 0,62
```

```diff
-24
+36 + (Parent.Width - 60) * 0,62
```

**Kurz erklärt:** Rechts neben dem neuen Knopf „Rundgang fertig“.

**Nachprüfen:** endet auf `36 + (Parent.Width - 60) * 0,62`

### A3.13 · `btnRuAbschluss.Width`

**Pfad:** `scrRundgang › conRuFuss › btnRuAbschluss` → Width

```
(Parent.Width - 60) * 0,38
```

```diff
-Parent.Width - 48
+(Parent.Width - 60) * 0,38
```

**Kurz erklärt:** 38 % der Breite.

**Nachprüfen:** endet auf `(Parent.Width - 60) * 0,38`

### A3.14 · `btnRuAbschluss.Size`

**Pfad:** `scrRundgang › conRuFuss › btnRuAbschluss` → Size

```
14
```

```diff
-18
+14
```

**Kurz erklärt:** Kleinere Schrift (Nebenweg).

**Nachprüfen:** endet auf `14`

### A3.15 · `btnRuAbschluss.Text`

**Pfad:** `scrRundgang › conRuFuss › btnRuAbschluss` → Text

```
If(varAbschlussFrage; "Wirklich? Nochmal tippen";
    CountRows(colErledigt) < CountRows(colKatListe); "Einzeln abschließen (noch " & (CountRows(colKatListe) - CountRows(colErledigt)) & " offen)";
    "Einzeln abschließen")
```

```diff
-If(varAbschlussFrage; "Wirklich abschließen? Zum Bestätigen erneut tippen";
-    CountRows(colErledigt) < CountRows(colKatListe); "Rundgang abschließen (noch " & (CountRows(colKatListe) - CountRows(colErledigt)) & " offen)";
-    "Rundgang abschließen")
+If(varAbschlussFrage; "Wirklich? Nochmal tippen";
+    CountRows(colErledigt) < CountRows(colKatListe); "Einzeln abschließen (noch " & (CountRows(colKatListe) - CountRows(colErledigt)) & " offen)";
+    "Einzeln abschließen")
```

**Kurz erklärt:** Heißt jetzt „Einzeln abschließen“ – der bisherige Weg bleibt bis Paket B (Tag abschließen) erhalten.

**Nachprüfen:** endet auf `"Einzeln abschließen")`

### A3.16 · `btnRuAbschluss.Fill`

**Pfad:** `scrRundgang › conRuFuss › btnRuAbschluss` → Fill

```
If(varAbschlussFrage; clrFehler; clrPrimaer)
```

```diff
-If(varAbschlussFrage; clrFehler; clrErfolg)
+If(varAbschlussFrage; clrFehler; clrPrimaer)
```

**Kurz erklärt:** Blau statt Grün, damit „Rundgang fertig“ (grün) der Hauptweg ist.

**Nachprüfen:** endet auf `If(varAbschlussFrage; clrFehler; clrPrimaer)`

## Test

| # | Schritt | erwartet |
|---|---|---|
| T1 | Startseite (Testmodus, Testrundgang) | „Rundgänge heute – 0 von n fertig“ |
| T2 | Testrundgang starten, alle Kategorien speichern | unten grün „Rundgang fertig ✓ · zur Tagesliste“, daneben blau „Einzeln abschließen“ |
| T3 | „Rundgang fertig“ | Meldung, Startseite: Karte „Fertig ✓ · Unterschrift am Tagesende“, Überschrift „1 von n fertig“; in SharePoint `Fertig = Ja`, Status weiter `InArbeit`, keine Mängel angelegt |
| T4 | Fertige Karte → „Ansehen / ändern“ → eine Kategorie ändern und speichern | geht; Karte bleibt „Fertig ✓“ |
| T5 | Anderer Rundgang → „Auslassen …“ ohne Text | „Auslassen“ gesperrt |
| T6 | Grund eintragen → „Auslassen“ | Karte „Ausgelassen: Grund“, kein Start-Knopf, Zähler +1; in SharePoint Zeile mit Status `Ausgelassen` |
| T7 | „↩ Doch machen“ | Karte wieder „Noch nicht begonnen“ (Zeile gelöscht) bzw. „In Arbeit“ (wenn schon begonnen) |
| T8 | Begonnenen Rundgang auslassen und zurücknehmen | gespeicherte Kategorien sind noch da |
| T9 | „Einzeln abschließen“ an einem Testrundgang | wie bisher (Unterschrift, Mängel, PDF) |
| T11 | **Mit dem Gerätekonto:** begonnenen und nie begonnenen Rundgang auslassen, dann „↩ Doch machen“ | nie begonnen: Zeile wird gelöscht – meldet die App „Konnte nicht zurückgenommen werden“, fehlt dem Konto das Löschrecht → dem Analyse-Chat melden (Ausweichweg ohne Löschen) |
| T12 | Archiv (Startseite › 🗂) mit „offene“ an | ausgelassene Läufe erscheinen; Öffnen zeigt keine Kategorien (bekannt, wird mit Paket B bereinigt) |
| T10 | Vortag im Tages-Auswahlfeld | Überschrift „Rundgänge am TT.MM.JJJJ – …“; Auslassen nur innerhalb der Nachholtage |

## Rückweg

1. `conAuslassen`, `btnRgAuslassen`, `btnRuFertig` löschen. 2. Vorher-Fassungen aus dem Anhang einsetzen. Die neuen Spalten dürfen bleiben; Zeilen mit Status `Ausgelassen` vorher auf `InArbeit` setzen oder löschen.

## Anhang – Vorher-Fassungen

**Rundgang DEV `App.Formulas` vorher**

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
clrGesperrt = ColorValue("#9AA0A6");;
clrGesperrtHell = ColorValue("#EEF0F3");;
clrWarnung = ColorValue("#9A5B00");;
stInArbeit = "InArbeit";;
stAbschluss = "Abschluss";;
stAbgeschlossen = "Abgeschlossen";;
cfgNachholTage = Max(
    0;
    Coalesce(
        Value(
            LookUp(
                RG_Konfiguration;
                Title = "NachholTage"
            ).Wert
        );
        0
    )
);;
cfgTestmodus = Coalesce(
    LookUp(
        RG_Konfiguration;
        Title = "Testmodus"
    ).Wert;
    "Ja"
) <> "Nein";;
cfgTestadresse = Coalesce(
    LookUp(
        RG_Konfiguration;
        Title = "Testadresse"
    ).Wert;
    ""
);;
cfgEmpfaenger = Coalesce(
    LookUp(
        RG_Konfiguration;
        Title = "Empfaenger"
    ).Wert;
    ""
);;
fnTagAnzeige(d: Date): Text = Text(
    d;
    "dddd, dd.mm.yyyy";
    "de-DE"
) & " · KW " & ISOWeekNum(d);;
fnTagLabel(d: Date; heute: Date): Text = Switch(
    DateDiff(
        d;
        heute;
        TimeUnit.Days
    );
    0;
    "Heute – ";
    1;
    "Gestern – ";
    ""
) & fnTagAnzeige(d);;
fnPlanPasst(start: DateTime; bis: DateTime; wt: Number; zyklus: Number; d: Date): Boolean = With(
    {
        t: DateDiff(
            DateAdd(start; 1 - Weekday(start; StartOfWeek.Monday); TimeUnit.Days);
            d;
            TimeUnit.Days
        );
        t0: DateDiff(
            start;
            d;
            TimeUnit.Days
        )
    };
    !IsBlank(start) && Weekday(
        d;
        StartOfWeek.Monday
    ) = wt && t0 >= 0 && (IsBlank(bis) || DateDiff(
        d;
        bis;
        TimeUnit.Days
    ) >= 0) && Mod(
        RoundDown(
            t / 7;
            0
        );
        Max(
            1;
            zyklus
        )
    ) = 0
);;
fnZahlBewertung(z: Number; mi: Number; ma: Number; gmodus: Text): Text = If(
    fnAusserhalb(z; mi; ma);
    Switch(If(gmodus = "Sperren" && !fnSperreGilt(mi; ma); "Mangel"; gmodus); "Warnen"; "IO"; "Sperren"; ""; "NIO");
    "IO"
);;
fnGrenzmodus(g: Text): Text = If(g = "Warnen" || g = "Sperren"; g; "Mangel");;
fnSperreGilt(mi: Number; ma: Number): Boolean = IsBlank(mi) || IsBlank(ma) || mi <= ma;;
fnHtml(t: Text): Text = Substitute(Substitute(Substitute(Substitute(Substitute(t; "&"; "&amp;"); "<"; "&lt;"); ">"; "&gt;"); """"; "&quot;"); "'"; "&#39;");;
cfgAdmins = Coalesce(LookUp(RG_Konfiguration; Title = "Admins").Wert; "");;
fnLinkAnzahl(t: Text): Number = CountRows(Filter(Split(Coalesce(t; ""); " | ") As s; Trim(s.Value) <> ""));;
fnFotoModus(f: Text; alt: Boolean): Text = If(f = "Aus" || f = "Optional" || f = "Pflicht"; f; f = "Bei Mangel Pflicht"; "BeiMangel"; alt; "Optional"; "Aus");;
fnFotoNeuErlaubt(bew: Text; foto: Text): Boolean = bew = "NIO" || foto = "Optional" || foto = "Pflicht";;
fnBeantwortet(bew: Text; wt: Text; wz: Number): Boolean = bew <> "" || Trim(wt) <> "" || !IsBlank(wz);;
fnAusserhalb(z: Number; mi: Number; ma: Number): Boolean = !IsBlank(z) && ((!IsBlank(mi) && z < mi) || (!IsBlank(ma) && z > ma));;
fnKommentarNoetig(typ: Text; bew: Text; wt: Text; wz: Number; kpfl: Boolean; gmodus: Text; mi: Number; ma: Number): Boolean = bew = "NIO" || (typ = "ZAHL" && wt = "nicht messbar") || (kpfl && fnBeantwortet(bew; wt; wz)) || (typ = "ZAHL" && gmodus = "Warnen" && fnAusserhalb(wz; mi; ma));;
fnFehltGrund(typ: Text; pflicht: Boolean; bew: Text; wt: Text; wz: Number; kom: Text; foto: Text; fanz: Number; kpfl: Boolean; gmodus: Text; mi: Number; ma: Number; kritoffen: Boolean): Text = If(
    pflicht && ((typ = "IONIO" && bew = "") || (typ = "AUSWAHL" && wt = "") || (typ = "ZAHL" && IsBlank(wz) && wt = "") || (typ = "TEXT" && Trim(wt) = "") || (typ = "MEHRFACH" && Trim(wt) = "") || ((typ = "DATUM" || typ = "DATUMZEIT") && wt = "")); "Wert";
    typ = "DATUMZEIT" && wt <> "" && (Len(wt) < 16 || "-" in wt); "Uhrzeit";
    typ = "ZAHL" && gmodus = "Sperren" && fnSperreGilt(mi; ma) && fnAusserhalb(wz; mi; ma); "Bereich";
    fnKommentarNoetig(typ; bew; wt; wz; kpfl; gmodus; mi; ma) && Trim(kom) = ""; "Kommentar";
    ((foto = "Pflicht" && (pflicht || bew <> "" || Trim(wt) <> "" || !IsBlank(wz))) || (foto = "BeiMangel" && bew = "NIO")) && fanz < 1; "Foto";
    kritoffen && bew = "NIO"; "Kritisch";
    ""
);;
fnBedNorm(w: Text): Text = Lower(Substitute(Substitute(Trim(Coalesce(w; "")); "."; ""); " "; ""));;
fnBedGueltig(w: Text; typ: Text; auswahl: Text): Boolean = With({n: fnBedNorm(w)}; n = "*" || ((typ = "IONIO" || typ = "ZAHL") && (n = "io" || n = "nio")) || ((typ = "AUSWAHL" || typ = "MEHRFACH") && CountRows(Filter(Split(auswahl; ";") As s; fnBedNorm(s.Value) = n)) > 0));;
fnBedPasst(w: Text; bew: Text; wt: Text; wz: Number): Boolean = With({n: fnBedNorm(w)}; If(n = "*"; fnBeantwortet(bew; wt; wz); n = fnBedNorm(bew) || n = fnBedNorm(wt) || CountRows(Filter(Split(wt; ";") As s; fnBedNorm(s.Value) = n)) > 0));;
fnSichtbar(bid: Number; w: Text; gef: Boolean; bBid: Number; bInaktiv: Boolean; bTyp: Text; bAuswahl: Text; bBew: Text; bWt: Text; bWz: Number): Boolean = bid = 0 || Trim(w) = "" || !gef || bInaktiv || bBid <> 0 || !fnBedGueltig(w; bTyp; bAuswahl) || fnBedPasst(w; bBew; bWt; bWz);;
fnDatumText(d: Date; h: Text; m: Text; mitZeit: Boolean): Text = If(IsBlank(d); ""; Text(d; "dd.mm.yyyy") & If(mitZeit && (h <> "" || m <> ""); " " & If(h = ""; "--"; h) & ":" & If(m = ""; "--"; m); ""));;
fnAbweichung(z: Number; l: Number; mx: Number; proz: Boolean; steig: Boolean): Boolean = !IsBlank(z) && !IsBlank(l) && ((steig && z < l) || (!IsBlank(mx) && Round(Abs(z - l); 6) > Round(If(proz; Abs(l) * mx / 100; mx); 6)));;
fnVergleich(z: Number; w: Number; tol: Number): Boolean = !IsBlank(z) && !IsBlank(w) && Round(Abs(z - w); 6) > Round(Coalesce(tol; 0); 6);;
fnFehlt(typ: Text; pflicht: Boolean; bew: Text; wt: Text; wz: Number; kom: Text; foto: Text; fanz: Number; kpfl: Boolean; gmodus: Text; mi: Number; ma: Number; kritoffen: Boolean): Boolean = fnFehltGrund(typ; pflicht; bew; wt; wz; kom; foto; fanz; kpfl; gmodus; mi; ma; kritoffen) <> "";;
fnDateiname(t: Text): Text = Trim(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(Substitute(t; "\"; "-"); "/"; "-"); ":"; "-"); "*"; ""); "?"; ""); """"; ""); "<"; ""); ">"; ""); "|"; "-"); "#"; ""); "%"; ""); "'"; ""));;
fnArchivOrdner(tag: Text; test: Boolean): Text = If(test; "TEST/"; "") & Left(tag; 4) & "/" & Mid(tag; 6; 2);;fnSpUrl(bib: Text; pfad: Text): Text = "https://technoformgroup.sharepoint.com/sites/IMSKonzept/" & bib & "/" & Substitute(pfad; " "; "%20");;
```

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
Set(varUnterschriftOffen; false);;
Set(varUnterschriftDa; false);;
Set(varUnterschriftBild; "");;
Set(varUnterschriftUrl; "")
```

**Rundgang DEV `galStartRundgaenge.Items` vorher**

```
Sort(
    AddColumns(
        AddColumns(
            Filter(colRundgaenge As r; CountRows(Filter(colPlan As p; p.RundgangID = r.ID && fnPlanPasst(p.StartMontag; p.GueltigBis; p.Wochentag; p.ZyklusWochen; varTag))) > 0 || !IsBlank(LookUp(colDurchTag As d2; d2.RundgangID = r.ID)));
            Durch; LookUp(colDurchTag As d; d.RundgangID = ID)
        );
        Erledigt; If(IsBlank(Durch); 0; CountRows(Filter(colErgTag As e; e.DurchfuehrungID = Durch.ID)));
        Gesamt; If(IsBlank(Durch); 0; Durch.AnzahlKategorien);
        Zustand; If(IsBlank(Durch); "offen"; Durch.Status = stAbgeschlossen; "abgeschlossen"; "inarbeit")
    );
    RgReihenfolge
)
```

**Rundgang DEV `lblStartListeTitel.Text` vorher**

```
"Geplante Rundgänge"
```

**Rundgang DEV `lblRgStatus.Text` vorher**

```
Switch(ThisItem.Zustand;
    "offen"; "Noch nicht begonnen";
    "inarbeit"; "In Arbeit · " & ThisItem.Erledigt & " von " & ThisItem.Gesamt & " Kategorien";
    "Abgeschlossen · " & Coalesce(ThisItem.Durch.AnzahlNIO; 0) & " n.i.O.")
```

**Rundgang DEV `lblRgStatus.Color` vorher**

```
If(ThisItem.Zustand = "abgeschlossen"; clrErfolg; clrTextGrau)
```

**Rundgang DEV `btnRgAktion.Text` vorher**

```
Switch(ThisItem.Zustand; "offen"; "Starten"; "inarbeit"; "Fortsetzen"; "Ansehen")
```

**Rundgang DEV `btnRgAktion.Fill` vorher**

```
If(ThisItem.Zustand = "abgeschlossen"; clrKarte; clrPrimaer)
```

**Rundgang DEV `btnRgAktion.Color` vorher**

```
If(ThisItem.Zustand = "abgeschlossen"; clrPrimaer; Color.White)
```

**Rundgang DEV `btnRgAktion.Visible` vorher**

```
true
```

**Rundgang DEV `galStartRundgaenge.TemplateSize` vorher**

```
136
```

**Rundgang DEV `btnRuAbschluss.X` vorher**

```
24
```

**Rundgang DEV `btnRuAbschluss.Width` vorher**

```
Parent.Width - 48
```

**Rundgang DEV `btnRuAbschluss.Size` vorher**

```
18
```

**Rundgang DEV `btnRuAbschluss.Text` vorher**

```
If(varAbschlussFrage; "Wirklich abschließen? Zum Bestätigen erneut tippen";
    CountRows(colErledigt) < CountRows(colKatListe); "Rundgang abschließen (noch " & (CountRows(colKatListe) - CountRows(colErledigt)) & " offen)";
    "Rundgang abschließen")
```

**Rundgang DEV `btnRuAbschluss.Fill` vorher**

```
If(varAbschlussFrage; clrFehler; clrErfolg)
```

