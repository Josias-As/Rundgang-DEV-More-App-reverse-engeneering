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


# ---------------------------------------------------------------- Paket 37 Test-Zurücksetzen
# Vorlage: arbeit/2026-12-14_Abschlussplan/vorlage_test_zuruecksetzen.js (Einsetz-Chat 08.12.)
P37_LADEN = '''Set(varTrTag, Text(Today(), "yyyy-mm-dd"));
    Concurrent(Refresh(RG_Durchfuehrungen), Refresh(RG_KategorieErgebnisse), Refresh(RG_Maengel), Refresh(RG_Unterschriften), Refresh(RG_Tage));
    Concurrent(
        ClearCollect(colTrDurch, ShowColumns(Filter(RG_Durchfuehrungen, TagText = varTrTag), ID, RundgangName, Status, TestDatensatz)),
        ClearCollect(colTrErg, ShowColumns(Filter(RG_KategorieErgebnisse, TagText = varTrTag), ID, TestDatensatz)),
        ClearCollect(colTrTage, ShowColumns(Filter(RG_Tage, TagText = varTrTag), ID, TestDatensatz)),
        ClearCollect(colTrMg, ShowColumns(Filter(RG_Maengel, DurchfuehrungID = -1), ID, TestDatensatz)),
        ClearCollect(colTrUs, ShowColumns(Filter(RG_Unterschriften, DurchfuehrungID = -1), ID))
    );
    ForAll(colTrDurch As d,
        Collect(colTrMg, ShowColumns(Filter(RG_Maengel, DurchfuehrungID = d.ID), ID, TestDatensatz));
        Collect(colTrUs, ShowColumns(Filter(RG_Unterschriften, DurchfuehrungID = d.ID), ID))
    );'''
P37_FREMD = ('(CountRows(Filter(colTrDurch, !Coalesce(TestDatensatz, false))) + CountRows(Filter(colTrErg, !Coalesce(TestDatensatz, false))) + '
             'CountRows(Filter(colTrMg, !Coalesce(TestDatensatz, false))) + CountRows(Filter(colTrTage, !Coalesce(TestDatensatz, false))))')
P37_SIG = ('CountRows(colTrDurch) & "/" & CountRows(colTrErg) & "/" & CountRows(colTrMg) & "/" & CountRows(colTrUs) & "/" & CountRows(colTrTage) & "/" & '
           'Concat(colTrDurch, ID, ",") & "/" & Concat(colTrErg, ID, ",") & "/" & Concat(colTrMg, ID, ",") & "/" & Concat(colTrUs, ID, ",") & "/" & Concat(colTrTage, ID, ",")')
P37_REST = '''Set(varTrRest,
            !IsEmpty(Filter(ForAll(colTrDurch As d, {w: !IsBlank(LookUp(RG_Durchfuehrungen, ID = d.ID).ID)}), w)) ||
            !IsEmpty(Filter(ForAll(colTrErg As e, {w: !IsBlank(LookUp(RG_KategorieErgebnisse, ID = e.ID).ID)}), w)) ||
            !IsEmpty(Filter(ForAll(colTrTage As t, {w: !IsBlank(LookUp(RG_Tage, ID = t.ID).ID)}), w)) ||
            !IsEmpty(Filter(ForAll(colTrMg As m, {w: !IsBlank(LookUp(RG_Maengel, ID = m.ID).ID)}), w)) ||
            !IsEmpty(Filter(ForAll(colTrUs As u, {w: !IsBlank(LookUp(RG_Unterschriften, ID = u.ID).ID)}), w))
        );'''


def paket37(dev, bld):
    pd, pb = neu(37), neu(37)
    oeffnen = ('If(!varIsLoading && varIstAdmin && Now() >= varSperreBis,\n'
               '    Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));\n'
               '    Set(varIsLoading, true);\n'
               '    ' + P37_LADEN + '\n'
               '    Set(varTrSig, ' + P37_SIG + ');\n'
               '    Set(varIsLoading, false);\n'
               '    Set(varTrOffen, true)\n'
               ')')
    neues_control(dev, pd, "btnStartTestReset", "scrStart", "Classic/Button@2.2.0", b._knopf(
        "sekundaer", Text='"🧪 Testläufe heute zurücksetzen"', Size="12", X="Parent.Width - 344", Y="104", Width="320", Height="36",
        Visible="varIstAdmin && !varTagOffen && !varAuslassOffen && !conPwWahl.Visible", DisplayMode="If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)", OnSelect=oeffnen))
    neues_control(dev, pd, "conTr", "scrStart", "GroupContainer@1.5.0", {
        "Fill": "RGBA(0, 0, 0, 0.45)", "Width": "Parent.Width", "Height": "Parent.Height", "Visible": "varTrOffen"})
    neues_control(dev, pd, "btnTrSperre", "conTr", "Classic/Button@2.2.0", {
        "Text": '""', "Fill": "RGBA(0, 0, 0, 0)", "HoverFill": "RGBA(0, 0, 0, 0)", "PressedFill": "RGBA(0, 0, 0, 0)",
        "BorderThickness": "0", "Width": "Parent.Width", "Height": "Parent.Height"})
    neues_control(dev, pd, "conTrKarte", "conTr", "GroupContainer@1.5.0", {
        "Fill": "clrKarte", "X": "48", "Y": "(Parent.Height - Self.Height) / 2", "Width": "Parent.Width - 96", "Height": "520",
        "RadiusTopLeft": "16", "RadiusTopRight": "16", "RadiusBottomLeft": "16", "RadiusBottomRight": "16"})
    neues_control(dev, pd, "lblTrTitel", "conTrKarte", "Label@2.5.1", b._label(
        Text='"Testläufe heute zurücksetzen"', Color="clrPrimaer", FontWeight="FontWeight.Semibold", Size="19",
        X="20", Y="14", Width="Parent.Width - 40", Height="40"))
    text = ('If((IsEmpty(colTrDurch) && IsEmpty(colTrErg) && IsEmpty(colTrTage)),\n'
            '    "Für heute (" & Text(Today(), "dd.mm.yyyy") & ") gibt es keine Testdaten. Nichts zu tun.",\n'
            '    ' + P37_FREMD + ' > 0,\n'
            '    "Abbruch – heute gibt es Daten, die keine Testdaten sind. Es wird nichts gelöscht." & Char(10) & Char(10) & '
            'Concat(Filter(colTrDurch, !Coalesce(TestDatensatz, false)), "• " & RundgangName & " (" & Status & ")", Char(10)),\n'
            '    "Heute (" & Text(Today(), "dd.mm.yyyy") & "): " & CountRows(colTrDurch) & " Läufe, " & CountRows(colTrErg) & " Kategorien, " & '
            'CountRows(colTrMg) & " Mängel, " & CountRows(colTrUs) & " Unterschriften, " & CountRows(colTrTage) & " Tagesabschluss." & Char(10) & '
            '"Alles in den SharePoint-Papierkorb legen? Fotos und PDFs in den Bibliotheken bleiben." & Char(10) & Char(10) & '
            'Concat(colTrDurch, "• " & RundgangName & " (" & Status & ")", Char(10))\n'
            ')')
    neues_control(dev, pd, "lblTrText", "conTrKarte", "Label@2.5.1", b._label(
        Text=text, Color="clrTextGrau", X="20", Y="58", Width="Parent.Width - 40", Height="Parent.Height - 158",
        VerticalAlign="VerticalAlign.Top", Overflow="Overflow.Scroll"))
    neues_control(dev, pd, "btnTrNein", "conTrKarte", "Classic/Button@2.2.0", b._knopf(
        "sekundaer", Text='"Abbrechen"', X="20", Y="Parent.Height - 80", Width="180", Height="56",
        DisplayMode="If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)", OnSelect="Set(varTrOffen, false)"))
    ja = ('If(!varIsLoading && Now() >= varSperreBis && varIstAdmin,\n'
          '    Set(varSperreBis, DateAdd(Now(), 2, TimeUnit.Seconds));\n'
          '    Set(varIsLoading, true);\n'
          '    Set(varTrSigAlt, varTrSig);\n'
          '    ' + P37_LADEN + '\n'
          '    Set(varTrSig, ' + P37_SIG + ');\n'
          '    If((IsEmpty(colTrDurch) && IsEmpty(colTrErg) && IsEmpty(colTrTage)) || ' + P37_FREMD + ' > 0 || varTrSig <> varTrSigAlt,\n'
          '        Notify("Der Stand hat sich geändert – nichts gelöscht. Bitte die Zahlen prüfen und erneut bestätigen.", NotificationType.Warning),\n'
          '        ForAll(colTrUs As u, Remove(RG_Unterschriften, LookUp(RG_Unterschriften, ID = u.ID)));\n'
          '        ForAll(colTrMg As m, Remove(RG_Maengel, LookUp(RG_Maengel, ID = m.ID)));\n'
          '        ForAll(colTrTage As t, Remove(RG_Tage, LookUp(RG_Tage, ID = t.ID)));\n'
          '        ForAll(colTrErg As e, Remove(RG_KategorieErgebnisse, LookUp(RG_KategorieErgebnisse, ID = e.ID)));\n'
          '        ForAll(colTrDurch As d, Remove(RG_Durchfuehrungen, LookUp(RG_Durchfuehrungen, ID = d.ID)));\n'
          '        Concurrent(Refresh(RG_Durchfuehrungen), Refresh(RG_KategorieErgebnisse), Refresh(RG_Maengel), Refresh(RG_Unterschriften), Refresh(RG_Tage));\n'
          '        ' + P37_REST + '\n'
          '        If(varTrRest,\n'
          '            Notify("Nicht alles gelöscht. Löschrecht des Kontos prüfen oder später erneut versuchen.", NotificationType.Error),\n'
          '            Notify("Fertig – " & CountRows(colTrDurch) & " Testläufe und ihre Daten im Papierkorb.", NotificationType.Success);\n'
          '            Set(varTrOffen, false)\n'
          '        )\n'
          '    );\n'
          '    Set(varIsLoading, false);\n'
          '    Select(btnStartTagLaden)\n'
          ')')
    neues_control(dev, pd, "btnTrJa", "conTrKarte", "Classic/Button@2.2.0", b._knopf(
        "primaer", Text='"In den Papierkorb"', X="Parent.Width - 300", Y="Parent.Height - 80", Width="280", Height="56",
        DisplayMode="If(varIsLoading || (IsEmpty(colTrDurch) && IsEmpty(colTrErg) && IsEmpty(colTrTage)) || " + P37_FREMD + " > 0, DisplayMode.Disabled, DisplayMode.Edit)",
        OnSelect=ja))
    TEXTE.extend([("btnStartTestReset", "🧪 Testläufe heute zurücksetzen", 12, 320, 1, 24),
                  ("lblTrTitel", "Testläufe heute zurücksetzen", 19, 632, 1, 10),
                  ("btnTrJa", "In den Papierkorb", 15, 280, 1, 24),
                  ("btnTrNein", "Abbrechen", 15, 180, 1, 24)])
    return pd, pb


