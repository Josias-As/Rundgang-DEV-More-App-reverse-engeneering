"""Mutationstest für abschluss.py (Pakete 36-41): jede Mutation muss mindestens einen Fehler auslösen.
Aufruf: python3 -I werkzeuge/mutation_abschluss.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import abschluss as A  # noqa: E402
import baukasten as b  # noqa: E402
import rg  # noqa: E402


def lauf(mut):
    A.TEXTE.clear()
    dev, bld = b.Stand(rg.App(A.DEV_EXPORT)), b.Stand(rg.App(A.BLD_EXPORT))
    pakete = [f(dev, bld) for f in A.PAKETE]
    mut(dev, bld)
    for st, idx in ((dev, 0), (bld, 1)):  # geänderte Properties: Paket-Eintrag mitziehen
        for p in pakete:
            for c in p[idx]["props"]:
                c["nachher"] = st.props[c["key"]]
    f, _ = A.pruefe_alle(dev, bld, pakete)
    return f


def setze(app, key, f):
    def m(dev, bld):
        st = dev if app == "dev" else bld
        st.props[key] = f(st.props[key])
    return m


MUT = [
    ("Klammer fehlt in btnTrJa.OnSelect", setze("dev", "btnTrJa.OnSelect", lambda t: t[:-1])),
    ("IfError als Wert in neuem btnRtStAktiv", setze("bld", "btnRtStAktiv.OnSelect", lambda t: t.replace(
        'If(IsError(Patch(RG_Stationen, LookUp(RG_Stationen, ID = varRtSt), {Aktiv: neu})),\n            Notify("Nicht gespeichert. Bitte erneut versuchen.", NotificationType.Error),',
        'If(true, IfError(Patch(RG_Stationen, LookUp(RG_Stationen, ID = varRtSt), {Aktiv: neu}), Set(varPatchFehler, true)),'))),
    ("IfError als Wert in geänderter Property", setze("bld", "btnPZahlMehr.OnSelect", lambda t: t.replace("Reset(txtZaUnzu);", "If(true, IfError(Patch(colP, Defaults(colP), {}), Set(varPatchFehler, true)), false);"))),
    ("unbekannter Name in btnRtStNeu", setze("bld", "btnRtStNeu.OnSelect", lambda t: t.replace("SetFocus(txtRtStName)", "SetFokus(txtRtStName)"))),
    ("Kommentar in Formel", setze("bld", "galRtPp.Items", lambda t: t + " // Test")),
    ("Pfad wieder mit festen Trennern", setze("bld", "lblMgDOrt.Text", lambda t: 'Coalesce(x.RundgangName, "") & "  ›  " & Coalesce(x.BereichName, "")')),
    ("Karte liest Abschnittshöhe nicht", setze("dev", "conKaKarte.Y", lambda t: "If(ThisItem.AbsKopf, 52, 8)")),
    ("Text zu lang", lambda dev, bld: A.TEXTE.append(("x", "W" * 60, 14, 200, 1, 10))),
    ("unbekanntes Steuerelement", setze("bld", "btnPZahlMehr.OnSelect", lambda t: t.replace("Reset(txtZaUnzu)", "Reset(txtZaUnzulaessig)"))),
    ("Liste falsch geschrieben", setze("bld", "btnRtStNeu.OnSelect", lambda t: t.replace("Defaults(RG_Stationen)", "Defaults(RG_Station)"))),
]


def main():
    basis = lauf(lambda d, b2: None)
    print("Basis: %d Fehler" % basis)
    ok = 0
    for name, m in MUT:
        n = lauf(m)
        erkannt = n > basis
        ok += erkannt
        print("  %-40s %s (%d)" % (name, "erkannt" if erkannt else "NICHT erkannt", n))
    print("Mutation %d/%d" % (ok, len(MUT)))
    return 0 if ok == len(MUT) and basis == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
