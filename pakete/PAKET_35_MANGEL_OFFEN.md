# Paket 35 – Mangel und offener Punkt unterscheidbar (Schild + Rahmenstärke)

Stand 01.12.2026. Erzeugt vom Einsetz-Chat mit `werkzeuge/baukasten.py` (paket35) und `werkzeuge/doc_paket35.py`. Vorher = Soll nach Paket 34. Wunsch Josias 01.12.: Mängel und offene Punkte sahen gleich aus (beide roter Rahmen). Recherche: Zustand nie nur über Farbe/Rahmen zeigen, sondern mit Text/Symbol; Befund und fehlendes Pflichtfeld sind getrennte Zustände.

## Kurzfassung

- **Neues Schild unten in der Prüfpunktkarte (`lblKaStatus`):** bei einem Mangel hellrot „●  Mangel“; nach dem ersten Speichern-Versuch bei einem Punkt, dem noch etwas fehlt, rot gefüllt mit weißer Schrift „!  Noch offen: Kommentar fehlt“ (bzw. Antwort / Foto / Uhrzeit fehlt, Wert unzulässig, kritisch: Bescheid bestätigen). Text kommt aus `fnFehltGrund` – dieselbe Regel, die das Speichern sperrt.
- **Rahmen:** offener Punkt dick (4), Mangel normal (2).
- Umfang: 1 neues Steuerelement, 2 Properties. Generator 0 Fehler. **Selbst geprüft, keine unabhängige Prüfung** (Nutzungsguthaben). Nicht in Studio getestet.
- **UNSICHER:** `PaddingLeft` am klassischen Label und `Self.Text` in `Visible`/`Fill` – üblich, hier bisher nicht benutzt. Meldet Studio „Unknown property“, die Zeile im YAML weglassen.

## Teil A – Rundgang DEV

### A1 – SharePoint und Daten (zuerst)

Keine neuen Spalten, keine neuen Daten. **Voraussetzung: Paket 33 eingesetzt** (Lage-Formeln der Karte).
**Reihenfolge:** zuerst das YAML `lblKaStatus` (A2.1), dann `conKaKarte.Height` und `conKaKarte.BorderThickness`.
**Hinweis:** `conKaKarte.BorderColor` bleibt die bisherige Fassung (rot bei n.i.O. oder offenem Punkt). Wer die orange Zwischenfassung des Einsetz-Chats eingesetzt hat, setzt `BorderColor` auf die Vorher-Fassung aus Paket 33 zurück (steht im Einsetz-Chat).

### A2.1 – neues Steuerelement `lblKaStatus`

**Wo hin:** in der Strukturansicht **`conKaKarte`** markieren → Strg+V.

```yaml
- lblKaStatus:
    Control: Label@2.5.1
    Properties:
      Color: =If(StartsWith(Self.Text, "!"), Color.White, clrFehler)
      Fill: =If(StartsWith(Self.Text, "!"), clrFehler, clrFehlerHell)
      Font: =Font.'Segoe UI'
      FontWeight: =FontWeight.Semibold
      Height: =26
      PaddingLeft: =10
      Size: =13
      Text: |-
        =With({g: fnFehltGrund(ThisItem.Typ, ThisItem.Pflicht, ThisItem.Bewertung, ThisItem.WertText, ThisItem.WertZahl, ThisItem.Kommentar, ThisItem.FotoModus, CountRows(Filter(colFotos, PruefpunktID = ThisItem.PruefpunktID && !Uebernommen)) + fnLinkAnzahl(ThisItem.Fotos), ThisItem.KommentarPflicht, ThisItem.Grenzmodus, ThisItem.MinWert, ThisItem.MaxWert, ThisItem.Kritisch && !ThisItem.KritischOk)},
            If(varZeigeFehlend && g <> "",
                "!  Noch offen: " & Switch(g, "Wert", "Antwort fehlt", "Kommentar", "Kommentar fehlt", "Foto", "Foto fehlt", "Bereich", "Wert unzulässig", "Uhrzeit", "Uhrzeit fehlt", "Kritisch", "kritisch: Bescheid bestätigen", g),
                ThisItem.Bewertung = "NIO", "●  Mangel",
                ""
            )
        )
      Visible: =Self.Text <> ""
      Width: =Parent.Width - 40
      X: =20
      Y: =Parent.Height - 46
```

Einfügen: in `scrKategorie › galKaPruefpunkte` die **erste Karte** und darin **`conKaKarte`** markieren → Strg+V. Danach Y/Height prüfen (Galerien verschieben beim Einfügen gern).

### A3 – geänderte Properties

### A3.1 · `conKaKarte.BorderThickness`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte` → BorderThickness

