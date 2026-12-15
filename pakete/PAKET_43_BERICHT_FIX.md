# Paket 43 – Berichte: „(, begründet)“ und eine Unterschrift im Tagesbericht

Stand 15.12.2026, Einsetz-Chat. Grundlage Export 15.12. 06:41.

- Fehler: In `htmProtokoll.HtmlText` war `Coalesce(Text(a.Value.AbwText), "") = ""` nie wahr (Coalesce liefert bei leerem Text Blank, `Blank() = ""` ist falsch) → bei jeder Zeile „(, begründet)“. Gemessen: gespeichertes AbwText ist "" (RG_KategorieErgebnisse ID 75, 74). Fix: `Len(…) = 0`.
- Wunsch Josias: Tagesbericht = Berichte aneinandergehängt, nur eine Unterschrift. Einzelbericht markiert Unterschrift/Archiv-Link/Fußzeile mit `<!--SIG-->…<!--/SIG-->`; `tmrPrTag` schneidet das beim Sammeln (`colTagHtml`) heraus; eine Unterschrift am Ende des Tagesberichts. Einzel-PDFs behalten ihre Unterschrift.
- Nicht in Studio getestet.

## htmProtokoll.HtmlText (deutsch)

```
With({d: varDurch; r: LookUp(RG_Rundgaenge; ID = varDurch.RundgangID)};
    "<div style='font-family:Segoe UI,Arial,sans-serif;font-size:14px;color:#1B1B1F'>" &
    "<div style='background:#171496;color:#ffffff;padding:14px 16px'>" &
        "<div style='font-size:20px;font-weight:600'>" & fnHtml(d.RundgangName) & "</div>" &
        If(Trim(Coalesce(r.Standort; "") & Coalesce(r.Adresse; "")) = ""; ""; "<div>" & fnHtml(Trim(Coalesce(r.Standort; "") & If(Coalesce(r.Standort; "") <> "" && Coalesce(r.Adresse; "") <> ""; " · "; "") & Coalesce(r.Adresse; ""))) & "</div>") &
        If(Trim(Coalesce(r.Auftraggeber; "")) = ""; ""; "<div>Auftraggeber: " & fnHtml(r.Auftraggeber) & "</div>") &
        "<div>" & fnTagAnzeige(DateValue(d.TagText)) & " · Prüfer: " & fnHtml(d.PrueferName) & "</div>" &
        "<div>Status: " & d.Status & " · Beginn " & Text(d.StartZeit; "hh:mm") & If(IsBlank(d.EndeZeit); ""; " · Ende " & Text(d.EndeZeit; "hh:mm")) & " · <b>" & Coalesce(d.AnzahlNIO; 0) & " n.i.O.</b></div>" &
    "</div>" &
    Concat(Sort(colErgProt; Position) As e;
        "<h3 style='margin:18px 0 6px 0;font-size:16px;color:#171496'>" & e.Position & ". " & fnHtml(e.KategorieName) &
        " <span style='font-weight:400;color:#5F6370;font-size:13px'>" & If(e.BereichName = ""; ""; fnHtml(e.BereichName) & " · ") & fnHtml(e.PrueferName) & " · " & Text(e.GespeichertAm; "hh:mm") & "</span></h3>" &
        "<table style='width:100%;border-collapse:collapse;table-layout:fixed'>" &
        Concat(Filter(Table(ParseJSON(e.Antworten)); !Coalesce(IfError(Boolean(ThisRecord.Value.Ausgeblendet); false); false)) As a;
            With({b: Text(a.Value.Bewertung); k: Text(a.Value.Kommentar); fo: Text(a.Value.Fotos); w: Coalesce(IfError(Boolean(a.Value.Warnung); false); false)};
                If(Coalesce(IfError(Boolean(a.Value.AbsKopf); false); false); "<tr><td colspan='3' style='padding:12px 8px 4px 8px;font-weight:600;color:#171496'>" & fnHtml(Text(a.Value.Abschnitt)) & "</td></tr>"; "") &
                "<tr style='border-bottom:1px solid #DADCE5;" & If(b = "NIO"; "background:#FCE8E6;"; "") & "'>" &
                "<td style='padding:6px 8px;width:46%'>" & fnHtml(Text(a.Value.Frage)) & "</td>" &
                "<td style='padding:6px 8px;width:110px;font-weight:600;color:" & If(b = "NIO"; "#B3261E"; w; "#9A5B00"; "#0F7B3F") & "'>" & Switch(b; "IO"; fnHtml(Coalesce(If(Coalesce(Text(a.Value.TextIO); "") = ""; Blank(); Text(a.Value.TextIO)); "i.O.")); "NIO"; fnHtml(Coalesce(If(Coalesce(Text(a.Value.TextNIO); "") = ""; Blank(); Text(a.Value.TextNIO)); "n.i.O.")); "") & "</td>" &
                "<td style='padding:6px 8px'>" & fnHtml(Text(a.Value.WertText)) & If(IsBlank(a.Value.WertZahl); ""; Text(Value(a.Value.WertZahl)) & " " & fnHtml(Text(a.Value.Einheit))) & If(w; " <span style='color:#9A5B00'>(außerhalb Soll, begründet)</span>"; "") & If(Len(Coalesce(Text(a.Value.AbwText); "")) = 0; ""; " <span style='color:#9A5B00'>(" & fnHtml(Text(a.Value.AbwText)) & If(IsBlank(a.Value.Letzter); ""; ", zuletzt " & Text(Value(a.Value.Letzter))) & ", begründet)</span>") &
                If(IsBlank(k) || k = ""; ""; "<br><i style='color:" & If(b = "NIO"; "#B3261E"; "#5F6370") & "'>" & fnHtml(k) & "</i>") &
                If(b = "NIO" && Coalesce(IfError(Boolean(a.Value.Kritisch); false); false); "<br><b style='color:#B3261E'>KRITISCH – " & If(Coalesce(IfError(Boolean(a.Value.KritischOk); false); false); "Bescheid gegeben, bestätigt von " & fnHtml(Coalesce(Text(a.Value.KritischVon); e.PrueferName)) & " am " & fnHtml(Coalesce(Text(a.Value.KritischZeit); "")); "nicht bestätigt") & "</b>"; "") &
                If(IsBlank(fo) || fo = ""; ""; "<br>" & Concat(Split(fo; " | ") As s; "<a href='" & Trim(s.Value) & "'>Foto ›</a> ")) &
                "</td></tr>"
            )
        ) & "</table>"
    ) &
    "<!--SIG-->" & If(IsBlank(d.UnterschriftZeit); ""; "<div style='margin-top:22px'>" & With({u: LookUp(RG_Unterschriften; DurchfuehrungID = d.ID).Bild}; If(Coalesce(u; "") = ""; ""; "<img src='" & u & "' style='height:90px'>")) &
        "<div style='border-top:1px solid #1B1B1F;width:300px;padding-top:4px;font-size:12px'>" & fnHtml(Coalesce(d.UnterschriftName; d.PrueferName)) & " · " & Text(d.UnterschriftZeit; "dd.mm.yyyy hh:mm") & "</div></div>") &
    If(IsBlank(d.ProtokollUrl); ""; "<p style='font-size:12px'>Archiv-PDF: <a href='" & d.ProtokollUrl & "'>" & fnHtml(d.Title) & ".pdf</a></p>") &
    "<p style='color:#5F6370;font-size:12px;margin-top:18px'>Erstellt mit der Rundgang-App · " & Text(varProtokollZeit; "dd.mm.yyyy hh:mm") & If(d.TestDatensatz; " · TESTDATEN"; "") & "</p><!--/SIG--></div>"
)
```

