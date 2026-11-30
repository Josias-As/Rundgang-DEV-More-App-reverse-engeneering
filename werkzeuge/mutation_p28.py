"""Mutationstest der Paket-28-Prüfungen (pruefe_p28): python3 -I werkzeuge/mutation_p28.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baukasten as b  # noqa: E402
import rg  # noqa: E402

M = [
    ("Prüfer-Stelle mit User() (KritOk)", "btnKaKritOk.OnSelect", "KritischVon: varPruefer.Name", "KritischVon: User().FullName"),
    ("Unterschrift-Name aus User()", "lblRuUName.Text", "varPruefer.Name", "User().FullName"),
    ("Geraetekonto fehlt", "btnRgAktion.OnSelect", " Geraetekonto: User().Email,", ""),
    ("Admin nicht mehr am Konto", "App.OnStart", "Lower(User().Email)", "Lower(varPruefer.Email)"),
    ("Zurücksetzen nach Abschluss (wie P11)", "btnRuAbschluss.OnSelect", "Set(varUnterschriftOffen, false);\n                                Set(varArchivStart, false);",
     "Set(varUnterschriftOffen, false);\n                                Set(varPruefer, {Name: \"\", Email: \"\"});\n                                Set(varArchivStart, false);"),
    ("A20: Schließen nur an Email", "btnPwZu.Visible", b.PR_LEER28, 'Coalesce(varPruefer.Email, "") = ""'),
    ("A20: Prüferliste ohne ShowColumns", "scrStart.OnVisible", "ShowColumns(RG_Pruefer, ID, Title, Email, Aktiv)", "RG_Pruefer"),
    ("A16: Office365Users", "galPwSuche.Items", "'Office365-Benutzer'", "Office365Users"),
    ("A18: Suchfeld an varSchreibbar", "txtPwSuche.DisplayMode", "varIsLoading", "varSchreibbar"),
]


def main():
    st = b.Stand(rg.App("2026-10-27_0909"))
    for f in b.PAKETE:
        f(st)
    basis = b.pruefe_p28(st.props)
    z = ["Ausgangslage: %d Probleme" % len(basis)]
    ok = 0
    for titel, k, alt, neu in M:
        props = dict(st.props)
        if alt not in props[k]:
            z.append("%-42s NICHT ANWENDBAR" % titel)
            continue
        props[k] = props[k].replace(alt, neu, 1)
        g = len(b.pruefe_p28(props)) > 0
        ok += g
        z.append("%-42s %s" % (titel, "gefunden" if g else "NICHT GEFUNDEN"))
    z.append("Ergebnis: %d/%d" % (ok, len(M)))
    print("\n".join(z))
    return 0 if ok == len(M) and not basis else 1


if __name__ == "__main__":
    sys.exit(main())
