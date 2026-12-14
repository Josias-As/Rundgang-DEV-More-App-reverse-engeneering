# Paket 38 – Hinweistexte bei Zahlen außerhalb der Grenzen änderbar

Stand 14.12.2026. Erzeugt mit `werkzeuge/abschluss.py` und `werkzeuge/doc_abschluss.py` direkt aus den Exporten vom 14.12. (DEV 08:21, Builder 08:17). Alle Vorher-Fassungen sind zeichengleich mit diesen Exporten bzw. mit dem Stand nach Paket 37. Auftrag: `arbeit/2026-12-14_Abschlussplan/AUFTRAG_PAKETE_36-41.md`.

## Kurzfassung

- Drei neue Textspalten an `RG_Pruefpunkte`: **`TextAusserhalb`** („außerhalb, bitte begründen“), **`TextBegruendet`** („außerhalb, begründet“), **`TextUnzulaessig`** („unzulässig, bitte prüfen“). Leer = heutiger Text, also ändert sich ohne Eintrag nichts.
- **DEV** `lblKaZahlInfo` nimmt den Text aus dem Prüfpunkt, sonst den Standard. `colPP` lädt ganze Datensätze aus `RG_Pruefpunkte` (`Filter(RG_Pruefpunkte, …)` in `scrKategorie.OnVisible`), die neuen Spalten kommen also ohne Änderung am Laden mit. Das Schema von `colAntworten` bleibt gleich (kein Eingriff in die drei Zweige).
- **Builder:** Der Knopf „Verlauf/Vergleich ›“ heißt jetzt **„Vergleich/Texte ›“** und ist hell gefüllt, sobald ein eigener Text gesetzt ist. Im Fenster gibt es einen neuen Abschnitt „Hinweistexte“: bei „Hinweis + Grund“ zwei Felder (ohne Grund / mit Grund), bei „nicht speicherbar“ ein Feld (unzulässig). Bei „Mangel“ steht nur ein Hinweis. Der Platzhalter zeigt den Standardtext, höchstens 40 Zeichen.
- **Fassungs-Kopie:** Die Kopierstelle im Zeitgeber (`tmrArbeit`, neue Fassung) überträgt die drei Spalten. Die Liste „Was ist geändert“ beim Aktivieren (`galAkt`) erkennt geänderte Texte.
- **Geklärt „unzulässig“ bei Grenzmodus „Mangel“:** Bei „Mangel“ zeigt die App „außerhalb des Sollbereichs“ und legt einen Mangel an. „Unzulässig“ gibt es nur bei „nicht speicherbar“. Der Mangel-Text bleibt fest. Eine vierte Spalte wäre einfach nachzurüsten.
- Das PDF-Protokoll schreibt weiter „(außerhalb Soll, begründet)“, es bleibt also unverändert. Auftrag war nur der Text in der App.
- Umfang: Rundgang DEV 1 Properties, Builder 10 Properties, neu `lblZaTexte`, `lblZaAuss`, `txtZaAuss`, `lblZaBegr`, `txtZaBegr`, `lblZaUnzu`, `txtZaUnzu`. Generator 0 Fehler. Mutationstest 10/10 (`werkzeuge/mutation_abschluss.py`). Unabhängige Prüfung: nicht gemacht (nur nach Rückfrage). **Nicht in Studio getestet.**

## Schritt 1 – SharePoint und Daten (zuerst)

SharePoint → Liste **`RG_Pruefpunkte`** → Spalte hinzufügen → **Eine Textzeile**, dreimal: `TextAusserhalb`, `TextBegruendet`, `TextUnzulaessig` (ohne Leerzeichen und Umlaute, nicht erforderlich, kein Standardwert).

Danach **in beiden Apps**: Daten → `RG_Pruefpunkte` → **Aktualisieren**.

## Schritt 2 – Rundgang DEV: Hinweistext aus dem Prüfpunkt

### 2.1 · `lblKaZahlInfo.Text`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › lblKaZahlInfo` → Text