# ---------------------------------------------------------------- Paket 38 Hinweistexte änderbar
P38_TEXTE = [  # Spalte, Standardtext, Zeilen-Beschriftung im Builder, Grenzmodus
    ("TextAusserhalb", "außerhalb, bitte begründen", "außerhalb, ohne Grund", "Warnen"),
    ("TextBegruendet", "außerhalb, begründet", "außerhalb, mit Grund", "Warnen"),
    ("TextUnzulaessig", "unzulässig, bitte prüfen", "Wert unzulässig", "Sperren"),
]
P38_MAX = 40
P38_MODUS = "fnGrenzmodus(LookUp(colP, ID = varAuswahlID).Grenzmodus.Value)"
P38_PATCH = '''If(Trim(Self.Text) <> Trim(Coalesce(LookUp(colP, ID = varAuswahlID).{s}, "")),
    If(varSchreibbar && varAuswahlEbene = 3,
        Refresh(RG_Rundgaenge);
        Set(varEntwurfOk, varIstVorlage || Coalesce(LookUp(RG_Rundgaenge, ID = varRgID).EntwurfFassung, 0) = varFassung);
        If(!varEntwurfOk, Set(varSchreibbar, false); Notify("Dieser Entwurf ist nicht mehr offen (inzwischen aktiviert oder verworfen). Nichts wurde geändert. Bitte zur Übersicht.", NotificationType.Error));
        If(varEntwurfOk,
            Set(varPatchFehler, false);
            IfError(Patch(RG_Pruefpunkte, LookUp(RG_Pruefpunkte, ID = varAuswahlID && RundgangID = varRgID && Fassung = varFassung), {{{s}: Left(Trim(Self.Text), {n})}}), Set(varPatchFehler, true));
            If(varPatchFehler,
                Notify("Nicht gespeichert. Bitte erneut versuchen.", NotificationType.Error),
                Patch(colP, LookUp(colP, ID = varAuswahlID), LookUp(RG_Pruefpunkte, ID = varAuswahlID));
                Set(varGespeichertText, "Gespeichert " & Text(Now(), "hh:mm:ss"))
            )
        )
    )
)'''


