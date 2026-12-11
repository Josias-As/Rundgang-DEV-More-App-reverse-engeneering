param([string]$In, [string]$Out)
$zeilen = Get-Content -LiteralPath $In -Encoding UTF8 | Where-Object { $_.Trim() -ne "" }
$d = foreach ($z in $zeilen) { $t = $z.Split("`t"); [pscustomobject]@{ Nr=[int]$t[0]; Raum=$t[1]; UF=$t[2]; R=$t[3]; K=$t[4]; A=$t[5]; P=$t[6]; Tage=$t[7]; Abg=$t[8]; Heute=$t[9]; Sich=$t[10] } }

$xl = New-Object -ComObject Excel.Application
$xl.Visible = $false; $xl.DisplayAlerts = $false
$wb = $xl.Workbooks.Add()
while ($wb.Worksheets.Count -lt 3) { $null = $wb.Worksheets.Add([Type]::Missing, $wb.Worksheets.Item($wb.Worksheets.Count)) }
$blau = 0x961417; $weiss = 0xFFFFFF

# ---------- Blatt 1: Laufweg (Baum) ----------
$ws = $wb.Worksheets.Item(1); $ws.Name = "Laufweg"
$kopfT = @("Nr.", "Raum / Station (heutiger Rundgang)", "Abschnitt", "Prüfpunkt (wie in MoreApp)", "Tage", "Abgleich mit App heute")
$baum = New-Object System.Collections.ArrayList
$aR = ""; $aNr = -1; $aA = $null
foreach ($x in $d) {
  if ($x.Raum -ne $aR) { $null = $baum.Add(@{ Art='R'; c=@("", $x.Raum, "", "", "", "") }); $aR = $x.Raum; $aNr = -1 }
  if ($x.Nr -ne $aNr) {
    $null = $baum.Add(@{ Art='S'; c=@([string]$x.Nr, ($x.UF + "  →  " + $x.R), "", "", "", "") }); $aNr = $x.Nr; $aA = $null
  }
  if ($x.A -ne "" -and $x.A -ne $aA) { $null = $baum.Add(@{ Art='A'; c=@("", "", $x.A, "", "", "") }); $aA = $x.A }
  $txt = $x.P; if ($txt -eq "") { $txt = "(nicht in den Screenshots) " + $x.Heute }
  $abg = $x.Abg; if ($x.Abg -eq "Text geändert" -or $x.Abg -eq "Abschnitt geändert") { $abg = $x.Abg + ": " + $x.Heute }
  if ($x.Abg -eq "gleich") { $abg = "" }
  $null = $baum.Add(@{ Art='P'; A=($x.A -ne ""); Abg=$x.Abg; c=@("", "", "", $txt, $x.Tage, $abg) })
}
$n = $baum.Count
$arr = New-Object 'object[,]' ($n + 1), 6
for ($c = 0; $c -lt 6; $c++) { $arr[0,$c] = $kopfT[$c] }
for ($r = 0; $r -lt $n; $r++) { for ($c = 0; $c -lt 6; $c++) { $arr[($r+1),$c] = $baum[$r].c[$c] } }
$ws.Range("A1").Resize($n + 1, 6).Value2 = $arr
$k = $ws.Range("A1:F1"); $k.Font.Bold = $true; $k.Interior.Color = $blau; $k.Font.Color = $weiss
$breiten = @(5, 58, 40, 70, 12, 60); for ($c = 0; $c -lt 6; $c++) { $ws.Columns.Item($c+1).ColumnWidth = $breiten[$c] }
$ws.Columns.Item(4).WrapText = $true; $ws.Columns.Item(6).WrapText = $true
$ws.Outline.SummaryRow = 0
for ($r = 0; $r -lt $n; $r++) {
  $zr = $r + 2; $b = $baum[$r]
  switch ($b.Art) {
    'R' { $ws.Rows.Item($zr).Font.Bold = $true; $ws.Rows.Item($zr).Font.Size = 12; $ws.Range("A${zr}:F${zr}").Interior.Color = 0xF7E8E8 }
    'S' { $ws.Range("A${zr}:B${zr}").Font.Bold = $true; $ws.Rows.Item($zr).OutlineLevel = 2 }
    'A' { $ws.Cells.Item($zr,3).Font.Italic = $true; $ws.Rows.Item($zr).OutlineLevel = 3 }
    'P' {
      $ws.Rows.Item($zr).OutlineLevel = $(if ($b.A) { 4 } else { 3 })
      if ($b.Abg -eq "fehlt in App") { $ws.Range("D${zr}:F${zr}").Interior.Color = 0xCCE5FF }      # orange-hell
      elseif ($b.Abg -like "nur in App*") { $ws.Range("D${zr}:F${zr}").Interior.Color = 0xDDEEDD } # grün-hell
      elseif ($b.Abg -ne "gleich") { $ws.Range("D${zr}:F${zr}").Interior.Color = 0xCCFFFF }         # gelb-hell
    }
  }
}
$ws.Activate(); $xl.ActiveWindow.SplitRow = 1; $xl.ActiveWindow.FreezePanes = $true