## tmrPrTag.OnTimerEnd (deutsch)

```
If(varTagLauf && !varIsLoading && !varArchivStart && DateDiff(varProtokollZeit; Now(); TimeUnit.Seconds) >= 3;
    If(IsBlank(varDurch.ProtokollUrl) && varTagLeer < 2;
        Set(varTagLeer; varTagLeer + 1);
        IsBlank(varDurch.ProtokollUrl);
        Set(varTagLauf; false);;
        Set(varTagErwartet; 0);;
        Set(varTagSig; false);;
        Notify("Tagesabschluss angehalten: Das Protokoll „" & varDurch.RundgangName & "“ wurde nicht archiviert. Bitte „Archivieren“ tippen und danach auf der Startseite erneut „Tag abschließen“."; NotificationType.Error);
        If(Coalesce(varDurch.TestDatensatz; false) = varTagTest; Collect(colTagHtml; {ID: varDurchID; Name: varDurch.RundgangName; NIO: Coalesce(varDurch.AnzahlNIO; 0); Html: With({hx: htmProtokoll.HtmlText}; With({p: Find("<!--SIG-->"; hx); q: Find("<!--/SIG-->"; hx)}; If(IsBlank(p) || IsBlank(q); hx; Left(hx; p - 1) & Mid(hx; q + 11))))}));;
        RemoveIf(colTagQueue; ID = varDurchID);;
        Set(varTagErwartet; 0);;
        If(!IsEmpty(colTagQueue);
            Set(varDurchID; First(colTagQueue).ID);;
            Navigate(scrRundgang; ScreenTransition.None);
            Set(varTagLauf; false);;
            Set(varIsLoading; true);;
            Set(varPatchFehler; false);;
            With({datei: "Tagesbericht " & varTagText & If(varTagTest; " TEST"; "") & " " & Text(Now(); "hhmmss") & ".pdf"; ordner: fnArchivOrdner(varTagText; varTagTest)};
                If(IsError(RG_Protokoll_archivieren.Run("<div style='font-family:Segoe UI,Arial,sans-serif;font-size:14px;color:#1B1B1F'>" &
                    "<div style='border-bottom:3px solid #171496;color:#171496;padding:14px 16px'>" &
                        "<div style='font-size:22px;font-weight:600'>Rundgangbericht " & fnTagAnzeige(DateValue(varTagText)) & "</div>" &
                        "<div>Prüfer: " & fnHtml(varPruefer.Name) & " · " & CountRows(colTagHtml) & If(CountRows(colTagHtml) = 1; " Rundgang"; " Rundgänge") & " · <b>" & Sum(colTagHtml; NIO) & " n.i.O.</b></div>" &
                    "</div>" &
                    "<ul>" & Concat(colTagHtml; "<li>" & fnHtml(Name) & ": " & NIO & " n.i.O.</li>") & "</ul>" &
                    With({aus: LookUp(RG_Tage; ID = varTagID).Ausgelassen}; If(Trim(Coalesce(aus; "")) = ""; ""; "<p><b>Ausgelassen:</b><br>" & Substitute(fnHtml(aus); Char(10); "<br>") & "</p>")) &
                    "</div>" &
                                    Concat(colTagHtml; "<div style='page-break-before:always'></div>" & Substitute(Html; "background:#171496;color:#ffffff"; "border-bottom:3px solid #171496;color:#171496")) &
                                    "<div style='page-break-inside:avoid;margin-top:28px;font-family:Segoe UI,Arial,sans-serif'><div style='font-size:14px;font-weight:600;color:#171496'>Unterschrift Prüfer (gilt für alle Rundgänge dieses Berichts)</div>" &
                                    If(varUnterschriftBild = ""; ""; "<div style='margin-top:12px'><img src='" & varUnterschriftBild & "' style='height:90px'></div>") &
                                    "<div style='border-top:1px solid #1B1B1F;width:300px;padding-top:4px;font-size:12px'>" & fnHtml(varPruefer.Name) & " · " & Text(Now(); "dd.mm.yyyy hh:mm") & "</div>" &
                                    "<p style='color:#5F6370;font-size:12px'>Erstellt mit der Rundgang-App" & If(varTagTest; " · TESTDATEN"; "") & "</p></div>"; datei; ordner; 0; varTagTest));
                    Set(varPatchFehler; true);
                    Refresh(RG_Tage);;
                    If(IsError(Patch(RG_Tage; LookUp(RG_Tage; ID = varTagID); {Status: stAbgeschlossen; GesamtUrl: fnSpUrl("RG_Protokolle"; ordner & "/" & datei); AnzahlMaengel: Sum(colTagHtml; NIO)})); Set(varPatchFehler; true))
                )
            );;
            Set(varTagSig; false);;
            Set(varIsLoading; false);;
            If(varPatchFehler;
                Notify("Alle Rundgänge sind abgeschlossen, aber der Gesamtbericht konnte nicht erstellt werden. Bitte auf der Startseite erneut „Tag abschließen“."; NotificationType.Error);
                Notify("Tag abgeschlossen · " & CountRows(colTagHtml) & If(CountRows(colTagHtml) = 1; " Rundgang · "; " Rundgänge · ") & Sum(colTagHtml; NIO) & " Mängel. Gesamtbericht erstellt."; NotificationType.Success)
            );;
            Navigate(scrStart; ScreenTransition.None)
        )
    )
)
```