def paket38(dev, bld):
    pd, pb = neu(38), neu(38)
    for st, p in ((dev, pd), (bld, pb)):
        for s, *_ in P38_TEXTE:
            st.sp.append(("RG_Pruefpunkte", s, "Text"))
            p["sp"].append(("RG_Pruefpunkte", s, "Text"))
    # DEV: lblKaZahlInfo liest die Texte aus colPP (colPP = ganze Datensätze aus RG_Pruefpunkte, neue Spalten kommen mit)
    def zahlinfo(t):
        t = rep(t, '"  ·  außerhalb, bitte begründen"', '"  ·  " & Coalesce(Trim(pt.TextAusserhalb), "außerhalb, bitte begründen")')
        t = rep(t, '"  ·  außerhalb, begründet"', '"  ·  " & Coalesce(Trim(pt.TextBegruendet), "außerhalb, begründet")', n=2)
        t = rep(t, '"  ·  unzulässig, bitte prüfen"', '"  ·  " & Coalesce(Trim(pt.TextUnzulaessig), "unzulässig, bitte prüfen")')
        return "With({pt: LookUp(colPP, ID = ThisItem.PruefpunktID)}, " + t + ")"
    aendern(dev, pd, "38.1", "lblKaZahlInfo.Text", zahlinfo)

    # Builder: Fenster „Verlauf und Vergleich“ bekommt einen Abschnitt „Hinweistexte“
    ganz(bld, pb, "38.2", "conZaKarte.Height", "720")
    ganz(bld, pb, "38.2", "lblZaTitel.Text", '"Verlauf, Vergleich und Hinweistexte"')
    ganz(bld, pb, "38.2", "lblZaHinweis.Y", "562")
    ganz(bld, pb, "38.2", "btnZaFertig.Y", "662")
    neues_control(bld, pb, "lblZaTexte", "conZaKarte", "Label@2.5.1", b._label(
        Text='If(' + P38_MODUS + ' = "Mangel", "Hinweistexte nur bei „Hinweis + Grund“ oder „nicht speicherbar“", '
             '"Hinweistexte in der App (leer = Standardtext, max. ' + str(P38_MAX) + ' Zeichen)")',
        FontWeight="FontWeight.Semibold", X="24", Y="396", Width="572", Height="24"))
    for i, (s, std, besch, modus) in enumerate(P38_TEXTE):
        k = s.replace("Text", "")[:4]  # Auss, Begr, Unzu
        y = 'If(%s = "Sperren", 430, %d)' % (P38_MODUS, 430 + 44 * i) if modus == "Sperren" else str(430 + 44 * i)
        sicht = '%s = "%s"' % (P38_MODUS, modus)
        neues_control(bld, pb, "lblZa" + k, "conZaKarte", "Label@2.5.1", b._label(
            Text='"%s"' % besch, Color="clrTextGrau", Size="12", X="24", Y=y, Width="196", Height="36", Visible=sicht))
        neues_control(bld, pb, "txtZa" + k, "conZaKarte", "Classic/TextInput@2.3.2", {
            "AccessibleLabel": '"Hinweistext %s"' % besch, "BorderColor": "clrRahmen", "Color": "clrText",
            "Default": 'Coalesce(LookUp(colP, ID = varAuswahlID).%s, "")' % s,
            "DisplayMode": "If(varSchreibbar && !varIsLoading, DisplayMode.Edit, DisplayMode.View)",
            "Fill": "clrKarte", "FocusedBorderColor": "clrPrimaer", "Font": "Font.'Segoe UI'", "HoverBorderColor": "clrPrimaer",
            "HintText": '"%s"' % std, "MaxLength": str(P38_MAX), "Size": "14", "X": "228", "Y": y, "Width": "368", "Height": "36",
            "Visible": sicht, "OnChange": P38_PATCH.format(s=s, n=P38_MAX)})
        TEXTE.append(("lblZa" + k, besch, 12, 196, 1, 10))
        TEXTE.append(("txtZa" + k + " Hint", std, 14, 368, 1, 24))
    TEXTE.append(("lblZaTexte", "Hinweistexte nur bei „Hinweis + Grund“ oder „nicht speicherbar“", 14, 572, 1, 10))
    TEXTE.append(("lblZaTexte", "Hinweistexte in der App (leer = Standardtext, max. %d Zeichen)" % P38_MAX, 14, 572, 1, 10))
    TEXTE.append(("lblZaTitel", "Verlauf, Vergleich und Hinweistexte", 18, 572, 1, 10))
    TEXTE.append(("btnPZahlMehr", "Vergleich/Texte  ›", 12, 204, 1, 24))
    gesetzt = ('Len(Trim(LookUp(colP, ID = varAuswahlID).TextAusserhalb & LookUp(colP, ID = varAuswahlID).TextBegruendet & '
               'LookUp(colP, ID = varAuswahlID).TextUnzulaessig)) > 0')
    aendern(bld, pb, "38.4", "btnPZahlMehr.OnSelect", lambda t: rep(t, "Reset(ddZaVgl);", "Reset(ddZaVgl);\n    Reset(txtZaAuss);\n    Reset(txtZaBegr);\n    Reset(txtZaUnzu);"))
    ganz(bld, pb, "38.4", "btnPZahlMehr.Text", '"Vergleich/Texte  ›"')
    for key in ("btnPZahlMehr.Fill", "btnPZahlMehr.HoverFill"):
        aendern(bld, pb, "38.4", key, lambda t: rep(t, "Coalesce(LookUp(colP, ID = varAuswahlID).VergleichPunkt, 0) <> 0,",
                                                    "Coalesce(LookUp(colP, ID = varAuswahlID).VergleichPunkt, 0) <> 0 || " + gesetzt + ","))
    # Fassungs-Kopie (Kopierstelle im Zeitgeber) und Vergleich „was ist geändert“ (galAkt)
    kopie = ', '.join('%s: Coalesce(q.%s, "")' % (s, s) for s, *_ in P38_TEXTE)
    aendern(bld, pb, "38.5", "tmrArbeit.OnTimerEnd", lambda t: rep(t, 'TextNIO: Coalesce(q.TextNIO, ""), NichtMessbar:',
                                                                   'TextNIO: Coalesce(q.TextNIO, ""), ' + kopie + ', NichtMessbar:'))
    vgl = ' || '.join('Coalesce(p.%s, "") <> Coalesce(a.%s, "")' % (s, s) for s, *_ in P38_TEXTE)
    aendern(bld, pb, "38.5", "galAkt.Items", lambda t: rep(t, 'Coalesce(p.TextNIO, "") <> Coalesce(a.TextNIO, "") ||',
                                                           'Coalesce(p.TextNIO, "") <> Coalesce(a.TextNIO, "") || ' + vgl + ' ||'))
    return pd, pb


# ---------------------------------------------------------------- Paket 41 Mängel als Teams-Aufgabe (Builder + Flow)
P41_M = "LookUp(colMg, ID = varMgID)"