```
With({pt: LookUp(colPP; ID = ThisItem.PruefpunktID)}; Trim(ThisItem.Einheit & If(IsBlank(ThisItem.MinWert) && IsBlank(ThisItem.MaxWert); ""; "  ·  " & If(ThisItem.Grenzmodus = "Sperren" && fnSperreGilt(ThisItem.MinWert; ThisItem.MaxWert); "zulässig "; "Soll ") & If(IsBlank(ThisItem.MinWert); ""; "ab " & ThisItem.MinWert & " ") & If(IsBlank(ThisItem.MaxWert); ""; "bis " & ThisItem.MaxWert)) & If(ThisItem.Bewertung = "NIO"; "  ·  außerhalb des Sollbereichs"; varNurLesen; If(ThisItem.Warnung; "  ·  " & Coalesce(Trim(pt.TextBegruendet); "außerhalb, begründet"); ""); !fnAusserhalb(ThisItem.WertZahl; ThisItem.MinWert; ThisItem.MaxWert); ""; ThisItem.Grenzmodus = "Warnen"; If(Trim(ThisItem.Kommentar) = ""; "  ·  " & Coalesce(Trim(pt.TextAusserhalb); "außerhalb, bitte begründen"); "  ·  " & Coalesce(Trim(pt.TextBegruendet); "außerhalb, begründet")); ThisItem.Grenzmodus = "Sperren"; "  ·  " & Coalesce(Trim(pt.TextUnzulaessig); "unzulässig, bitte prüfen"); "")) & If(IsBlank(ThisItem.Letzter); ""; "  ·  zuletzt " & Text(ThisItem.Letzter) & If(ThisItem.LetzterTag = ""; ""; " (" & ThisItem.LetzterTag & ")")) & If(ThisItem.AbwText = ""; ""; "  ·  " & ThisItem.AbwText & If(varNurLesen || Trim(ThisItem.Kommentar) <> ""; ", begründet"; ", bitte begründen")))
```

```diff
- Trim(ThisItem.Einheit & If(IsBlank(ThisItem.MinWert) && IsBlank(ThisItem.MaxWert); ""; "  ·  " & If(ThisItem.Grenzmodus = "Sperren" && fnSperreGilt(ThisItem.MinWert; ThisItem.MaxWe …
+ With({pt: LookUp(colPP; ID = ThisItem.PruefpunktID)}; Trim(ThisItem.Einheit & If(IsBlank(ThisItem.MinWert) && IsBlank(ThisItem.MaxWert); ""; "  ·  " & If(ThisItem.Grenzmodus = "Spe …
```

**Kurz erklärt:** Gleiche Formel wie bisher, nur die drei festen Texte kommen jetzt aus dem Prüfpunkt (`pt`), leer = Standardtext. `colPP` hat die neuen Spalten schon.

**Nachprüfen:** endet auf `urLesen || Trim(ThisItem.Kommentar) <> ""; ", begründet"; ", bitte begründen")))`

## Schritt 3 – Rundgang Builder: Fenster „Verlauf, Vergleich und Hinweistexte“

### 3.1 · `conZaKarte.Height`

**Pfad:** `scrEditor › conZa › conZaKarte` → Height

```
720
```

```diff
-560
+720
```

**Kurz erklärt:** Fenster 160 px höher für den neuen Abschnitt (passt in 768).

**Nachprüfen:** endet auf `720`

### 3.2 · `lblZaTitel.Text`

**Pfad:** `scrEditor › conZa › conZaKarte › lblZaTitel` → Text

```
"Verlauf, Vergleich und Hinweistexte"
```

```diff
-"Verlauf und Vergleich"
+"Verlauf, Vergleich und Hinweistexte"
```

**Kurz erklärt:** Titel nennt den neuen Abschnitt.

**Nachprüfen:** endet auf `"Verlauf, Vergleich und Hinweistexte"`

### 3.3 · `lblZaHinweis.Y`

**Pfad:** `scrEditor › conZa › conZaKarte › lblZaHinweis` → Y

```
562
```

```diff
-396
+562
```

**Kurz erklärt:** Nach unten unter die Hinweistexte.

**Nachprüfen:** endet auf `562`

### 3.4 · `btnZaFertig.Y`

**Pfad:** `scrEditor › conZa › conZaKarte › btnZaFertig` → Y

```
662
```

```diff
-496
+662
```

**Kurz erklärt:** Nach unten.

**Nachprüfen:** endet auf `662`

### 3.5 · neues Steuerelement `lblZaTexte`

**Wo hin:** in der Strukturansicht **`scrEditor › conZa › conZaKarte`** markieren → Strg+V.

```yaml
- lblZaTexte:
    Control: Label@2.5.1
    Properties:
      Color: =clrText
      Font: =Font.'Segoe UI'
      FontWeight: =FontWeight.Semibold
      Height: =24
      Size: =14
      Text: =If(fnGrenzmodus(LookUp(colP, ID = varAuswahlID).Grenzmodus.Value) = "Mangel", "Hinweistexte nur bei „Hinweis + Grund“ oder „nicht speicherbar“", "Hinweistexte in der App (leer = Standardtext, max. 40 Zeichen)")
      Width: =572
      X: =24
      Y: =396
```

**Kurz erklärt:** Überschrift des neuen Abschnitts. Bei Grenzmodus „Mangel“ erklärt sie, warum keine Felder da sind.

### 3.6 · neues Steuerelement `lblZaAuss`

**Wo hin:** in der Strukturansicht **`scrEditor › conZa › conZaKarte`** markieren → Strg+V.

