# Paket 28 – Prüferauswahl wieder einführen (Gerätekonto, „Wer prüft?“ beim Start)

Stand 30.11.2026. Erzeugt mit `werkzeuge/baukasten.py` (paket28), `werkzeuge/builder.py`, `werkzeuge/doc_paket28.py`. Vorher = **Export 30.11.** (Rundgang DEV 07:37 = Stand nach Paket 26, zeichengleich geprüft; Builder 07:41 = Stand nach Paket 27, Abweichungen siehe Teil 0). Antworten von Josias: `arbeit/2026-11-30_Auftrag_Paket28/ANTWORTEN_JOSIAS.md`.

## Kurzfassung

- Das Tablet läuft mit einem **gemeinsamen Gerätekonto**. Beim **Start** fragt die App „Wer prüft?“ (Liste `RG_Pruefer` + „Andere Person suchen“). Der Prüfer gilt, bis jemand oben rechts „wechseln“ tippt oder die App neu startet – **nach dem Abschluss wird nicht neu gefragt**. Keine PIN.
- Prüfer statt `User()` an allen Prüfer-Stellen (Start, Kategorie, kritisch, Abschluss, Unterschrift). `Geraetekonto` = angemeldetes Konto. **Admin bleibt am Konto** (`User()`).
- Builder: Bildschirm **„👤 Prüfer“** wie in Paket 11 (Liste, aktiv/inaktiv, Personensuche).
- **Fehler vom ersten Einsetzen sind eingebaut:** A16 Connector heißt in beiden Apps `'Office365-Benutzer'` (Vorab-Test V1), A18 Suchfelder nur an `varIsLoading`, A20 Liste mit `ShowColumns` und „gewählt“ = Name **und** E-Mail, A17 kein `IfError` als Wert (Builder-Prüfer-Bildschirm umgebaut auf `If(IsError(…))`), A19 Nachprüf-Liste am Ende + alle Formeln als Dateien in `pakete/paket28_formeln/`.
- **Folge von Antwort 3:** Tippt der nächste Prüfer nicht auf „wechseln“, prüft er unter dem Namen des Vorgängers weiter. Ein Prüfer, der im Builder inaktiv gesetzt wird, bleibt bis zum Neustart oder Wechsel gewählt. Wer über „Andere Person suchen“ einen inaktiven Prüfer wählt, macht ihn wieder aktiv (wie im Builder).
- Unterschrift, Kopfdaten, Paket 26 und 27 bleiben unverändert. Die Grundlage für `btnRgAktion` und `btnKaSpeichern` ist die Paket-26-Fassung aus dem Export.
- Umfang: DEV 10 Properties + 11 neue Steuerelemente (`conPwWahl`), Builder 1 Bildschirm + 1 Knopf, Reparaturen in Teil 0. Generatoren 0 Fehler; Mutation DEV 13/13, Builder 19/19, Paket-28-Prüfungen 9/9 (kein `User()` an Prüfer-Stellen, `varIstAdmin` weiter `User()`, kein Zurücksetzen nach dem Abschluss, A16/A18/A20). Unabhängig geprüft (`arbeit/2026-11-30_Paket28/pruefung_unabhaengig.md`, kein hoher Befund, alle 8 Befunde eingearbeitet) → **zum Einfügen freigegeben. Nicht in Studio getestet.**

## Teil 0 – Reparaturen aus dem Export 30.11. (zuerst)

| # | App | Befund im Export | Was tun |
|---|---|---|---|
| R1 | Builder | Paket 27: Der alte Knopf `btnPZahlMehr` steht noch in `conPZahl` (Text „Verlauf/Vergleich: an ›“, Y 56); der neue heißt `btnPZahlMehr_1` (in `conEdP`). | Strukturansicht `scrEditor › conEdMitte › conEdP › conPZahl › btnPZahlMehr` **löschen**, dann `conEdP › btnPZahlMehr_1` **umbenennen** in `btnPZahlMehr`. Keine Formel verweist darauf. |
| R2 | Builder | `lblPKat.Y` = 206 (Soll 186): „Gehört zur Kategorie“ liegt auf der Auswahl. | `lblPKat.Y` = `186` |
| R3 | Rundgang DEV | `btnKaBild`/`conKaBild` (Paket 24) noch da, `btnKaBild.Visible` = `ThisItem.BildID > 0` → zweiter Knopf neben ⓘ. | In `scrKategorie` `btnKaBild` und `conKaBild` (mit Kindern) **löschen**. Keine andere Formel verweist darauf (geprüft). |

Bewusst **nicht** geändert (vermutlich Josias’ Optik): Builder `txtPHinweis.Size` 9, `lblPAbschnitt.Y` 184, `lblLiName.Width` 500, `btnLiVerwerfen.Width` 170, `conPlTermine` 982/116; leerer Bildschirm `Screen1` im Builder (nirgends angesprungen, kann gelöscht werden); DEV `btnArOeffnen.X`.

## Vorab-Test V1 – Connector-Name (A16), in **jeder** App direkt nach „Daten hinzufügen“

1. Ein Probe-Label einfügen, `Text` =

```
'Office365-Benutzer'.MyProfileV2().displayName
```

2. Erwartet: der Name des Gerätekontos, nichts rot.
3. **Rot?** Links unter „Daten“ nachsehen, wie der Connector heißt (z. B. `Office365Users`). Dann in den Formeln dieses Pakets `'Office365-Benutzer'` durch diesen Namen ersetzen (DEV: `galPwSuche.Items`; Builder: `galPfSuche.Items`) und dem Analyse-Chat melden.
4. Probe-Label wieder löschen.

## Teil A – Rundgang DEV

### A1 – SharePoint und Daten (zuerst)

Keine neuen Spalten. `RG_Pruefer` (Title, Email, Aktiv) und `RG_Durchfuehrungen.Geraetekonto` gibt es schon (Paket 11).
1. Daten → Daten hinzufügen → SharePoint → IMS+ → **`RG_Pruefer`**.
2. Daten → Daten hinzufügen → **Office 365-Benutzer** (Connector). Danach **Vorab-Test V1** (unten).
**Rote Stellen ankündigen:** Das YAML in A2 nutzt `varPruefer`/`varPrWahl`. Bis A3.1 (`App.OnStart`) eingesetzt ist, sind sie rot – danach verschwinden sie. Reihenfolge: A1 → A2 → A3.1 → Rest von A3.

### A2.1 – neues Steuerelement `conPwWahl`

**Wo hin:** in der Strukturansicht **`scrStart`** markieren → Strg+V.