def paket41(dev, bld):
    pd, pb = neu(41), neu(41)
    for s, typ in (("ZustaendigName", "Text"), ("ZustaendigEmail", "Text"), ("AufgabeGesendetAm", "Datum und Uhrzeit"),
                   ("AufgabeKarteAm", "Datum und Uhrzeit"), ("AufgabeAntwort", "Mehrere Textzeilen")):
        bld.sp.append(("RG_Maengel", s, typ))
        pb["sp"].append(("RG_Maengel", s, typ))
    oeffnen = ('If(!varIsLoading && varMgID > 0,\n'
               '    With({m: ' + P41_M + '},\n'
               '        Set(varMgAufPerson, If(Coalesce(m.ZustaendigEmail, "") = "", {Name: "", Email: ""}, {Name: Coalesce(m.ZustaendigName, m.ZustaendigEmail), Email: Lower(m.ZustaendigEmail)}))\n'
               '    );\n'
               '    Reset(txtMgAufSuche);\n'
               '    Set(varMgAufOffen, true)\n'
               ')')
    neues_control(bld, pb, "btnMgDAufgabe", "conMgDetail", "Classic/Button@2.2.0", b._knopf(
        "sekundaer", Text='If(IsBlank(' + P41_M + '.AufgabeGesendetAm), "👥 Teams-Aufgabe ›", "👥 Aufgabe gesendet")',
        Size="12", X="Parent.Width - 212", Y="200", Width="196", Height="32",
        RadiusTopLeft="6", RadiusTopRight="6", RadiusBottomLeft="6", RadiusBottomRight="6",
        DisplayMode='If(varIsLoading || ' + P41_M + '.Status.Value = mgErledigt, DisplayMode.Disabled, DisplayMode.Edit)',
        OnSelect=oeffnen))
    neues_control(bld, pb, "conMgAuf", "scrMaengel", "GroupContainer@1.5.0", {
        "Fill": "RGBA(0, 0, 0, 0.45)", "Width": "Parent.Width", "Height": "Parent.Height", "Visible": "varMgAufOffen && varMgID > 0"})
    neues_control(bld, pb, "btnMgAufSperre", "conMgAuf", "Classic/Button@2.2.0", {
        "Text": '""', "Fill": "RGBA(0, 0, 0, 0)", "HoverFill": "RGBA(0, 0, 0, 0)", "PressedFill": "RGBA(0, 0, 0, 0)",
        "BorderThickness": "0", "Width": "Parent.Width", "Height": "Parent.Height"})
    neues_control(bld, pb, "conMgAufKarte", "conMgAuf", "GroupContainer@1.5.0", {
        "Fill": "clrKarte", "X": "(Parent.Width - Self.Width) / 2", "Y": "(Parent.Height - Self.Height) / 2", "Width": "560", "Height": "560",
        "RadiusTopLeft": "12", "RadiusTopRight": "12", "RadiusBottomLeft": "12", "RadiusBottomRight": "12"})
    neues_control(bld, pb, "lblMgAufTitel", "conMgAufKarte", "Label@2.5.1", b._label(
        Text='"Mangel als Teams-Aufgabe senden"', FontWeight="FontWeight.Semibold", Size="18", X="24", Y="16", Width="512", Height="32"))
    neues_control(bld, pb, "lblMgAufFrage", "conMgAufKarte", "Label@2.5.1", b._label(
        Text=P41_M + '.Frage', Color="clrTextGrau", Size="13", X="24", Y="52", Width="512", Height="44", VerticalAlign="VerticalAlign.Top"))
    stand = ('With({m: ' + P41_M + '},\n'
             '    If(IsBlank(m.AufgabeGesendetAm), "Noch nicht als Aufgabe gesendet.",\n'
             '        "Gesendet am " & Text(m.AufgabeGesendetAm, "dd.mm.yyyy hh:mm") & " an " & Coalesce(m.ZustaendigName, m.ZustaendigEmail) & '
             'If(Trim(Coalesce(m.AufgabeAntwort, "")) = "", " · noch keine Antwort", " · Antwort: " & m.AufgabeAntwort)\n'
             '    )\n'
             ')')
    neues_control(bld, pb, "lblMgAufStand", "conMgAufKarte", "Label@2.5.1", b._label(
        Text=stand, Color="clrWarnung", Size="12", X="24", Y="100", Width="512", Height="44", VerticalAlign="VerticalAlign.Top", Overflow="Overflow.Scroll"))
    neues_control(bld, pb, "lblMgAufSuchT", "conMgAufKarte", "Label@2.5.1", b._label(
        Text='"Zuständige Person suchen"', Color="clrTextGrau", Size="12", X="24", Y="150", Width="300", Height="20"))
    neues_control(bld, pb, "txtMgAufSuche", "conMgAufKarte", "Classic/TextInput@2.3.2", {
        "AccessibleLabel": '"Zuständige Person suchen"', "BorderColor": "clrRahmen", "Color": "clrText", "Default": '""', "DelayOutput": "true",
        "DisplayMode": "If(varIsLoading, DisplayMode.View, DisplayMode.Edit)", "Fill": "clrKarte", "FocusedBorderColor": "clrPrimaer",
        "Font": "Font.'Segoe UI'", "HoverBorderColor": "clrPrimaer", "HintText": '"Name eingeben (mind. 3 Buchstaben)"', "Size": "14",
        "X": "24", "Y": "172", "Width": "512", "Height": "40"})
    neues_control(bld, pb, "galMgAufSuche", "conMgAufKarte", "Gallery@2.15.0", {
        "AccessibleLabel": '"Suchergebnisse"', "X": "24", "Y": "218", "Width": "512", "Height": "200", "TemplateSize": "44", "TemplatePadding": "0",
        "Items": "If(varMgAufOffen && Len(Trim(txtMgAufSuche.Text)) >= 3, Filter('Office365-Benutzer'.SearchUserV2({searchTerm: Trim(txtMgAufSuche.Text), top: 15, isSearchTermRequired: true}).value, !IsBlank(Mail) && AccountEnabled))"})
    gew = "Lower(ThisItem.Mail) = varMgAufPerson.Email"
    neues_control(bld, pb, "btnMgAufTreffer", "galMgAufSuche", "Classic/Button@2.2.0", b._knopf(
        "sekundaer", Text='Coalesce(ThisItem.DisplayName, ThisItem.Mail) & If(Coalesce(ThisItem.Department, "") = "", "", "  ·  " & ThisItem.Department)',
        Align="Align.Left", PaddingLeft="12", Size="13", X="0", Y="2", Width="Parent.TemplateWidth", Height="40",
        RadiusTopLeft="6", RadiusTopRight="6", RadiusBottomLeft="6", RadiusBottomRight="6",
        Fill="If(" + gew + ", clrPrimaerHell, clrKarte)", BorderThickness="If(" + gew + ", 2, 1)",
        DisplayMode="If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)",
        OnSelect='Set(varMgAufPerson, {Name: Coalesce(ThisItem.DisplayName, ThisItem.Mail), Email: Lower(ThisItem.Mail)})'))
    neues_control(bld, pb, "lblMgAufWahl", "conMgAufKarte", "Label@2.5.1", b._label(
        Text='If(varMgAufPerson.Email = "", "Noch niemand gewählt.", "Zuständig: " & varMgAufPerson.Name & " (" & varMgAufPerson.Email & ")")',
        FontWeight="FontWeight.Semibold", Size="13", X="24", Y="426", Width="512", Height="44", VerticalAlign="VerticalAlign.Top"))
    neues_control(bld, pb, "btnMgAufNein", "conMgAufKarte", "Classic/Button@2.2.0", b._knopf(
        "sekundaer", Text='"Abbrechen"', Size="14", X="24", Y="492", Width="160", Height="44",
        RadiusTopLeft="6", RadiusTopRight="6", RadiusBottomLeft="6", RadiusBottomRight="6",
        DisplayMode="If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)", OnSelect="Set(varMgAufOffen, false)"))
    senden = ('If(!varIsLoading && Now() >= varSperreBis && varMgID > 0 && varMgAufPerson.Email <> "",\n'
              '    Set(varSperreBis, DateAdd(Now(), 2, TimeUnit.Seconds));\n'
              '    Set(varIsLoading, true);\n'
              '    Set(varPatchFehler, false);\n'
              '    Set(varMgAufOk, false);\n'
              '    Refresh(RG_Maengel);\n'
              '    With({m: LookUp(RG_Maengel, ID = varMgID), t: Now()},\n'
              '        If(IsBlank(m.ID),\n'
              '            Set(varPatchFehler, true),\n'
              '            m.Status.Value = mgErledigt,\n'
              '            Notify("Der Mangel ist schon erledigt. Es wurde nichts gesendet.", NotificationType.Warning),\n'
              '            If(IsError(Patch(RG_Maengel, m, {ZustaendigName: varMgAufPerson.Name, ZustaendigEmail: varMgAufPerson.Email, AufgabeGesendetAm: t, AufgabeAntwort: "", '
              'Status: {Value: mgInArbeit}, Frist: If(IsBlank(m.Frist), DateAdd(Today(), 7, TimeUnit.Days), m.Frist), '
              'Verantwortlich: If(Trim(Coalesce(m.Verantwortlich, "")) = "", varMgAufPerson.Name, m.Verantwortlich)})), Set(varPatchFehler, true));\n'
              '            Refresh(RG_Maengel);\n'
              '            With({n: LookUp(RG_Maengel, ID = varMgID)},\n'
              '                If(!varPatchFehler && n.ZustaendigEmail = varMgAufPerson.Email && !IsBlank(n.AufgabeGesendetAm) && Abs(DateDiff(n.AufgabeGesendetAm, t, TimeUnit.Seconds)) <= 1, Set(varMgAufOk, true), Set(varPatchFehler, true))\n'
              '            )\n'
              '        )\n'
              '    );\n'
              '    Patch(colMg, LookUp(colMg, ID = varMgID), LookUp(RG_Maengel, ID = varMgID));\n'
              '    If(varPatchFehler, Notify("Nicht gesendet. Bitte erneut versuchen.", NotificationType.Error));\n'
              '    If(varMgAufOk, Notify("Aufgabe an " & varMgAufPerson.Name & " gesendet. Die Karte kommt in Teams in 1–2 Minuten.", NotificationType.Success); Set(varMgAufOffen, false));\n'
              '    Set(varIsLoading, false);\n'
              '    Reset(dpMgDFrist);\n'
              '    Reset(txtMgDVerantw)\n'
              ')')
    neues_control(bld, pb, "btnMgAufJa", "conMgAufKarte", "Classic/Button@2.2.0", b._knopf(
        "primaer", Text='If(IsBlank(' + P41_M + '.AufgabeGesendetAm), "Als Aufgabe senden", "Erneut senden")', Size="14",
        X="296", Y="492", Width="240", Height="44",
        RadiusTopLeft="6", RadiusTopRight="6", RadiusBottomLeft="6", RadiusBottomRight="6",
        DisplayMode='If(varIsLoading || varMgAufPerson.Email = "", DisplayMode.Disabled, DisplayMode.Edit)', OnSelect=senden))
    TEXTE.extend([("btnMgDAufgabe", "👥 Aufgabe gesendet", 12, 196, 1, 24),
                  ("lblMgAufTitel", "Mangel als Teams-Aufgabe senden", 18, 512, 1, 10),
                  ("btnMgAufJa", "Als Aufgabe senden", 14, 240, 1, 24),
                  ("btnMgAufNein", "Abbrechen", 14, 160, 1, 24),
                  ("txtMgAufSuche Hint", "Name eingeben (mind. 3 Buchstaben)", 14, 512, 1, 24)])
    return pd, pb