# ---------- Blatt 2: Liste (flach) ----------
$wl = $wb.Worksheets.Item(2); $wl.Name = "Liste"
$kopfL = @("Nr.", "Station", "Raum", "Station in MoreApp", "Rundgang heute", "Kategorie heute", "Abschnitt", "Prüfpunkt (wie in MoreApp)", "Tage", "Abgleich", "Prüfpunkt heute in der App")
$m = $d.Count
$fl = New-Object 'object[,]' ($m + 1), 11
for ($c = 0; $c -lt 11; $c++) { $fl[0,$c] = $kopfL[$c] }
$i = 1
foreach ($x in $d) {
  $v = @([double]$i, [double]$x.Nr, $x.Raum, $x.UF, $x.R, $x.K, $x.A, $x.P, $x.Tage, $x.Abg, $x.Heute)
  for ($c = 0; $c -lt 11; $c++) { $fl[$i,$c] = $v[$c] }; $i++
}
$wl.Range("A1").Resize($m + 1, 11).Value2 = $fl
$k2 = $wl.Range("A1:K1"); $k2.Font.Bold = $true; $k2.Interior.Color = $blau; $k2.Font.Color = $weiss
$b2 = @(5, 7, 30, 38, 18, 34, 34, 60, 12, 18, 60); for ($c = 0; $c -lt 11; $c++) { $wl.Columns.Item($c+1).ColumnWidth = $b2[$c] }
$null = $wl.Range("A1").Resize($m + 1, 11).AutoFilter()
$wl.Activate(); $xl.ActiveWindow.SplitRow = 1; $xl.ActiveWindow.FreezePanes = $true

# ---------- Blatt 3: Hinweise ----------
$wh = $wb.Worksheets.Item(3); $wh.Name = "Hinweise"
$h = @(
 'Laufweg-Liste aus den MoreApp-Screenshots (Stand der Bilder: 02.11. und 10.11.2026), abgeglichen mit der App am 11.12.2026',
 '',
 'Grundlage: Bildanalyse vom 10.11. (Repo arbeit/2026-11-10_Bildanalyse). Das alte MoreApp-Formular „Objektrundgang TGI MMS“ war EIN Formular für alle Rundgänge.',
 'Die Stationen (Unterformulare) standen dort in Laufweg-Reihenfolge. Die Kürzel zeigen, zu welchem Rundgang sie gehören: (IS) = Infrastruktur, (BS) = Brandschutz, ohne Kürzel = Haustechnik.',
 'Reihenfolge der Stationen: wie im MoreApp-Hauptformular. Montag ist die vollständigste Fassung, Mittwoch ist komplett fotografiert.',
 '  - belegt: Station 1, 3, 4, 6–10, 13, 15, 16, 18 (Reihenfolge auf den Screenshots der Formularliste zu sehen).',
 '  - geschlussfolgert: Station 2, 5, 11, 12, 14 (aus der Uhrzeit der Screenshots).',
 '  - UNSICHER: Station 17 Legionellen. Am Mittwoch stand sie zwischen „Büro 1. OG (IS)“ und „Brandschutz“. Wo sie montags zwischen Sozialräumen/Allgemein/Sammelstation liegt, ist nicht fotografiert.',
 '  - Station 8 Gefahrstoffschränke: Position belegt (Mittwoch), Inhalt nicht fotografiert, Fragen aus dem PDF vom 28.10.',
 '„Raum“ ist meine Zusammenfassung zur besseren Übersicht (z. B. Infrastrukturraum Haustechnik + IS). Die Stationsnamen sind wörtlich aus MoreApp.',
 'Prüfpunkt-Texte wörtlich aus den Screenshots, nur der Doppelpunkt am Ende ist weggelassen. Tippfehler bleiben stehen (z. B. „Kältemschine“).',
 'Tage: an welchen fotografierten Tagen die Frage in MoreApp vorkam (Mo/Di/Mi). Donnerstag/Freitag wurden nicht fotografiert.',
 '',
 'Abgleich mit der App heute (aktive Fassungen, Entwürfe nicht berücksichtigt):',
 '  - gleich: 193 Prüfpunkte',
 '  - Text geändert (gelb): 2 – Heizungspumpe min. 2,0 → 1,5 bar (11.12.), Tippfehler „Kühlamellen“ korrigiert',
 '  - Abschnitt geändert (gelb): 6 – „Kältemschine 1“ Tippfehler korrigiert (4), „WZB“ heißt jetzt „AV“ (2, seit 30.11.)',
 '  - fehlt in App (orange): 3 – Haustechnik: Büro EG „Kontrolle Reinigungsstand“, Büro 1. OG „Kontrolle Reinigungsstand“ und „Kontrolle Ordnung und Sauberkeit“ (Küchenbereich). Waren in Fassung 1 drin, seit Fassung 2 (30.11.) nicht mehr.',
 '  - nur in App (grün): 5 – je Rundgang ein Abschluss-Feld „Bemerkungen“ (in MoreApp gab es das einmal am Ende des Formulars). Hier am Ende als Station 19.',
 'Neue Brandschutz-Punkte „Regale und Sprinkler (TP2, Wareneingang)“ sind noch im Entwurf und deshalb nicht enthalten.',
 '',
 'Achtung: Auch in MoreApp war es kein ganz gemischter Laufweg. In der Produktionshalle standen Brandschutz (Station 9) und Infrastruktur (Station 10) als zwei getrennte Blöcke hintereinander, obwohl beide z. B. WZB/AV, Analysebüro und „Allgemein“ haben.'
)
for ($r = 0; $r -lt $h.Count; $r++) { $wh.Cells.Item($r+1, 1).Value2 = $h[$r] }
$wh.Cells.Item(1,1).Font.Bold = $true; $wh.Cells.Item(1,1).Font.Size = 13
$wh.Columns.Item(1).ColumnWidth = 160

$ws.Activate(); $ws.Range("A1").Select() | Out-Null
if (Test-Path -LiteralPath $Out) { Remove-Item -LiteralPath $Out -Force -Confirm:$false }
$wb.SaveAs($Out, 51)
$wb.Close($false); $xl.Quit()
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($xl) | Out-Null
"gespeichert: $Out  (Laufweg-Zeilen: $n, Liste: $m)"