```yaml
- conPwWahl:
    Control: GroupContainer@1.5.0
    Variant: ManualLayout
    Properties:
      Fill: =clrHintergrund
      Height: =Parent.Height
      Visible: =varPrWahl || (Coalesce(varPruefer.Email, "") = "" || Coalesce(varPruefer.Name, "") = "")
      Width: =Parent.Width
    Children:
    - lblPwTitel:
        Control: Label@2.5.1
        Properties:
          Color: =clrPrimaer
          Font: =Font.'Segoe UI'
          FontWeight: =FontWeight.Semibold
          Height: =48
          Size: =24
          Text: ="Wer prüft?"
          Width: =Parent.Width - 48
          X: =24
          Y: =32
    - lblPwHinweis:
        Control: Label@2.5.1
        Properties:
          Color: =clrTextGrau
          Font: =Font.'Segoe UI'
          Height: =48
          Size: =14
          Text: ="Bitte deinen Namen antippen. Er gilt, bis du oben rechts „wechseln“ tippst oder die App neu startest."
          VerticalAlign: =VerticalAlign.Top
          Width: =Parent.Width - 48
          X: =24
          Y: =84
    - galPwListe:
        Control: Gallery@2.15.0
        Variant: Vertical
        Properties:
          AccessibleLabel: ="Prüfer"
          Height: =420
          Items: =Sort(Filter(colPrueferAlle, Coalesce(Aktiv, false) && Trim(Coalesce(Email, "")) <> "" && Trim(Coalesce(Title, "")) <> ""), Lower(Title))
          ShowScrollbar: =true
          TemplatePadding: =0
          TemplateSize: =68
          Width: =Parent.Width
          X: =0
          Y: =140
        Children:
        - btnPwName:
            Control: Classic/Button@2.2.0
            Properties:
              Align: =Align.Left
              BorderColor: =clrPrimaer
              BorderThickness: =1
              Color: =clrPrimaer
              DisabledBorderColor: =clrGesperrtHell
              DisabledColor: =clrGesperrt
              DisabledFill: =clrGesperrtHell
              Fill: =clrKarte
              Font: =Font.'Segoe UI'
              Height: =Parent.TemplateHeight - 12
              HoverColor: =clrPrimaer
              HoverFill: =clrPrimaerHell
              OnSelect: |-
                =If(!varIsLoading && Now() >= varSperreBis,
                    Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));
                    Set(varPruefer, {Name: Coalesce(ThisItem.Title, ThisItem.Email), Email: Lower(ThisItem.Email)});
                    Reset(txtPwSuche);
                    Set(varPrWahl, false)
                )
              PaddingLeft: =20
              PressedColor: =clrPrimaer
              PressedFill: =clrPrimaerHell
              RadiusBottomLeft: =8
              RadiusBottomRight: =8
              RadiusTopLeft: =8
              RadiusTopRight: =8
              Size: =18
              Text: =ThisItem.Title & If(Lower(ThisItem.Email) = Lower(Coalesce(varPruefer.Email, "")), "   ✓", "")
              Width: =Parent.TemplateWidth - 48
              X: =24
              Y: =6
    - lblPwLeer:
        Control: Label@2.5.1
        Properties:
          Color: =clrTextGrau
          Font: =Font.'Segoe UI'
          Height: =48
          Size: =14
          Text: ="Noch niemand in der Prüferliste. Unten nach dem Namen suchen."
          Visible: =IsEmpty(Filter(colPrueferAlle, Coalesce(Aktiv, false)))
          Width: =Parent.Width - 48
          X: =24
          Y: =150
    - lblPwSuchT:
        Control: Label@2.5.1
        Properties:
          Color: =clrText
          Font: =Font.'Segoe UI'
          FontWeight: =FontWeight.Semibold
          Height: =28
          Size: =15
          Text: ="Andere Person suchen (z. B. Vertretung)"
          Width: =Parent.Width - 48
          X: =24
          Y: =576
    - txtPwSuche:
        Control: Classic/TextInput@2.3.2
        Properties:
          AccessibleLabel: ="Name suchen"
          BorderColor: =clrRahmen
          Color: =clrText
          Default: =""
          DelayOutput: =true
          DisplayMode: =If(varIsLoading, DisplayMode.View, DisplayMode.Edit)
          FocusedBorderColor: =clrPrimaer
          Font: =Font.'Segoe UI'
          Height: =56
          HintText: ="Name eingeben (mind. 3 Buchstaben)"
          HoverBorderColor: =clrPrimaer
          RadiusBottomLeft: =8
          RadiusBottomRight: =8
          RadiusTopLeft: =8
          RadiusTopRight: =8
          Size: =16
          Width: =Parent.Width - 48
          X: =24
          Y: =608
    - galPwSuche:
        Control: Gallery@2.15.0
        Variant: Vertical
        Properties:
          AccessibleLabel: ="Suchergebnisse"
          Height: =Parent.Height - 676 - 96
          Items: |-
            =If(varPrWahl || (Coalesce(varPruefer.Email, "") = "" || Coalesce(varPruefer.Name, "") = ""), If(Len(Trim(txtPwSuche.Text)) >= 3, Filter('Office365-Benutzer'.SearchUserV2({searchTerm: Trim(txtPwSuche.Text), top: 15, isSearchTermRequired: true}).value, !IsBlank(Mail) && AccountEnabled)))
          ShowScrollbar: =true
          TemplatePadding: =0
          TemplateSize: =64
          Width: =Parent.Width
          X: =0
          Y: =676
        Children:
        - btnPwTreffer:
            Control: Classic/Button@2.2.0
            Properties:
              Align: =Align.Left
              BorderColor: =clrPrimaer
              BorderThickness: =1
              Color: =clrPrimaer
              DisabledBorderColor: =clrGesperrtHell
              DisabledColor: =clrGesperrt
              DisabledFill: =clrGesperrtHell
              Fill: =clrKarte
              Font: =Font.'Segoe UI'
              Height: =Parent.TemplateHeight - 10
              HoverColor: =clrPrimaer
              HoverFill: =clrPrimaerHell
              OnSelect: |-
                =If(!varIsLoading && Now() >= varSperreBis,
                    Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));
                    Set(varPruefer, {Name: Coalesce(ThisItem.DisplayName, ThisItem.Mail), Email: Lower(ThisItem.Mail)});
                    Refresh(RG_Pruefer);
                    With({alt: LookUp(RG_Pruefer, Email = Lower(ThisItem.Mail))},
                        If(IsBlank(alt.ID),
                            If(IsError(Patch(RG_Pruefer, Defaults(RG_Pruefer), {Title: Coalesce(ThisItem.DisplayName, ThisItem.Mail), Email: Lower(ThisItem.Mail), Aktiv: true})), Notify("In die Prüferliste konnte nicht gespeichert werden – du prüfst trotzdem unter diesem Namen.", NotificationType.Warning)),
                            !Coalesce(alt.Aktiv, false),
                            If(IsError(Patch(RG_Pruefer, LookUp(RG_Pruefer, ID = alt.ID), {Aktiv: true})), Notify("Die Prüferliste konnte nicht aktualisiert werden – du prüfst trotzdem unter diesem Namen.", NotificationType.Warning))
                        )
                    );
                    Refresh(RG_Pruefer);
                    ClearCollect(colPrueferAlle, ShowColumns(RG_Pruefer, ID, Title, Email, Aktiv));
                    Reset(txtPwSuche);
                    Set(varPrWahl, false)
                )
              PaddingLeft: =20
              PressedColor: =clrPrimaer
              PressedFill: =clrPrimaerHell
              RadiusBottomLeft: =8
              RadiusBottomRight: =8
              RadiusTopLeft: =8
              RadiusTopRight: =8
              Size: =15
              Text: =Coalesce(ThisItem.DisplayName, ThisItem.Mail) & If(Coalesce(ThisItem.Department, "") = "", "", "  ·  " & ThisItem.Department)
              Width: =Parent.TemplateWidth - 48
              X: =24
              Y: =5
    - btnPwZu:
        Control: Classic/Button@2.2.0
        Properties:
          BorderColor: =clrPrimaer
          BorderThickness: =1
          Color: =clrPrimaer
          DisabledBorderColor: =clrGesperrtHell
          DisabledColor: =clrGesperrt
          DisabledFill: =clrGesperrtHell
          DisplayMode: =If((Coalesce(varPruefer.Email, "") = "" || Coalesce(varPruefer.Name, "") = "") || varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
          Fill: =clrKarte
          Font: =Font.'Segoe UI'
          Height: =56
          HoverColor: =clrPrimaer
          HoverFill: =clrPrimaerHell
          OnSelect: =If(!((Coalesce(varPruefer.Email, "") = "" || Coalesce(varPruefer.Name, "") = "")), Set(varPrWahl, false))
          PressedColor: =clrPrimaer
          PressedFill: =clrPrimaerHell
          RadiusBottomLeft: =8
          RadiusBottomRight: =8
          RadiusTopLeft: =8
          RadiusTopRight: =8
          Size: =16
          Text: ="Schließen"
          Visible: =!(Coalesce(varPruefer.Email, "") = "" || Coalesce(varPruefer.Name, "") = "")
          Width: =200
          X: =Parent.Width - 224
          Y: =Parent.Height - 80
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
Set(varUnterschriftOffen; false);;
Set(varUnterschriftDa; false);;
Set(varUnterschriftBild; "");;
Set(varUnterschriftUrl; "")
```

```diff
+Set(varPruefer; {Name: ""; Email: ""});;
+Set(varPrWahl; true);;
```

**Kurz erklärt:** Startwerte `varPruefer` (leer) und `varPrWahl` (true): Beim Start erscheint „Wer prüft?“. `varIstAdmin` bleibt am angemeldeten Konto (`User()`).

**Nachprüfen:** endet auf `Set(varUnterschriftUrl; "")`

### A3.2 · `scrStart.OnVisible`

**Pfad:** `scrStart` → OnVisible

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

```diff
-    ClearCollect(colPlan; Filter(RG_Plan; Aktiv = true))
+    ClearCollect(colPlan; Filter(RG_Plan; Aktiv = true));
+    ClearCollect(colPrueferAlle; ShowColumns(RG_Pruefer; ID; Title; Email; Aktiv))
```

**Kurz erklärt:** Lädt die Prüferliste **mit `ShowColumns(…; ID; Title; Email; Aktiv)`** (A20: ohne das kam `Title` leer an).

**Nachprüfen:** endet auf `Select(btnStartTagLaden)`

### A3.3 · `lblStartNutzer.Text`

**Pfad:** `scrStart › conStartKopf › lblStartNutzer` → Text

```
If((Coalesce(varPruefer.Email; "") = "" || Coalesce(varPruefer.Name; "") = ""); "Kein Prüfer gewählt"; varPruefer.Name & "  ·  wechseln ›") & If(cfgTestmodus; "  ·  TESTMODUS"; "")
```

```diff
-User().FullName & If(cfgTestmodus; "  ·  TESTMODUS"; "")
+If((Coalesce(varPruefer.Email; "") = "" || Coalesce(varPruefer.Name; "") = ""); "Kein Prüfer gewählt"; varPruefer.Name & "  ·  wechseln ›") & If(cfgTestmodus; "  ·  TESTMODUS"; "")
```

**Kurz erklärt:** Oben rechts „Name · wechseln ›“ bzw. „Kein Prüfer gewählt“. „Gewählt“ heißt: Name **und** E-Mail gefüllt (A20).

**Nachprüfen:** endet auf `"; varPruefer.Name & "  ·  wechseln ›") & If(cfgTestmodus; "  ·  TESTMODUS"; "")`

### A3.4 · `lblStartNutzer.OnSelect`

**Pfad:** `scrStart › conStartKopf › lblStartNutzer` → OnSelect

```
If(!varIsLoading; Set(varPrWahl; true))
```

```diff
-false
+If(!varIsLoading; Set(varPrWahl; true))
```

**Kurz erklärt:** Antippen öffnet „Wer prüft?“ (Wechsel jederzeit, auch mitten im Lauf).

**Nachprüfen:** endet auf `If(!varIsLoading; Set(varPrWahl; true))`

### A3.5 · `btnRgAktion.OnSelect`

**Pfad:** `scrStart › galStartRundgaenge › conRgKarte › btnRgAktion` → OnSelect