# ---------------------------------------------------------------- Paket 39 Route Teil A (SP + Builder)
def stil(st, name, ohne=("OnSelect", "OnChange", "Text", "X", "Y", "Width", "Height", "Visible", "Default", "Items", "Items.Value", "AccessibleLabel"), **kw):
    """Stil aus einem vorhandenen Steuerelement der App übernehmen (Design-Regel 10.11.)."""
    p = {k.split(".", 1)[1]: v for k, v in st.app.props.items() if k.split(".", 1)[0] == name and k.split(".", 1)[1] not in ohne}
    if not p:
        raise Abbruch("Stil-Vorlage fehlt: " + name)
    p.update(kw)
    return p


P39_KEY = "RoutenNr * 10000000 + RgID * 10000 + Reihe"
P39_LADEN = '''Set(varIsLoading, true);
    Set(varLadeText, "Route wird geladen …");
    Concurrent(Refresh(RG_Rundgaenge), Refresh(RG_Stationen), Refresh(RG_Kategorien), Refresh(RG_Pruefpunkte));
    ClearCollect(colRtRg, ForAll(Filter(RG_Rundgaenge, Aktiv = true) As r, {ID: r.ID, Name: r.Title, F: fnAktiveFassung(r.Fassung), EF: Coalesce(r.EntwurfFassung, 0), Vorlage: r.Status = "Vorlage"}));
    RemoveIf(colRtRg, Vorlage);
    ClearCollect(colRtSt, RG_Stationen);
    Clear(colRtK);
    ForAll(colRtRg As r, Collect(colRtK, ShowColumns(Filter(RG_Kategorien, RundgangID = r.ID && Fassung = r.F), ID, Title)));
    Clear(colRtPp);
    ForAll(colRtRg As r,
        Collect(colRtPp, ForAll(Filter(RG_Pruefpunkte, RundgangID = r.ID && Fassung = r.F && Aktiv = true) As p,
            {ID: p.ID, RgID: r.ID, Rg: r.Name, Kat: LookUp(colRtK, ID = p.KategorieID).Title, Frage: p.Title, StationID: Coalesce(p.StationID, 0), RoutenNr: Coalesce(p.RoutenNr, 0), Reihe: Coalesce(p.RgReihenfolge, 0)}))
    );
    If(varRtSt <> 0 && IsBlank(LookUp(colRtSt, ID = varRtSt).ID), Set(varRtSt, 0));
    Reset(txtRtStName);
    Reset(txtRtStHinweis);
    Set(varLadeText, "");
    Set(varIsLoading, false)'''
# colRtTmp = {ID, RgID, St, Neu}: zu schreibende Prüfpunkte. Schreibt aktive Fassung, die Kopie im offenen Entwurf (QuelleID) und die Sammlung.
P39_SPEICHERN = '''ClearCollect(colRtErg, ForAll(colRtTmp As t, {Ok: !IsError(Patch(RG_Pruefpunkte, LookUp(RG_Pruefpunkte, ID = t.ID), {StationID: t.St, RoutenNr: t.Neu}))}));
        ForAll(colRtTmp As t,
            With({r: LookUp(colRtRg, ID = t.RgID)},
                If(r.EF > r.F,
                    With({e: LookUp(RG_Pruefpunkte, QuelleID = t.ID && RundgangID = r.ID && Fassung = r.EF)},
                        If(!IsBlank(e.ID), Patch(RG_Pruefpunkte, e, {StationID: t.St, RoutenNr: t.Neu}))
                    )
                )
            );
            Patch(colRtPp, LookUp(colRtPp, ID = t.ID), {StationID: t.St, RoutenNr: t.Neu})
        );
        If(!IsEmpty(Filter(colRtErg, !Ok)), Notify("Nicht alles gespeichert. Bitte „↻ Neu laden“ und erneut versuchen.", NotificationType.Error))'''


def _pp_schieben(richtung):
    a, b2 = ("k - 1", "k") if richtung < 0 else ("k", "k + 1")
    grenze = "k > 1" if richtung < 0 else "k < CountRows(s)"
    return ('If(!varIsLoading && Now() >= varSperreBis && varRtSt <> 0,\n'
            '    Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));\n'
            '    Set(varIsLoading, true);\n'
            '    With({s: Sort(Filter(colRtPp, StationID = varRtSt), ' + P39_KEY + '), w: ThisItem.' + P39_KEY.replace(" RgID", " ThisItem.RgID").replace(" Reihe", " ThisItem.Reihe") + '},\n'
            '        With({k: CountRows(Filter(s, ' + P39_KEY + ' < w)) + 1},\n'
            '            If(' + grenze + ',\n'
            '                ClearCollect(colRtTmp, Filter(ForAll(Sequence(CountRows(s)) As i, With({x: Index(s, i.Value)}, '
            '{ID: x.ID, RgID: x.RgID, St: varRtSt, Alt: x.RoutenNr, Neu: If(i.Value = ' + a + ', ' + b2 + ', i.Value = ' + b2 + ', ' + a + ', i.Value)})), Alt <> Neu))\n'
            '            )\n'
            '        )\n'
            '    );\n'
            '    If(!IsEmpty(colRtTmp),\n'
            '        ' + P39_SPEICHERN + '\n'
            '    );\n'
            '    Clear(colRtTmp);\n'
            '    Set(varIsLoading, false)\n'
            ')')


