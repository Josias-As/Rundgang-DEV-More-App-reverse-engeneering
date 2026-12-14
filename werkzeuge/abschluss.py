"""Pakete 36-41 (Abschlussplan 14.12.2026) direkt auf den Exporten vom 14.12. (DEV 08:21, Builder 08:17).
Aufruf: python3 -I werkzeuge/abschluss.py   ->  arbeit/2026-12-14_Abschlussplan/bloecke.json, pruefung_auto.txt
Jedes Vorher ist zeichengleich mit dem Export (bzw. mit dem Stand nach dem vorigen Paket dieser Kette)."""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baukasten as b  # noqa: E402
import rg  # noqa: E402
from baukasten import Abbruch, aendern, ganz, neues_control, standard_ersetzen, rep  # noqa: E402

DEV_EXPORT = "2026-12-14_0821"
BLD_EXPORT = "2026-12-14_Builder"
AUS = os.path.join(rg.REPO, "arbeit", "2026-12-14_Abschlussplan")

# (Steuerelement, Text, Size, Breite px, erlaubte Zeilen, Innenabstand) – Textbreiten neuer/geänderter Texte
TEXTE = []


def neu(nr):
    return {"nr": nr, "props": [], "neu": [], "sp": []}


# ---------------------------------------------------------------- Paket 36 Lange Labels
P36_ORT = 'Concat(Filter(Table({t: Coalesce({m}.RundgangName, "")}, {t: Coalesce({m}.BereichName, "")}, {t: Coalesce({m}.KategorieName, "")}), Trim(t) <> ""), t, "  ›  ")'


def ort(m):
    return P36_ORT.replace("{m}", m)


def paket36(dev, bld):
    pd, pb = neu(36), neu(36)
    # DEV: Abschnitt-Überschrift wächst mit (Muster Paket 33)
    standard_ersetzen(dev, pd, "36.1", "lblKaAbschnitt.AutoHeight", "false", "true")
    ganz(dev, pd, "36.1", "conKaKarte.Y", "If(ThisItem.AbsKopf, 8 + Max(44, lblKaAbschnitt.Height), 8)")
    # DEV: Kategorie-Name in der Rundgang-Übersicht zweizeilig
    ganz(dev, pd, "36.2", "lblRuKatName.Size", "16")
    ganz(dev, pd, "36.2", "lblRuKatName.Height", "54")
    ganz(dev, pd, "36.2", "lblRuKatName.Y", "4")
    ganz(dev, pd, "36.2", "lblRuKatZustand.Y", "56")
    # DEV: lange Fragen in den beiden Rückfrage-Fenstern scrollen statt abschneiden
    standard_ersetzen(dev, pd, "36.3", "lblKaKritFrage.Overflow", "Overflow.Hidden", "Overflow.Scroll")
    standard_ersetzen(dev, pd, "36.3", "lblKaRueckFrage.Overflow", "Overflow.Hidden", "Overflow.Scroll")
    # Builder: Titel der Mängel-Vollansicht
    ganz(bld, pb, "36.4", "lblMgDFrage.Y", "6")
    ganz(bld, pb, "36.4", "lblMgDFrage.Height", "54")
    ganz(bld, pb, "36.4", "lblMgDFrage.Size", "If(Len(LookUp(colMg, ID = varMgID).Frage) > 90, 13, 16)")
    standard_ersetzen(bld, pb, "36.4", "lblMgDFrage.PaddingTop", "5", "0")
    standard_ersetzen(bld, pb, "36.4", "lblMgDFrage.PaddingBottom", "5", "0")
    standard_ersetzen(bld, pb, "36.4", "lblMgDFrage.Overflow", "Overflow.Hidden", "Overflow.Scroll")
    ganz(bld, pb, "36.5", "lblMgDOrt.Y", "60")
    ganz(bld, pb, "36.5", "lblMgDVerlauf.Y", "80")
    ganz(bld, pb, "36.5", "lblMgDWdh.Y", "100")
    ganz(bld, pb, "36.5", "lblMgDWert.Y", "120")
    ganz(bld, pb, "36.6", "lblMgDOrt.Text", "With({m: LookUp(colMg, ID = varMgID)}, " + ort("m") + ")")
    aendern(bld, pb, "36.6", "lblMgOrt.Text", lambda t: rep(t,
            'Coalesce(ThisItem.RundgangName, "") & "  ›  " & Coalesce(ThisItem.BereichName, "") & "  ›  " & Coalesce(ThisItem.KategorieName, "")',
            ort("ThisItem")))
    return pd, pb