## Korrekturen aus dem Abgleich 15.12. (deutsch)

### scrLaufweg.OnVisible

```
Set(varIsLoading; true);;
Set(varRoute; true);;
Clear(colLwFehler);;
Concurrent(Refresh(RG_Durchfuehrungen); Refresh(RG_KategorieErgebnisse); Refresh(RG_Stationen));;
Concurrent(
    ClearCollect(colLwDurch; Filter(RG_Durchfuehrungen; TagText = varTagText && Status = stInArbeit));
    ClearCollect(colLwErg; ShowColumns(Filter(RG_KategorieErgebnisse; TagText = varTagText); DurchfuehrungID; KategorieID));
    ClearCollect(colLwSt; Filter(RG_Stationen; Aktiv = true))
);;
IfError(
    ClearCollect(colLwKat; Ungroup(ForAll(colLwDurch As d; {K: ForAll(Table(ParseJSON(d.KategorieListe)) As j; {DurchID: d.ID; RundgangName: d.RundgangName; KategorieID: Value(j.Value.KategorieID); Position: Value(j.Value.Position); BereichName: Text(j.Value.BereichName); KategorieName: Text(j.Value.KategorieName)})}); K));
    Clear(colLwKat)
);;
If(IsEmpty(colLwKat) && !IsEmpty(colLwDurch); Notify("Die Route konnte nicht vollständig geladen werden. Bitte zurück und erneut öffnen."; NotificationType.Error));;
Clear(colLwPP);;
ForAll(Distinct(colLwKat; KategorieID) As kd; Collect(colLwPP; ShowColumns(Filter(RG_Pruefpunkte; KategorieID = kd.Value && Aktiv = true && StationID > 0); KategorieID; StationID; RoutenNr)));;
ClearCollect(colLwListe; ForAll(colLwKat As k;
    With({s: LookUp(colLwSt As s0; s0.ID = Coalesce(LookUp(colLwPP As q; q.KategorieID = k.KategorieID).StationID; 0)); rn: Min(Filter(colLwPP As q2; q2.KategorieID = k.KategorieID); RoutenNr)};
        {DurchID: k.DurchID; RundgangName: k.RundgangName; KategorieID: k.KategorieID; Position: k.Position; BereichName: k.BereichName; KategorieName: k.KategorieName;
         StationID: If(IsBlank(s.ID); 0; s.ID);
         StationName: If(IsBlank(s.ID); "Zum Schluss (ohne Raum)"; s.Title);
         StationHinweis: If(IsBlank(s.ID); ""; Coalesce(s.Hinweis; ""));
         Sortier: If(IsBlank(s.ID); 99999; Coalesce(s.Reihenfolge; 9999)) * 100000 + Coalesce(rn; 999) * 100 + k.Position + Mod(k.DurchID; 1000) / 1000;
         Erledigt: !IsBlank(LookUp(colLwErg As e; e.DurchfuehrungID = k.DurchID && e.KategorieID = k.KategorieID));
         Kopf: false}
    )
));;
ClearCollect(colLwKopf; ForAll(Distinct(colLwListe; StationID) As g; {StationID: g.Value; Erster: Min(Filter(colLwListe As r; r.StationID = g.Value); Sortier)}));;
UpdateIf(colLwListe; Sortier = LookUp(colLwKopf As h; h.StationID = StationID).Erster; {Kopf: true});;
Set(varLwNaechst; Min(Filter(colLwListe; !Erledigt); Sortier));;
ForAll(Filter(colLwDurch As d1; !Coalesce(d1.Fertig; false) && !IsEmpty(Filter(colLwListe As r1; r1.DurchID = d1.ID)) && IsEmpty(Filter(colLwListe As r2; r2.DurchID = d1.ID && !r2.Erledigt)) && CountRows(Filter(colLwErg As e1; e1.DurchfuehrungID = d1.ID)) >= d1.AnzahlKategorien) As f;
    If(IsError(Patch(RG_Durchfuehrungen; LookUp(RG_Durchfuehrungen; ID = f.ID); {Fertig: true})); Collect(colLwFehler; {Name: f.RundgangName}))
);;
Set(varLwZiel; "");;
Set(varIsLoading; false);;
If(varWeiter;
    Set(varWeiter; false);;
    If(IsEmpty(Filter(colLwListe; !Erledigt));
        Set(varLwZiel; "start");;
        Set(varLwAuto; true);
        Set(varLwWahl; First(Sort(Filter(colLwListe; !Erledigt); Sortier)));;
        Set(varLwAuto; true)
    )
)
```

