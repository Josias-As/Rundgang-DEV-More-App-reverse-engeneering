# Paket 36 – Lange Labels (Abschnitt-Überschrift, Kategorien, Rückfragen, Mängel-Vollansicht)

Stand 14.12.2026. Erzeugt mit `werkzeuge/abschluss.py` und `werkzeuge/doc_abschluss.py` direkt aus den Exporten vom 14.12. (DEV 08:21, Builder 08:17). Alle Vorher-Fassungen sind zeichengleich mit diesen Exporten. Auftrag: `arbeit/2026-12-14_Abschlussplan/AUFTRAG_PAKETE_36-41.md`.

## Kurzfassung

- **DEV, Abschnitt-Überschrift** (`lblKaAbschnitt`, z. B. „Kältemaschine 1 (Außenbereich/ Display im Infrastrukturraum)“): wächst jetzt mit wie Frage und Hinweis in Paket 33. Die Karte darunter rückt um die echte Höhe nach (`Max(44; lblKaAbschnitt.Height)`), einzeilige Überschriften sehen aus wie vorher.
- **DEV, Rundgang-Übersicht:** Kategorie-Namen (`lblRuKatName`, z. B. „12. Grünflächen, Parkplätze (vor Bürogebäude)“) haben jetzt 2 Zeilen (Größe 16 statt 18), der Status rückt 12 px tiefer.
- **DEV, Rückfrage-Fenster** „kritisch“ und „Rückfrage“: sehr lange Fragen (bis 212 Zeichen im Bestand) werden nicht mehr abgeschnitten, das Feld scrollt.
- **Builder, Mängel-Vollansicht:** Titel (`lblMgDFrage`) ohne Innenabstand 54 hoch, ab 90 Zeichen Schrift 13 (3 Zeilen), noch länger: scrollt. Ort/Verlauf/Wiederholung/Wert rücken 2–4 px tiefer und überdecken sich nicht mehr.
- **Builder, Pfad ohne „›  ›“:** In Vollansicht und Liste werden leere Teile (z. B. ausgeblendeter Bereich) weggelassen: „Brandschutzrundgang TGI MMS  ›  Produktionshalle“.
- **Geprüft, bleibt so** (Schätzung mit den echten Namen vom 11.12., längster Text je Art): Kategorie-Titel im Kopf (1 Zeile, passt), Rundgang-Titel im Kopf (passt), Rundgang-Karte Startseite (2 Zeilen seit Paket 33, passt), Prüfpunkt-Frage und Hinweis (wachsen seit Paket 33), Tagesfenster-Liste (scrollt seit Paket 32). Archiv-Karte `lblArName`: bei Testläufen mit dem längsten Namen wird „· Test“ am Ende abgeschnitten (nur Testläufe, bleibt).
- Umfang: Rundgang DEV 8 Properties, Builder 12 Properties. Generator 0 Fehler. Mutationstest 10/10 (`werkzeuge/mutation_abschluss.py`). Unabhängige Prüfung: nicht gemacht (Auftrag 14.12.: nur nach Rückfrage). **Nicht in Studio getestet.**

## Schritt 1 – Rundgang DEV: Abschnitt-Überschrift wächst mit

### 1.1 · `lblKaAbschnitt.AutoHeight`

**Pfad:** `scrKategorie › galKaPruefpunkte › lblKaAbschnitt` → AutoHeight

```
true
```

```diff
- false (Standard)
+ true
```

**Kurz erklärt:** Die Überschrift wird so hoch wie ihr Text (wie `lblKaFrage` seit Paket 33). Die Höhe-Formel bleibt stehen und wird dabei nicht mehr benutzt.

**Nachprüfen:** endet auf `true`

### 1.2 · `conKaKarte.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte` → Y

```
If(ThisItem.AbsKopf; 8 + Max(44; lblKaAbschnitt.Height); 8)
```

```diff
-If(ThisItem.AbsKopf; 52; 8)
+If(ThisItem.AbsKopf; 8 + Max(44; lblKaAbschnitt.Height); 8)
```

**Kurz erklärt:** Die Karte beginnt unter der echten Höhe der Überschrift, mindestens wie bisher (8 + 44 = 52).

**Nachprüfen:** endet auf `If(ThisItem.AbsKopf; 8 + Max(44; lblKaAbschnitt.Height); 8)`

## Schritt 2 – Rundgang DEV: Kategorie-Name zweizeilig, Rückfragen scrollen

### 2.1 · `lblRuKatName.Size`

**Pfad:** `scrRundgang › galRuKategorien › conRuKarte › lblRuKatName` → Size

```
16
```

```diff
-18
+16
```

