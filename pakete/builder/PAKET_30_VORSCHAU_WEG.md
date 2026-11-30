# Paket 30 – Builder: Vorschau weg, Prüfliste nach oben

Stand 30.11.2026. Erzeugt mit `werkzeuge/builder.py` und `werkzeuge/doc_paket30.py`. Vorher = Soll nach Paket 29 (unabhängig davon, ob 28/29 schon eingesetzt sind: die Prüfliste ändern sie nicht).

## Kurzfassung

- Josias (30.11.): Die Vorschau „so sieht es der Prüfer“ war nur zur Info. Sie fällt weg, ebenso die Liste „Diese Seite/Dieser Bereich enthält …“.
- Die **Prüfliste** („Prüfung: … Fehler“) rückt in der rechten Spalte ganz nach oben und nutzt die volle Höhe. Sie bleibt nötig: Fehler sperren „Aktivieren …“, Antippen springt zum Punkt.
- Umfang: 13 Steuerelemente löschen, 4 Werte (nur Lage). Generator 0 Fehler, Mutation 22/22. Unabhängig geprüft (`arbeit/2026-11-30_Paket30/pruefung_unabhaengig.md`, keine Verweise auf die gelöschten Steuerelemente) → **freigegeben. Nicht in Studio getestet.**

## Teil B – Builder

### B0 – Daten

Keine neuen Daten.

### B1 – löschen

In `scrEditor › conEdRechts` diese Steuerelemente **löschen**: `conVsKarte`, `lblVsListe`, `lblVsTitel` (`conVsKarte` mit allen Kindern: `btnVsIO`, `btnVsNIO`, `ddVsAuswahl`, `lblVsDatum`, `lblVsEinheit`, `lblVsFrage`, `lblVsHinweis`, `lblVsMehr`, `lblVsRegeln`, `txtVsWert`). Keine andere Formel verweist darauf (Generator geprüft).

### B2.1 · `galPr.Height`

**Pfad:** `scrEditor › conEdRechts › galPr` → Height

```
Parent.Height - 52
```

```diff
-Parent.Height - 392
+Parent.Height - 52
```

**Kurz erklärt:** … und nutzt die ganze Höhe der Spalte.

**Nachprüfen:** endet auf `Parent.Height - 52`

### B2.2 · `galPr.Y`

**Pfad:** `scrEditor › conEdRechts › galPr` → Y

```
44
```

```diff
-384
+44
```

**Kurz erklärt:** Die Prüfliste beginnt direkt darunter.

**Nachprüfen:** endet auf `44`

### B2.3 · `lblPrLeer.Y`

**Pfad:** `scrEditor › conEdRechts › lblPrLeer` → Y

```
44
```

```diff
-384
+44
```

**Kurz erklärt:** „Alles in Ordnung ✓“ an derselben Stelle wie die Liste.

**Nachprüfen:** endet auf `44`

### B2.4 · `lblPrTitel.Y`

**Pfad:** `scrEditor › conEdRechts › lblPrTitel` → Y

```
8
```

```diff
-350
+8
```

**Kurz erklärt:** „Prüfung: …“ steht jetzt oben in der rechten Spalte.

**Nachprüfen:** endet auf `8`

## Test

| # | Schritt | erwartet |
|---|---|---|
| T1 | Editor öffnen, Prüfpunkt antippen | rechts oben „Prüfung: …“, darunter die Liste bzw. „Alles in Ordnung ✓“, keine Vorschau-Karte |
| T2 | Kategorie/Bereich antippen | rechts dieselbe Prüfliste (keine Inhaltsliste mehr) |
| T3 | Fehler erzeugen (z. B. Frage leeren) und in der Liste antippen | springt zum Prüfpunkt; „Aktivieren …“ grau |
| T4 | App-Prüfung | keine neuen Fehler |

## Rückweg

Vorher-Werte aus dem Anhang einsetzen. Die gelöschten Steuerelemente stehen als YAML im Export vom 30.11. bzw. in `pakete/builder/teile/scrEditor_*_conEdRechts.yaml` der Fassung vor Paket 30 (Repo-Verlauf); `conEdRechts` markieren und einfügen.

## Anhang – Vorher-Fassungen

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