```yaml
- lblZaAuss:
    Control: Label@2.5.1
    Properties:
      Color: =clrTextGrau
      Font: =Font.'Segoe UI'
      Height: =36
      Size: =12
      Text: ="außerhalb, ohne Grund"
      Visible: =fnGrenzmodus(LookUp(colP, ID = varAuswahlID).Grenzmodus.Value) = "Warnen"
      Width: =196
      X: =24
      Y: =430
```

### 3.7 · neues Steuerelement `txtZaAuss`

**Wo hin:** in der Strukturansicht **`scrEditor › conZa › conZaKarte`** markieren → Strg+V.

```yaml
- txtZaAuss:
    Control: Classic/TextInput@2.3.2
    Properties:
      AccessibleLabel: ="Hinweistext außerhalb, ohne Grund"
      BorderColor: =clrRahmen
      Color: =clrText
      Default: =Coalesce(LookUp(colP, ID = varAuswahlID).TextAusserhalb, "")
      DisplayMode: =If(varSchreibbar && !varIsLoading, DisplayMode.Edit, DisplayMode.View)
      Fill: =clrKarte
      FocusedBorderColor: =clrPrimaer
      Font: =Font.'Segoe UI'
      Height: =36
      HintText: ="außerhalb, bitte begründen"
      HoverBorderColor: =clrPrimaer
      MaxLength: =40
      OnChange: |-
        =If(Trim(Self.Text) <> Trim(Coalesce(LookUp(colP, ID = varAuswahlID).TextAusserhalb, "")),
            If(varSchreibbar && varAuswahlEbene = 3,
                Refresh(RG_Rundgaenge);
                Set(varEntwurfOk, varIstVorlage || Coalesce(LookUp(RG_Rundgaenge, ID = varRgID).EntwurfFassung, 0) = varFassung);
                If(!varEntwurfOk, Set(varSchreibbar, false); Notify("Dieser Entwurf ist nicht mehr offen (inzwischen aktiviert oder verworfen). Nichts wurde geändert. Bitte zur Übersicht.", NotificationType.Error));
                If(varEntwurfOk,
                    Set(varPatchFehler, false);
                    IfError(Patch(RG_Pruefpunkte, LookUp(RG_Pruefpunkte, ID = varAuswahlID && RundgangID = varRgID && Fassung = varFassung), {TextAusserhalb: Left(Trim(Self.Text), 40)}), Set(varPatchFehler, true));
                    If(varPatchFehler,
                        Notify("Nicht gespeichert. Bitte erneut versuchen.", NotificationType.Error),
                        Patch(colP, LookUp(colP, ID = varAuswahlID), LookUp(RG_Pruefpunkte, ID = varAuswahlID));
                        Set(varGespeichertText, "Gespeichert " & Text(Now(), "hh:mm:ss"))
                    )
                )
            )
        )
      Size: =14
      Visible: =fnGrenzmodus(LookUp(colP, ID = varAuswahlID).Grenzmodus.Value) = "Warnen"
      Width: =368
      X: =228
      Y: =430
```

**Kurz erklärt:** Eigener Text für „außerhalb, bitte begründen“, nur bei „Hinweis + Grund“ sichtbar. Speichert beim Verlassen des Felds wie die anderen Felder im Editor (Entwurfsprüfung, Nachlesen).

### 3.8 · neues Steuerelement `lblZaBegr`

**Wo hin:** in der Strukturansicht **`scrEditor › conZa › conZaKarte`** markieren → Strg+V.

```yaml
- lblZaBegr:
    Control: Label@2.5.1
    Properties:
      Color: =clrTextGrau
      Font: =Font.'Segoe UI'
      Height: =36
      Size: =12
      Text: ="außerhalb, mit Grund"
      Visible: =fnGrenzmodus(LookUp(colP, ID = varAuswahlID).Grenzmodus.Value) = "Warnen"
      Width: =196
      X: =24
      Y: =474
```

### 3.9 · neues Steuerelement `txtZaBegr`

**Wo hin:** in der Strukturansicht **`scrEditor › conZa › conZaKarte`** markieren → Strg+V.