**Kurz erklärt:** 16 statt 18, damit zwei Zeilen in die 84 px hohe Karte passen.

**Nachprüfen:** endet auf `16`

### 2.2 · `lblRuKatName.Height`

**Pfad:** `scrRundgang › galRuKategorien › conRuKarte › lblRuKatName` → Height

```
54
```

```diff
-32
+54
```

**Kurz erklärt:** Platz für 2 Zeilen.

**Nachprüfen:** endet auf `54`

### 2.3 · `lblRuKatName.Y`

**Pfad:** `scrRundgang › galRuKategorien › conRuKarte › lblRuKatName` → Y

```
4
```

```diff
-12
+4
```

**Kurz erklärt:** Nur Lage/Größe.

**Nachprüfen:** endet auf `4`

### 2.4 · `lblRuKatZustand.Y`

**Pfad:** `scrRundgang › galRuKategorien › conRuKarte › lblRuKatZustand` → Y

```
56
```

```diff
-44
+56
```

**Kurz erklärt:** Status-Zeile unter den zweizeiligen Namen.

**Nachprüfen:** endet auf `56`

### 2.5 · `lblKaKritFrage.Overflow`

**Pfad:** `scrKategorie › conKaKrit › conKaKritKarte › lblKaKritFrage` → Overflow

```
Overflow.Scroll
```

```diff
- Overflow.Hidden (Standard)
+ Overflow.Scroll
```

**Kurz erklärt:** Lange Frage im Fenster „kritisch“ scrollt im Feld, statt unten abgeschnitten zu werden.

**Nachprüfen:** endet auf `Overflow.Scroll`

### 2.6 · `lblKaRueckFrage.Overflow`

**Pfad:** `scrKategorie › conKaRueck › conKaRueckKarte › lblKaRueckFrage` → Overflow

```
Overflow.Scroll
```

```diff
- Overflow.Hidden (Standard)
+ Overflow.Scroll
```

**Kurz erklärt:** Ebenso im Fenster „Rückfrage“ (Frage + „Ihre Antwort …“).

**Nachprüfen:** endet auf `Overflow.Scroll`

## Schritt 3 – Rundgang Builder: Titel der Mängel-Vollansicht

### 3.1 · `lblMgDFrage.Y`

**Pfad:** `scrMaengel › conMgDetail › lblMgDFrage` → Y

```
6
```

```diff
-8
+6
```

**Kurz erklärt:** Nur Lage/Größe.

**Nachprüfen:** endet auf `6`

### 3.2 · `lblMgDFrage.Height`

**Pfad:** `scrMaengel › conMgDetail › lblMgDFrage` → Height

```
54
```

```diff
-48
+54
```

**Kurz erklärt:** 54 statt 48: zwei Zeilen Größe 16 oder drei Zeilen Größe 13 ohne Innenabstand.

**Nachprüfen:** endet auf `54`

### 3.3 · `lblMgDFrage.Size`

**Pfad:** `scrMaengel › conMgDetail › lblMgDFrage` → Size

```
If(Len(LookUp(colMg; ID = varMgID).Frage) > 90; 13; 16)
```

```diff
-16
+If(Len(LookUp(colMg; ID = varMgID).Frage) > 90; 13; 16)
```

**Kurz erklärt:** Ab 90 Zeichen kleiner (13), damit bis ca. 160 Zeichen alles sichtbar ist.

**Nachprüfen:** endet auf `If(Len(LookUp(colMg; ID = varMgID).Frage) > 90; 13; 16)`

### 3.4 · `lblMgDFrage.PaddingTop`

**Pfad:** `scrMaengel › conMgDetail › lblMgDFrage` → PaddingTop

```
0
```

```diff
- 5 (Standard)
+ 0
```

**Kurz erklärt:** Kein Innenabstand oben (gewinnt 5 px).

**Nachprüfen:** endet auf `0`

### 3.5 · `lblMgDFrage.PaddingBottom`

**Pfad:** `scrMaengel › conMgDetail › lblMgDFrage` → PaddingBottom

```
0
```

```diff
- 5 (Standard)
+ 0
```

**Kurz erklärt:** Kein Innenabstand unten.

**Nachprüfen:** endet auf `0`

### 3.6 · `lblMgDFrage.Overflow`

**Pfad:** `scrMaengel › conMgDetail › lblMgDFrage` → Overflow

```
Overflow.Scroll
```

```diff
- Overflow.Hidden (Standard)
+ Overflow.Scroll
```

**Kurz erklärt:** Noch längere Texte scrollen, statt in die Zeile darunter zu laufen.

**Nachprüfen:** endet auf `Overflow.Scroll`