```
If((Coalesce(varPruefer.Email; "") = "" || Coalesce(varPruefer.Name; "") = "");
    Set(varPrWahl; true);
    If(!varIsLoading && Now() >= varSperreBis;
        Set(varIsLoading; true);;
        Set(varPatchFehler; false);;
        Set(varRgID; ThisItem.ID);;
        Set(varSchluessel; "R" & ThisItem.ID & "-" & varTagText);;
        Refresh(RG_Durchfuehrungen);;
        Set(varDurchID; Coalesce(LookUp(RG_Durchfuehrungen; Title = varSchluessel).ID; 0));;
        If(varDurchID = 0;
            If(DateDiff(varTag; varHeute; TimeUnit.Days) < 0 || DateDiff(varTag; varHeute; TimeUnit.Days) > cfgNachholTage;
                Notify("Für diesen Tag kann kein Rundgang gestartet werden."; NotificationType.Error);
                With({b: Filter(RG_Bereiche; RundgangID = varRgID && Aktiv = true); k1: Filter(RG_Kategorien; RundgangID = varRgID && Aktiv = true); p1: ShowColumns(Filter(RG_Pruefpunkte; RundgangID = varRgID && Aktiv = true); KategorieID)};
                With({k: If(IsEmpty(k1); Filter(RG_Kategorien; Aktiv = true); k1)};
                    With({kk: Sort(AddColumns(Filter(k As kat; CountRows(Filter(b As be; be.ID = kat.BereichID)) > 0 && (IsEmpty(p1) || !IsBlank(LookUp(p1 As pp; pp.KategorieID = kat.ID)))); BReihe; LookUp(b As be2; be2.ID = BereichID).RgReihenfolge; BName; If(Coalesce(LookUp(b As be3; be3.ID = BereichID).Ausblenden; false); ""; LookUp(b As be4; be4.ID = BereichID).Title)); BReihe * 10000 + RgReihenfolge)};
                        ClearCollect(colKatBau; ForAll(Sequence(CountRows(kk)) As s; With({z: Index(kk; s.Value)}; {KategorieID: z.ID; Position: s.Value; BereichName: z.BName; KategorieName: z.Title})))
                    )
                )
                );;
                If(CountRows(colKatBau) = 0;
                    Notify("Für diesen Rundgang sind keine aktiven Kategorien hinterlegt."; NotificationType.Error);
                    IfError(
                        Patch(RG_Durchfuehrungen; Defaults(RG_Durchfuehrungen); {Title: varSchluessel; RundgangID: varRgID; RundgangName: ThisItem.Title; TagText: varTagText; KW: ISOWeekNum(varTag); Wochentag: Weekday(varTag; StartOfWeek.Monday); Status: stInArbeit; AnzahlKategorien: CountRows(colKatBau); KategorieListe: JSON(colKatBau; JSONFormat.Compact); PrueferEmail: varPruefer.Email; PrueferName: varPruefer.Name; Geraetekonto: User().Email; StartZeit: Now(); TestDatensatz: Coalesce(ThisItem.Testrundgang; false)});
                        Set(varPatchFehler; true)
                    );;
                    Refresh(RG_Durchfuehrungen);;
                    Set(varDurchID; Coalesce(LookUp(RG_Durchfuehrungen; Title = varSchluessel).ID; 0));;
                    If(varDurchID = 0; Notify("Der Rundgang konnte nicht gestartet werden. Bitte erneut versuchen." & If(varPatchFehler; " (SharePoint hat einen Schreibfehler gemeldet – Verbindung prüfen.)"; ""); NotificationType.Error))
                )
            )
        );;
        If(varDurchID > 0; Navigate(scrRundgang; ScreenTransition.None));;
        Set(varSperreBis; DateAdd(Now(); 2; TimeUnit.Seconds));;
        Set(varIsLoading; false)
    )
)
```

```diff
-If(!varIsLoading && Now() >= varSperreBis;
-    Set(varIsLoading; true);;
-    Set(varPatchFehler; false);;
-    Set(varRgID; ThisItem.ID);;
-    Set(varSchluessel; "R" & ThisItem.ID & "-" & varTagText);;
-    Refresh(RG_Durchfuehrungen);;
-    Set(varDurchID; Coalesce(LookUp(RG_Durchfuehrungen; Title = varSchluessel).ID; 0));;
-    If(varDurchID = 0;
-        If(DateDiff(varTag; varHeute; TimeUnit.Days) < 0 || DateDiff(varTag; varHeute; TimeUnit.Days) > cfgNachholTage;
-            Notify("Für diesen Tag kann kein Rundgang gestartet werden."; NotificationType.Error);
-            With({b: Filter(RG_Bereiche; RundgangID = varRgID && Aktiv = true); k1: Filter(RG_Kategorien; RundgangID = varRgID && Aktiv = true); p1: ShowColumns(Filter(RG_Pruefpunkte; RundgangID = varRgID && Aktiv = true); KategorieID)};
-            With({k: If(IsEmpty(k1); Filter(RG_Kategorien; Aktiv = true); k1)};
- With({kk: Sort(AddColumns(Filter(k As kat; CountRows(Filter(b As be; be.ID = kat.BereichID)) > 0 && (IsEmpty(p1) || !IsBlank(LookUp(p1 As pp; pp.KategorieID = kat.I …
-                    ClearCollect(colKatBau; ForAll(Sequence(CountRows(kk)) As s; With({z: Index(kk; s.Value)}; {KategorieID: z.ID; Position: s.Value; BereichName: z.BName; KategorieName: z.Title})))
+If((Coalesce(varPruefer.Email; "") = "" || Coalesce(varPruefer.Name; "") = "");
+    Set(varPrWahl; true);
+    If(!varIsLoading && Now() >= varSperreBis;
+        Set(varIsLoading; true);;
+        Set(varPatchFehler; false);;
+        Set(varRgID; ThisItem.ID);;
+        Set(varSchluessel; "R" & ThisItem.ID & "-" & varTagText);;
+        Refresh(RG_Durchfuehrungen);;
+        Set(varDurchID; Coalesce(LookUp(RG_Durchfuehrungen; Title = varSchluessel).ID; 0));;
+        If(varDurchID = 0;
+            If(DateDiff(varTag; varHeute; TimeUnit.Days) < 0 || DateDiff(varTag; varHeute; TimeUnit.Days) > cfgNachholTage;
+                Notify("Für diesen Tag kann kein Rundgang gestartet werden."; NotificationType.Error);
+ With({b: Filter(RG_Bereiche; RundgangID = varRgID && Aktiv = true); k1: Filter(RG_Kategorien; RundgangID = varRgID && Aktiv = true); p1: ShowColumns(Filter(RG_Pruef …
+                With({k: If(IsEmpty(k1); Filter(RG_Kategorien; Aktiv = true); k1)};
+ With({kk: Sort(AddColumns(Filter(k As kat; CountRows(Filter(b As be; be.ID = kat.BereichID)) > 0 && (IsEmpty(p1) || !IsBlank(LookUp(p1 As pp; pp.KategorieID = k …
+                        ClearCollect(colKatBau; ForAll(Sequence(CountRows(kk)) As s; With({z: Index(kk; s.Value)}; {KategorieID: z.ID; Position: s.Value; BereichName: z.BName; KategorieName: z.Title})))
+                    )
+                )
+                );;
+                If(CountRows(colKatBau) = 0;
+                    Notify("Für diesen Rundgang sind keine aktiven Kategorien hinterlegt."; NotificationType.Error);
+                    IfError(
+ Patch(RG_Durchfuehrungen; Defaults(RG_Durchfuehrungen); {Title: varSchluessel; RundgangID: varRgID; RundgangName: ThisItem.Title; TagText: varTagText; KW: I …
+                        Set(varPatchFehler; true)
+                    );;
+                    Refresh(RG_Durchfuehrungen);;
+                    Set(varDurchID; Coalesce(LookUp(RG_Durchfuehrungen; Title = varSchluessel).ID; 0));;
+                    If(varDurchID = 0; Notify("Der Rundgang konnte nicht gestartet werden. Bitte erneut versuchen." & If(varPatchFehler; " (SharePoint hat einen Schreibfehler gemeldet – Verbindung prüfen.)"; ""); NotificationType.Error))
-            );;
-            If(CountRows(colKatBau) = 0;
-                Notify("Für diesen Rundgang sind keine aktiven Kategorien hinterlegt."; NotificationType.Error);
-                IfError(
- Patch(RG_Durchfuehrungen; Defaults(RG_Durchfuehrungen); {Title: varSchluessel; RundgangID: varRgID; RundgangName: ThisItem.Title; TagText: varTagText; KW: ISOWe …
-                    Set(varPatchFehler; true)
-                );;
-                Refresh(RG_Durchfuehrungen);;
-                Set(varDurchID; Coalesce(LookUp(RG_Durchfuehrungen; Title = varSchluessel).ID; 0));;
-                If(varDurchID = 0; Notify("Der Rundgang konnte nicht gestartet werden. Bitte erneut versuchen." & If(varPatchFehler; " (SharePoint hat einen Schreibfehler gemeldet – Verbindung prüfen.)"; ""); NotificationType.Error))
-            )
-        )
-    );;
-    If(varDurchID > 0; Navigate(scrRundgang; ScreenTransition.None));;
-    Set(varSperreBis; DateAdd(Now(); 2; TimeUnit.Seconds));;
-    Set(varIsLoading; false)
+        );;
+        If(varDurchID > 0; Navigate(scrRundgang; ScreenTransition.None));;
+        Set(varSperreBis; DateAdd(Now(); 2; TimeUnit.Seconds));;
+        Set(varIsLoading; false)
+    )
```

**Kurz erklärt:** **Grundlage ist die Fassung aus Paket 26** (A3/A10 bleiben). Ohne Prüfer öffnet sich „Wer prüft?“. Prüfer = gewählte Person, `Geraetekonto` = angemeldetes Konto.

**Nachprüfen:** endet auf `)`

### A3.6 · `btnKaSpeichern.OnSelect`

**Pfad:** `scrKategorie › conKaFuss › btnKaSpeichern` → OnSelect

