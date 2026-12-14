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

PAKETE[37] = {
    "titel": "Testläufe heute zurücksetzen (Startseite DEV)",
    "datei": "PAKET_37_TEST_ZURUECKSETZEN.md",
    "nach": "36",
    "pruefung": "Unabhängige Prüfung: nicht gemacht (nur nach Rückfrage).",
    "kurz": [
        "- Neuer Knopf **„🧪 Testläufe heute zurücksetzen“** oben rechts auf der Startseite (Zeile „Tag“), **nur für Admins** (`varIstAdmin`, Liste `cfgAdmins`).",
        "- Antippen liest frisch: alle Läufe von **heute** (`TagText`), deren Kategorien, Mängel, Unterschriften und den Tagesabschluss. Ein Fenster zeigt die Zahlen je Liste und die Läufe.",
        "- **Abbruch**, sobald ein Lauf, eine Kategorie, ein Mangel oder ein Tagesabschluss **nicht** `TestDatensatz = true` ist: Das Fenster nennt die Läufe, der Knopf „In den Papierkorb“ ist gesperrt.",
        "- „In den Papierkorb“ liest noch einmal frisch und löscht nur, wenn sich nichts geändert hat (gleiche Zahlen und gleiche Lauf-IDs). Reihenfolge wie im Konsolen-Skript: Unterschriften, Mängel, Tagesabschluss, Kategorien, Läufe. Gelöscht wird genau nach den gezeigten IDs.",
        "- Danach Nachlese: Bleibt irgendetwas übrig (z. B. fehlendes Löschrecht), kommt eine rote Meldung und das Fenster bleibt offen. Die Startseite lädt den Tag neu (`btnStartTagLaden`).",
        "- **Nicht** gelöscht werden Fotos und PDFs in den Bibliotheken (wie im Konsolen-Skript).",
        "- `Remove` legt SharePoint-Elemente in den Papierkorb (**UNSICHER, Test T6 belegt es**). Das Löschrecht des Gerätekontos ist noch offen (T11 aus Paket 31) → Test T7.",
    ],
    "sp": [
        "Keine neue Spalte. **Rechte prüfen:** Das Konto, mit dem das Tablet angemeldet ist, braucht in `RG_Durchfuehrungen`, `RG_KategorieErgebnisse`, `RG_Maengel`, `RG_Unterschriften` und `RG_Tage` mindestens **Mitwirken** (enthält Löschen). Der Knopf erscheint aber nur, wenn dieses Konto in `cfgAdmins` steht.",
    ],
    "schritte": [
        ("dev", "Knopf auf der Startseite", ["#btnStartTestReset"]),
        ("dev", "Bestätigungsfenster", ["#conTr"]),
    ],
    "nach_neu": {
        "btnStartTestReset": ["**Kurz erklärt:** Sichtbar nur für Admins. Liest die heutigen Daten frisch und öffnet das Fenster. Er liegt rechts neben „Tag“ über der Tagesauswahl.", "",
                              "**Nachprüfen:** `Visible` = `varIstAdmin`; `OnSelect` endet auf `Set(varTrOffen; true))`.", ""],
        "conTr": ["**Kurz erklärt:** Abgedunkelter Hintergrund (sperrt die Startseite) und Karte mit Titel, Zahlen, „Abbrechen“ und „In den Papierkorb“. Liegt über allem, weil es zuletzt eingefügt wird.", "",
                  "**Nachprüfen:** `conTr.Visible` = `varTrOffen`; `btnTrJa.OnSelect` endet auf `Select(btnStartTagLaden))`; `lblTrText.Overflow` = `Overflow.Scroll`.", ""],
    },
    "erkl": {},
    "tests": [
        ("T1", "Mit einem Konto, das **nicht** in `cfgAdmins` steht, Startseite öffnen", "kein Knopf „Testläufe heute zurücksetzen“"),
        ("T2", "Admin, heute kein Lauf → Knopf", "Fenster: „gibt es keinen Lauf. Nichts zu tun.“, „In den Papierkorb“ gesperrt"),
        ("T3", "Admin: zwei **Testrundgänge** starten, einen mit Mangel (n.i.O.) abschließen, Knopf", "Fenster zeigt 2 Läufe, passende Zahl Kategorien/Mängel/Unterschriften, Liste der Läufe"),
        ("T4", "„Abbrechen“", "Fenster zu, nichts gelöscht"),
        ("T5", "erneut Knopf → „In den Papierkorb“", "grüne Meldung „Fertig – 2 Testläufe im Papierkorb“, Startseite zeigt beide Rundgänge wieder als offen"),
        ("T6", "SharePoint → Website-Papierkorb", "die Elemente aus T5 liegen dort; eins **wiederherstellen** klappt (danach wieder löschen)"),
        ("T7", "T3+T5 mit dem **Gerätekonto** des Tablets (in `cfgAdmins` eintragen oder Josias' Konto testweise ohne Löschrecht)", "mit Recht: wie T5. Ohne Löschrecht: rote Meldung „Nicht alles gelöscht …“, Fenster bleibt offen, nichts halb Gelöschtes ohne Meldung"),
        ("T8", "Einen **echten** Rundgang (kein Testrundgang) heute starten, Knopf", "Fenster „Abbruch – … keine Testdaten …“ mit dem Namen, Papierkorb-Knopf gesperrt"),
        ("T9", "Fenster offen lassen, auf einem zweiten Gerät einen weiteren Testlauf starten, dann „In den Papierkorb“", "gelbe Meldung „Der Stand hat sich geändert – nichts gelöscht“, Zahlen im Fenster jetzt neu; zweites Tippen löscht"),
        ("T10", "„In den Papierkorb“ zweimal schnell tippen", "nur ein Löschlauf (Sperre), keine Fehlermeldung"),
    ],
    "nachpruef": [
        "- In `scrStart` gibt es oben **`btnStartTestReset`** und als letztes Element **`conTr`** mit `btnTrSperre`, `conTrKarte` (darin `lblTrTitel`, `lblTrText`, `btnTrNein`, `btnTrJa`).",
        "- Formelleiste zeigt `;` (deutsch). Keine roten Fehler in den beiden `OnSelect`.",
        "- `btnTrJa.DisplayMode` enthält `IsEmpty(colTrDurch)` und `> 0`.",
        "- App-Prüfung: höchstens Delegationshinweise zu `ForAll`/`LookUp` (klein, unkritisch).",
    ],
    "rueck": ["`btnStartTestReset` und `conTr` löschen. Sonst wurde nichts geändert."],
}