## Schritt 4 – Rundgang Builder: Zeilen darunter und Pfad ohne leere Teile

### 4.1 · `lblMgDOrt.Y`

**Pfad:** `scrMaengel › conMgDetail › lblMgDOrt` → Y

```
60
```

```diff
-56
+60
```

**Kurz erklärt:** Nur Lage/Größe.

**Nachprüfen:** endet auf `60`

### 4.2 · `lblMgDVerlauf.Y`

**Pfad:** `scrMaengel › conMgDetail › lblMgDVerlauf` → Y

```
80
```

```diff
-78
+80
```

**Kurz erklärt:** Nur Lage/Größe.

**Nachprüfen:** endet auf `80`

### 4.3 · `lblMgDWdh.Y`

**Pfad:** `scrMaengel › conMgDetail › lblMgDWdh` → Y

```
100
```

```diff
-98
+100
```

**Kurz erklärt:** Nur Lage/Größe.

**Nachprüfen:** endet auf `100`

### 4.4 · `lblMgDWert.Y`

**Pfad:** `scrMaengel › conMgDetail › lblMgDWert` → Y

```
120
```

```diff
-118
+120
```

**Kurz erklärt:** Nur Lage/Größe. Endet weiter über den Fotos (Y 162).

**Nachprüfen:** endet auf `120`

### 4.5 · `lblMgDOrt.Text`

**Pfad:** `scrMaengel › conMgDetail › lblMgDOrt` → Text

```
With({m: LookUp(colMg; ID = varMgID)}; Concat(Filter(Table({t: Coalesce(m.RundgangName; "")}; {t: Coalesce(m.BereichName; "")}; {t: Coalesce(m.KategorieName; "")}); Trim(t) <> ""); t; "  ›  "))
```

```diff
-Coalesce(LookUp(colMg; ID = varMgID).RundgangName; "") & "  ›  " & Coalesce(LookUp(colMg; ID = varMgID).BereichName; "") & "  ›  " & Coalesce(LookUp(colMg; ID = varMgID).KategorieName; "")
+With({m: LookUp(colMg; ID = varMgID)}; Concat(Filter(Table({t: Coalesce(m.RundgangName; "")}; {t: Coalesce(m.BereichName; "")}; {t: Coalesce(m.KategorieName; "")}); Trim(t) <> ""); t; "  ›  "))
```

**Kurz erklärt:** Rundgang › Bereich › Kategorie, leere Teile fallen weg (kein „›  ›“ mehr, wenn der Bereich ausgeblendet/leer ist).

**Nachprüfen:** endet auf `ichName; "")}; {t: Coalesce(m.KategorieName; "")}); Trim(t) <> ""); t; "  ›  "))`

### 4.6 · `lblMgOrt.Text`

**Pfad:** `scrMaengel › galMg › lblMgOrt` → Text

```
Concat(Filter(Table({t: Coalesce(ThisItem.RundgangName; "")}; {t: Coalesce(ThisItem.BereichName; "")}; {t: Coalesce(ThisItem.KategorieName; "")}); Trim(t) <> ""); t; "  ›  ") & If(Trim(Coalesce(ThisItem.Wert; "")) = ""; ""; "  ·  Wert: " & ThisItem.Wert)
```

```diff
-Coalesce(ThisItem.RundgangName; "") & "  ›  " & Coalesce(ThisItem.BereichName; "") & "  ›  " & Coalesce(ThisItem.KategorieName; "") & If(Trim(Coalesce(ThisItem.Wert; "")) = ""; ""; "  ·  Wert: " & ThisItem.Wert)
+ Concat(Filter(Table({t: Coalesce(ThisItem.RundgangName; "")}; {t: Coalesce(ThisItem.BereichName; "")}; {t: Coalesce(ThisItem.KategorieName; "")}); Trim(t) <> ""); t; "  ›  ") & If( …
```

**Kurz erklärt:** Gleiche Regel in der Listenzeile; „· Wert: …“ bleibt am Ende.

**Nachprüfen:** endet auf ` & If(Trim(Coalesce(ThisItem.Wert; "")) = ""; ""; "  ·  Wert: " & ThisItem.Wert)`

## Test