```
If(
    varRueckPP > 0 || varKritPP > 0;
        Notify("Bitte zuerst die offene Frage im Fenster beantworten."; NotificationType.Warning);
    Value(lblKaFehlendAnzahl.Text) > 0;
        Set(varZeigeFehlend; true);;
        Set(varSprungRec; First(Filter(Sort(Filter(colAntworten; !Inaktiv); Reihenfolge) As a; If(varNurLesen; !a.Ausgeblendet; With({b: LookUp(colAntworten As b0; b0.PruefpunktID = a.BedID)}; fnSichtbar(a.BedID; a.BedWert; !IsBlank(b); b.BedID; b.Inaktiv; b.Typ; b.Auswahl; b.Bewertung; b.WertText; b.WertZahl))) && fnFehlt(a.Typ; a.Pflicht; a.Bewertung; a.WertText; a.WertZahl; a.Kommentar; a.FotoModus; CountRows(Filter(colFotos; PruefpunktID = a.PruefpunktID && !Uebernommen)) + fnLinkAnzahl(a.Fotos); a.KommentarPflicht; a.Grenzmodus; a.MinWert; a.MaxWert; a.Kritisch && !a.KritischOk))));;
        Set(varKritPP; Coalesce(First(Sort(Filter(colAntworten As a; !a.Inaktiv && a.Bewertung = "NIO" && a.Kritisch && !a.KritischOk && If(varNurLesen; !a.Ausgeblendet; With({b: LookUp(colAntworten As b0; b0.PruefpunktID = a.BedID)}; fnSichtbar(a.BedID; a.BedWert; !IsBlank(b); b.BedID; b.Inaktiv; b.Typ; b.Auswahl; b.Bewertung; b.WertText; b.WertZahl)))); Reihenfolge)).PruefpunktID; 0));;
        Reset(galKaPruefpunkte);
    !varIsLoading && Now() >= varSperreBis;
        Set(varIsLoading; true);;
        Set(varPatchFehler; false);;
        Concurrent(Refresh(RG_Durchfuehrungen); Refresh(RG_KategorieErgebnisse));;
        Concurrent(
            ClearCollect(colErledigt; ShowColumns(Filter(RG_KategorieErgebnisse; DurchfuehrungID = varDurchID); ID; KategorieID; AnzahlNIO; GespeichertAm; PrueferName));
            Set(varDurch; LookUp(RG_Durchfuehrungen; ID = varDurchID))
        );;
        With({durch: varDurch; erg: LookUp(RG_KategorieErgebnisse; Title = varSchluesselK)};
            If(
                CountRows(Filter(colAntworten; !Inaktiv)) = 0;
                    Notify("Diese Kategorie hat keine aktiven Prüfpunkte. Bitte die Stammdaten prüfen lassen."; NotificationType.Error);
                Value(lblKaFehlendAnzahl.Text) > 0;
                    Notify("Bitte noch ausfüllen: " & lblKaFehlend.Text; NotificationType.Warning);
                durch.Status <> stInArbeit;
                    Notify("Der Rundgang ist nicht mehr in Arbeit – Änderungen sind nicht möglich."; NotificationType.Error);
                !IsBlank(erg) && erg.GespeichertAm <> varGespeichertBeimOeffnen;
                    Notify("Diese Kategorie wurde inzwischen von " & erg.PrueferName & " gespeichert. Bitte zurück und neu öffnen."; NotificationType.Error);
                ClearCollect(colVersteckt; ShowColumns(Filter(colAntworten As a; !a.Inaktiv && !(If(varNurLesen; !a.Ausgeblendet; With({b: LookUp(colAntworten As b0; b0.PruefpunktID = a.BedID)}; fnSichtbar(a.BedID; a.BedWert; !IsBlank(b); b.BedID; b.Inaktiv; b.Typ; b.Auswahl; b.Bewertung; b.WertText; b.WertZahl))))); PruefpunktID));;
                ClearCollect(colFotoNeu; Filter(colFotos As f0; IsBlank(f0.Url) && With({a: LookUp(colAntworten As a0; a0.PruefpunktID = f0.PruefpunktID)}; !(a.PruefpunktID in colVersteckt.PruefpunktID) && fnFotoNeuErlaubt(a.Bewertung; a.FotoModus))));;
                ForAll(colFotoNeu As f;
                    Patch(colFotos; LookUp(colFotos; Nr = f.Nr);
                        {Url: With({ordner: fnArchivOrdner(durch.TagText; durch.TestDatensatz) & "/" & durch.Title}; If(IsError(aRG_Foto_hochladen.Run({contentBytes: f.Bild; name: f.Datei}; f.Datei; ordner; varDurchID; f.PruefpunktID; durch.TestDatensatz)); ""; fnSpUrl("RG_Fotos"; ordner & "/" & f.Datei)))})
                );;
                If(CountRows(Filter(colFotos As f1; IsBlank(f1.Url) && With({a: LookUp(colAntworten As a1; a1.PruefpunktID = f1.PruefpunktID)}; !(a.PruefpunktID in colVersteckt.PruefpunktID) && fnFotoNeuErlaubt(a.Bewertung; a.FotoModus)))) > 0;
                    Notify(CountRows(Filter(colFotos As f2; IsBlank(f2.Url) && With({a: LookUp(colAntworten As a2; a2.PruefpunktID = f2.PruefpunktID)}; !(a.PruefpunktID in colVersteckt.PruefpunktID) && fnFotoNeuErlaubt(a.Bewertung; a.FotoModus)))) & " Foto(s) konnten nicht hochgeladen werden. Bitte „Speichern“ erneut tippen."; NotificationType.Error);
                    ForAll(Distinct(Filter(colFotos; !Uebernommen && !IsBlank(Url) && !(PruefpunktID in colVersteckt.PruefpunktID)); PruefpunktID) As d;
                        Patch(colAntworten; LookUp(colAntworten; PruefpunktID = d.Value);
                            {Fotos: With({alt: LookUp(colAntworten; PruefpunktID = d.Value).Fotos; neu: Concat(Filter(colFotos; PruefpunktID = d.Value && !Uebernommen && !IsBlank(Url)); Url; " | ")};
                                If(IsBlank(alt); neu; alt & " | " & neu))})
                    );;
                    UpdateIf(colFotos; !Uebernommen && !IsBlank(Url) && !(PruefpunktID in colVersteckt.PruefpunktID); {Uebernommen: true});;
                    UpdateIf(colAntworten; !Inaktiv && !fnKommentarNoetig(Typ; Bewertung; WertText; WertZahl; KommentarPflicht; Grenzmodus; MinWert; MaxWert); {Kommentar: ""});;
                    UpdateIf(colAntworten; !Inaktiv; {Warnung: Typ = "ZAHL" && Grenzmodus = "Warnen" && fnAusserhalb(WertZahl; MinWert; MaxWert)});;
                    ClearCollect(colSpeichern; ForAll(Filter(colAntworten; !Inaktiv) As r; If(r.PruefpunktID in colVersteckt.PruefpunktID; Patch(r; {Bewertung: ""; WertText: ""; WertZahl: Blank(); Kommentar: ""; Fotos: ""; Warnung: false; Ausgeblendet: true}); Patch(r; {Ausgeblendet: false}))));;
                    ClearCollect(colAbsTmp; ShowColumns(Filter(colSpeichern; !Inaktiv && !Ausgeblendet && Abschnitt <> ""); PruefpunktID; Reihenfolge; Abschnitt));;
                    UpdateIf(colSpeichern; AbsKopf; {AbsKopf: false});;
                    ForAll(colAbsTmp As t;
                        Patch(colSpeichern; LookUp(colSpeichern; PruefpunktID = t.PruefpunktID);
                            {AbsKopf: t.Reihenfolge * 1000000 + t.PruefpunktID = Min(Filter(colAbsTmp As u; Lower(u.Abschnitt) = Lower(t.Abschnitt)); Reihenfolge * 1000000 + PruefpunktID)}
                        )
                    );;
                    Set(varAntwortJSON; JSON(ShowColumns(colSpeichern; PruefpunktID; Frage; Typ; Bewertung; WertZahl; WertText; Einheit; Kommentar; Fotos; Warnung; Ausgeblendet; Abschnitt; AbsKopf; Kritisch; KritischOk; KritischZeit; KritischVon; TextIO; TextNIO; Letzter; LetzterTag; AbwText); JSONFormat.Compact));;
                    IfError(
                        Patch(RG_KategorieErgebnisse; If(IsBlank(erg); Defaults(RG_KategorieErgebnisse); erg);
                            {Title: varSchluesselK; DurchfuehrungID: varDurchID; TagText: durch.TagText; KategorieID: varKatID; Position: varKatPos; BereichName: varBereichName; KategorieName: varKatName; Antworten: varAntwortJSON; AnzahlNIO: CountRows(Filter(colSpeichern; Bewertung = "NIO")); PrueferEmail: varPruefer.Email; PrueferName: varPruefer.Name; GespeichertAm: Now(); TestDatensatz: durch.TestDatensatz});
                        Set(varPatchFehler; true)
                    );;
                    Refresh(RG_KategorieErgebnisse);;
                    Set(varNachlese; LookUp(RG_KategorieErgebnisse; Title = varSchluesselK));;
                    If(varNachlese.Antworten = varAntwortJSON;
                        Set(varGeaendert; false);;
                        Clear(colFotos);;
                        Notify("Gespeichert."; NotificationType.Success);;
                        Set(varWeiter; true);;
                        Navigate(scrRundgang; ScreenTransition.None);
                        Notify("Speichern wurde nicht bestätigt. Bitte erneut tippen." & If(varPatchFehler; " (SharePoint hat einen Schreibfehler gemeldet – Verbindung prüfen.)"; ""); NotificationType.Error)
                    )
                )
            )
        );;
        Set(varSperreBis; DateAdd(Now(); 2; TimeUnit.Seconds));;
        Set(varIsLoading; false)
)
```

```diff
- … ows(Filter(colSpeichern; Bewertung = "NIO")); PrueferEmail: User().Email; PrueferName: User().FullName; GespeichertAm: Now(); TestDatensatz: durch.TestDatensatz}); …
+ … ows(Filter(colSpeichern; Bewertung = "NIO")); PrueferEmail: varPruefer.Email; PrueferName: varPruefer.Name; GespeichertAm: Now(); TestDatensatz: durch.TestDatensatz}); …
```

**Kurz erklärt:** **Grundlage ist die Fassung aus Paket 26** (A9 bleibt). Prüfer der Kategorie = gewählte Person.

**Nachprüfen:** endet auf `)`

### A3.7 · `btnKaKritOk.OnSelect`

**Pfad:** `scrKategorie › conKaKrit › conKaKritKarte › btnKaKritOk` → OnSelect

```
If(LookUp(colAntworten; PruefpunktID = varKritPP).Bewertung = "NIO"; Patch(colAntworten; LookUp(colAntworten; PruefpunktID = varKritPP); {KritischOk: true; KritischZeit: Text(Now(); "dd.mm.yyyy hh:mm"); KritischVon: varPruefer.Name}));;
Set(varKritPP; 0);;
Set(varGeaendert; true)
```

```diff
-If(LookUp(colAntworten; PruefpunktID = varKritPP).Bewertung = "NIO"; Patch(colAntworten; LookUp(colAntworten; PruefpunktID = varKritPP); {KritischOk: true; KritischZeit: Text(Now(); "dd.mm.yyyy hh:mm"); KritischVon: User().FullName}));;
+If(LookUp(colAntworten; PruefpunktID = varKritPP).Bewertung = "NIO"; Patch(colAntworten; LookUp(colAntworten; PruefpunktID = varKritPP); {KritischOk: true; KritischZeit: Text(Now(); "dd.mm.yyyy hh:mm"); KritischVon: varPruefer.Name}));;
```

