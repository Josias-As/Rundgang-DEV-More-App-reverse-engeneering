"""Paket 30 (Builder: Vorschau weg, Prüfliste nach oben): python3 -I werkzeuge/builder.py && python3 -I werkzeuge/doc_paket30.py
Vorher = arbeit/2026-11-02_Paket8/builder_nach_p29.json."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import builder  # noqa: E402
import doc_app89  # noqa: E402
import doc_generisch as g  # noqa: E402

ERKL = {"lblPrTitel.Y": "„Prüfung: …“ steht jetzt oben in der rechten Spalte.",
        "galPr.Y": "Die Prüfliste beginnt direkt darunter.",
        "galPr.Height": "… und nutzt die ganze Höhe der Spalte.",
        "lblPrLeer.Y": "„Alles in Ordnung ✓“ an derselben Stelle wie die Liste."}


def main():
    bv = json.load(open(os.path.join(g.SNAP, "builder_nach_p29.json"), encoding="utf-8"))
    bn = json.load(open(os.path.join(builder.AUS_ARB, "bloecke.json"), encoding="utf-8"))
    weg = sorted({k.split(".")[0] for k in bv["props"]} - {k.split(".")[0] for k in bn["props"]})
    oben = [c for c in weg if bv["eltern"].get(c) not in weg]
    rest = [c for c in weg if c not in oben]
    zb, keys_b, neu_b, anh_b = g.builder_teil("builder_nach_p29.json", None, ERKL, ["Keine neuen Daten."])
    assert not neu_b and sorted(keys_b) == sorted(ERKL), (neu_b, keys_b)
    zb = zb[:6] + ["### B1 – löschen", "",
                   "In `scrEditor › conEdRechts` diese Steuerelemente **löschen**: " + ", ".join("`%s`" % c for c in oben)
                   + " (`conVsKarte` mit allen Kindern: " + ", ".join("`%s`" % c for c in rest) + "). Keine andere Formel verweist darauf (Generator geprüft).", ""] + zb[6:]
    z = ["# Paket 30 – Builder: Vorschau weg, Prüfliste nach oben", "",
         "Stand 30.11.2026. Erzeugt mit `werkzeuge/builder.py` und `werkzeuge/doc_paket30.py`. Vorher = Soll nach Paket 29 (unabhängig davon, ob 28/29 schon eingesetzt sind: die Prüfliste ändern sie nicht).", "",
         "## Kurzfassung", "",
         "- Josias (30.11.): Die Vorschau „so sieht es der Prüfer“ war nur zur Info. Sie fällt weg, ebenso die Liste „Diese Seite/Dieser Bereich enthält …“.",
         "- Die **Prüfliste** („Prüfung: … Fehler“) rückt in der rechten Spalte ganz nach oben und nutzt die volle Höhe. Sie bleibt nötig: Fehler sperren „Aktivieren …“, Antippen springt zum Punkt.",
         "- Umfang: %d Steuerelemente löschen, %d Werte (nur Lage). Generator 0 Fehler, Mutation 22/22. Unabhängig geprüft (`arbeit/2026-11-30_Paket30/pruefung_unabhaengig.md`, keine Verweise auf die gelöschten Steuerelemente) → **freigegeben. Nicht in Studio getestet.**" % (len(weg), len(keys_b)), ""] + zb + [
         "## Test", "", "| # | Schritt | erwartet |", "|---|---|---|",
         "| T1 | Editor öffnen, Prüfpunkt antippen | rechts oben „Prüfung: …“, darunter die Liste bzw. „Alles in Ordnung ✓“, keine Vorschau-Karte |",
         "| T2 | Kategorie/Bereich antippen | rechts dieselbe Prüfliste (keine Inhaltsliste mehr) |",
         "| T3 | Fehler erzeugen (z. B. Frage leeren) und in der Liste antippen | springt zum Prüfpunkt; „Aktivieren …“ grau |",
         "| T4 | App-Prüfung | keine neuen Fehler |", "",
         "## Rückweg", "", "Vorher-Werte aus dem Anhang einsetzen. Die gelöschten Steuerelemente stehen als YAML im Export vom 30.11. bzw. in `pakete/builder/teile/scrEditor_*_conEdRechts.yaml` der Fassung vor Paket 30 (Repo-Verlauf); `conEdRechts` markieren und einfügen.", "",
         "## Anhang – Vorher-Fassungen", ""] + anh_b
    open(os.path.join(doc_app89.AUS, "builder", "PAKET_30_VORSCHAU_WEG.md"), "w", encoding="utf-8").write("\n".join(z) + "\n")
    print("geschrieben: pakete/builder/PAKET_30_VORSCHAU_WEG.md (weg %s; Werte %s)" % (weg, keys_b))


if __name__ == "__main__":
    main()
