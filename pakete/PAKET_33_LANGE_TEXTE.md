# Paket 33 – Lange Texte: Frage und Hinweis wachsen mit, Rundgangname zweizeilig

Stand 01.12.2026. Erzeugt vom Einsetz-Chat mit `werkzeuge/baukasten.py` (paket33) und `werkzeuge/doc_paket33.py`. Vorher = Soll nach Paket 32. Wunsch Josias 01.12. (Screenshots: „Sichtprüfung Gefahrstoffschränke TGI MMS“ abgeschnitten, Frage „Sichtprüfung Innen (beschädigte Gefäße, …)“ abgeschnitten).

## Kurzfassung

- **Prüfpunktkarte (Kategorie):** Frage und Hinweis haben keine feste Höhe mehr (`AutoHeight`). Die Galerie hat schon variable Höhe; Antwortknöpfe, Eingaben, Kommentar und Foto rutschen nach unten, die Karte wächst mit. Einzeilige Fragen sehen aus wie bisher (Mindesthöhen 32/24 bleiben).
- **Hinweise mehrzeilig:** Zeilenumbrüche im Hinweis (Builder-Feld ist schon mehrzeilig) werden angezeigt, lange Hinweise umbrechen.
- **Startseite:** Rundgangname darf zwei Zeilen haben; alle Karten 20 px höher (diese Galerie hat feste Höhe je Karte, Entscheidung Josias 01.12.).
- Umfang: 23 Properties, keine neuen Steuerelemente. Generator 0 Fehler (Prüfung: keine Stelle mehr mit der alten festen Basis `54 + If(ThisItem.Hinweis …, 24, 0)`), Mutation 13/13 + 9/9, Logik unverändert. **Selbst geprüft, keine unabhängige Prüfung** (Nutzungsguthaben; Änderung ist eine gleichförmige Ersetzung). Nicht in Studio getestet.
- **UNSICHER:** `AutoHeight` am klassischen Label (`Label@2.5.1`) in einer Galerie mit variabler Höhe – erwartet, aber in dieser App bisher nicht benutzt. Test T1 zeigt es sofort.

## Teil A – Rundgang DEV

### A1 – SharePoint und Daten (zuerst)

Keine neuen Spalten, keine neuen Daten.
**Reihenfolge:** zuerst `lblKaFrage.AutoHeight` und `lblKaHinweis.AutoHeight`, dann der Rest. Die neuen Formeln verweisen auf `lblKaFrage.Height`/`lblKaHinweis.Height`.

### A3 – geänderte Properties

### A3.1 · `lblKaFrage.AutoHeight`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › lblKaFrage` → AutoHeight

```
true
```

```diff
-false
+true
```

**Kurz erklärt:** Die Frage wächst mit dem Text (beliebig viele Zeilen statt abgeschnitten).

**Nachprüfen:** endet auf `true`

### A3.2 · `lblKaHinweis.AutoHeight`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › lblKaHinweis` → AutoHeight

```
true
```

```diff
-false
+true
```

**Kurz erklärt:** Der Hinweis wächst mit dem Text; Zeilenumbrüche aus dem Builder werden angezeigt.

**Nachprüfen:** endet auf `true`

### A3.3 · `lblKaHinweis.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › lblKaHinweis` → Y

```
14 + Max(32; lblKaFrage.Height)
```

```diff
-46
+14 + Max(32; lblKaFrage.Height)
```

**Kurz erklärt:** Hinweis steht direkt unter der (evtl. mehrzeiligen) Frage.

**Nachprüfen:** endet auf `14 + Max(32; lblKaFrage.Height)`

### A3.4 · `conKaKarte.Height`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte` → Height

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0)) + 56 + If(txtKaKommentar.Visible || btnKaFoto.Visible; 68; 0) + 20
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0) + 56 + If(txtKaKommentar.Visible || btnKaFoto.Visible; 68; 0) + 20
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0)) + 56 + If(txtKaKommentar.Visible || btnKaFoto.Visible; 68; 0) + 20
```

**Kurz erklärt:** Karte wird so hoch wie Frage + Hinweis + Eingabe (+ Kommentar/Foto).

**Nachprüfen:** endet auf `.Height); 0)) + 56 + If(txtKaKommentar.Visible || btnKaFoto.Visible; 68; 0) + 20`

### A3.5 · `btnKaDatumLeeren.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › btnKaDatumLeeren` → Y

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0)
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

**Kurz erklärt:** Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind.

**Nachprüfen:** endet auf `blKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))`

### A3.6 · `btnKaFoto.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › btnKaFoto` → Y

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0)) + 68
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0) + 68
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0)) + 68
```