def _st_schieben(richtung):
    a, b2 = ("k - 1", "k") if richtung < 0 else ("k", "k + 1")
    grenze = "k > 1" if richtung < 0 else "k < CountRows(s)"
    key = "Coalesce(Reihenfolge, 0) * 100000 + ID"
    return ('If(!varIsLoading && Now() >= varSperreBis,\n'
            '    Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));\n'
            '    Set(varIsLoading, true);\n'
            '    With({s: Sort(colRtSt, ' + key + '), w: Coalesce(ThisItem.Reihenfolge, 0) * 100000 + ThisItem.ID},\n'
            '        With({k: CountRows(Filter(s, ' + key + ' < w)) + 1},\n'
            '            If(' + grenze + ',\n'
            '                ClearCollect(colRtStTmp, Filter(ForAll(Sequence(CountRows(s)) As i, With({x: Index(s, i.Value)}, '
            '{ID: x.ID, Alt: Coalesce(x.Reihenfolge, 0), Neu: If(i.Value = ' + a + ', ' + b2 + ', i.Value = ' + b2 + ', ' + a + ', i.Value)})), Alt <> Neu));\n'
            '                ClearCollect(colRtErg, ForAll(colRtStTmp As t, {Ok: !IsError(Patch(RG_Stationen, LookUp(RG_Stationen, ID = t.ID), {Reihenfolge: t.Neu}))}));\n'
            '                ForAll(colRtStTmp As t, Patch(colRtSt, LookUp(colRtSt, ID = t.ID), {Reihenfolge: t.Neu}));\n'
            '                If(!IsEmpty(Filter(colRtErg, !Ok)), Notify("Nicht alles gespeichert. Bitte „↻ Neu laden“.", NotificationType.Error))\n'
            '            )\n'
            '        )\n'
            '    );\n'
            '    Set(varIsLoading, false)\n'
            ')')


def _pp_ziel(ziel):
    """ziel: Formel der Ziel-Station (0 = ohne Station)."""
    return ('If(!varIsLoading && Now() >= varSperreBis && ' + ziel + ' <> ThisItem.StationID,\n'
            '    Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));\n'
            '    Set(varIsLoading, true);\n'
            '    With({z: ' + ziel + '},\n'
            '        ClearCollect(colRtTmp, Table({ID: ThisItem.ID, RgID: ThisItem.RgID, St: z, Neu: If(z = 0, 0, Coalesce(Max(Filter(colRtPp, StationID = z), RoutenNr), 0) + 1)}))\n'
            '    );\n'
            '    ' + P39_SPEICHERN.replace("\n        ", "\n    ") + ';\n'
            '    Clear(colRtTmp);\n'
            '    Set(varIsLoading, false)\n'
            ')')


def _st_text(feld, laenge):
    return ('If(varRtSt <> 0 && Trim(Self.Text) <> Trim(Coalesce(LookUp(colRtSt, ID = varRtSt).' + feld + ', "")) && (Trim(Self.Text) <> "" || "' + feld + '" = "Hinweis"),\n'
            '    If(IsError(Patch(RG_Stationen, LookUp(RG_Stationen, ID = varRtSt), {' + feld + ': Left(Trim(Self.Text), ' + str(laenge) + ')})),\n'
            '        Notify("Nicht gespeichert. Bitte erneut versuchen.", NotificationType.Error),\n'
            '        Patch(colRtSt, LookUp(colRtSt, ID = varRtSt), {' + feld + ': Left(Trim(Self.Text), ' + str(laenge) + ')})\n'
            '    )\n'
            ')')