```yaml
- txtZaBegr:
    Control: Classic/TextInput@2.3.2
    Properties:
      AccessibleLabel: ="Hinweistext außerhalb, mit Grund"
      BorderColor: =clrRahmen
      Color: =clrText
      Default: =Coalesce(LookUp(colP, ID = varAuswahlID).TextBegruendet, "")
      DisplayMode: =If(varSchreibbar && !varIsLoading, DisplayMode.Edit, DisplayMode.View)
      Fill: =clrKarte
      FocusedBorderColor: =clrPrimaer
      Font: =Font.'Segoe UI'
      Height: =36
      HintText: ="außerhalb, begründet"
      HoverBorderColor: =clrPrimaer
      MaxLength: =40
      OnChange: |-
        =If(Trim(Self.Text) <> Trim(Coalesce(LookUp(colP, ID = varAuswahlID).TextBegruendet, "")),
            If(varSchreibbar && varAuswahlEbene = 3,
                Refresh(RG_Rundgaenge);
                Set(varEntwurfOk, varIstVorlage || Coalesce(LookUp(RG_Rundgaenge, ID = varRgID).EntwurfFassung, 0) = varFassung);
                If(!varEntwurfOk, Set(varSchreibbar, false); Notify("Dieser Entwurf ist nicht mehr offen (inzwischen aktiviert oder verworfen). Nichts wurde geändert. Bitte zur Übersicht.", NotificationType.Error));
                If(varEntwurfOk,
                    Set(varPatchFehler, false);
                    IfError(Patch(RG_Pruefpunkte, LookUp(RG_Pruefpunkte, ID = varAuswahlID && RundgangID = varRgID && Fassung = varFassung), {TextBegruendet: Left(Trim(Self.Text), 40)}), Set(varPatchFehler, true));
                    If(varPatchFehler,
                        Notify("Nicht gespeichert. Bitte erneut versuchen.", NotificationType.Error),
                        Patch(colP, LookUp(colP, ID = varAuswahlID), LookUp(RG_Pruefpunkte, ID = varAuswahlID));
                        Set(varGespeichertText, "Gespeichert " & Text(Now(), "hh:mm:ss"))
                    )
                )
            )
        )
      Size: =14
      Visible: =fnGrenzmodus(LookUp(colP, ID = varAuswahlID).Grenzmodus.Value) = "Warnen"
      Width: =368
      X: =228
      Y: =474
```

**Kurz erklärt:** Eigener Text für „außerhalb, begründet“ (auch im abgeschlossenen Lauf).

### 3.10 · neues Steuerelement `lblZaUnzu`

**Wo hin:** in der Strukturansicht **`scrEditor › conZa › conZaKarte`** markieren → Strg+V.

```yaml
- lblZaUnzu:
    Control: Label@2.5.1
    Properties:
      Color: =clrTextGrau
      Font: =Font.'Segoe UI'
      Height: =36
      Size: =12
      Text: ="Wert unzulässig"
      Visible: =fnGrenzmodus(LookUp(colP, ID = varAuswahlID).Grenzmodus.Value) = "Sperren"
      Width: =196
      X: =24
      Y: =If(fnGrenzmodus(LookUp(colP, ID = varAuswahlID).Grenzmodus.Value) = "Sperren", 430, 518)
```

### 3.11 · neues Steuerelement `txtZaUnzu`

**Wo hin:** in der Strukturansicht **`scrEditor › conZa › conZaKarte`** markieren → Strg+V.

```yaml
- txtZaUnzu:
    Control: Classic/TextInput@2.3.2
    Properties:
      AccessibleLabel: ="Hinweistext Wert unzulässig"
      BorderColor: =clrRahmen
      Color: =clrText
      Default: =Coalesce(LookUp(colP, ID = varAuswahlID).TextUnzulaessig, "")
      DisplayMode: =If(varSchreibbar && !varIsLoading, DisplayMode.Edit, DisplayMode.View)
      Fill: =clrKarte
      FocusedBorderColor: =clrPrimaer
      Font: =Font.'Segoe UI'
      Height: =36
      HintText: ="unzulässig, bitte prüfen"
      HoverBorderColor: =clrPrimaer
      MaxLength: =40
      OnChange: |-
        =If(Trim(Self.Text) <> Trim(Coalesce(LookUp(colP, ID = varAuswahlID).TextUnzulaessig, "")),
            If(varSchreibbar && varAuswahlEbene = 3,
                Refresh(RG_Rundgaenge);
                Set(varEntwurfOk, varIstVorlage || Coalesce(LookUp(RG_Rundgaenge, ID = varRgID).EntwurfFassung, 0) = varFassung);
                If(!varEntwurfOk, Set(varSchreibbar, false); Notify("Dieser Entwurf ist nicht mehr offen (inzwischen aktiviert oder verworfen). Nichts wurde geändert. Bitte zur Übersicht.", NotificationType.Error));
                If(varEntwurfOk,
                    Set(varPatchFehler, false);
                    IfError(Patch(RG_Pruefpunkte, LookUp(RG_Pruefpunkte, ID = varAuswahlID && RundgangID = varRgID && Fassung = varFassung), {TextUnzulaessig: Left(Trim(Self.Text), 40)}), Set(varPatchFehler, true));
                    If(varPatchFehler,
                        Notify("Nicht gespeichert. Bitte erneut versuchen.", NotificationType.Error),
                        Patch(colP, LookUp(colP, ID = varAuswahlID), LookUp(RG_Pruefpunkte, ID = varAuswahlID));
                        Set(varGespeichertText, "Gespeichert " & Text(Now(), "hh:mm:ss"))
                    )
                )
            )
        )
      Size: =14
      Visible: =fnGrenzmodus(LookUp(colP, ID = varAuswahlID).Grenzmodus.Value) = "Sperren"
      Width: =368
      X: =228
      Y: =If(fnGrenzmodus(LookUp(colP, ID = varAuswahlID).Grenzmodus.Value) = "Sperren", 430, 518)
```