### btnMgDSpeichern.OnSelect

```
If(!varIsLoading && Now() >= varSperreBis && varMgID > 0;
    Set(varSperreBis; DateAdd(Now(); 1; TimeUnit.Seconds));;
    Set(varIsLoading; true);;
    Set(varPatchFehler; false);;
    Set(varMgVeraltet; false);;
    Refresh(RG_Maengel);;
    With({m: LookUp(RG_Maengel; ID = varMgID)};
        If(IsBlank(m.ID);
            Set(varPatchFehler; true);
            m.Modified <> LookUp(colMg; ID = varMgID).Modified;
            Set(varMgVeraltet; true);
            With({dd: If(Trim(txtMgDMassnahme.Text) <> Trim(Coalesce(m.Massnahme; "")); "Maßnahme: " & Trim(txtMgDMassnahme.Text) & "; "; "") & If(Trim(txtMgDVerantw.Text) <> Trim(Coalesce(m.Verantwortlich; "")); "Verantwortlich: " & Trim(txtMgDVerantw.Text) & "; "; "") & If(Text(dpMgDFrist.SelectedDate; "dd.mm.yyyy") <> Text(m.Frist; "dd.mm.yyyy"); "Frist: " & If(IsBlank(dpMgDFrist.SelectedDate); "keine"; Text(dpMgDFrist.SelectedDate; "dd.mm.yyyy")) & "; "; "") & If(Trim(txtMgDErlKom.Text) <> Trim(Coalesce(m.ErledigtKommentar; "")); "Kommentar: " & Trim(txtMgDErlKom.Text) & "; "; "")};
                If(IsError(Patch(RG_Maengel; m; {Massnahme: Trim(txtMgDMassnahme.Text); Verantwortlich: Trim(txtMgDVerantw.Text); Frist: dpMgDFrist.SelectedDate; ErledigtKommentar: Trim(txtMgDErlKom.Text); Verlauf: If(dd = ""; Coalesce(m.Verlauf; ""); Coalesce(m.Verlauf; "") & Char(10) & Text(Now(); "dd.mm.yyyy hh:mm") & " · " & User().FullName & " · " & Left(dd; Len(dd) - 2))})); Set(varPatchFehler; true))
            )
        )
    );;
    Patch(colMg; LookUp(colMg; ID = varMgID); LookUp(RG_Maengel; ID = varMgID));;
    If(varMgVeraltet; Notify("Nicht gespeichert: Der Mangel wurde inzwischen geändert (z. B. über Teams). Die neuen Werte sind jetzt geladen. Bitte prüfen und erneut speichern."; NotificationType.Warning);; Reset(txtMgDMassnahme);; Reset(txtMgDVerantw);; Reset(dpMgDFrist);; Reset(txtMgDErlKom); varPatchFehler; Notify("Nicht gespeichert. Bitte erneut versuchen."; NotificationType.Error); Notify("Gespeichert."; NotificationType.Success));;
    Set(varIsLoading; false)
)
```

