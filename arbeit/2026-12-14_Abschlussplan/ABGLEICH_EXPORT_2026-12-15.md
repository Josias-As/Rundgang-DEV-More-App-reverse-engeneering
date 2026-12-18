# Export-Abgleich 15.12.2026 (Einsetz-Chat, gemessen)

Exporte: `quellen/2026-12-15_RundgangApp/` (06:41) und `quellen/2026-12-15_Verwaltung/` (06:40, Builder umbenannt in „Rundgang Verwaltung“).
Soll: `bloecke.json` (P36–39, 41), P40-YAML (`scrLaufweg2.yaml`, `conStartRoute2.yaml`) + Nachträge, P42-Formeln.

- 1275 Werte gleich. Keine doppelten Steuerelemente (`_1`).
- P38/P39 `tmrArbeit.OnTimerEnd` und `galAkt.Items`: gleich Soll inkl. P39-Einfügung.
- P42: alle 5 Formeln zeichengleich, `lblMgDVerlauf.Width` gesetzt, `btnMgDVerlauf`/`conMgVerlauf` vorhanden.
- P40: scrKategorie-Änderungen, btnStartLaufweg (ohne varWeiter, Concat-JSON, If(IsError)), scrStart.OnVisible, lblKaTitel/lblKaUnter gleich.
- „Property nicht gesetzt“ bei 30 Werten = jeweils Standardwert des Steuerelements (Höhe 40, X/Y 0, Size 13 …) → in Ordnung.
- Galerie `galStartRundgaenge` wird per `Visible` ausgeblendet (nicht per Height); die Startkarte zeigt trotzdem die Rundgänge (Screenshot Josias 14.12.) → in Ordnung.

## Abweichungen (zu korrigieren)
1. Verwaltung `conZaKarte`: `lblZaTitel.Y` = 562 (Soll 16) und `lblZaHinweis.Y` = 396 (Soll 562) – beim Einsetzen von P38 vertauscht. Folge: Titel unten, Hinweis überlagert die neuen Hinweistext-Felder.
2. App `btnStartTag.Visible` ohne `!conStartRoute.Visible && (…)` → unterer „Tag abschließen“-Knopf zusätzlich sichtbar und über der Routen-Karte.
3. App `conLwKarte.Y` = 16 (Soll `If(ThisItem.Kopf, 44, 0) + 8`) → Karte überdeckt Raum-Überschrift.
4. Klein: App `lblRuKatZustand.Y` = 54 (Soll 56, P36).

## Unabhängiger Prüfer (Subagent, 15.12.) – Befunde und Entscheidung Einsetz-Chat
Kein kritischer Befund; Tagesabschluss und PDF je Rundgang bleiben intakt (Ablauf nachverfolgt).
- Übernommen (Korrektur geliefert): btnStartLaufweg über Overlays (Visible erweitert); conLwKarte.Y; btnStartTag.Visible; colLwPP nur für heutige Kategorien (Zeilenlimit); Sortier eindeutig (+ DurchID-Anteil); btnMgDSpeichern: Schutz gegen gleichzeitige Änderung (Modified-Vergleich) + Trim auf beiden Seiten.
- Nicht übernommen (klein, bewusst): Delegation LookUp Title im Doppelstart-Schutz; IfError je Durchführung; deaktivierte Rundgänge in der Route; automatische Frist-Änderung nicht im Verlauf; Rückweg aus Listenansicht („Zur Route“ startet nur offene Rundgänge, harmlos).
- Regel für Pflege (an Eduard/Peter): Im Route-Bildschirm der Verwaltung immer ganze Kategorien in einen Raum legen; einzelne Punkte einer Kategorie in verschiedene Räume → Kategorie landet beim Raum eines ihrer Punkte.

## Abgleich 18.12.2026 (Exporte 10:45/10:46, `quellen/2026-12-18_*`)
- 1262 Werte aus Paketen 36–42 gleich; alle Abweichungen dort = spätere gewollte Änderungen (P39-Einfügung, P42, P44, Korrektur B, Route-Karten).
- Gezielte Prüfung 54 Soll-Werte (Korrekturen 15.12., P43, P44, galGl variabel): gleich bis auf 2 fehlende Formeln: `btnMgDSpeichern.OnSelect` (Korrektur C fehlt, P42-Stand) und `tmrPrTag.OnTimerEnd` (alte Titelseite „Rundgangbericht“, neue nach Skizze fehlt). Wrap/Height-„fehlt“ = Standardwerte.
- Keine doppelten Steuerelemente. galGl ist VariableHeight.