def paket39(dev, bld):
    pd, pb = neu(39), neu(39)
    for st, p in ((dev, pd), (bld, pb)):
        st.neue_quellen.add("RG_Stationen")
        for s, typ in (("Title", "Text (vorhanden)"), ("Reihenfolge", "Zahl"), ("Aktiv", "Ja/Nein"), ("Hinweis", "Text"), ("TestDatensatz", "Ja/Nein")):
            st.sp.append(("RG_Stationen", s, typ))
            p["sp"].append(("RG_Stationen", s, typ))
        for s in ("StationID", "RoutenNr"):
            st.sp.append(("RG_Pruefpunkte", s, "Zahl"))
            p["sp"].append(("RG_Pruefpunkte", s, "Zahl"))
    # Knopf in der Übersicht
    neues_control(bld, pb, "btnLiRoute", "conLiKopf" if "conLiKopf" in bld.app.typ else bld.app.eltern["btnLiMaengel"], "Classic/Button@2.2.0",
                  stil(bld, "btnLiMaengel", Text='"🧭 Route  ›"', X="Parent.Width - 864", Y="12", Width="148",
                       OnSelect='If(!varIsLoading && Now() >= varSperreBis, Set(varFrage, ""); Navigate(scrRoute, ScreenTransition.None))'))
    # Bildschirm
    neues_control(bld, pb, "scrRoute", None, "Screen", {"Fill": "clrHintergrund", "OnVisible": "Set(varFrage, \"\");\nIf(IsBlank(varRtSt), Set(varRtSt, 0));\n" + P39_LADEN.replace("\n    ", "\n")})
    neues_control(bld, pb, "conRtKopf", "scrRoute", "GroupContainer@1.5.0", stil(bld, "conMgKopf", Width="Parent.Width", Height="64"))
    neues_control(bld, pb, "btnRtZurueck", "conRtKopf", "Classic/Button@2.2.0", stil(bld, "btnMgZurueck", Text='"← Übersicht"', X="16", Y="12", Width="140",
                  OnSelect="If(!varIsLoading, Navigate(scrListe, ScreenTransition.None))"))
    neues_control(bld, pb, "lblRtTitel", "conRtKopf", "Label@2.5.1", stil(bld, "lblMgTitel", Text='"Route – Laufweg über alle Rundgänge"', X="172", Width="700", Height="64"))
    neues_control(bld, pb, "btnRtNeuLaden", "conRtKopf", "Classic/Button@2.2.0", stil(bld, "btnMgNeuLaden", Text='"↻ Neu laden"', X="Parent.Width - 176", Y="12", Width="160",
                  OnSelect="If(!varIsLoading,\n    " + P39_LADEN + "\n)"))
    # links: Stationen
    neues_control(bld, pb, "lblRtStT", "scrRoute", "Label@2.5.1", b._label(Text='"Stationen (Reihenfolge = Laufweg)"', FontWeight="FontWeight.Semibold", X="24", Y="80", Width="440", Height="24"))
    neues_control(bld, pb, "galRtSt", "scrRoute", "Gallery@2.15.0", {
        "AccessibleLabel": '"Stationen"', "Items": "Sort(colRtSt, Coalesce(Reihenfolge, 0) * 100000 + ID)",
        "X": "24", "Y": "108", "Width": "440", "Height": "420", "TemplateSize": "48", "TemplatePadding": "0"})
    gew = "ThisItem.ID = varRtSt"
    neues_control(bld, pb, "btnRtStZeile", "galRtSt", "Classic/Button@2.2.0", b._knopf(
        "sekundaer", Align="Align.Left", PaddingLeft="12", Size="13", X="0", Y="4", Width="Parent.TemplateWidth - 104", Height="40",
        RadiusTopLeft="6", RadiusTopRight="6", RadiusBottomLeft="6", RadiusBottomRight="6",
        Text='Coalesce(ThisItem.Reihenfolge, 0) & ".  " & ThisItem.Title & "  (" & CountRows(Filter(colRtPp, StationID = ThisItem.ID)) & ")" & If(Coalesce(ThisItem.Aktiv, false), "", "  · inaktiv")',
        Fill="If(" + gew + ", clrPrimaerHell, clrKarte)", BorderThickness="If(" + gew + ", 2, 1)",
        Color="If(Coalesce(ThisItem.Aktiv, false), clrPrimaer, clrTextGrau)",
        DisplayMode="If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)",
        OnSelect="Set(varRtSt, ThisItem.ID);\nReset(txtRtStName);\nReset(txtRtStHinweis)"))
    for nm, txt, x, r in (("btnRtStHoch", "▲", "Parent.TemplateWidth - 96", -1), ("btnRtStRunter", "▼", "Parent.TemplateWidth - 48", 1)):
        neues_control(bld, pb, nm, "galRtSt", "Classic/Button@2.2.0", b._knopf(
            "sekundaer", Text='"%s"' % txt, Size="12", X=x, Y="4", Width="44", Height="40",
            RadiusTopLeft="6", RadiusTopRight="6", RadiusBottomLeft="6", RadiusBottomRight="6",
            DisplayMode="If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)", OnSelect=_st_schieben(r)))
    neues_control(bld, pb, "btnRtOhne", "scrRoute", "Classic/Button@2.2.0", b._knopf(
        "sekundaer", Align="Align.Left", PaddingLeft="12", Size="13", X="24", Y="540", Width="440", Height="40",
        RadiusTopLeft="6", RadiusTopRight="6", RadiusBottomLeft="6", RadiusBottomRight="6",
        Text='"Ohne Station  (" & CountRows(Filter(colRtPp, StationID = 0)) & ")"',
        Fill="If(varRtSt = 0, clrPrimaerHell, clrKarte)", BorderThickness="If(varRtSt = 0, 2, 1)",
        DisplayMode="If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)", OnSelect="Set(varRtSt, 0)"))
    neues_control(bld, pb, "lblRtStNameT", "scrRoute", "Label@2.5.1", b._label(
        Text='If(varRtSt = 0, "Station oben auswählen, um sie zu bearbeiten", "Gewählte Station: Name und Hinweis")', Color="clrTextGrau", Size="12", X="24", Y="590", Width="440", Height="20"))
    st_edit = "If(varRtSt <> 0 && !varIsLoading, DisplayMode.Edit, DisplayMode.View)"
    neues_control(bld, pb, "txtRtStName", "scrRoute", "Classic/TextInput@2.3.2", stil(bld, "txtZaTol",
        ohne=("OnChange", "Default", "Format", "HintText", "X", "Y", "Width", "Height", "AccessibleLabel", "DisplayMode"),
        AccessibleLabel='"Name der Station"', Default='If(varRtSt = 0, "", LookUp(colRtSt, ID = varRtSt).Title)', HintText='"Name, z. B. Infrastrukturraum"',
        DisplayMode=st_edit, X="24", Y="610", Width="440", Height="36", OnChange=_st_text("Title", 255)))
    neues_control(bld, pb, "txtRtStHinweis", "scrRoute", "Classic/TextInput@2.3.2", stil(bld, "txtZaTol",
        ohne=("OnChange", "Default", "Format", "HintText", "X", "Y", "Width", "Height", "AccessibleLabel", "DisplayMode"),
        AccessibleLabel='"Hinweis zur Station"', Default='If(varRtSt = 0, "", Coalesce(LookUp(colRtSt, ID = varRtSt).Hinweis, ""))', HintText='"Hinweis, z. B. Schlüssel beim Pförtner"',
        DisplayMode=st_edit, X="24", Y="652", Width="440", Height="36", OnChange=_st_text("Hinweis", 255)))
    aktiv_um = ('If(!varIsLoading && varRtSt <> 0,\n'
                '    With({neu: !Coalesce(LookUp(colRtSt, ID = varRtSt).Aktiv, false)},\n'
                '        If(IsError(Patch(RG_Stationen, LookUp(RG_Stationen, ID = varRtSt), {Aktiv: neu})),\n'
                '            Notify("Nicht gespeichert. Bitte erneut versuchen.", NotificationType.Error),\n'
                '            Patch(colRtSt, LookUp(colRtSt, ID = varRtSt), {Aktiv: neu})\n'
                '        )\n'
                '    )\n'
                ')')
    neues_control(bld, pb, "btnRtStAktiv", "scrRoute", "Classic/Button@2.2.0", b._knopf(
        "sekundaer", Size="13", X="24", Y="700", Width="210", Height="40",
        RadiusTopLeft="6", RadiusTopRight="6", RadiusBottomLeft="6", RadiusBottomRight="6",
        Text='If(varRtSt = 0, "Aktiv / inaktiv", Coalesce(LookUp(colRtSt, ID = varRtSt).Aktiv, false), "✓ aktiv (ausschalten)", "inaktiv (einschalten)")',
        DisplayMode="If(varRtSt <> 0 && !varIsLoading, DisplayMode.Edit, DisplayMode.Disabled)", OnSelect=aktiv_um))
    neu_st = ('If(!varIsLoading && Now() >= varSperreBis,\n'
              '    Set(varSperreBis, DateAdd(Now(), 1, TimeUnit.Seconds));\n'
              '    With({n: Patch(RG_Stationen, Defaults(RG_Stationen), {Title: "Neue Station", Reihenfolge: Coalesce(Max(colRtSt, Reihenfolge), 0) + 1, Aktiv: true, TestDatensatz: false})},\n'
              '        If(IsBlank(n.ID),\n'
              '            Notify("Station konnte nicht angelegt werden.", NotificationType.Error),\n'
              '            Collect(colRtSt, n);\n'
              '            Set(varRtSt, n.ID);\n'
              '            Reset(txtRtStName);\n'
              '            Reset(txtRtStHinweis);\n'
              '            SetFocus(txtRtStName)\n'
              '        )\n'
              '    )\n'
              ')')
    neues_control(bld, pb, "btnRtStNeu", "scrRoute", "Classic/Button@2.2.0", b._knopf(
        "primaer", Text='"+ Neue Station"', Size="13", X="254", Y="700", Width="210", Height="40",
        RadiusTopLeft="6", RadiusTopRight="6", RadiusBottomLeft="6", RadiusBottomRight="6",
        DisplayMode="If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)", OnSelect=neu_st))
    # rechts: Prüfpunkte der Station
    neues_control(bld, pb, "lblRtPpT", "scrRoute", "Label@2.5.1", b._label(
        Text='If(varRtSt = 0, "Ohne Station", "Station: " & LookUp(colRtSt, ID = varRtSt).Title) & "  –  " & CountRows(galRtPp.AllItems) & " Prüfpunkte" & If(varRtSt = 0, "", " in Laufweg-Reihenfolge")',
        FontWeight="FontWeight.Semibold", X="488", Y="80", Width="Parent.Width - 512", Height="24"))
    neues_control(bld, pb, "lblRtZielT", "scrRoute", "Label@2.5.1", b._label(Text='"„→“ schiebt nach:"', Color="clrTextGrau", Size="12", X="488", Y="112", Width="160", Height="36"))
    neues_control(bld, pb, "ddRtZiel", "scrRoute", "Classic/DropDown@2.3.1", stil(bld, "ddPKategorie",
        ohne=("OnChange", "Default", "Items", "Items.Value", "X", "Y", "Width", "Height", "AccessibleLabel", "DisplayMode"),
        AccessibleLabel='"Ziel-Station"', Items="Sort(Filter(colRtSt, Coalesce(Aktiv, false)), Coalesce(Reihenfolge, 0) * 100000 + ID)", **{"Items.Value": "Title"},
        DisplayMode="If(varIsLoading, DisplayMode.View, DisplayMode.Edit)", X="652", Y="112", Width="400", Height="36"))
    neues_control(bld, pb, "galRtPp", "scrRoute", "Gallery@2.15.0", {
        "AccessibleLabel": '"Prüfpunkte der Station"', "Items": "Sort(Filter(colRtPp, StationID = varRtSt), " + P39_KEY + ")",
        "X": "488", "Y": "156", "Width": "Parent.Width - 512", "Height": "Parent.Height - 172", "TemplateSize": "52", "TemplatePadding": "0"})
    neues_control(bld, pb, "lblRtPpNr", "galRtPp", "Label@2.5.1", b._label(
        Text='If(ThisItem.StationID = 0 || ThisItem.RoutenNr = 0, "–", Text(ThisItem.RoutenNr))', FontWeight="FontWeight.Semibold", Align="Align.Right",
        X="0", Y="0", Width="44", Height="52"))
    neues_control(bld, pb, "lblRtPpRg", "galRtPp", "Label@2.5.1", b._label(
        Text="ThisItem.Rg", Size="10", Color="clrPrimaer", Fill="clrPrimaerHell", X="52", Y="6", Width="150", Height="40",
        VerticalAlign="VerticalAlign.Middle", PaddingLeft="6", PaddingRight="6"))
    neues_control(bld, pb, "lblRtPpText", "galRtPp", "Label@2.5.1", b._label(
        Text='Coalesce(ThisItem.Kat, "?") & "  ›  " & ThisItem.Frage', Size="12", X="212", Y="2", Width="Parent.TemplateWidth - 412", Height="48",
        VerticalAlign="VerticalAlign.Middle"))
    knoepfe = (("btnRtPpHoch", "▲", "Parent.TemplateWidth - 196", _pp_schieben(-1), "varRtSt <> 0"),
               ("btnRtPpRunter", "▼", "Parent.TemplateWidth - 148", _pp_schieben(1), "varRtSt <> 0"),
               ("btnRtPpZu", "→", "Parent.TemplateWidth - 100", _pp_ziel("Coalesce(ddRtZiel.Selected.ID, 0)"), "true"),
               ("btnRtPpRaus", "✕", "Parent.TemplateWidth - 52", _pp_ziel("0"), "varRtSt <> 0"))
    for nm, txt, x, f, sicht in knoepfe:
        neues_control(bld, pb, nm, "galRtPp", "Classic/Button@2.2.0", b._knopf(
            "sekundaer", Text='"%s"' % txt, Size="12", X=x, Y="6", Width="44", Height="40",
            RadiusTopLeft="6", RadiusTopRight="6", RadiusBottomLeft="6", RadiusBottomRight="6", Visible=sicht,
            DisplayMode="If(varIsLoading, DisplayMode.Disabled, DisplayMode.Edit)", OnSelect=f))
    # Ladeanzeige
    neues_control(bld, pb, "conRtLaden", "scrRoute", "GroupContainer@1.5.0", stil(bld, "conMgLaden", Width="Parent.Width", Height="Parent.Height", Visible="varIsLoading"))
    neues_control(bld, pb, "btnRtLadenSperre", "conRtLaden", "Classic/Button@2.2.0", stil(bld, "btnMgLadenSperre", Text='""', Width="Parent.Width", Height="Parent.Height"))
    neues_control(bld, pb, "lblRtLadenText", "conRtLaden", "Label@2.5.1", stil(bld, "lblMgLadenText", Text='If(varLadeText = "", "Bitte warten …", varLadeText)',
                  Width="Parent.Width", Height="60", Y="(Parent.Height - 60) / 2"))
    # Prüfpunkt-Editor zeigt Station und Nr.
    neues_control(bld, pb, "lblPStation", bld.app.eltern["lblPFrage"], "Label@2.5.1", b._label(
        Text='With({p: LookUp(colP, ID = varAuswahlID)}, If(Coalesce(p.StationID, 0) = 0, "Route: ohne Station", "Route: " & LookUp(RG_Stationen, ID = p.StationID).Title & " · Nr. " & Coalesce(p.RoutenNr, 0)))',
        Color="clrTextGrau", Size="11", Align="Align.Right", X="200", Y="0", Width="328", Height="20"))
    # Fassungs-Kopie + Änderungsliste
    aendern(bld, pb, "39.9", "tmrArbeit.OnTimerEnd", lambda t: rep(t, 'TextUnzulaessig: Coalesce(q.TextUnzulaessig, ""), NichtMessbar:',
                                                                   'TextUnzulaessig: Coalesce(q.TextUnzulaessig, ""), StationID: Coalesce(q.StationID, 0), RoutenNr: Coalesce(q.RoutenNr, 0), NichtMessbar:'))
    aendern(bld, pb, "39.9", "galAkt.Items", lambda t: rep(t, 'Coalesce(p.TextUnzulaessig, "") <> Coalesce(a.TextUnzulaessig, "") ||',
                                                           'Coalesce(p.TextUnzulaessig, "") <> Coalesce(a.TextUnzulaessig, "") || Coalesce(p.StationID, 0) <> Coalesce(a.StationID, 0) || Coalesce(p.RoutenNr, 0) <> Coalesce(a.RoutenNr, 0) ||'))
    TEXTE.extend([("btnLiRoute", "🧭 Route  ›", 14, 148, 1, 24),
                  ("lblRtTitel", "Route – Laufweg über alle Rundgänge", 20, 700, 1, 10),
                  ("lblRtStT", "Stationen (Reihenfolge = Laufweg)", 14, 440, 1, 10),
                  ("lblRtStNameT", "Station oben auswählen, um sie zu bearbeiten", 12, 440, 1, 10),
                  ("btnRtStAktiv", "✓ aktiv (ausschalten)", 13, 210, 1, 24),
                  ("btnRtStNeu", "+ Neue Station", 13, 210, 1, 24),
                  ("lblRtZielT", "„→“ schiebt nach:", 12, 160, 1, 10),
                  ("lblPStation", "Route: Infrastrukturraum · Nr. 12", 11, 328, 1, 10)])
    return pd, pb