**Kurz erklärt:** Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind.

**Nachprüfen:** endet auf `rage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0)) + 68`

### A3.7 · `btnKaIO.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › btnKaIO` → Y

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0)
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

**Kurz erklärt:** Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind.

**Nachprüfen:** endet auf `blKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))`

### A3.8 · `btnKaNIO.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › btnKaNIO` → Y

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0)
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

**Kurz erklärt:** Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind.

**Nachprüfen:** endet auf `blKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))`

### A3.9 · `btnKaNM.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › btnKaNM` → Y

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0)
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

**Kurz erklärt:** Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind.

**Nachprüfen:** endet auf `blKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))`

### A3.10 · `cboKaMehrfach.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › cboKaMehrfach` → Y

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0)
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

**Kurz erklärt:** Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind.

**Nachprüfen:** endet auf `blKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))`

### A3.11 · `ddKaAuswahl.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › ddKaAuswahl` → Y

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0)
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

**Kurz erklärt:** Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind.

**Nachprüfen:** endet auf `blKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))`

### A3.12 · `ddKaMinute.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › ddKaMinute` → Y

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0)
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

**Kurz erklärt:** Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind.

**Nachprüfen:** endet auf `blKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))`

### A3.13 · `ddKaStunde.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › ddKaStunde` → Y

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0)
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

**Kurz erklärt:** Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind.

**Nachprüfen:** endet auf `blKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))`

### A3.14 · `dpKaDatum.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › dpKaDatum` → Y

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0)
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

**Kurz erklärt:** Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind.

**Nachprüfen:** endet auf `blKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))`

### A3.15 · `lblKaZahlInfo.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › lblKaZahlInfo` → Y

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0)
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

**Kurz erklärt:** Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind.

**Nachprüfen:** endet auf `blKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))`

### A3.16 · `txtKaKommentar.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › txtKaKommentar` → Y

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0)) + 68
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0) + 68
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0)) + 68
```

**Kurz erklärt:** Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind.

**Nachprüfen:** endet auf `rage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0)) + 68`

### A3.17 · `txtKaText.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › txtKaText` → Y

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0)
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

**Kurz erklärt:** Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind.

**Nachprüfen:** endet auf `blKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))`

### A3.18 · `txtKaZahl.Y`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte › txtKaZahl` → Y

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

```diff
-54 + If(ThisItem.Hinweis <> ""; 24; 0)
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))
```

**Kurz erklärt:** Lage jetzt aus der tatsächlichen Höhe von Frage und Hinweis berechnet (vorher fest `54 + 24`): rutscht nach unten, wenn Frage oder Hinweis mehrzeilig sind.

**Nachprüfen:** endet auf `blKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0))`

### A3.19 · `galStartRundgaenge.TemplateSize`

**Pfad:** `scrStart › galStartRundgaenge` → TemplateSize

```
172
```

```diff
-152
+172
```

**Kurz erklärt:** Karten 20 px höher, damit der Rundgangname zwei Zeilen haben kann.

**Nachprüfen:** endet auf `172`

### A3.20 · `lblRgName.Y`

**Pfad:** `scrStart › galStartRundgaenge › conRgKarte › lblRgName` → Y

```
8
```

```diff
-14
+8
```

**Kurz erklärt:** Name etwas höher, Platz für zwei Zeilen.

**Nachprüfen:** endet auf `8`

### A3.21 · `lblRgName.Height`

**Pfad:** `scrStart › galStartRundgaenge › conRgKarte › lblRgName` → Height

```
62
```

```diff
-36
+62
```

**Kurz erklärt:** Zwei Zeilen statt einer (lange Namen wie „Sichtprüfung Gefahrstoffschränke TGI MMS“).

**Nachprüfen:** endet auf `62`

### A3.22 · `lblRgStatus.Y`

**Pfad:** `scrStart › galStartRundgaenge › conRgKarte › lblRgStatus` → Y

