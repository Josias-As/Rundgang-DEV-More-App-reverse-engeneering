# Unabhängige Prüfung Paket 30 (leicht), 30.11.2026

Urteil: freigabefähig, keine Befunde mit Schwere hoch/mittel.

1. Verweise auf gelöschte Steuerelemente: keine. Skript (Wortgrenzen-Suche nach allen 13 Namen) über alle Formeln im Vorher-Stand außerhalb der 13 Steuerelemente und im Nachher-Stand: 0 Treffer. Auch kein Verweis auf `conEdRechts` selbst. Nachher-Stand hat keine Vs-Steuerelemente mehr.
2. Vorher/Nachher-Diff: 182 Properties entfallen (= die 13 Steuerelemente), 0 neue, genau 4 geänderte (`lblPrTitel.Y`, `galPr.Y`, `galPr.Height`, `lblPrLeer.Y`), alle wie im Dokument. Kinder von `conEdRechts` danach: `lblPrTitel`, `galPr`, `lblPrLeer`.
3. Geometrie (Bildschirm 768, `conEdRechts` Höhe 768 − 64 = 704): Titel Y 8–38, `galPr` Y 44 bis 44 + (704 − 52) = 696, also 8 px Rand unten und 6 px Abstand zum Titel; kein Abschneiden. `lblPrLeer` Y 44, Höhe 40 liegt über `galPr`, aber nur sichtbar bei `IsEmpty(galPr.AllItems)` (gewollte Überlagerung). Keine Überlappung.
4. Dokument: Schritte, Pfade, Vorher-Werte im Anhang (392/384/384/350) und Tests T1–T4 stimmen mit den Daten überein. 
   - Niedrig: B1 nennt die zu löschenden Steuerelemente doppelt (Liste und Klammer), unschädlich. Löschen am besten `conVsKarte` (nimmt Kinder mit), `lblVsListe`, `lblVsTitel`; ein Hinweis "App-Prüfung danach" steht in T4.
   - Niedrig: Rückweg verweist auf "Git", das Repo ist laut Umgebung kein Git-Repo; besser auf `pakete/builder/scrEditor.yaml` aus dem Vorgängerpaket/Export verweisen.
   - Niedrig: Nach dem Löschen im Studio ggf. gemerkte Reihenfolge (Z-Order) prüfen; T1 deckt das ab.
Nicht in Studio getestet (Dokument sagt das selbst).