PAKETE = [paket36, paket37, paket38, paket39, paket41]


def pruefe_alle(dev, bld, pakete):
    zeilen, fehler = [], 0
    for app, st, idx in (("DEV", dev, 0), ("Builder", bld, 1)):
        f, z = b.pruefe(st, [p[idx] for p in pakete if p[idx]["props"] or p[idx]["neu"]])
        if app == "Builder":  # Regel aus Paket 7 gilt nur für DEV; die Builder-Kopie überträgt FotoMoeglich zu Recht
            nur_dev = [x for x in z if "FEHLER: FotoMoeglich außerhalb OnVisible" in x and x.split()[0] in ("tmrArbeit.OnTimerEnd", "galAkt.Items")]
            f -= len(nur_dev)
            z = [x.replace("FEHLER: FotoMoeglich außerhalb OnVisible", "ok (DEV-Regel P7 gilt hier nicht: Fassungs-Kopie)") if x in nur_dev else x for x in z]
        fehler += f
        zeilen += ["### %s" % app] + z
    fx, zx = extra_pruefungen(dev, bld)
    fehler += fx
    zeilen += zx
    # IfError als Wert auch in neuen Steuerelementen (baukasten.pruefe prüft das nur bei geänderten Properties)
    for st, app in ((dev, "DEV"), (bld, "Builder")):
        for name in st.neue_controls:
            for k, v in st.props.items():
                if k.startswith(name + ".") and b.iferror_als_wert(v):
                    zeilen.append("  FEHLER %s (%s): IfError(…, Set(…)) als Wert (A17)" % (k, app))
                    fehler += 1
    return fehler, zeilen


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
    fehler, zeilen = pruefe_alle(dev, bld, pakete)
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
    z.append("  Textbreiten neuer Texte (Breite minus Innenabstand):")
    for n, t, s, w, zl, pad in TEXTE:
        px = b.textbreite(t, s)
        ok = px <= (w - pad) * zl
        z.append("    %-6s %-20s %r Size %d: %.0f px von %d" % ("ok" if ok else "FEHLER", n, t, s, px, (w - pad) * zl))
        f += 0 if ok else 1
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
