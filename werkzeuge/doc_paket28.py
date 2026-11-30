"""Paket 28 (Prüferauswahl wieder einführen): python3 -I werkzeuge/baukasten.py 2026-10-27_0909 && python3 -I werkzeuge/builder.py && python3 -I werkzeuge/doc_paket28.py
Vorher DEV = Export 30.11. 07:37 (= Kette bis Paket 26), Vorher Builder = arbeit/2026-11-02_Paket8/builder_nach_p27.json (Soll nach Paket 27)."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import builder  # noqa: E402
import doc_app89  # noqa: E402
import doc_generisch as g  # noqa: E402

AUS_FORMELN = os.path.join(doc_app89.AUS, "paket28_formeln")

ERKL_APP = {
    "App.OnStart": "Startwerte `varPruefer` (leer) und `varPrWahl` (true): Beim Start erscheint „Wer prüft?“. `varIstAdmin` bleibt am angemeldeten Konto (`User()`).",
    "scrStart.OnVisible": "Lädt die Prüferliste **mit `ShowColumns(…; ID; Title; Email; Aktiv)`** (A20: ohne das kam `Title` leer an).",
    "lblStartNutzer.Text": "Oben rechts „Name · wechseln ›“ bzw. „Kein Prüfer gewählt“. „Gewählt“ heißt: Name **und** E-Mail gefüllt (A20).",
    "lblStartNutzer.OnSelect": "Antippen öffnet „Wer prüft?“ (Wechsel jederzeit, auch mitten im Lauf).",
    "btnRgAktion.OnSelect": "**Grundlage ist die Fassung aus Paket 26** (A3/A10 bleiben). Ohne Prüfer öffnet sich „Wer prüft?“. Prüfer = gewählte Person, `Geraetekonto` = angemeldetes Konto.",
    "btnKaSpeichern.OnSelect": "**Grundlage ist die Fassung aus Paket 26** (A9 bleibt). Prüfer der Kategorie = gewählte Person.",
    "btnKaKritOk.OnSelect": "„Bescheid gegeben“ mit dem Namen der gewählten Person.",
    "btnRuAbschluss.OnSelect": "Ohne Prüfer kein Abschluss (Meldung). Mangel `FestgestelltVon` und `UnterschriftName` = gewählte Person. **Kein Zurücksetzen nach dem Abschluss** (Antwort 3: nur beim Start fragen). Unterschrift, A17-Korrektur und alles andere unverändert.",
    "lblRuUText.Text": "Name der gewählten Person im Unterschrift-Fenster.",
    "lblRuUName.Text": "Name unter der Unterschrift = gewählte Person.",
}
ERKL_B = {}
NEU_PRUEF = {
    "conPwWahl.Visible": "varPrWahl ||", "btnPwZu.Visible": "!(Coalesce(varPruefer.Email", "btnPwZu.DisplayMode": "DisplayMode.Disabled",
    "galPwSuche.Items": "'Office365-Benutzer'.SearchUserV2", "btnPwName.OnSelect": "Set(varPruefer", "btnPwTreffer.OnSelect": "Patch(RG_Pruefer",
    "txtPwSuche.DisplayMode": "If(varIsLoading", "galPwListe.Items": "Trim(Coalesce(Title", "btnPwZu.OnSelect": "Set(varPrWahl; false)",
    "lblPwHinweis.Text": "oder die App neu startest",
}
NEU_PRUEF_B = {
    "scrPruefer.OnVisible": "ShowColumns(RG_Pruefer", "galPfSuche.Items": "'Office365-Benutzer'.SearchUserV2", "txtPfSuche.DisplayMode": "If(varIsLoading",
    "btnPfNeu.OnSelect": "If(IsError(Patch(RG_Pruefer", "btnPfAktiv.OnSelect": "Patch(colPfAlle", "btnKoPruefer.OnSelect": "Navigate(scrPruefer",
}


def kurz(t, n=45):
    t = re.sub(r"\s+", " ", t.strip())
    return t[:n]


def ende(t, n=45):
    t = re.sub(r"\s+", " ", t.strip())
    return t[-n:]


def nachpruef(key, de, merkmal):
    m = merkmal
    if m not in de:
        raise ValueError("Merkmal nicht in %s: %s" % (key, m))
    return "| `%s` | `%s` | `%s` | `%s` |" % (key, kurz(de).replace("|", "\\|"), m.replace("|", "\\|"), ende(de).replace("|", "\\|"))


def rg_de(t):
    import rg
    return rg.to_de(t) if any(ch in t for ch in ",;") else t


def main():
    bl = json.load(open(doc_app89.BLOECKE, encoding="utf-8"))
    p28 = [q for q in bl["pakete"] if q["nr"] == 28][0]
    za, na, neu_a, anh_a = g.app_teil(28, ERKL_APP, [
        "Keine neuen Spalten. `RG_Pruefer` (Title, Email, Aktiv) und `RG_Durchfuehrungen.Geraetekonto` gibt es schon (Paket 11).",
        "1. Daten → Daten hinzufügen → SharePoint → IMS+ → **`RG_Pruefer`**.",
        "2. Daten → Daten hinzufügen → **Office 365-Benutzer** (Connector). Danach **Vorab-Test V1** (unten).",
        "**Rote Stellen ankündigen:** Das YAML in A2 nutzt `varPruefer`/`varPrWahl`. Bis A3.1 (`App.OnStart`) eingesetzt ist, sind sie rot – danach verschwinden sie. Reihenfolge: A1 → A2 → A3.1 → Rest von A3."])
    zb, keys_b, neu_b, anh_b = g.builder_teil("builder_nach_p27.json", None, ERKL_B, [
        "1. Daten → Daten hinzufügen → SharePoint → IMS+ → **`RG_Pruefer`**.",
        "2. Daten → Daten hinzufügen → **Office 365-Benutzer**. Danach **Vorab-Test V1** im Builder.",
        "Reihenfolge: zuerst **B1.2 `scrPruefer`**, dann B1.1 `btnKoPruefer` (der Knopf springt auf den Bildschirm und ist sonst rot)."])
    assert not keys_b, keys_b
    bn = json.load(open(os.path.join(builder.AUS_ARB, "bloecke.json"), encoding="utf-8"))

    os.makedirs(AUS_FORMELN, exist_ok=True)
    for c in p28["props"]:
        open(os.path.join(AUS_FORMELN, "DEV_" + c["key"] + ".txt"), "w", encoding="utf-8").write(doc_app89.de(c["nachher"]) + "\n")
    alle = doc_app89.neue_bis(bl, 28)
    for k in NEU_PRUEF:
        ctl, prop = k.split(".", 1)
        open(os.path.join(AUS_FORMELN, "DEV_" + k + ".txt"), "w", encoding="utf-8").write(doc_app89.de(alle[ctl]["props"][prop]) + "\n")
    for k in NEU_PRUEF_B:
        open(os.path.join(AUS_FORMELN, "BUILDER_" + k + ".txt"), "w", encoding="utf-8").write(bn["de"][k] + "\n")

    nl = ["| Property | beginnt mit | enthält | endet auf |", "|---|---|---|---|"]
    merk = {"App.OnStart": "Set(varPruefer", "scrStart.OnVisible": "ShowColumns(RG_Pruefer; ID; Title; Email; Aktiv)",
            "lblStartNutzer.Text": "wechseln ›", "lblStartNutzer.OnSelect": "Set(varPrWahl; true)",
            "btnRgAktion.OnSelect": "Geraetekonto: User().Email", "btnKaSpeichern.OnSelect": "PrueferEmail: varPruefer.Email",
            "btnKaKritOk.OnSelect": "KritischVon: varPruefer.Name", "btnRuAbschluss.OnSelect": "UnterschriftName: varPruefer.Name",
            "lblRuUText.Text": "varPruefer.Name", "lblRuUName.Text": "varPruefer.Name"}
    for c in p28["props"]:
        nl.append(nachpruef("DEV " + c["key"], doc_app89.de(c["nachher"]), merk[c["key"]]))
    for k, m in NEU_PRUEF.items():
        ctl, prop = k.split(".", 1)
        nl.append(nachpruef("DEV " + k, doc_app89.de(alle[ctl]["props"][prop]), m))
    for k, m in NEU_PRUEF_B.items():
        nl.append(nachpruef("Builder " + k, bn["de"][k], m))

    z = ["# Paket 28 – Prüferauswahl wieder einführen (Gerätekonto, „Wer prüft?“ beim Start)", "",
         "Stand 30.11.2026. Erzeugt mit `werkzeuge/baukasten.py` (paket28), `werkzeuge/builder.py`, `werkzeuge/doc_paket28.py`. "
         "Vorher = **Export 30.11.** (Rundgang DEV 07:37 = Stand nach Paket 26, zeichengleich geprüft; Builder 07:41 = Stand nach Paket 27, Abweichungen siehe Teil 0). "
         "Antworten von Josias: `arbeit/2026-11-30_Auftrag_Paket28/ANTWORTEN_JOSIAS.md`.", "",
         "## Kurzfassung", "",
         "- Das Tablet läuft mit einem **gemeinsamen Gerätekonto**. Beim **Start** fragt die App „Wer prüft?“ (Liste `RG_Pruefer` + „Andere Person suchen“). Der Prüfer gilt, bis jemand oben rechts „wechseln“ tippt oder die App neu startet – **nach dem Abschluss wird nicht neu gefragt**. Keine PIN.",
         "- Prüfer statt `User()` an allen Prüfer-Stellen (Start, Kategorie, kritisch, Abschluss, Unterschrift). `Geraetekonto` = angemeldetes Konto. **Admin bleibt am Konto** (`User()`).",
         "- Builder: Bildschirm **„👤 Prüfer“** wie in Paket 11 (Liste, aktiv/inaktiv, Personensuche).",
         "- **Fehler vom ersten Einsetzen sind eingebaut:** A16 Connector heißt in beiden Apps `'Office365-Benutzer'` (Vorab-Test V1), A18 Suchfelder nur an `varIsLoading`, A20 Liste mit `ShowColumns` und „gewählt“ = Name **und** E-Mail, A17 kein `IfError` als Wert (Builder-Prüfer-Bildschirm umgebaut auf `If(IsError(…))`), A19 Nachprüf-Liste am Ende + alle Formeln als Dateien in `pakete/paket28_formeln/`.",
         "- **Folge von Antwort 3:** Tippt der nächste Prüfer nicht auf „wechseln“, prüft er unter dem Namen des Vorgängers weiter. Ein Prüfer, der im Builder inaktiv gesetzt wird, bleibt bis zum Neustart oder Wechsel gewählt. Wer über „Andere Person suchen“ einen inaktiven Prüfer wählt, macht ihn wieder aktiv (wie im Builder).",
         "- Unterschrift, Kopfdaten, Paket 26 und 27 bleiben unverändert. Die Grundlage für `btnRgAktion` und `btnKaSpeichern` ist die Paket-26-Fassung aus dem Export.",
         "- Umfang: DEV %d Properties + 11 neue Steuerelemente (`conPwWahl`), Builder 1 Bildschirm + 1 Knopf, Reparaturen in Teil 0. Generatoren 0 Fehler; Mutation DEV 13/13, Builder 19/19, Paket-28-Prüfungen 9/9 "
         "(kein `User()` an Prüfer-Stellen, `varIstAdmin` weiter `User()`, kein Zurücksetzen nach dem Abschluss, A16/A18/A20). Unabhängig geprüft (`arbeit/2026-11-30_Paket28/pruefung_unabhaengig.md`, kein hoher Befund, alle 8 Befunde eingearbeitet) → **zum Einfügen freigegeben. Nicht in Studio getestet.**" % na, "",
         "## Teil 0 – Reparaturen aus dem Export 30.11. (zuerst)", "",
         "| # | App | Befund im Export | Was tun |", "|---|---|---|---|",
         "| R1 | Builder | Paket 27: Der alte Knopf `btnPZahlMehr` steht noch in `conPZahl` (Text „Verlauf/Vergleich: an ›“, Y 56); der neue heißt `btnPZahlMehr_1` (in `conEdP`). | Strukturansicht `scrEditor › conEdMitte › conEdP › conPZahl › btnPZahlMehr` **löschen**, dann `conEdP › btnPZahlMehr_1` **umbenennen** in `btnPZahlMehr`. Keine Formel verweist darauf. |",
         "| R2 | Builder | `lblPKat.Y` = 206 (Soll 186): „Gehört zur Kategorie“ liegt auf der Auswahl. | `lblPKat.Y` = `186` |",
         "| R3 | Rundgang DEV | `btnKaBild`/`conKaBild` (Paket 24) noch da, `btnKaBild.Visible` = `ThisItem.BildID > 0` → zweiter Knopf neben ⓘ. | In `scrKategorie` `btnKaBild` und `conKaBild` (mit Kindern) **löschen**. Keine andere Formel verweist darauf (geprüft). |", "",
         "Bewusst **nicht** geändert (vermutlich Josias’ Optik): Builder `txtPHinweis.Size` 9, `lblPAbschnitt.Y` 184, `lblLiName.Width` 500, `btnLiVerwerfen.Width` 170, `conPlTermine` 982/116; leerer Bildschirm `Screen1` im Builder (nirgends angesprungen, kann gelöscht werden); DEV `btnArOeffnen.X`.", "",
         "## Vorab-Test V1 – Connector-Name (A16), in **jeder** App direkt nach „Daten hinzufügen“", "",
         "1. Ein Probe-Label einfügen, `Text` =", "", "```", "'Office365-Benutzer'.MyProfileV2().displayName", "```", "",
         "2. Erwartet: der Name des Gerätekontos, nichts rot.",
         "3. **Rot?** Links unter „Daten“ nachsehen, wie der Connector heißt (z. B. `Office365Users`). Dann in den Formeln dieses Pakets `'Office365-Benutzer'` durch diesen Namen ersetzen (DEV: `galPwSuche.Items`; Builder: `galPfSuche.Items`) und dem Analyse-Chat melden.",
         "4. Probe-Label wieder löschen.", ""] + za + zb + [
         "## Test", "", "| # | Schritt | erwartet |", "|---|---|---|",
         "| T1 | DEV neu starten | Vollbild „Wer prüft?“; ohne Auswahl geht nichts, „Schließen“ ist nicht da |",
         "| T2 | „Andere Person suchen“: 3 Buchstaben eines Kollegen | Treffer mit Abteilung; antippen → Startseite, oben „Name · wechseln ›“; Kollege steht in `RG_Pruefer` (mit Namen) |",
         "| T3 | Name oben antippen → anderen wählen | Wechsel ohne Neustart; „Schließen“ sichtbar, solange ein Prüfer gewählt ist |",
         "| T4 | Rundgang starten, Kategorie speichern | `PrueferName`/`PrueferEmail` = gewählte Person, `Geraetekonto` = Gerätekonto; nur Kategorien mit aktivem Prüfpunkt (Paket 26 bleibt) |",
         "| T5 | „Rundgang abschließen“ | Unterschrift-Fenster mit dem Namen der gewählten Person |",
         "| T6 | Unterschreiben und abschließen | Protokoll mit Unterschrift und Name der gewählten Person; Mängel `FestgestelltVon` = ihre E-Mail |",
         "| T7 | Zurück zur Startseite | **Kein** „Wer prüft?“: oben steht weiter derselbe Name (Antwort 3) |",
         "| T8 | App ganz beenden (Tablet: aus der Liste der offenen Apps wegwischen; Browser: Seite neu laden) und neu öffnen | „Wer prüft?“ erscheint wieder (nur Minimieren startet die App nicht neu) |",
         "| T9 | Builder › Ansprechpartner › 👤 Prüfer: Person suchen, „+“; Eintrag inaktiv | Suchfeld ist bedienbar (A18); erscheint/verschwindet in der App-Auswahl (nach Neustart) |",
         "| T10 | Mitten im Lauf Prüfer wechseln, Kategorie speichern | neue Kategorie mit neuem Prüfer, ältere behalten ihren; Unterschrift leistet, wer abschließt |",
         "| T11 | Kritischer Mangel → „Bescheid gegeben“ | `KritischVon` = gewählte Person |",
         "| T12 | Admin-Funktionen (Testmodus usw.) | hängen weiter am angemeldeten Konto, nicht am gewählten Prüfer |",
         "| T13 | Startseite: „Weiter ›“ im roten Hinweis direkt nach dem Start | erst „Wer prüft?“, der Hinweis liegt darunter |",
         "| T14 (A20) | In SharePoint bei einem Prüfer `Title` auf ein Leerzeichen setzen (Pflichtspalte), App neu starten | dieser Eintrag erscheint **nicht** in der Liste; ein Prüfer ohne Namen kann nicht gewählt werden, „Schließen“ bleibt weg. Danach `Title` wieder eintragen |",
         "| T15 | Builder: Prüfer auf „inaktiv“, DEV neu starten | erscheint nicht mehr in der Liste. Über „Andere Person suchen“ gewählt → wird wieder aktiv (in `RG_Pruefer` und im Builder) |", "",
         "Alle Tests immer ab der Startseite (`scrStart`) beginnen, in Studio also nicht direkt auf einem anderen Bildschirm in die Vorschau gehen – sonst ist kein Prüfer gewählt.", "",
         "## Rückweg", "", "Reihenfolge, sonst wird es rot: 1. Vorher-Fassungen aus dem Anhang einsetzen (alle 10 DEV-Properties). 2. `conPwWahl` (DEV) bzw. `btnKoPruefer`, dann `scrPruefer` (Builder) löschen. 3. Zuletzt die Datenquellen `RG_Pruefer` und Office 365-Benutzer entfernen (= Stand Paket 25/26). Teil 0 bleibt.", "",
         "## Nachprüf-Liste (A19) – nach dem Einsetzen jede Zeile in Studio vergleichen", "",
         "Alle Formeln stehen zusätzlich als Dateien in `pakete/paket28_formeln/` (eine Datei je Property, deutsch).", ""] + nl + ["",
         "Danach veröffentlichen und **beide Apps exportieren** – ich gleiche maschinell gegen den Soll-Stand ab.", "",
         "## Anhang – Vorher-Fassungen", ""] + anh_a + anh_b
    open(os.path.join(doc_app89.AUS, "PAKET_28_PRUEFERAUSWAHL.md"), "w", encoding="utf-8").write("\n".join(z) + "\n")
    print("geschrieben: pakete/PAKET_28_PRUEFERAUSWAHL.md (DEV %d Properties, neu %s; Builder neu %s)" % (na, neu_a, neu_b))


if __name__ == "__main__":
    main()