```
72
```

```diff
-52
+72
```

**Kurz erklärt:** Statuszeile 20 px tiefer, unter dem zweizeiligen Namen.

**Nachprüfen:** endet auf `72`

### A3.23 · `conRgBalken.Y`

**Pfad:** `scrStart › galStartRundgaenge › conRgKarte › conRgBalken` → Y

```
108
```

```diff
-88
+108
```

**Kurz erklärt:** Fortschrittsbalken 20 px tiefer.

**Nachprüfen:** endet auf `108`

## Test

| # | Schritt | erwartet |
|---|---|---|
| T1 | Kategorie mit langer Frage öffnen (z. B. Gefahrstoffschränke „Sichtprüfung Innen …“) | Frage vollständig in 2 Zeilen, i.O./n.i.O.-Knöpfe darunter, nichts überlappt |
| T2 | Kurze Frage ohne Hinweis | sieht aus wie vorher |
| T3 | Im Builder einem Test-Prüfpunkt einen Hinweis mit zwei Zeilen (Enter) geben, aktivieren, in der App öffnen | beide Zeilen sichtbar, Eingabe darunter |
| T4 | n.i.O. tippen (Kommentar + Foto erscheinen) | Kommentar und Foto unter der Eingabe, Karte wächst |
| T5 | Zahl-Prüfpunkt mit Info-Zeile und Datum+Uhrzeit-Prüfpunkt | Infozeile/Dropdowns an der richtigen Stelle |
| T6 | Startseite | „Sichtprüfung Gefahrstoffschränke TGI MMS“ vollständig in zwei Zeilen; Status und Balken darunter; Knöpfe „Starten“/„Auslassen …“ nicht verdeckt |
| T7 | Startseite mit Knopf „Tag abschließen“ unten | letzte Karte nicht verdeckt (Galerie scrollt) |

## Falls `AutoHeight` nicht greift

Bleibt die Frage abgeschnitten (Label wächst nicht): dem Einsetz-Chat melden – Ausweg ist eine geschätzte Höhe nach Textlänge statt `AutoHeight` (nur `lblKaFrage.Height`/`lblKaHinweis.Height` ändern, die anderen Formeln bleiben).

## Rückweg

Vorher-Fassungen aus dem Anhang einsetzen; `AutoHeight` beider Labels auf `false`.

## Anhang – Vorher-Fassungen

**Rundgang DEV `lblKaFrage.AutoHeight` vorher**

```
false
```

**Rundgang DEV `lblKaHinweis.AutoHeight` vorher**

```
false
```

**Rundgang DEV `lblKaHinweis.Y` vorher**

```
46
```

**Rundgang DEV `conKaKarte.Height` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0) + 56 + If(txtKaKommentar.Visible || btnKaFoto.Visible; 68; 0) + 20
```

**Rundgang DEV `btnKaDatumLeeren.Y` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0)
```

**Rundgang DEV `btnKaFoto.Y` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0) + 68
```

**Rundgang DEV `btnKaIO.Y` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0)
```

**Rundgang DEV `btnKaNIO.Y` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0)
```

**Rundgang DEV `btnKaNM.Y` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0)
```

**Rundgang DEV `cboKaMehrfach.Y` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0)
```

**Rundgang DEV `ddKaAuswahl.Y` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0)
```

**Rundgang DEV `ddKaMinute.Y` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0)
```

**Rundgang DEV `ddKaStunde.Y` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0)
```

**Rundgang DEV `dpKaDatum.Y` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0)
```

**Rundgang DEV `lblKaZahlInfo.Y` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0)
```

**Rundgang DEV `txtKaKommentar.Y` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0) + 68
```

**Rundgang DEV `txtKaText.Y` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0)
```

**Rundgang DEV `txtKaZahl.Y` vorher**

```
54 + If(ThisItem.Hinweis <> ""; 24; 0)
```

**Rundgang DEV `galStartRundgaenge.TemplateSize` vorher**

```
152
```

**Rundgang DEV `lblRgName.Y` vorher**

```
14
```

**Rundgang DEV `lblRgName.Height` vorher**

```
36
```

**Rundgang DEV `lblRgStatus.Y` vorher**

```
52
```

**Rundgang DEV `conRgBalken.Y` vorher**

```
88
```