## Nachtrag: Titelseite Tagesbericht nach Skizze Josias (15.12.)

Titel „Bericht dd.mm.yyyy“, darunter Wochentag/KW/Prüfer/Summe klein, Rundgänge groß untereinander mit n.i.O./alles i.O., keine Unterschrift auf der Titelseite (nur am Ende).

### tmrPrTag.OnTimerEnd (deutsch, ersetzt die Fassung oben)

```
If(varTagLauf && !varIsLoading && !varArchivStart && DateDiff(varProtokollZeit; Now(); TimeUnit.Seconds) >= 3;
    If(IsBlank(varDurch.ProtokollUrl) && varTagLeer < 2;
        Set(varTagLeer; varTagLeer + 1);
        IsBlank(varDurch.ProtokollUrl);
        Set(varTagLauf; false);;
        Set(varTagErwartet; 0);;
        Set(varTagSig; false);;
        Notify("Tagesabschluss angehalten: Das Protokoll „" & varDurch.RundgangName & "“ wurde nicht archiviert. Bitte „Archivieren“ tippen und danach auf der Startseite erneut „Tag abschließen“."; NotificationType.Error);
        If(Coalesce(varDurch.TestDatensatz; false) = varTagTest; Collect(colTagHtml; {ID: varDurchID; Name: varDurch.RundgangName; NIO: Coalesce(varDurch.AnzahlNIO; 0); Html: With({hx: htmProtokoll.HtmlText}; With({p: Find("<!--SIG-->"; hx); q: Find("<!--/SIG-->"; hx)}; If(IsBlank(p) || IsBlank(q); hx; Left(hx; p - 1) & Mid(hx; q + 11))))}));;
        RemoveIf(colTagQueue; ID = varDurchID);;
        Set(varTagErwartet; 0);;
        If(!IsEmpty(colTagQueue);
            Set(varDurchID; First(colTagQueue).ID);;
            Navigate(scrRundgang; ScreenTransition.None);
            Set(varTagLauf; false);;
            Set(varIsLoading; true);;
            Set(varPatchFehler; false);;
            With({datei: "Tagesbericht " & varTagText & If(varTagTest; " TEST"; "") & " " & Text(Now(); "hhmmss") & ".pdf"; ordner: fnArchivOrdner(varTagText; varTagTest)};
                If(IsError(RG_Protokoll_archivieren.Run("<div style='font-family:Segoe UI,Arial,sans-serif;font-size:14px;color:#1B1B1F'>" &
                    "<div style='padding:48px 16px 10px 16px'>" &
                        "<div style='font-size:36px;font-weight:600;color:#171496'>Bericht " & Text(DateValue(varTagText); "dd.mm.yyyy") & "</div>" &
                        "<div style='margin-top:6px;color:#5F6370'>" & Text(DateValue(varTagText); "dddd"; "de-DE") & " · KW " & ISOWeekNum(DateValue(varTagText)) & " · Prüfer: " & fnHtml(varPruefer.Name) & " · " & CountRows(colTagHtml) & If(CountRows(colTagHtml) = 1; " Rundgang"; " Rundgänge") & " · <b>" & Sum(colTagHtml; NIO) & " n.i.O.</b></div>" &
                    "</div>" &
                    "<div style='border-bottom:3px solid #171496;margin:0 16px 8px 16px'></div>" &
                    Concat(colTagHtml; "<div style='margin:22px 16px 0 16px;font-size:28px;font-weight:600;color:#171496'>" & fnHtml(Name) & "</div>" & "<div style='margin:2px 16px 0 16px;font-size:15px;color:" & If(NIO > 0; "#B3261E"; "#0F7B3F") & "'>" & If(NIO > 0; NIO & " n.i.O."; "alles i.O.") & "</div>") &
                    With({aus: LookUp(RG_Tage; ID = varTagID).Ausgelassen}; If(Trim(Coalesce(aus; "")) = ""; ""; "<p style='margin:28px 16px 0 16px'><b>Ausgelassen:</b><br>" & Substitute(fnHtml(aus); Char(10); "<br>") & "</p>")) &
                    "<p style='margin:36px 16px 0 16px;color:#5F6370;font-size:12px'>Erstellt mit der Rundgang-App" & If(varTagTest; " · TESTDATEN"; "") & " · Unterschrift am Ende des Berichts</p>" &
                    "</div>" &
                    Concat(colTagHtml; "<div style='page-break-before:always'></div>" & Substitute(Html; "background:#171496;color:#ffffff"; "border-bottom:3px solid #171496;color:#171496")) &
                                    "<div style='page-break-inside:avoid;margin-top:28px;font-family:Segoe UI,Arial,sans-serif'><div style='font-size:14px;font-weight:600;color:#171496'>Unterschrift Prüfer (gilt für alle Rundgänge dieses Berichts)</div>" &
                                    If(varUnterschriftBild = ""; ""; "<div style='margin-top:12px'><img src='" & varUnterschriftBild & "' style='height:90px'></div>") &
                                    "<div style='border-top:1px solid #1B1B1F;width:300px;padding-top:4px;font-size:12px'>" & fnHtml(varPruefer.Name) & " · " & Text(Now(); "dd.mm.yyyy hh:mm") & "</div>" &
                                    "<p style='color:#5F6370;font-size:12px'>Erstellt mit der Rundgang-App" & If(varTagTest; " · TESTDATEN"; "") & "</p></div>"; datei; ordner; 0; varTagTest));
                    Set(varPatchFehler; true);
                    Refresh(RG_Tage);;
                    If(IsError(Patch(RG_Tage; LookUp(RG_Tage; ID = varTagID); {Status: stAbgeschlossen; GesamtUrl: fnSpUrl("RG_Protokolle"; ordner & "/" & datei); AnzahlMaengel: Sum(colTagHtml; NIO)})); Set(varPatchFehler; true))
                )
            );;
            Set(varTagSig; false);;
            Set(varIsLoading; false);;
            If(varPatchFehler;
                Notify("Alle Rundgänge sind abgeschlossen, aber der Gesamtbericht konnte nicht erstellt werden. Bitte auf der Startseite erneut „Tag abschließen“."; NotificationType.Error);
                Notify("Tag abgeschlossen · " & CountRows(colTagHtml) & If(CountRows(colTagHtml) = 1; " Rundgang · "; " Rundgänge · ") & Sum(colTagHtml; NIO) & " Mängel. Gesamtbericht erstellt."; NotificationType.Success)
            );;
            Navigate(scrStart; ScreenTransition.None)
        )
    )
)
```