**Kurz erklärt:** „Bescheid gegeben“ mit dem Namen der gewählten Person.

**Nachprüfen:** endet auf `Set(varGeaendert; true)`

### A3.8 · `btnRuAbschluss.OnSelect`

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

```diff
-    If(!varAbschlussFrage;
+    If(!varAbschlussFrage && (Coalesce(varPruefer.Email; "") = "" || Coalesce(varPruefer.Name; "") = "");
+        Notify("Kein Prüfer gewählt. Bitte auf der Startseite oben rechts den Prüfer wählen."; NotificationType.Warning);
+        !varAbschlussFrage;
- {Title: m.Title; DurchfuehrungID: varDurchID; PruefpunktID: m.PruefpunktID; RundgangName: varDurch.RundgangName; BereichName: m.BereichName; Kategor …
+ {Title: m.Title; DurchfuehrungID: varDurchID; PruefpunktID: m.PruefpunktID; RundgangName: varDurch.RundgangName; BereichName: m.BereichName; Kategor …
- IfError(Patch(RG_Durchfuehrungen; LookUp(RG_Durchfuehrungen; ID = varDurchID); {Status: stAbgeschlossen; EndeZeit: Now(); AnzahlNIO: CountRows(colMaengelSol …
+ IfError(Patch(RG_Durchfuehrungen; LookUp(RG_Durchfuehrungen; ID = varDurchID); {Status: stAbgeschlossen; EndeZeit: Now(); AnzahlNIO: CountRows(colMaengelSol …
```

**Kurz erklärt:** Ohne Prüfer kein Abschluss (Meldung). Mangel `FestgestelltVon` und `UnterschriftName` = gewählte Person. **Kein Zurücksetzen nach dem Abschluss** (Antwort 3: nur beim Start fragen). Unterschrift, A17-Korrektur und alles andere unverändert.

**Nachprüfen:** endet auf `)`

### A3.9 · `lblRuUText.Text`

**Pfad:** `scrRundgang › conRuUnterschrift › conRuUKarte › lblRuUText` → Text

```
"Mit der Unterschrift schließt " & varPruefer.Name & " den Rundgang ab. Danach sind keine Änderungen mehr möglich."
```

```diff
-"Mit der Unterschrift schließt " & User().FullName & " den Rundgang ab. Danach sind keine Änderungen mehr möglich."
+"Mit der Unterschrift schließt " & varPruefer.Name & " den Rundgang ab. Danach sind keine Änderungen mehr möglich."
```

**Kurz erklärt:** Name der gewählten Person im Unterschrift-Fenster.

**Nachprüfen:** endet auf `varPruefer.Name & " den Rundgang ab. Danach sind keine Änderungen mehr möglich."`

### A3.10 · `lblRuUName.Text`

**Pfad:** `scrRundgang › conRuUnterschrift › conRuUKarte › lblRuUName` → Text

```
varPruefer.Name & "  ·  " & Text(Today(); "dd.mm.yyyy")
```

```diff
-User().FullName & "  ·  " & Text(Today(); "dd.mm.yyyy")
+varPruefer.Name & "  ·  " & Text(Today(); "dd.mm.yyyy")
```

**Kurz erklärt:** Name unter der Unterschrift = gewählte Person.

**Nachprüfen:** endet auf `varPruefer.Name & "  ·  " & Text(Today(); "dd.mm.yyyy")`

## Teil B – Builder

### B0 – Daten

1. Daten → Daten hinzufügen → SharePoint → IMS+ → **`RG_Pruefer`**.
2. Daten → Daten hinzufügen → **Office 365-Benutzer**. Danach **Vorab-Test V1** im Builder.
Reihenfolge: zuerst **B1.2 `scrPruefer`**, dann B1.1 `btnKoPruefer` (der Knopf springt auf den Bildschirm und ist sonst rot).

### B1.1 – neues Steuerelement `btnKoPruefer`

**Wo hin:** **`conKoKopf`** markieren → Strg+V.

```yaml
- btnKoPruefer:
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
      OnSelect: =If(!varIsLoading, Navigate(scrPruefer, ScreenTransition.None))
      PressedColor: =Color.White
      PressedFill: =RGBA(255, 255, 255, 0.32)
      RadiusBottomLeft: =6
      RadiusBottomRight: =6
      RadiusTopLeft: =6
      RadiusTopRight: =6
      Size: =14
      Text: ="👤 Prüfer ›"
      Width: =180
      X: =Parent.Width - 196
      Y: =12
```

### B1.2 – neuer Bildschirm `scrPruefer`

**Wo hin:** einen Bildschirm markieren → Strg+V.

```yaml
Screens:
  scrPruefer:
    Properties:
      Fill: =clrHintergrund
      OnVisible: |-
        =Set(varIsLoading, true);
        Set(varLadeText, "");
        Refresh(RG_Pruefer);
        ClearCollect(colPfAlle, ShowColumns(RG_Pruefer, ID, Title, Email, Aktiv));
        Reset(txtPfSuche);
        Set(varIsLoading, false)
    Children:
      - conPfKopf:
          Control: GroupContainer@1.5.0
          Variant: ManualLayout
          Properties:
            BorderThickness: =0
            Fill: =clrPrimaer
            Height: =64
            Width: =Parent.Width
          Children:
            - btnPfZurueck:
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
                  OnSelect: =If(!varIsLoading, Navigate(scrKontakte, ScreenTransition.None))
                  PressedColor: =Color.White
                  PressedFill: =RGBA(255, 255, 255, 0.32)
                  RadiusBottomLeft: =6
                  RadiusBottomRight: =6
                  RadiusTopLeft: =6
                  RadiusTopRight: =6
                  Size: =14
                  Text: ="← Ansprechpartner"
                  Width: =210
                  X: =16
                  Y: =12
            - lblPfTitelKopf:
                Control: Label@2.5.1
                Properties:
                  Color: =Color.White
                  Font: =Font.'Segoe UI'
                  FontWeight: =FontWeight.Semibold
                  Height: =64
                  Size: =20
                  Text: ="Prüfer"
                  Width: =600
                  X: =242
                  Y: =0
      - lblPfHilfe:
          Control: Label@2.5.1
          Properties:
            Color: =clrTextGrau
            Font: =Font.'Segoe UI'
            Height: =44
            Size: =13
            Text: |-
              ="Diese Personen erscheinen in der Rundgang-App zum Antippen. Jeder Mitarbeiter darf prüfen: Vertretungen sucht der Prüfer dort selbst, sie kommen dann automatisch hierher. Nicht mehr gebraucht: auf „inaktiv“ tippen (nicht löschen)."
            Width: =Parent.Width - 48
            X: =24
            Y: =72
      - galPf:
          Control: Gallery@2.15.0
          Variant: Vertical
          Properties:
            AccessibleLabel: ="Prüfer"
            Height: =Parent.Height - 140
            Items: =Sort(colPfAlle, If(Coalesce(Aktiv, false), "0", "1") & Lower(Title))
            ShowScrollbar: =true
            TemplatePadding: =0
            TemplateSize: =60
            Width: =620
            X: =24
            Y: =124
          Children:
            - lblPfName:
                Control: Label@2.5.1
                Properties:
                  Color: =If(Coalesce(ThisItem.Aktiv, false), clrText, clrTextGrau)
                  Font: =Font.'Segoe UI'
                  Height: =Parent.TemplateHeight - 4
                  Size: =14
                  Text: =Coalesce(ThisItem.Title, "(ohne Namen)") & "  ·  " & Coalesce(ThisItem.Email, "")
                  Width: =Parent.TemplateWidth - 160
                  Wrap: =false
                  X: =12
                  Y: =0
            - btnPfAktiv:
                Control: Classic/Button@2.2.0
                Properties:
                  BorderColor: =clrPrimaer
                  BorderThickness: =1
                  Color: =clrPrimaer
                  DisabledBorderColor: =clrGesperrtHell
                  DisabledColor: =clrGesperrt
                  DisabledFill: =clrGesperrtHell
                  DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
                  Fill: =If(Coalesce(ThisItem.Aktiv, false), clrPrimaerHell, clrKarte)
                  Font: =Font.'Segoe UI'
                  Height: =40
                  HoverColor: =clrPrimaer
                  HoverFill: =clrPrimaerHell
                  OnSelect: |-
                    =If(!varIsLoading && Now() >= varSperreBis,
                        Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));
                        Set(varPatchFehler, false);
                        IfError(Patch(RG_Pruefer, LookUp(RG_Pruefer, ID = ThisItem.ID), {Aktiv: !Coalesce(ThisItem.Aktiv, false)}), Set(varPatchFehler, true));
                        If(varPatchFehler,
                            Notify("Nicht gespeichert. Bitte erneut versuchen.", NotificationType.Error),
                            Patch(colPfAlle, LookUp(colPfAlle, ID = ThisItem.ID), {Aktiv: !Coalesce(ThisItem.Aktiv, false)})
                        )
                    )
                  PressedColor: =clrPrimaer
                  PressedFill: =clrPrimaerHell
                  RadiusBottomLeft: =6
                  RadiusBottomRight: =6
                  RadiusTopLeft: =6
                  RadiusTopRight: =6
                  Size: =13
                  Text: =If(Coalesce(ThisItem.Aktiv, false), "aktiv", "inaktiv")
                  Width: =128
                  X: =Parent.TemplateWidth - 140
                  Y: =8
      - lblPfLeer:
          Control: Label@2.5.1
          Properties:
            Color: =clrTextGrau
            Font: =Font.'Segoe UI'
            Height: =48
            Size: =13
            Text: ="Noch keine Prüfer. Rechts nach Namen suchen."
            Visible: =IsEmpty(colPfAlle) && !varIsLoading
            Width: =620
            X: =24
            Y: =134
      - lblPfSuchT:
          Control: Label@2.5.1
          Properties:
            Color: =clrText
            Font: =Font.'Segoe UI'
            FontWeight: =FontWeight.Semibold
            Height: =24
            Size: =13
            Text: ="Person aus dem Firmenverzeichnis hinzufügen"
            Width: =Parent.Width - 692
            X: =668
            Y: =124
      - txtPfSuche:
          Control: Classic/TextInput@2.3.2
          Properties:
            AccessibleLabel: ="Name suchen"
            BorderColor: =clrRahmen
            Color: =clrText
            Default: =""
            DelayOutput: =true
            DisplayMode: =If(varIsLoading, DisplayMode.View, DisplayMode.Edit)
            Fill: =clrKarte
            FocusedBorderColor: =clrPrimaer
            Font: =Font.'Segoe UI'
            Height: =44
            HintText: ="Name eingeben (mind. 3 Buchstaben)"
            HoverBorderColor: =clrPrimaer
            OnChange: =false
            Size: =14
            Width: =Parent.Width - 692
            X: =668
            Y: =152
      - galPfSuche:
          Control: Gallery@2.15.0
          Variant: Vertical
          Properties:
            AccessibleLabel: ="Suchergebnisse"
            Height: =Parent.Height - 220
            Items: |-
              =If(Len(Trim(txtPfSuche.Text)) >= 3, Filter('Office365-Benutzer'.SearchUserV2({searchTerm: Trim(txtPfSuche.Text), top: 15, isSearchTermRequired: true}).value, !IsBlank(Mail) && AccountEnabled))
            ShowScrollbar: =true
            TemplatePadding: =0
            TemplateSize: =56
            Width: =Parent.Width - 692
            X: =668
            Y: =204
          Children:
            - btnPfNeu:
                Control: Classic/Button@2.2.0
                Properties:
                  Align: =Align.Left
                  BorderColor: =clrPrimaer
                  BorderThickness: =1
                  Color: =clrPrimaer
                  DisabledBorderColor: =clrGesperrtHell
                  DisabledColor: =clrGesperrt
                  DisabledFill: =clrGesperrtHell
                  DisplayMode: =If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)
                  Fill: =clrKarte
                  Font: =Font.'Segoe UI'
                  Height: =48
                  HoverColor: =clrPrimaer
                  HoverFill: =clrPrimaerHell
                  OnSelect: |-
                    =If(!varIsLoading && Now() >= varSperreBis,
                        Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));
                        With({e: Lower(ThisItem.Mail), n: Coalesce(ThisItem.DisplayName, ThisItem.Mail), alt: LookUp(colPfAlle, Lower(Email) = Lower(ThisItem.Mail))},
                            Set(varPatchFehler, false);
                            If(IsBlank(alt),
                                If(IsError(Patch(RG_Pruefer, Defaults(RG_Pruefer), {Title: n, Email: e, Aktiv: true})), Set(varPatchFehler, true)),
                                !Coalesce(alt.Aktiv, false),
                                If(IsError(Patch(RG_Pruefer, LookUp(RG_Pruefer, ID = alt.ID), {Aktiv: true})), Set(varPatchFehler, true))
                            );
                            Refresh(RG_Pruefer);
                            ClearCollect(colPfAlle, ShowColumns(RG_Pruefer, ID, Title, Email, Aktiv));
                            If(varPatchFehler, Notify("Nicht gespeichert. Bitte erneut versuchen.", NotificationType.Error), Notify(n & " ist in der Prüferliste.", NotificationType.Success))
                        )
                    )
                  PaddingLeft: =12
                  PressedColor: =clrPrimaer
                  PressedFill: =clrPrimaerHell
                  RadiusBottomLeft: =6
                  RadiusBottomRight: =6
                  RadiusTopLeft: =6
                  RadiusTopRight: =6
                  Size: =13
                  Text: ="+ " & Coalesce(ThisItem.DisplayName, ThisItem.Mail) & If(Coalesce(ThisItem.Department, "") = "", "", "  ·  " & ThisItem.Department)
                  Width: =Parent.TemplateWidth
                  X: =0
                  Y: =4
      - conPfLaden:
          Control: GroupContainer@1.5.0
          Variant: ManualLayout
          Properties:
            BorderThickness: =0
            Fill: =RGBA(255, 255, 255, 0.7)
            Height: =Parent.Height
            Visible: =varIsLoading
            Width: =Parent.Width
          Children:
            - btnPfLadenSperre:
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
            - lblPfLadenText:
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
```