**Kurz erklärt:** Eigener Text für „unzulässig, bitte prüfen“, nur bei „nicht speicherbar“ sichtbar, dann ganz oben im Abschnitt.

**Nachprüfen (alle drei Felder):** `MaxLength` = 40; `OnChange` endet auf `Set(varGespeichertText; "Gespeichert " & Text(Now(); "hh:mm:ss"))))))`.

## Schritt 4 – Rundgang Builder: Knopf im Prüfpunkt-Editor

### 4.1 · `btnPZahlMehr.OnSelect`

**Pfad:** `scrEditor › conEdMitte › conEdP › btnPZahlMehr` → OnSelect

```
If(!varIsLoading;
    Reset(txtZaAbwMax);;
    Reset(txtZaTol);;
    Reset(ddZaVgl);;
    Reset(txtZaAuss);;
    Reset(txtZaBegr);;
    Reset(txtZaUnzu);;
    Set(varZaOffen; true)
)
```

```diff
+    Reset(txtZaAuss);;
+    Reset(txtZaBegr);;
+    Reset(txtZaUnzu);;
```

**Kurz erklärt:** Setzt die drei neuen Felder beim Öffnen zurück (zeigt den Stand des gewählten Prüfpunkts).

**Nachprüfen:** endet auf `)`

### 4.2 · `btnPZahlMehr.Text`

**Pfad:** `scrEditor › conEdMitte › conEdP › btnPZahlMehr` → Text

```
"Vergleich/Texte  ›"
```

```diff
-"Verlauf/Vergleich  ›"
+"Vergleich/Texte  ›"
```

**Kurz erklärt:** Neuer Name, damit man die Texte findet.

**Nachprüfen:** endet auf `"Vergleich/Texte  ›"`

### 4.3 · `btnPZahlMehr.Fill`

**Pfad:** `scrEditor › conEdMitte › conEdP › btnPZahlMehr` → Fill

```
If(!IsBlank(LookUp(colP; ID = varAuswahlID).AbwMax) || Coalesce(LookUp(colP; ID = varAuswahlID).NurSteigend; false) || Coalesce(LookUp(colP; ID = varAuswahlID).VergleichPunkt; 0) <> 0 || Len(Trim(LookUp(colP; ID = varAuswahlID).TextAusserhalb & LookUp(colP; ID = varAuswahlID).TextBegruendet & LookUp(colP; ID = varAuswahlID).TextUnzulaessig)) > 0; clrPrimaerHell; clrKarte)
```

```diff
-If(!IsBlank(LookUp(colP; ID = varAuswahlID).AbwMax) || Coalesce(LookUp(colP; ID = varAuswahlID).NurSteigend; false) || Coalesce(LookUp(colP; ID = varAuswahlID).VergleichPunkt; 0) <> 0; clrPrimaerHell; clrKarte)
+ … esce(LookUp(colP; ID = varAuswahlID).VergleichPunkt; 0) <> 0 || Len(Trim(LookUp(colP; ID = varAuswahlID).TextAusserhalb & LookUp(colP; ID = varAuswahlID).TextBegruendet & LookUp(co …
```

**Kurz erklärt:** Hell gefüllt auch, wenn ein eigener Hinweistext gesetzt ist.

**Nachprüfen:** endet auf `LookUp(colP; ID = varAuswahlID).TextUnzulaessig)) > 0; clrPrimaerHell; clrKarte)`

### 4.4 · `btnPZahlMehr.HoverFill`

**Pfad:** `scrEditor › conEdMitte › conEdP › btnPZahlMehr` → HoverFill

```
If(!IsBlank(LookUp(colP; ID = varAuswahlID).AbwMax) || Coalesce(LookUp(colP; ID = varAuswahlID).NurSteigend; false) || Coalesce(LookUp(colP; ID = varAuswahlID).VergleichPunkt; 0) <> 0 || Len(Trim(LookUp(colP; ID = varAuswahlID).TextAusserhalb & LookUp(colP; ID = varAuswahlID).TextBegruendet & LookUp(colP; ID = varAuswahlID).TextUnzulaessig)) > 0; ColorFade(clrPrimaerHell; -10%); clrPrimaerHell)
```

