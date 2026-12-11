import csv, sys, difflib, re
BA = r"C:/rundgang_work/repo/arbeit/2026-11-10_Bildanalyse/"
BAUM = sys.argv[1]; OUT = sys.argv[2]

KURZ = {"Infrastrukturrundgang": "Infrastruktur", "Brandschutzrundgang": "Brandschutz",
        "Haustechnikrundgang": "Haustechnik", "Legionellen Prävention": "Legionellen",
        "Gefahrstoffschränke": "Gefahrstoffschränke"}
LIVE_R = {"Infrastrukturrundgang TGI MMS": "Infrastruktur", "Brandschutzrundgang TGI MMS": "Brandschutz",
          "Haustechnikrundgang TGI MMS": "Haustechnik", "Legionellen Prävention TGI MMS": "Legionellen",
          "Sichtprüfung Gefahrstoffschränke TGI MMS": "Gefahrstoffschränke"}

# Reihenfolge der MoreApp-Unterformulare (Montag = Obermenge), Quelle 01_inventar.md 2.3 / 02_struktur_*.md
# (Raum, Unterformular wörtlich, Rundgang heute, Kategorie heute, Reihenfolge-Sicherheit)
LAUF = [
 ("Außenbereich vor Bürogebäude", "Grünflächen, Parkplätze (vor Bürogebäude)", "Haustechnik", "Grünflächen, Parkplätze (vor Bürogebäude)", "belegt"),
 ("Eingangsbereich/ Treppenhaus", "Eingangsbereich/ Treppenhaus", "Haustechnik", "Eingangsbereich/ Treppenhaus", "geschlussfolgert"),
 ("Brandmeldezentrale", "Brandmeldezentrale (BMZ)", "Brandschutz", "Brandmeldezentrale (BMZ)", "belegt"),
 ("Batterieraum", "Batterieraum", "Infrastruktur", "Batterieraum", "belegt"),
 ("Infrastrukturraum", "Infrastrukturraum", "Haustechnik", "Infrastrukturraum", "geschlussfolgert"),
 ("Infrastrukturraum", "Infrastrukturraum (IS)", "Infrastruktur", "Infrastrukturraum", "belegt"),
 ("Infrastrukturraum / Produktionshalle", "Infrastrukturraum/ Produktionshalle (BS)", "Brandschutz", "Infrastrukturraum/ Produktionshalle", "belegt"),
 ("Gefahrstoffschränke", "Gefahrstoffschränke", "Gefahrstoffschränke", "Gefahrstoffschränke", "belegt (nur Mi)"),
 ("Produktionshalle", "Produktionshalle", "Brandschutz", "Produktionshalle", "belegt"),
 ("Produktionshalle", "Produktionshalle (IS)", "Infrastruktur", "Produktionshalle", "belegt"),
 ("Büro EG", "Büro EG", "Haustechnik", "Büro EG", "geschlussfolgert"),
 ("Büro 1. OG", "Büro 1. OG", "Haustechnik", "Büro 1. OG", "geschlussfolgert"),
 ("Büro 1. OG", "Büro 1. OG (IS)", "Infrastruktur", "Büro 1. OG", "belegt"),
 ("Sozialräume", "Sozialräume", "Haustechnik", "Sozialräume", "geschlussfolgert"),
 ("Trinkwasserleitungen (alle Entnahmestellen)", "Allgemein", "Haustechnik", "Allgemein", "belegt"),
 ("Sammelstation Altöl und Gefahrstoffe", "Sammelstation für Altöl und Gefahrstoffe", "Haustechnik", "Sammelstation für Altöl und Gefahrstoffe", "belegt"),
 ("Legionellen Prävention", "Legionellen Prävention", "Legionellen", "Legionellen Prävention", "UNSICHER (Mo nicht fotografiert)"),
 ("Brandschutz (verschiedene Orte)", "Brandschutz", "Brandschutz", "Brandschutz", "belegt"),
]

def norm(s):
    s = (s or "").strip().rstrip(":").strip()
    s = re.sub(r"\s+", " ", s)
    return s.lower()

# --- Screenshot-Rohdaten
shot = {}
for f in ["infrastruktur", "brandschutz", "haustechnik", "legionellen", "gefahrstoffschraenke"]:
    with open(BA + "04_rundgang_%s.csv" % f, encoding="utf-8-sig") as fh:
        rd = csv.reader(fh, delimiter="|"); next(rd)   # Kopf hat ein "|" im Spaltennamen -> nach Position lesen
        for row in rd:
            r = KURZ[row[1]]
            tage = row[-1].strip() or ("Mi (nur PDF 28.10.)" if r == "Gefahrstoffschränke" else "")
            shot.setdefault((r, row[3]), []).append({"A": row[4], "P": row[5].strip(), "Tage": tage})

# --- Live-Stand (baum.txt)
live = {}; R = K = A = None; zaehl = 0
for line in open(BAUM, encoding="utf-8"):
    line = line.rstrip("\n")
    if not line.strip(): continue
    t, name = line.split("\t", 1)
    if t == "R": R = LIVE_R[name]
    elif t == "K": K = name; A = ""; live.setdefault((R, K), [])
    elif t == "A": A = name
    elif t == "P": zaehl += 1; live[(R, K)].append({"A": A, "P": name, "n": zaehl})