## Test

| # | Schritt | erwartet |
|---|---|---|
| T1 | DEV neu starten | Vollbild „Wer prüft?“; ohne Auswahl geht nichts, „Schließen“ ist nicht da |
| T2 | „Andere Person suchen“: 3 Buchstaben eines Kollegen | Treffer mit Abteilung; antippen → Startseite, oben „Name · wechseln ›“; Kollege steht in `RG_Pruefer` (mit Namen) |
| T3 | Name oben antippen → anderen wählen | Wechsel ohne Neustart; „Schließen“ sichtbar, solange ein Prüfer gewählt ist |
| T4 | Rundgang starten, Kategorie speichern | `PrueferName`/`PrueferEmail` = gewählte Person, `Geraetekonto` = Gerätekonto; nur Kategorien mit aktivem Prüfpunkt (Paket 26 bleibt) |
| T5 | „Rundgang abschließen“ | Unterschrift-Fenster mit dem Namen der gewählten Person |
| T6 | Unterschreiben und abschließen | Protokoll mit Unterschrift und Name der gewählten Person; Mängel `FestgestelltVon` = ihre E-Mail |
| T7 | Zurück zur Startseite | **Kein** „Wer prüft?“: oben steht weiter derselbe Name (Antwort 3) |
| T8 | App ganz beenden (Tablet: aus der Liste der offenen Apps wegwischen; Browser: Seite neu laden) und neu öffnen | „Wer prüft?“ erscheint wieder (nur Minimieren startet die App nicht neu) |
| T9 | Builder › Ansprechpartner › 👤 Prüfer: Person suchen, „+“; Eintrag inaktiv | Suchfeld ist bedienbar (A18); erscheint/verschwindet in der App-Auswahl (nach Neustart) |
| T10 | Mitten im Lauf Prüfer wechseln, Kategorie speichern | neue Kategorie mit neuem Prüfer, ältere behalten ihren; Unterschrift leistet, wer abschließt |
| T11 | Kritischer Mangel → „Bescheid gegeben“ | `KritischVon` = gewählte Person |
| T12 | Admin-Funktionen (Testmodus usw.) | hängen weiter am angemeldeten Konto, nicht am gewählten Prüfer |
| T13 | Startseite: „Weiter ›“ im roten Hinweis direkt nach dem Start | erst „Wer prüft?“, der Hinweis liegt darunter |
| T14 (A20) | In SharePoint bei einem Prüfer `Title` auf ein Leerzeichen setzen (Pflichtspalte), App neu starten | dieser Eintrag erscheint **nicht** in der Liste; ein Prüfer ohne Namen kann nicht gewählt werden, „Schließen“ bleibt weg. Danach `Title` wieder eintragen |
| T15 | Builder: Prüfer auf „inaktiv“, DEV neu starten | erscheint nicht mehr in der Liste. Über „Andere Person suchen“ gewählt → wird wieder aktiv (in `RG_Pruefer` und im Builder) |

Alle Tests immer ab der Startseite (`scrStart`) beginnen, in Studio also nicht direkt auf einem anderen Bildschirm in die Vorschau gehen – sonst ist kein Prüfer gewählt.

## Rückweg

Reihenfolge, sonst wird es rot: 1. Vorher-Fassungen aus dem Anhang einsetzen (alle 10 DEV-Properties). 2. `conPwWahl` (DEV) bzw. `btnKoPruefer`, dann `scrPruefer` (Builder) löschen. 3. Zuletzt die Datenquellen `RG_Pruefer` und Office 365-Benutzer entfernen (= Stand Paket 25/26). Teil 0 bleibt.

## Nachprüf-Liste (A19) – nach dem Einsetzen jede Zeile in Studio vergleichen

Alle Formeln stehen zusätzlich als Dateien in `pakete/paket28_formeln/` (eine Datei je Property, deutsch).