```diff
-If(!IsBlank(LookUp(colP; ID = varAuswahlID).AbwMax) || Coalesce(LookUp(colP; ID = varAuswahlID).NurSteigend; false) || Coalesce(LookUp(colP; ID = varAuswahlID).VergleichPunkt; 0) <> 0; ColorFade(clrPrimaerHell; -10%); clrPrimaerHell)
+ … esce(LookUp(colP; ID = varAuswahlID).VergleichPunkt; 0) <> 0 || Len(Trim(LookUp(colP; ID = varAuswahlID).TextAusserhalb & LookUp(colP; ID = varAuswahlID).TextBegruendet & LookUp(co …
```

**Kurz erklärt:** Wie `Fill`.

**Nachprüfen:** endet auf `swahlID).TextUnzulaessig)) > 0; ColorFade(clrPrimaerHell; -10%); clrPrimaerHell)`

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

```diff
- … : Coalesce(q.TextIO; ""); TextNIO: Coalesce(q.TextNIO; ""); NichtMessbar: Coalesce(q.NichtMessbar; false); AbwMax: q.AbwMax; AbwProzent: Coalesce(q.AbwProzent; false); NurSteigend: …
+ … : Coalesce(q.TextIO; ""); TextNIO: Coalesce(q.TextNIO; ""); TextAusserhalb: Coalesce(q.TextAusserhalb; ""); TextBegruendet: Coalesce(q.TextBegruendet; ""); TextUnzulaessig: Coalesc …
```

**Kurz erklärt:** Beim Anlegen einer neuen Fassung werden die drei Texte mitkopiert (sonst wären sie in der neuen Fassung leer). Nur der Datensatz der Kopie ändert sich, sonst alles gleich.

**Nachprüfen:** endet auf `Set(varIsLoading; false)`

### 5.2 · `galAkt.Items`

**Pfad:** `scrEditor › conAkt › conAktKarte › galAkt` → Items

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

```diff
- … sce(p.TextNIO; "") <> Coalesce(a.TextNIO; "") || Coalesce(p.NichtMessbar; false) <> Coalesce(a.NichtMessbar; false) || Coalesce(p.AbwMax; -999999) <> Coalesce(a.AbwMax; -999999) || …
+ … sce(p.TextNIO; "") <> Coalesce(a.TextNIO; "") || Coalesce(p.TextAusserhalb; "") <> Coalesce(a.TextAusserhalb; "") || Coalesce(p.TextBegruendet; "") <> Coalesce(a.TextBegruendet; "" …
```

**Kurz erklärt:** Geänderte Hinweistexte zählen als Änderung in der Liste vor dem Aktivieren.

**Nachprüfen:** endet auf `)`

## Test

| # | Schritt | erwartet |
|---|---|---|
| T1 | Builder: Entwurf öffnen, Zahl-Prüfpunkt mit Grenzen, Grenzmodus „Hinweis + Grund“ → „Vergleich/Texte ›“ | Abschnitt mit zwei Feldern, Platzhalter = Standardtexte |
| T2 | „außerhalb, ohne Grund“ = „zu hoch – Grund eintragen“, Feld verlassen | „Gespeichert hh:mm:ss“, Knopf hell gefüllt |
| T3 | Grenzmodus auf „nicht speicherbar“, Fenster öffnen | nur das Feld „Wert unzulässig“, oben im Abschnitt |
| T4 | Grenzmodus „Mangel“, Fenster öffnen | keine Felder, Hinweis „nur bei …“ |
| T5 | Entwurf aktivieren | Liste „Was ist geändert“ zeigt den Prüfpunkt |
| T6 | DEV: Testrundgang, Wert außerhalb eintragen, ohne Kommentar | eigener Text „zu hoch – Grund eintragen“ |
| T7 | Kommentar eintragen | „außerhalb, begründet“ (Standard, weil leer) |
| T8 | Prüfpunkt ohne eigene Texte | alles wie bisher |
| T9 | Builder: neue Fassung anlegen (Bearbeiten eines aktiven Rundgangs) | Texte aus T2 stehen auch in der neuen Fassung |

## Nachprüf-Liste (nach dem Einsetzen)

- DEV `lblKaZahlInfo.Text` beginnt mit `With({pt: LookUp(colPP; ID = ThisItem.PruefpunktID)};` und enthält dreimal `Coalesce(Trim(pt.Text`.
- Builder `conZaKarte.Height` 720, `lblZaHinweis.Y` 562, `btnZaFertig.Y` 662.
- Builder `tmrArbeit.OnTimerEnd` enthält `TextUnzulaessig: Coalesce(q.TextUnzulaessig; "")`.
- Builder `galAkt.Items` enthält `Coalesce(p.TextUnzulaessig; "") <> Coalesce(a.TextUnzulaessig; "")`.
- Keine roten Fehler (sonst: `RG_Pruefpunkte` in beiden Apps aktualisieren).