zeilen = []; stat = {}
def add(z):
    zeilen.append(z); stat[z["Abgleich"].split(":")[0]] = stat.get(z["Abgleich"].split(":")[0], 0) + 1

benutzt = set()
for nr, (raum, uf, r, k, sich) in enumerate(LAUF, 1):
    benutzt.add((r, k))
    S = shot.get((r, k), []); L = live.get((r, k), [])
    a = [norm(x["A"]) + "|" + norm(x["P"]) for x in S]
    b = [norm(x["A"]) + "|" + norm(x["P"]) for x in L]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            for i, j in zip(range(i1, i2), range(j1, j2)):
                add(dict(Nr=nr, Raum=raum, UF=uf, R=r, K=k, A=S[i]["A"], P=S[i]["P"], Tage=S[i]["Tage"],
                         Abgleich="gleich", Heute=L[j]["P"], Sich=sich, LP=L[j]))
            continue
        si = list(range(i1, i2)); lj = list(range(j1, j2))
        # paarweise nach Ähnlichkeit zuordnen
        paare = {}
        for i in si:
            best, bj = 0, None
            for j in lj:
                if j in paare.values(): continue
                q = difflib.SequenceMatcher(None, norm(S[i]["P"]), norm(L[j]["P"])).ratio()
                if q > best: best, bj = q, j
            if bj is not None and best >= 0.6: paare[i] = bj
        rest_l = [j for j in lj if j not in paare.values()]
        for i in si:
            if i in paare:
                j = paare[i]
                was = "Text geändert" if norm(S[i]["P"]) != norm(L[j]["P"]) else "Abschnitt geändert"
                add(dict(Nr=nr, Raum=raum, UF=uf, R=r, K=k, A=S[i]["A"], P=S[i]["P"], Tage=S[i]["Tage"],
                         Abgleich=was, Heute=(L[j]["A"] + " › " if L[j]["A"] else "") + L[j]["P"], Sich=sich, LP=L[j]))
            else:
                add(dict(Nr=nr, Raum=raum, UF=uf, R=r, K=k, A=S[i]["A"], P=S[i]["P"], Tage=S[i]["Tage"],
                         Abgleich="fehlt in App", Heute="", Sich=sich, LP=None))
        for j in rest_l:
            add(dict(Nr=nr, Raum=raum, UF=uf, R=r, K=k, A=L[j]["A"], P="", Tage="",
                     Abgleich="nur in App (neu)", Heute=L[j]["P"], Sich=sich, LP=L[j]))

ueber = [k for k in list(live) + list(shot) if k not in benutzt]
print("nicht zugeordnet:", ueber)
print("Zeilen:", len(zeilen), stat)
ab = [z for z in zeilen if z["A"] == "Abschluss" and z["Abgleich"].startswith("nur in App")]
zeilen = [z for z in zeilen if z not in ab]
for z in ab:
    z.update(Nr=19, Raum="Abschluss je Rundgang", UF="(gab es in MoreApp nur einmal am Formularende)", A="", Sich="App-Aufbau",
             Abgleich="nur in App (Abschluss)", Heute=z["Heute"] + " (" + z["R"] + ")")
zeilen += ab
for z in zeilen:
    z["P"] = z["P"].rstrip().rstrip(":")
cols = ["Nr", "Raum", "UF", "R", "K", "A", "P", "Tage", "Abgleich", "Heute", "Sich"]
with open(OUT, "w", encoding="utf-8") as fh:
    for z in zeilen:
        fh.write("\t".join(str(z[c]).replace("\t", " ") for c in cols) + "\n")
for z in zeilen:
    if z["Abgleich"] != "gleich":
        print(z["Nr"], z["R"], "|", z["K"], "|", z["A"], "|", z["P"], "=>", z["Abgleich"], "|", z["Heute"])

# --- Abgabe-Fassung für Peter: nur Punkte, die es heute gibt, mit heutigen Namen, in MoreApp-Laufweg-Reihenfolge
TAGE = {"Mo": "Mo", "Mo/Di/Mi": "Mo–Mi", "Mi": "Mi", "Mi (nur PDF 28.10.)": "Mi"}
abg = [z for z in zeilen if z["LP"] is not None]
assert len(abg) == zaehl and len({z["LP"]["n"] for z in abg}) == zaehl, (len(abg), zaehl)
with open(sys.argv[3], "w", encoding="utf-8") as fh:
    for z in abg:
        uf = z["UF"] if z["Nr"] != 19 else "Bemerkungen am Ende des Rundgangs"
        fh.write("\t".join(str(x) for x in [z["Nr"], z["Raum"], uf, z["R"], z["K"], z["LP"]["A"] if z["Nr"] != 19 else "", z["LP"]["P"], TAGE.get(z["Tage"], ""), z["LP"]["n"]]) + "\n")
print("Abgabe-Zeilen:", len(abg))
