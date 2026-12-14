"""Texte der Paketdokumente 36-41 (doc_abschluss.py)."""

LAGE = "Nur Lage/Größe."

PAKETE = {}

PAKETE[36] = {
    "titel": "Lange Labels (Abschnitt-Überschrift, Kategorien, Rückfragen, Mängel-Vollansicht)",
    "datei": "PAKET_36_LANGE_LABELS.md",
    "pruefung": "Unabhängige Prüfung: nicht gemacht (Auftrag 14.12.: nur nach Rückfrage).",
    "kurz": [
        "- **DEV, Abschnitt-Überschrift** (`lblKaAbschnitt`, z. B. „Kältemaschine 1 (Außenbereich/ Display im Infrastrukturraum)“): wächst jetzt mit wie Frage und Hinweis in Paket 33. Die Karte darunter rückt um die echte Höhe nach (`Max(44; lblKaAbschnitt.Height)`), einzeilige Überschriften sehen aus wie vorher.",
        "- **DEV, Rundgang-Übersicht:** Kategorie-Namen (`lblRuKatName`, z. B. „12. Grünflächen, Parkplätze (vor Bürogebäude)“) haben jetzt 2 Zeilen (Größe 16 statt 18), der Status rückt 12 px tiefer.",
        "- **DEV, Rückfrage-Fenster** „kritisch“ und „Rückfrage“: sehr lange Fragen (bis 212 Zeichen im Bestand) werden nicht mehr abgeschnitten, das Feld scrollt.",
        "- **Builder, Mängel-Vollansicht:** Titel (`lblMgDFrage`) ohne Innenabstand 54 hoch, ab 90 Zeichen Schrift 13 (3 Zeilen), noch länger: scrollt. Ort/Verlauf/Wiederholung/Wert rücken 2–4 px tiefer und überdecken sich nicht mehr.",
        "- **Builder, Pfad ohne „›  ›“:** In Vollansicht und Liste werden leere Teile (z. B. ausgeblendeter Bereich) weggelassen: „Brandschutzrundgang TGI MMS  ›  Produktionshalle“.",
        "- **Geprüft, bleibt so** (Schätzung mit den echten Namen vom 11.12., längster Text je Art): Kategorie-Titel im Kopf (1 Zeile, passt), Rundgang-Titel im Kopf (passt), Rundgang-Karte Startseite (2 Zeilen seit Paket 33, passt), Prüfpunkt-Frage und Hinweis (wachsen seit Paket 33), Tagesfenster-Liste (scrollt seit Paket 32). Archiv-Karte `lblArName`: bei Testläufen mit dem längsten Namen wird „· Test“ am Ende abgeschnitten (nur Testläufe, bleibt).",
    ],
    "schritte": [
        ("dev", "Abschnitt-Überschrift wächst mit", ["lblKaAbschnitt.AutoHeight", "conKaKarte.Y"]),
        ("dev", "Kategorie-Name zweizeilig, Rückfragen scrollen", ["lblRuKatName.Size", "lblRuKatName.Height", "lblRuKatName.Y", "lblRuKatZustand.Y", "lblKaKritFrage.Overflow", "lblKaRueckFrage.Overflow"]),
        ("bld", "Titel der Mängel-Vollansicht", ["lblMgDFrage.Y", "lblMgDFrage.Height", "lblMgDFrage.Size", "lblMgDFrage.PaddingTop", "lblMgDFrage.PaddingBottom", "lblMgDFrage.Overflow"]),
        ("bld", "Zeilen darunter und Pfad ohne leere Teile", ["lblMgDOrt.Y", "lblMgDVerlauf.Y", "lblMgDWdh.Y", "lblMgDWert.Y", "lblMgDOrt.Text", "lblMgOrt.Text"]),
    ],
    "erkl": {
        "lblKaAbschnitt.AutoHeight": "Die Überschrift wird so hoch wie ihr Text (wie `lblKaFrage` seit Paket 33). Die Höhe-Formel bleibt stehen und wird dabei nicht mehr benutzt.",
        "conKaKarte.Y": "Die Karte beginnt unter der echten Höhe der Überschrift, mindestens wie bisher (8 + 44 = 52).",
        "lblRuKatName.Size": "16 statt 18, damit zwei Zeilen in die 84 px hohe Karte passen.",
        "lblRuKatName.Height": "Platz für 2 Zeilen.", "lblRuKatName.Y": LAGE, "lblRuKatZustand.Y": "Status-Zeile unter den zweizeiligen Namen.",
        "lblKaKritFrage.Overflow": "Lange Frage im Fenster „kritisch“ scrollt im Feld, statt unten abgeschnitten zu werden.",
        "lblKaRueckFrage.Overflow": "Ebenso im Fenster „Rückfrage“ (Frage + „Ihre Antwort …“).",
        "lblMgDFrage.Y": LAGE, "lblMgDFrage.Height": "54 statt 48: zwei Zeilen Größe 16 oder drei Zeilen Größe 13 ohne Innenabstand.",
        "lblMgDFrage.Size": "Ab 90 Zeichen kleiner (13), damit bis ca. 160 Zeichen alles sichtbar ist.",
        "lblMgDFrage.PaddingTop": "Kein Innenabstand oben (gewinnt 5 px).", "lblMgDFrage.PaddingBottom": "Kein Innenabstand unten.",
        "lblMgDFrage.Overflow": "Noch längere Texte scrollen, statt in die Zeile darunter zu laufen.",
        "lblMgDOrt.Y": LAGE, "lblMgDVerlauf.Y": LAGE, "lblMgDWdh.Y": LAGE, "lblMgDWert.Y": LAGE + " Endet weiter über den Fotos (Y 162).",
        "lblMgDOrt.Text": "Rundgang › Bereich › Kategorie, leere Teile fallen weg (kein „›  ›“ mehr, wenn der Bereich ausgeblendet/leer ist).",
        "lblMgOrt.Text": "Gleiche Regel in der Listenzeile; „· Wert: …“ bleibt am Ende.",
    },
    "tests": [
        ("T1", "DEV: Infrastrukturrundgang → Kategorie mit „Kältemaschine 1 (Außenbereich/ Display im Infrastrukturraum)“", "Überschrift zweizeilig ganz lesbar, Karte beginnt darunter"),
        ("T2", "DEV: Kategorie mit kurzer Abschnitt-Überschrift und ohne Abschnitt", "sieht aus wie vorher"),
        ("T3", "DEV: Rundgang mit Kategorie „Grünflächen, Parkplätze (vor Bürogebäude)“ öffnen", "Name zweizeilig, Status darunter nicht überdeckt"),
        ("T4", "DEV: Prüfpunkt mit sehr langer Frage kritisch/Rückfrage auslösen (Testrundgang)", "Frage scrollt im Fenster, Text darunter frei"),
        ("T5", "DEV: Tablet quer drehen (falls genutzt)", "nichts überlappt"),
        ("T6", "Builder (1366 px): Mangel „Sanitärräume (Herren WC) › Kontrolle Füllstand Seifenspender …“ öffnen", "Titel ganz lesbar, Zeile „Rundgang › …“ darunter frei"),
        ("T7", "Builder: Mangel aus Brandschutz-Produktionshalle (Bereich leer)", "Pfad „Brandschutzrundgang TGI MMS  ›  Produktionshalle“ ohne doppeltes ›, auch in der Liste"),
        ("T8", "Builder: kurzer Mangel-Titel (1 Zeile)", "Schrift 16, sieht aus wie vorher"),
    ],
    "nachpruef": [
        "- DEV `lblKaAbschnitt.AutoHeight` = `true`; `conKaKarte.Y` endet auf `lblKaAbschnitt.Height); 8)`.",
        "- DEV `lblRuKatName`: Size 16, Height 54, Y 4; `lblRuKatZustand.Y` 56.",
        "- DEV `lblKaKritFrage.Overflow` und `lblKaRueckFrage.Overflow` = `Overflow.Scroll`.",
        "- Builder `lblMgDFrage`: Y 6, Height 54, PaddingTop/Bottom 0, Overflow.Scroll, Size endet auf `> 90; 13; 16)`.",
        "- Builder `lblMgDOrt/Verlauf/Wdh/Wert.Y` = 60/80/100/120.",
        "- Builder `lblMgDOrt.Text` und `lblMgOrt.Text` enthalten `Concat(Filter(Table(`.",
    ],
    "rueck": ["Vorher-Fassungen aus dem Anhang einsetzen (Standardwerte: `AutoHeight` false, `Overflow` Hidden, `PaddingTop/Bottom` 5)."],
}
