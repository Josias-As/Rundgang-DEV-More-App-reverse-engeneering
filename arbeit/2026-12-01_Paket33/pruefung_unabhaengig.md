# Unabhängige Prüfung Paket 33 (01.12.2026, sehr leicht)

Fazit: freigabefähig. Keine hohen oder mittleren Befunde.

1. ShowControls: Die Stifteingabe (klassisch, PenInput) hat nach meinem Wissen die Boolean-Property `ShowControls`, Standard true. Sicherheit mittel, Kennzeichnung UNSICHER, nicht belegt. Der Vorab-Test V1 fängt es ab, Rückfall im Paket ist beschrieben.
2. Lücke: Mit ShowControls=false verschwinden ×, Radierer und Modus-Umschalter. Das Feld leert dann nur noch `btnTagLoeschen` (setzt `varTagDa` false) und `Reset` in `btnStartTag.OnSelect` (setzt `varTagDa` false vor `varTagOffen`). Beim Abbrechen bleiben Zeichnung und `varTagDa` stehen, beim erneuten Öffnen setzt `btnStartTag` beides zurück (T4 deckt das ab). Weitere Wege sehe ich nicht. Offen bleibt Niedrig: Wer nur einen Punkt tippt, gilt als unterschrieben (OnSelect), und ein per `Reset` geleertes Feld hat weiter ein nicht leeres `.Image`. Beides ist kein Rückschritt gegenüber heute.
3. Tests: T1–T4 sind in Studio ausführbar. T1 sollte ergänzen: Vorschau (F5) starten, weil ShowControls im Studio-Editmodus anders aussehen kann. Rückweg (ShowControls=true) ist korrekt und vollständig. Niedrig: Aussage „Abbrechen leert das Feld“ steht nirgends. Gemeint ist das Leeren beim erneuten Öffnen, das passt zu T4.