| # | Schritt | erwartet |
|---|---|---|
| T1 | DEV: Infrastrukturrundgang → Kategorie mit „Kältemaschine 1 (Außenbereich/ Display im Infrastrukturraum)“ | Überschrift zweizeilig ganz lesbar, Karte beginnt darunter |
| T2 | DEV: Kategorie mit kurzer Abschnitt-Überschrift und ohne Abschnitt | sieht aus wie vorher |
| T3 | DEV: Rundgang mit Kategorie „Grünflächen, Parkplätze (vor Bürogebäude)“ öffnen | Name zweizeilig, Status darunter nicht überdeckt |
| T4 | DEV: Prüfpunkt mit sehr langer Frage kritisch/Rückfrage auslösen (Testrundgang) | Frage scrollt im Fenster, Text darunter frei |
| T5 | DEV: Tablet quer drehen (falls genutzt) | nichts überlappt |
| T6 | Builder (1366 px): Mangel „Sanitärräume (Herren WC) › Kontrolle Füllstand Seifenspender …“ öffnen | Titel ganz lesbar, Zeile „Rundgang › …“ darunter frei |
| T7 | Builder: Mangel aus Brandschutz-Produktionshalle (Bereich leer) | Pfad „Brandschutzrundgang TGI MMS  ›  Produktionshalle“ ohne doppeltes ›, auch in der Liste |
| T8 | Builder: kurzer Mangel-Titel (1 Zeile) | Schrift 16, sieht aus wie vorher |

## Nachprüf-Liste (nach dem Einsetzen)

- DEV `lblKaAbschnitt.AutoHeight` = `true`; `conKaKarte.Y` endet auf `lblKaAbschnitt.Height); 8)`.
- DEV `lblRuKatName`: Size 16, Height 54, Y 4; `lblRuKatZustand.Y` 56.
- DEV `lblKaKritFrage.Overflow` und `lblKaRueckFrage.Overflow` = `Overflow.Scroll`.
- Builder `lblMgDFrage`: Y 6, Height 54, PaddingTop/Bottom 0, Overflow.Scroll, Size endet auf `> 90; 13; 16)`.
- Builder `lblMgDOrt/Verlauf/Wdh/Wert.Y` = 60/80/100/120.
- Builder `lblMgDOrt.Text` und `lblMgOrt.Text` enthalten `Concat(Filter(Table(`.

## Rückweg

Vorher-Fassungen aus dem Anhang einsetzen (Standardwerte: `AutoHeight` false, `Overflow` Hidden, `PaddingTop/Bottom` 5).

## Anhang – Vorher-Fassungen

**Rundgang DEV `lblKaAbschnitt.AutoHeight` vorher (Standardwert)**

```
false
```

**Rundgang DEV `conKaKarte.Y` vorher**

```
If(ThisItem.AbsKopf; 52; 8)
```

**Rundgang DEV `lblRuKatName.Size` vorher**

```
18
```

**Rundgang DEV `lblRuKatName.Height` vorher**

```
32
```

**Rundgang DEV `lblRuKatName.Y` vorher**

```
12
```

**Rundgang DEV `lblRuKatZustand.Y` vorher**

```
44
```

**Rundgang DEV `lblKaKritFrage.Overflow` vorher (Standardwert)**

```
Overflow.Hidden
```

**Rundgang DEV `lblKaRueckFrage.Overflow` vorher (Standardwert)**

```
Overflow.Hidden
```

**Rundgang Builder `lblMgDFrage.Y` vorher**

```
8
```

**Rundgang Builder `lblMgDFrage.Height` vorher**

```
48
```

**Rundgang Builder `lblMgDFrage.Size` vorher**

```
16
```

**Rundgang Builder `lblMgDFrage.PaddingTop` vorher (Standardwert)**

```
5
```

**Rundgang Builder `lblMgDFrage.PaddingBottom` vorher (Standardwert)**

```
5
```

**Rundgang Builder `lblMgDFrage.Overflow` vorher (Standardwert)**

```
Overflow.Hidden
```

**Rundgang Builder `lblMgDOrt.Y` vorher**

```
56
```

**Rundgang Builder `lblMgDVerlauf.Y` vorher**

```
78
```

**Rundgang Builder `lblMgDWdh.Y` vorher**

```
98
```

**Rundgang Builder `lblMgDWert.Y` vorher**

```
118
```

**Rundgang Builder `lblMgDOrt.Text` vorher**

```
Coalesce(LookUp(colMg; ID = varMgID).RundgangName; "") & "  ›  " & Coalesce(LookUp(colMg; ID = varMgID).BereichName; "") & "  ›  " & Coalesce(LookUp(colMg; ID = varMgID).KategorieName; "")
```

**Rundgang Builder `lblMgOrt.Text` vorher**

```
Coalesce(ThisItem.RundgangName; "") & "  ›  " & Coalesce(ThisItem.BereichName; "") & "  ›  " & Coalesce(ThisItem.KategorieName; "") & If(Trim(Coalesce(ThisItem.Wert; "")) = ""; ""; "  ·  Wert: " & ThisItem.Wert)
```