| Property | beginnt mit | enthält | endet auf |
|---|---|---|---|
| `DEV App.OnStart` | `Set(varHeute; Today());; Set(varTag; Today())` | `Set(varPruefer` | `chriftBild; "");; Set(varUnterschriftUrl; "")` |
| `DEV scrStart.OnVisible` | `Set(varIsLoading; true);; Set(varAusArchiv; f` | `ShowColumns(RG_Pruefer; ID; Title; Email; Aktiv)` | `; Email; Aktiv)) );; Select(btnStartTagLaden)` |
| `DEV lblStartNutzer.Text` | `If((Coalesce(varPruefer.Email; "") = "" \|\| Co` | `wechseln ›` | `ln ›") & If(cfgTestmodus; " · TESTMODUS"; "")` |
| `DEV lblStartNutzer.OnSelect` | `If(!varIsLoading; Set(varPrWahl; true))` | `Set(varPrWahl; true)` | `If(!varIsLoading; Set(varPrWahl; true))` |
| `DEV btnRgAktion.OnSelect` | `If((Coalesce(varPruefer.Email; "") = "" \|\| Co` | `Geraetekonto: User().Email` | `Unit.Seconds));; Set(varIsLoading; false) ) )` |
| `DEV btnKaSpeichern.OnSelect` | `If( varRueckPP > 0 \|\| varKritPP > 0; Notify("` | `PrueferEmail: varPruefer.Email` | `meUnit.Seconds));; Set(varIsLoading; false) )` |
| `DEV btnKaKritOk.OnSelect` | `If(LookUp(colAntworten; PruefpunktID = varKri` | `KritischVon: varPruefer.Name` | `; Set(varKritPP; 0);; Set(varGeaendert; true)` |
| `DEV btnRuAbschluss.OnSelect` | `If(!varIsLoading && Now() >= varSperreBis; If` | `UnterschriftName: varPruefer.Name` | `Unit.Seconds));; Set(varIsLoading; false) ) )` |
| `DEV lblRuUText.Text` | `"Mit der Unterschrift schließt " & varPruefer` | `varPruefer.Name` | `. Danach sind keine Änderungen mehr möglich."` |
| `DEV lblRuUName.Text` | `varPruefer.Name & " · " & Text(Today(); "dd.m` | `varPruefer.Name` | `er.Name & " · " & Text(Today(); "dd.mm.yyyy")` |
| `DEV conPwWahl.Visible` | `varPrWahl \|\| (Coalesce(varPruefer.Email; "") ` | `varPrWahl \|\|` | `) = "" \|\| Coalesce(varPruefer.Name; "") = "")` |
| `DEV btnPwZu.Visible` | `!(Coalesce(varPruefer.Email; "") = "" \|\| Coal` | `!(Coalesce(varPruefer.Email` | `) = "" \|\| Coalesce(varPruefer.Name; "") = "")` |
| `DEV btnPwZu.DisplayMode` | `If((Coalesce(varPruefer.Email; "") = "" \|\| Co` | `DisplayMode.Disabled` | `ding; DisplayMode.Disabled; DisplayMode.Edit)` |
| `DEV galPwSuche.Items` | `If(varPrWahl \|\| (Coalesce(varPruefer.Email; "` | `'Office365-Benutzer'.SearchUserV2` | `}).value; !IsBlank(Mail) && AccountEnabled)))` |
| `DEV btnPwName.OnSelect` | `If(!varIsLoading && Now() >= varSperreBis; Se` | `Set(varPruefer` | `; Reset(txtPwSuche);; Set(varPrWahl; false) )` |
| `DEV btnPwTreffer.OnSelect` | `If(!varIsLoading && Now() >= varSperreBis; Se` | `Patch(RG_Pruefer` | `; Reset(txtPwSuche);; Set(varPrWahl; false) )` |
| `DEV txtPwSuche.DisplayMode` | `If(varIsLoading; DisplayMode.View; DisplayMod` | `If(varIsLoading` | `sLoading; DisplayMode.View; DisplayMode.Edit)` |
| `DEV galPwListe.Items` | `Sort(Filter(colPrueferAlle; Coalesce(Aktiv; f` | `Trim(Coalesce(Title` | `im(Coalesce(Title; "")) <> ""); Lower(Title))` |
| `DEV btnPwZu.OnSelect` | `If(!((Coalesce(varPruefer.Email; "") = "" \|\| ` | `Set(varPrWahl; false)` | `efer.Name; "") = "")); Set(varPrWahl; false))` |
| `DEV lblPwHinweis.Text` | `"Bitte deinen Namen antippen. Er gilt, bis du` | `oder die App neu startest` | `„wechseln“ tippst oder die App neu startest."` |
| `Builder scrPruefer.OnVisible` | `Set(varIsLoading; true);; Set(varLadeText; ""` | `ShowColumns(RG_Pruefer` | ` Reset(txtPfSuche);; Set(varIsLoading; false)` |
| `Builder galPfSuche.Items` | `If(Len(Trim(txtPfSuche.Text)) >= 3; Filter('O` | `'Office365-Benutzer'.SearchUserV2` | `e}).value; !IsBlank(Mail) && AccountEnabled))` |
| `Builder txtPfSuche.DisplayMode` | `If(varIsLoading; DisplayMode.View; DisplayMod` | `If(varIsLoading` | `sLoading; DisplayMode.View; DisplayMode.Edit)` |
| `Builder btnPfNeu.OnSelect` | `If(!varIsLoading && Now() >= varSperreBis; Se` | `If(IsError(Patch(RG_Pruefer` | `Prüferliste."; NotificationType.Success)) ) )` |
| `Builder btnPfAktiv.OnSelect` | `If(!varIsLoading && Now() >= varSperreBis; Se` | `Patch(colPfAlle` | `Aktiv: !Coalesce(ThisItem.Aktiv; false)}) ) )` |
| `Builder btnKoPruefer.OnSelect` | `If(!varIsLoading; Navigate(scrPruefer; Screen` | `Navigate(scrPruefer` | ` Navigate(scrPruefer; ScreenTransition.None))` |

