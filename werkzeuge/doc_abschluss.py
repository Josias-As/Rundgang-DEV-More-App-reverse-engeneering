"""Dokumente zu den Paketen 36-41 aus arbeit/2026-12-14_Abschlussplan/bloecke.json.
Aufruf: python3 -I werkzeuge/abschluss.py && python3 -I werkzeuge/doc_abschluss.py"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doc_app89  # noqa: E402
import rg  # noqa: E402
from doc_paket12_16 import block, pfad  # noqa: E402
import abschluss_text as T  # noqa: E402

BL = json.load(open(os.path.join(rg.REPO, "arbeit", "2026-12-14_Abschlussplan", "bloecke.json"), encoding="utf-8"))
APPNAME = {"dev": "Rundgang DEV", "bld": "Rundgang Builder"}


def paket(nr):
    for p in BL["pakete"]:
        if p["dev"]["nr"] == nr:
            return p
    raise KeyError(nr)


def neue_yaml(app, name):
    alle = {k: dict(v) for k, v in BL["neu_" + app].items()}
    if alle[name]["typ"] == "Screen":
        z = ["Screens:", "  " + name + ":", "    Properties:"]
        for k in sorted(alle[name]["props"]):
            w = doc_app89.yaml_wert(alle[name]["props"][k])
            zeilen = w.split("\n")
            z.append("      " + k + ": " + zeilen[0])
            z += ["      " + x for x in zeilen[1:]]
        z.append("    Children:")
        for k in [n for n, i in alle.items() if i["eltern"] == name]:
            z += ["      " + x for x in doc_app89.yaml_block(k, alle)]
        return z
    return doc_app89.yaml_block(name, alle)


def de(f):
    return rg.to_de(f)


def dokument(nr):
    t = T.PAKETE[nr]
    p = paket(nr)
    z = ["# Paket %d – %s" % (nr, t["titel"]), "",
         "Stand 14.12.2026. Erzeugt mit `werkzeuge/abschluss.py` und `werkzeuge/doc_abschluss.py` direkt aus den Exporten vom 14.12. "
         "(DEV 08:21, Builder 08:17). Alle Vorher-Fassungen sind zeichengleich mit diesen Exporten" + (" bzw. mit dem Stand nach Paket %s." % t["nach"] if t.get("nach") else ".") +
         " Auftrag: `arbeit/2026-12-14_Abschlussplan/AUFTRAG_PAKETE_36-41.md`.", "",
         "## Kurzfassung", ""] + t["kurz"]
    n_dev, n_bld = len(p["dev"]["props"]), len(p["bld"]["props"])
    z += ["- Umfang: Rundgang DEV %d Properties%s, Builder %d Properties%s. Generator 0 Fehler. %s **Nicht in Studio getestet.**" % (
        n_dev, (", neu " + ", ".join("`%s`" % x for x in p["dev"]["neu"])) if p["dev"]["neu"] else "",
        n_bld, (", neu " + ", ".join("`%s`" % x for x in p["bld"]["neu"])) if p["bld"]["neu"] else "", t.get("pruefung", "")), ""]
    schritt = 0
    if t.get("sp"):
        schritt += 1
        z += ["## Schritt %d – SharePoint und Daten (zuerst)" % schritt, ""] + t["sp"] + [""]
    anhang = []
    gesehen = set()
    for app, titel, keys in t["schritte"]:
        schritt += 1
        z += ["## Schritt %d – %s: %s" % (schritt, APPNAME[app], titel), ""]
        eltern = BL["eltern_" + app]
        liste = {c["key"]: c for c in p[app]["props"]}
        i = 0
        for k in keys:
            i += 1
            nr_s = "%d.%d" % (schritt, i)
            if k.startswith("#"):
                name = k[1:]
                wo = BL["neu_" + app][name]["eltern"]
                z += ["### %s · neues Steuerelement `%s`" % (nr_s, name), "",
                      ("**Wo hin:** in der Strukturansicht **`%s`** markieren → Strg+V." % pfad(wo, eltern)) if wo else "**Wo hin:** in der Strukturansicht einen Bildschirm markieren → Strg+V (legt einen neuen Bildschirm an).", "",
                      "```yaml"] + neue_yaml(app, name) + ["```", ""]
                z += t.get("nach_neu", {}).get(name, [])
                continue
            c = liste[k]
            gesehen.add((app, k))
            z += block(nr_s, k, de(c["vorher"]), de(c["nachher"]), t["erkl"][k], eltern, standard=c.get("standard", False))
            anhang += ["**%s `%s` vorher%s**" % (APPNAME[app], k, " (Standardwert)" if c.get("standard") else ""), "", "```", de(c["vorher"]), "```", ""]
    fehlt = [(a, c["key"]) for a in ("dev", "bld") for c in p[a]["props"] if (a, c["key"]) not in gesehen]
    assert not fehlt, fehlt
    neu_doc = {(a, k[1:]) for a, _, ks in t["schritte"] for k in ks if k.startswith("#")}
    oben = {(a, n) for a in ("dev", "bld") for n in p[a]["neu"] if BL["neu_" + a][n]["eltern"] not in p[a]["neu"]}
    assert oben <= neu_doc, oben - neu_doc
    z += t.get("extra", [])
    z += ["## Test", "", "| # | Schritt | erwartet |", "|---|---|---|"] + ["| %s | %s | %s |" % x for x in t["tests"]] + [""]
    z += ["## Nachprüf-Liste (nach dem Einsetzen)", ""] + t["nachpruef"] + [""]
    z += ["## Rückweg", ""] + t["rueck"] + ["", "## Anhang – Vorher-Fassungen", ""] + anhang
    datei = os.path.join(doc_app89.AUS, t["datei"])
    open(datei, "w", encoding="utf-8").write("\n".join(z) + "\n")
    print("geschrieben: pakete/%s (DEV %d, Builder %d)" % (t["datei"], n_dev, n_bld))


if __name__ == "__main__":
    for nr in (sys.argv[1:] or [str(p["dev"]["nr"]) for p in BL["pakete"]]):
        dokument(int(nr))