```
If(varZeigeFehlend && fnFehlt(ThisItem.Typ; ThisItem.Pflicht; ThisItem.Bewertung; ThisItem.WertText; ThisItem.WertZahl; ThisItem.Kommentar; ThisItem.FotoModus; CountRows(Filter(colFotos; PruefpunktID = ThisItem.PruefpunktID && !Uebernommen)) + fnLinkAnzahl(ThisItem.Fotos); ThisItem.KommentarPflicht; ThisItem.Grenzmodus; ThisItem.MinWert; ThisItem.MaxWert; ThisItem.Kritisch && !ThisItem.KritischOk); 4; ThisItem.Bewertung = "NIO"; 2; 1)
```

```diff
- If(ThisItem.Bewertung = "NIO" || (varZeigeFehlend && fnFehlt(ThisItem.Typ; ThisItem.Pflicht; ThisItem.Bewertung; ThisItem.WertText; ThisItem.WertZahl; ThisItem.Kommentar; ThisItem. …
+ If(varZeigeFehlend && fnFehlt(ThisItem.Typ; ThisItem.Pflicht; ThisItem.Bewertung; ThisItem.WertText; ThisItem.WertZahl; ThisItem.Kommentar; ThisItem.FotoModus; CountRows(Filter(col …
```

**Kurz erklärt:** Offener Punkt (nach dem ersten Speichern-Versuch, es fehlt noch etwas) bekommt einen dicken Rahmen (4), ein Mangel einen normalen (2), sonst 1. Die Farbe bleibt wie bisher: rot bei Mangel oder offenem Punkt.

**Nachprüfen:** endet auf `ThisItem.Kritisch && !ThisItem.KritischOk); 4; ThisItem.Bewertung = "NIO"; 2; 1)`

### A3.2 · `conKaKarte.Height`

**Pfad:** `scrKategorie › galKaPruefpunkte › conKaKarte` → Height

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0)) + 56 + If(txtKaKommentar.Visible || btnKaFoto.Visible; 68; 0) + 20 + If(lblKaStatus.Visible; 36; 0)
```

```diff
-(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0)) + 56 + If(txtKaKommentar.Visible || btnKaFoto.Visible; 68; 0) + 20
+(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0)) + 56 + If(txtKaKommentar.Visible || btnKaFoto.Visible; 68; 0) + 20 + If(lblKaStatus.Visible; 36; 0)
```

**Kurz erklärt:** Karte wird 36 px höher, wenn das neue Schild unten sichtbar ist.

**Nachprüfen:** endet auf `entar.Visible || btnKaFoto.Visible; 68; 0) + 20 + If(lblKaStatus.Visible; 36; 0)`

## Test

| # | Schritt | erwartet |
|---|---|---|
| T1 | Punkt auf n.i.O., Kommentar ausgefüllt | unten hellrotes Schild „●  Mangel“, Rahmen rot normal |
| T2 | Punkt auf n.i.O., Kommentar leer → Speichern | Schild rot „!  Noch offen: Kommentar fehlt“, Rahmen dick |
| T3 | Anderer Pflichtpunkt unbeantwortet → Speichern | „!  Noch offen: Antwort fehlt“, dicker Rahmen |
| T4 | Kommentar nachtragen | Schild wechselt zu „●  Mangel“, Rahmen normal |
| T5 | i.O.-Punkt | kein Schild, Karte wie vorher |
| T6 | Kategorie im Archiv/nur Ansicht öffnen | Mängel mit „●  Mangel“, keine „Noch offen“-Schilder |

## Rückweg

`lblKaStatus` löschen, Vorher-Fassungen aus dem Anhang einsetzen.

## Anhang – Vorher-Fassungen

**Rundgang DEV `conKaKarte.BorderThickness` vorher**

```
If(ThisItem.Bewertung = "NIO" || (varZeigeFehlend && fnFehlt(ThisItem.Typ; ThisItem.Pflicht; ThisItem.Bewertung; ThisItem.WertText; ThisItem.WertZahl; ThisItem.Kommentar; ThisItem.FotoModus; CountRows(Filter(colFotos; PruefpunktID = ThisItem.PruefpunktID && !Uebernommen)) + fnLinkAnzahl(ThisItem.Fotos); ThisItem.KommentarPflicht; ThisItem.Grenzmodus; ThisItem.MinWert; ThisItem.MaxWert; ThisItem.Kritisch && !ThisItem.KritischOk)); 2; 1)
```

**Rundgang DEV `conKaKarte.Height` vorher**

```
(22 + Max(32; lblKaFrage.Height) + If(ThisItem.Hinweis <> ""; Max(24; lblKaHinweis.Height); 0)) + 56 + If(txtKaKommentar.Visible || btnKaFoto.Visible; 68; 0) + 20
```