Danach veröffentlichen und **beide Apps exportieren** – ich gleiche maschinell gegen den Soll-Stand ab.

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
Set(varUnterschriftOffen; false);;
Set(varUnterschriftDa; false);;
Set(varUnterschriftBild; "");;
Set(varUnterschriftUrl; "")
```

**Rundgang DEV `scrStart.OnVisible` vorher**

```
Set(varIsLoading; true);;
Set(varAusArchiv; false);;
If(IsBlank(varHeute) || varHeute <> Today(); Set(varHeute; Today());; Set(varTag; Today()));;
Set(varTagText; Text(varTag; "yyyy-mm-dd"));;
Concurrent(
    ClearCollect(colRundgaenge; Filter(RG_Rundgaenge; Aktiv = true));
    ClearCollect(colPlan; Filter(RG_Plan; Aktiv = true))
);;
Select(btnStartTagLaden)
```

**Rundgang DEV `lblStartNutzer.Text` vorher**

```
User().FullName & If(cfgTestmodus; "  ·  TESTMODUS"; "")
```

**Rundgang DEV `lblStartNutzer.OnSelect` vorher**

```
false
```

**Rundgang DEV `btnRgAktion.OnSelect` vorher**

```
If(!varIsLoading && Now() >= varSperreBis;
    Set(varIsLoading; true);;
    Set(varPatchFehler; false);;
    Set(varRgID; ThisItem.ID);;
    Set(varSchluessel; "R" & ThisItem.ID & "-" & varTagText);;
    Refresh(RG_Durchfuehrungen);;
    Set(varDurchID; Coalesce(LookUp(RG_Durchfuehrungen; Title = varSchluessel).ID; 0));;
    If(varDurchID = 0;
        If(DateDiff(varTag; varHeute; TimeUnit.Days) < 0 || DateDiff(varTag; varHeute; TimeUnit.Days) > cfgNachholTage;
            Notify("Für diesen Tag kann kein Rundgang gestartet werden."; NotificationType.Error);
            With({b: Filter(RG_Bereiche; RundgangID = varRgID && Aktiv = true); k1: Filter(RG_Kategorien; RundgangID = varRgID && Aktiv = true); p1: ShowColumns(Filter(RG_Pruefpunkte; RundgangID = varRgID && Aktiv = true); KategorieID)};
            With({k: If(IsEmpty(k1); Filter(RG_Kategorien; Aktiv = true); k1)};
                With({kk: Sort(AddColumns(Filter(k As kat; CountRows(Filter(b As be; be.ID = kat.BereichID)) > 0 && (IsEmpty(p1) || !IsBlank(LookUp(p1 As pp; pp.KategorieID = kat.ID)))); BReihe; LookUp(b As be2; be2.ID = BereichID).RgReihenfolge; BName; If(Coalesce(LookUp(b As be3; be3.ID = BereichID).Ausblenden; false); ""; LookUp(b As be4; be4.ID = BereichID).Title)); BReihe * 10000 + RgReihenfolge)};
                    ClearCollect(colKatBau; ForAll(Sequence(CountRows(kk)) As s; With({z: Index(kk; s.Value)}; {KategorieID: z.ID; Position: s.Value; BereichName: z.BName; KategorieName: z.Title})))
                )
            )
            );;
            If(CountRows(colKatBau) = 0;
                Notify("Für diesen Rundgang sind keine aktiven Kategorien hinterlegt."; NotificationType.Error);
                IfError(
                    Patch(RG_Durchfuehrungen; Defaults(RG_Durchfuehrungen); {Title: varSchluessel; RundgangID: varRgID; RundgangName: ThisItem.Title; TagText: varTagText; KW: ISOWeekNum(varTag); Wochentag: Weekday(varTag; StartOfWeek.Monday); Status: stInArbeit; AnzahlKategorien: CountRows(colKatBau); KategorieListe: JSON(colKatBau; JSONFormat.Compact); PrueferEmail: User().Email; PrueferName: User().FullName; StartZeit: Now(); TestDatensatz: Coalesce(ThisItem.Testrundgang; false)});
                    Set(varPatchFehler; true)
                );;
                Refresh(RG_Durchfuehrungen);;
                Set(varDurchID; Coalesce(LookUp(RG_Durchfuehrungen; Title = varSchluessel).ID; 0));;
                If(varDurchID = 0; Notify("Der Rundgang konnte nicht gestartet werden. Bitte erneut versuchen." & If(varPatchFehler; " (SharePoint hat einen Schreibfehler gemeldet – Verbindung prüfen.)"; ""); NotificationType.Error))
            )
        )
    );;
    If(varDurchID > 0; Navigate(scrRundgang; ScreenTransition.None));;
    Set(varSperreBis; DateAdd(Now(); 2; TimeUnit.Seconds));;
    Set(varIsLoading; false)
)
```

**Rundgang DEV `btnKaSpeichern.OnSelect` vorher**

```
If(
    varRueckPP > 0 || varKritPP > 0;
        Notify("Bitte zuerst die offene Frage im Fenster beantworten."; NotificationType.Warning);
    Value(lblKaFehlendAnzahl.Text) > 0;
        Set(varZeigeFehlend; true);;
        Set(varSprungRec; First(Filter(Sort(Filter(colAntworten; !Inaktiv); Reihenfolge) As a; If(varNurLesen; !a.Ausgeblendet; With({b: LookUp(colAntworten As b0; b0.PruefpunktID = a.BedID)}; fnSichtbar(a.BedID; a.BedWert; !IsBlank(b); b.BedID; b.Inaktiv; b.Typ; b.Auswahl; b.Bewertung; b.WertText; b.WertZahl))) && fnFehlt(a.Typ; a.Pflicht; a.Bewertung; a.WertText; a.WertZahl; a.Kommentar; a.FotoModus; CountRows(Filter(colFotos; PruefpunktID = a.PruefpunktID && !Uebernommen)) + fnLinkAnzahl(a.Fotos); a.KommentarPflicht; a.Grenzmodus; a.MinWert; a.MaxWert; a.Kritisch && !a.KritischOk))));;
        Set(varKritPP; Coalesce(First(Sort(Filter(colAntworten As a; !a.Inaktiv && a.Bewertung = "NIO" && a.Kritisch && !a.KritischOk && If(varNurLesen; !a.Ausgeblendet; With({b: LookUp(colAntworten As b0; b0.PruefpunktID = a.BedID)}; fnSichtbar(a.BedID; a.BedWert; !IsBlank(b); b.BedID; b.Inaktiv; b.Typ; b.Auswahl; b.Bewertung; b.WertText; b.WertZahl)))); Reihenfolge)).PruefpunktID; 0));;
        Reset(galKaPruefpunkte);
    !varIsLoading && Now() >= varSperreBis;
        Set(varIsLoading; true);;
        Set(varPatchFehler; false);;
        Concurrent(Refresh(RG_Durchfuehrungen); Refresh(RG_KategorieErgebnisse));;
        Concurrent(
            ClearCollect(colErledigt; ShowColumns(Filter(RG_KategorieErgebnisse; DurchfuehrungID = varDurchID); ID; KategorieID; AnzahlNIO; GespeichertAm; PrueferName));
            Set(varDurch; LookUp(RG_Durchfuehrungen; ID = varDurchID))
        );;
        With({durch: varDurch; erg: LookUp(RG_KategorieErgebnisse; Title = varSchluesselK)};
            If(
                CountRows(Filter(colAntworten; !Inaktiv)) = 0;
                    Notify("Diese Kategorie hat keine aktiven Prüfpunkte. Bitte die Stammdaten prüfen lassen."; NotificationType.Error);
                Value(lblKaFehlendAnzahl.Text) > 0;
                    Notify("Bitte noch ausfüllen: " & lblKaFehlend.Text; NotificationType.Warning);
                durch.Status <> stInArbeit;
                    Notify("Der Rundgang ist nicht mehr in Arbeit – Änderungen sind nicht möglich."; NotificationType.Error);
                !IsBlank(erg) && erg.GespeichertAm <> varGespeichertBeimOeffnen;
                    Notify("Diese Kategorie wurde inzwischen von " & erg.PrueferName & " gespeichert. Bitte zurück und neu öffnen."; NotificationType.Error);
                ClearCollect(colVersteckt; ShowColumns(Filter(colAntworten As a; !a.Inaktiv && !(If(varNurLesen; !a.Ausgeblendet; With({b: LookUp(colAntworten As b0; b0.PruefpunktID = a.BedID)}; fnSichtbar(a.BedID; a.BedWert; !IsBlank(b); b.BedID; b.Inaktiv; b.Typ; b.Auswahl; b.Bewertung; b.WertText; b.WertZahl))))); PruefpunktID));;
                ClearCollect(colFotoNeu; Filter(colFotos As f0; IsBlank(f0.Url) && With({a: LookUp(colAntworten As a0; a0.PruefpunktID = f0.PruefpunktID)}; !(a.PruefpunktID in colVersteckt.PruefpunktID) && fnFotoNeuErlaubt(a.Bewertung; a.FotoModus))));;
                ForAll(colFotoNeu As f;
                    Patch(colFotos; LookUp(colFotos; Nr = f.Nr);
                        {Url: With({ordner: fnArchivOrdner(durch.TagText; durch.TestDatensatz) & "/" & durch.Title}; If(IsError(aRG_Foto_hochladen.Run({contentBytes: f.Bild; name: f.Datei}; f.Datei; ordner; varDurchID; f.PruefpunktID; durch.TestDatensatz)); ""; fnSpUrl("RG_Fotos"; ordner & "/" & f.Datei)))})
                );;
                If(CountRows(Filter(colFotos As f1; IsBlank(f1.Url) && With({a: LookUp(colAntworten As a1; a1.PruefpunktID = f1.PruefpunktID)}; !(a.PruefpunktID in colVersteckt.PruefpunktID) && fnFotoNeuErlaubt(a.Bewertung; a.FotoModus)))) > 0;
                    Notify(CountRows(Filter(colFotos As f2; IsBlank(f2.Url) && With({a: LookUp(colAntworten As a2; a2.PruefpunktID = f2.PruefpunktID)}; !(a.PruefpunktID in colVersteckt.PruefpunktID) && fnFotoNeuErlaubt(a.Bewertung; a.FotoModus)))) & " Foto(s) konnten nicht hochgeladen werden. Bitte „Speichern“ erneut tippen."; NotificationType.Error);
                    ForAll(Distinct(Filter(colFotos; !Uebernommen && !IsBlank(Url) && !(PruefpunktID in colVersteckt.PruefpunktID)); PruefpunktID) As d;
                        Patch(colAntworten; LookUp(colAntworten; PruefpunktID = d.Value);
                            {Fotos: With({alt: LookUp(colAntworten; PruefpunktID = d.Value).Fotos; neu: Concat(Filter(colFotos; PruefpunktID = d.Value && !Uebernommen && !IsBlank(Url)); Url; " | ")};
                                If(IsBlank(alt); neu; alt & " | " & neu))})
                    );;
                    UpdateIf(colFotos; !Uebernommen && !IsBlank(Url) && !(PruefpunktID in colVersteckt.PruefpunktID); {Uebernommen: true});;
                    UpdateIf(colAntworten; !Inaktiv && !fnKommentarNoetig(Typ; Bewertung; WertText; WertZahl; KommentarPflicht; Grenzmodus; MinWert; MaxWert); {Kommentar: ""});;
                    UpdateIf(colAntworten; !Inaktiv; {Warnung: Typ = "ZAHL" && Grenzmodus = "Warnen" && fnAusserhalb(WertZahl; MinWert; MaxWert)});;
                    ClearCollect(colSpeichern; ForAll(Filter(colAntworten; !Inaktiv) As r; If(r.PruefpunktID in colVersteckt.PruefpunktID; Patch(r; {Bewertung: ""; WertText: ""; WertZahl: Blank(); Kommentar: ""; Fotos: ""; Warnung: false; Ausgeblendet: true}); Patch(r; {Ausgeblendet: false}))));;
                    ClearCollect(colAbsTmp; ShowColumns(Filter(colSpeichern; !Inaktiv && !Ausgeblendet && Abschnitt <> ""); PruefpunktID; Reihenfolge; Abschnitt));;
                    UpdateIf(colSpeichern; AbsKopf; {AbsKopf: false});;
                    ForAll(colAbsTmp As t;
                        Patch(colSpeichern; LookUp(colSpeichern; PruefpunktID = t.PruefpunktID);
                            {AbsKopf: t.Reihenfolge * 1000000 + t.PruefpunktID = Min(Filter(colAbsTmp As u; Lower(u.Abschnitt) = Lower(t.Abschnitt)); Reihenfolge * 1000000 + PruefpunktID)}
                        )
                    );;
                    Set(varAntwortJSON; JSON(ShowColumns(colSpeichern; PruefpunktID; Frage; Typ; Bewertung; WertZahl; WertText; Einheit; Kommentar; Fotos; Warnung; Ausgeblendet; Abschnitt; AbsKopf; Kritisch; KritischOk; KritischZeit; KritischVon; TextIO; TextNIO; Letzter; LetzterTag; AbwText); JSONFormat.Compact));;
                    IfError(
                        Patch(RG_KategorieErgebnisse; If(IsBlank(erg); Defaults(RG_KategorieErgebnisse); erg);
                            {Title: varSchluesselK; DurchfuehrungID: varDurchID; TagText: durch.TagText; KategorieID: varKatID; Position: varKatPos; BereichName: varBereichName; KategorieName: varKatName; Antworten: varAntwortJSON; AnzahlNIO: CountRows(Filter(colSpeichern; Bewertung = "NIO")); PrueferEmail: User().Email; PrueferName: User().FullName; GespeichertAm: Now(); TestDatensatz: durch.TestDatensatz});
                        Set(varPatchFehler; true)
                    );;
                    Refresh(RG_KategorieErgebnisse);;
                    Set(varNachlese; LookUp(RG_KategorieErgebnisse; Title = varSchluesselK));;
                    If(varNachlese.Antworten = varAntwortJSON;
                        Set(varGeaendert; false);;
                        Clear(colFotos);;
                        Notify("Gespeichert."; NotificationType.Success);;
                        Set(varWeiter; true);;
                        Navigate(scrRundgang; ScreenTransition.None);
                        Notify("Speichern wurde nicht bestätigt. Bitte erneut tippen." & If(varPatchFehler; " (SharePoint hat einen Schreibfehler gemeldet – Verbindung prüfen.)"; ""); NotificationType.Error)
                    )
                )
            )
        );;
        Set(varSperreBis; DateAdd(Now(); 2; TimeUnit.Seconds));;
        Set(varIsLoading; false)
)
```

**Rundgang DEV `btnKaKritOk.OnSelect` vorher**

```
If(LookUp(colAntworten; PruefpunktID = varKritPP).Bewertung = "NIO"; Patch(colAntworten; LookUp(colAntworten; PruefpunktID = varKritPP); {KritischOk: true; KritischZeit: Text(Now(); "dd.mm.yyyy hh:mm"); KritischVon: User().FullName}));;
Set(varKritPP; 0);;
Set(varGeaendert; true)
```

**Rundgang DEV `btnRuAbschluss.OnSelect` vorher**

```
If(!varIsLoading && Now() >= varSperreBis;
    If(!varAbschlussFrage;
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
                                {Title: m.Title; DurchfuehrungID: varDurchID; PruefpunktID: m.PruefpunktID; RundgangName: varDurch.RundgangName; BereichName: m.BereichName; KategorieName: m.KategorieName; Frage: m.Frage; Wert: m.Wert; Kommentar: m.Kommentar; FotoUrls: m.FotoUrls; FestgestelltAm: Now(); FestgestelltVon: User().Email; Status: {Value: "Offen"}; TestDatensatz: varDurch.TestDatensatz})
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
                        IfError(Patch(RG_Durchfuehrungen; LookUp(RG_Durchfuehrungen; ID = varDurchID); {Status: stAbgeschlossen; EndeZeit: Now(); AnzahlNIO: CountRows(colMaengelSoll); UnterschriftUrl: varUnterschriftUrl; UnterschriftName: User().FullName; UnterschriftZeit: Now()}); Set(varPatchFehler; true));;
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

**Rundgang DEV `lblRuUText.Text` vorher**

```
"Mit der Unterschrift schließt " & User().FullName & " den Rundgang ab. Danach sind keine Änderungen mehr möglich."
```

**Rundgang DEV `lblRuUName.Text` vorher**

```
User().FullName & "  ·  " & Text(Today(); "dd.mm.yyyy")
```