def zeilen_check():
    """Schätzung mit echten Namen (live_stand_2026-12-11_baum.txt): wie viele Zeilen braucht der längste Text, wie viele passen."""
    rows = [z.rstrip("\n").split("\t") for z in open(os.path.join(rg.REPO, "arbeit", "2026-12-11_Routenplanung", "live_stand_2026-12-11_baum.txt"), encoding="utf-8") if "\t" in z]

    def mx(t):
        return max((r[1] for r in rows if r[0] == t), key=lambda s: b.textbreite(s, 20))
    faelle = [  # Steuerelement, Text, Size, Breite, Höhe vorher, Höhe nachher, Zeilenhöhe-Faktor
        ("lblKaAbschnitt (DEV)", mx("A"), 17, 712, 44, None),
        ("lblRuKatName (DEV)", "12. " + mx("K"), 16, 460, 32, 54),
        ("lblKaTitel (DEV)", mx("K"), 24, 720, 40, 40),
        ("lblRgName (DEV)", mx("R"), 20, 484, 62, 62),
        ("lblRuTitel (DEV)", mx("R"), 24, 720, 40, 40),
        ("lblKaKritFrage (DEV)", mx("P"), 18, 672, 92, "scrollt"),
        ("lblMgDFrage (Builder, 1366)", mx("K") + " › " + mx("P")[:60], 16, 562, 48, 54),
    ]
    aus = []
    for n, t, s, w, h0, h1 in faelle:
        px = b.textbreite(t, s) * 1.1
        noetig = int(px // (w - 10)) + 1
        zh = s * 1.333  # belegt: lblRgName Size 20, Höhe 62 zeigt 2 Zeilen (Paket 33, getestet)
        pad = 0 if n.startswith("lblMgDFrage") else 8
        passt = h1 if isinstance(h1, str) else (int((h1 - pad) // zh) if h1 else 99)
        aus.append((n, t, s, w, noetig, passt))
    return aus


PAKETE = [paket36]


def main():
    dev = b.Stand(rg.App(DEV_EXPORT))
    bld = b.Stand(rg.App(BLD_EXPORT))
    for st, name in ((dev, "Rundgang DEV"), (bld, "Rundgang Builder")):
        if name == "Rundgang DEV":
            assert "colAntworten" in st.props["scrKategorie.OnVisible"], "falsche App"
        else:
            assert "scrMaengel" in {v for v in st.app.eltern.values()}, "falsche App"
    pakete = []
    for f in PAKETE:
        pd, pb = f(dev, bld)
        pakete.append((pd, pb))
    zeilen, fehler = [], 0
    for app, st, idx in (("DEV", dev, 0), ("Builder", bld, 1)):
        f, z = b.pruefe(st, [p[idx] for p in pakete if p[idx]["props"] or p[idx]["neu"]])
        fehler += f
        zeilen += ["### %s" % app] + z
    fx, zx = extra_pruefungen(dev, bld)
    fehler += fx
    zeilen += zx
    os.makedirs(AUS, exist_ok=True)
    daten = {"dev_export": DEV_EXPORT, "bld_export": BLD_EXPORT, "pakete": [{"dev": pd, "bld": pb} for pd, pb in pakete],
             "neu_dev": {k: {"eltern": e, "typ": t, "props": {pk.split(".", 1)[1]: v for pk, v in dev.props.items() if pk.split(".", 1)[0] == k}} for k, (e, t) in dev.neue_controls.items()},
             "neu_bld": {k: {"eltern": e, "typ": t, "props": {pk.split(".", 1)[1]: v for pk, v in bld.props.items() if pk.split(".", 1)[0] == k}} for k, (e, t) in bld.neue_controls.items()},
             "eltern_dev": dict(dev.app.eltern), "eltern_bld": dict(bld.app.eltern)}
    for k, (e, t) in dev.neue_controls.items():
        daten["eltern_dev"][k] = e
    for k, (e, t) in bld.neue_controls.items():
        daten["eltern_bld"][k] = e
    json.dump(daten, open(os.path.join(AUS, "bloecke.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    text = "\n".join(zeilen + ["", "Fehler gesamt: %d" % fehler])
    open(os.path.join(AUS, "pruefung_auto.txt"), "w", encoding="utf-8").write(text + "\n")
    print(text)
    return 1 if fehler else 0


def extra_pruefungen(dev, bld):
    z, f = ["### Zusatzprüfungen"], 0
    # P36: kein doppeltes "›" mehr in Ort-Zeilen
    for st, keys in ((bld, ("lblMgDOrt.Text", "lblMgOrt.Text")),):
        for k in keys:
            if '"  ›  " & Coalesce' in st.props[k]:
                z.append("  FEHLER %s baut den Pfad noch mit festen Trennern" % k)
                f += 1
    if "lblKaAbschnitt.Height" not in dev.props["conKaKarte.Y"]:
        z.append("  FEHLER conKaKarte.Y liest die echte Höhe des Abschnitts nicht")
        f += 1
    z.append("  Zeilen-Schätzung mit echten Namen (Stand 11.12.):")
    for n, t, s, w, noetig, passt in zeilen_check():
        z.append("    %-28s Size %2d, %3d px: %d Zeile(n) nötig, Platz %s  %r" % (n, s, w, noetig, "wächst mit" if passt == 99 else passt, t[:70]))
    return f, z


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Abbruch as e:
        print("ABBRUCH:", e)
        sys.exit(2)