## Rückweg

Vorher-Fassungen aus dem Anhang einsetzen und die 7 neuen Steuerelemente in `conZaKarte` löschen. Die Spalten können bleiben (leer = Standard).

## Anhang – Vorher-Fassungen

**Rundgang DEV `lblKaZahlInfo.Text` vorher**

```
Trim(ThisItem.Einheit & If(IsBlank(ThisItem.MinWert) && IsBlank(ThisItem.MaxWert); ""; "  ·  " & If(ThisItem.Grenzmodus = "Sperren" && fnSperreGilt(ThisItem.MinWert; ThisItem.MaxWert); "zulässig "; "Soll ") & If(IsBlank(ThisItem.MinWert); ""; "ab " & ThisItem.MinWert & " ") & If(IsBlank(ThisItem.MaxWert); ""; "bis " & ThisItem.MaxWert)) & If(ThisItem.Bewertung = "NIO"; "  ·  außerhalb des Sollbereichs"; varNurLesen; If(ThisItem.Warnung; "  ·  außerhalb, begründet"; ""); !fnAusserhalb(ThisItem.WertZahl; ThisItem.MinWert; ThisItem.MaxWert); ""; ThisItem.Grenzmodus = "Warnen"; If(Trim(ThisItem.Kommentar) = ""; "  ·  außerhalb, bitte begründen"; "  ·  außerhalb, begründet"); ThisItem.Grenzmodus = "Sperren"; "  ·  unzulässig, bitte prüfen"; "")) & If(IsBlank(ThisItem.Letzter); ""; "  ·  zuletzt " & Text(ThisItem.Letzter) & If(ThisItem.LetzterTag = ""; ""; " (" & ThisItem.LetzterTag & ")")) & If(ThisItem.AbwText = ""; ""; "  ·  " & ThisItem.AbwText & If(varNurLesen || Trim(ThisItem.Kommentar) <> ""; ", begründet"; ", bitte begründen"))
```

**Rundgang Builder `conZaKarte.Height` vorher**

```
560
```

**Rundgang Builder `lblZaTitel.Text` vorher**

```
"Verlauf und Vergleich"
```

**Rundgang Builder `lblZaHinweis.Y` vorher**

```
396
```

**Rundgang Builder `btnZaFertig.Y` vorher**

```
496
```

**Rundgang Builder `btnPZahlMehr.OnSelect` vorher**

```
If(!varIsLoading;
    Reset(txtZaAbwMax);;
    Reset(txtZaTol);;
    Reset(ddZaVgl);;
    Set(varZaOffen; true)
)
```

**Rundgang Builder `btnPZahlMehr.Text` vorher**

```
"Verlauf/Vergleich  ›"
```

**Rundgang Builder `btnPZahlMehr.Fill` vorher**

```
If(!IsBlank(LookUp(colP; ID = varAuswahlID).AbwMax) || Coalesce(LookUp(colP; ID = varAuswahlID).NurSteigend; false) || Coalesce(LookUp(colP; ID = varAuswahlID).VergleichPunkt; 0) <> 0; clrPrimaerHell; clrKarte)
```

**Rundgang Builder `btnPZahlMehr.HoverFill` vorher**

```
If(!IsBlank(LookUp(colP; ID = varAuswahlID).AbwMax) || Coalesce(LookUp(colP; ID = varAuswahlID).NurSteigend; false) || Coalesce(LookUp(colP; ID = varAuswahlID).VergleichPunkt; 0) <> 0; ColorFade(clrPrimaerHell; -10%); clrPrimaerHell)
```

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
                         Neu: If(ziel = 0; 0; IfError(Patch(RG_Pruefpunkte; Defaults(RG_Pruefpunkte); {Title: Left(q.Title & If(IsEmpty(colQK); varKopieZusatz; ""); 255); KategorieID: ziel; RundgangID: varZielR; Fassung: varZielF; RgReihenfolge: If(!IsEmpty(colQK) || varKopieBehalteR; q.RgReihenfolge; Coalesce(Max(Filter(colP; KategorieID = varZielK); RgReihenfolge); 0) + i.Value * 10); Aktiv: true; QuelleID: q.ID; Eingabetyp: {Value: Coalesce(q.Eingabetyp.Value; "IONIO")}; Pflicht: Coalesce(q.Pflicht; false); Auswahlwerte: q.Auswahlwerte; Einheit: q.Einheit; MinWert: q.MinWert; MaxWert: q.MaxWert; Hinweis: q.Hinweis; FotoMoeglich: Coalesce(q.FotoMoeglich; false); Foto: {Value: fnFotoWert(q.Foto.Value; Coalesce(q.FotoMoeglich; false))}; KommentarPflicht: Coalesce(q.KommentarPflicht; false); Grenzmodus: {Value: fnGrenzmodus(q.Grenzmodus.Value)}; BedingungPunkt: 0; BedingungWert: ""; HinweisBildID: Coalesce(q.HinweisBildID; 0); Abschnitt: Coalesce(q.Abschnitt; ""); Kritisch: Coalesce(q.Kritisch; false); KritischText: Coalesce(q.KritischText; ""); Ansprechpartner: Coalesce(q.Ansprechpartner; ""); Rueckfrage: Coalesce(q.Rueckfrage; false); RueckfrageText: Coalesce(q.RueckfrageText; ""); TextIO: Coalesce(q.TextIO; ""); TextNIO: Coalesce(q.TextNIO; ""); NichtMessbar: Coalesce(q.NichtMessbar; false); AbwMax: q.AbwMax; AbwProzent: Coalesce(q.AbwProzent; false); NurSteigend: Coalesce(q.NurSteigend; false); VergleichPunkt: 0; VergleichTol: q.VergleichTol; AnleitungID: Coalesce(q.AnleitungID; 0); ZugangscodeID: Coalesce(q.ZugangscodeID; 0)}).ID; 0))}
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
        {T: ForAll(Filter(colP As p; With({a: LookUp(colAltP As a0; a0.ID = p.QuelleID)}; !IsBlank(a) && (p.Title <> a.Title || Coalesce(p.Eingabetyp.Value; "") <> Coalesce(a.Eingabetyp.Value; "") || Coalesce(p.Pflicht; false) <> Coalesce(a.Pflicht; false) || Coalesce(p.Auswahlwerte; "") <> Coalesce(a.Auswahlwerte; "") || Coalesce(p.Einheit; "") <> Coalesce(a.Einheit; "") || Coalesce(p.MinWert; -999999) <> Coalesce(a.MinWert; -999999) || Coalesce(p.MaxWert; -999999) <> Coalesce(a.MaxWert; -999999) || Coalesce(p.Hinweis; "") <> Coalesce(a.Hinweis; "") || fnFotoWert(p.Foto.Value; Coalesce(p.FotoMoeglich; false)) <> fnFotoWert(a.Foto.Value; Coalesce(a.FotoMoeglich; false)) || Coalesce(p.KommentarPflicht; false) <> Coalesce(a.KommentarPflicht; false) || fnGrenzmodus(p.Grenzmodus.Value) <> fnGrenzmodus(a.Grenzmodus.Value) || Coalesce(p.BedingungWert; "") <> Coalesce(a.BedingungWert; "") || Coalesce(LookUp(colP As b0; b0.ID = p.BedingungPunkt).QuelleID; 0) <> Coalesce(a.BedingungPunkt; 0) || Coalesce(p.HinweisBildID; 0) <> Coalesce(a.HinweisBildID; 0) || Coalesce(LookUp(colK As k0; k0.ID = p.KategorieID).QuelleID; 0) <> a.KategorieID || Trim(Coalesce(p.Abschnitt; "")) <> Trim(Coalesce(a.Abschnitt; "")) || Coalesce(p.Kritisch; false) <> Coalesce(a.Kritisch; false) || Coalesce(p.KritischText; "") <> Coalesce(a.KritischText; "") || Coalesce(p.Ansprechpartner; "") <> Coalesce(a.Ansprechpartner; "") || Coalesce(p.Rueckfrage; false) <> Coalesce(a.Rueckfrage; false) || Coalesce(p.RueckfrageText; "") <> Coalesce(a.RueckfrageText; "") || Coalesce(p.TextIO; "") <> Coalesce(a.TextIO; "") || Coalesce(p.TextNIO; "") <> Coalesce(a.TextNIO; "") || Coalesce(p.NichtMessbar; false) <> Coalesce(a.NichtMessbar; false) || Coalesce(p.AbwMax; -999999) <> Coalesce(a.AbwMax; -999999) || Coalesce(p.AbwProzent; false) <> Coalesce(a.AbwProzent; false) || Coalesce(p.NurSteigend; false) <> Coalesce(a.NurSteigend; false) || Coalesce(p.VergleichTol; 0) <> Coalesce(a.VergleichTol; 0) || Coalesce(LookUp(colP As v0; v0.ID = p.VergleichPunkt).QuelleID; 0) <> Coalesce(a.VergleichPunkt; 0) || Coalesce(p.AnleitungID; 0) <> Coalesce(a.AnleitungID; 0) || Coalesce(p.ZugangscodeID; 0) <> Coalesce(a.ZugangscodeID; 0)))) As p; {Art: "geändert"; Text: p.Title})};
        {T: ForAll(Filter(colAltP As a; IsBlank(LookUp(colP As p; p.QuelleID = a.ID))) As a; {Art: "entfernt"; Text: a.Title})}
    );
    T
)
```

