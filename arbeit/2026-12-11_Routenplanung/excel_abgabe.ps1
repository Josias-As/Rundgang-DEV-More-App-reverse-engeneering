param([string]$BaumDatei, [string]$LaufDatei, [string]$Out)
$blau = 0x961417; $weiss = 0xFFFFFF; $hell = 0xF7E8E8; $gelb = 0xCCFFFF

$zeilen = Get-Content -LiteralPath $BaumDatei -Encoding UTF8 | Where-Object { $_.Trim() -ne "" }
$knoten = foreach ($z in $zeilen) { $t = $z.Split("`t", 2); [pscustomobject]@{ Art = $t[0]; Name = $t[1] } }
$lauf = Get-Content -LiteralPath $LaufDatei -Encoding UTF8 | Where-Object { $_.Trim() -ne "" } | ForEach-Object {
  $t = $_.Split("`t"); [pscustomobject]@{ St=[int]$t[0]; Raum=$t[1]; UF=$t[2]; R=$t[3]; K=$t[4]; A=$t[5]; P=$t[6]; Tage=$t[7]; N=[int]$t[8] } }

$xl = New-Object -ComObject Excel.Application
$xl.Visible = $false; $xl.DisplayAlerts = $false
$wb = $xl.Workbooks.Add()
while ($wb.Worksheets.Count -lt 4) { $null = $wb.Worksheets.Add([Type]::Missing, $wb.Worksheets.Item($wb.Worksheets.Count)) }

function Set-Druck($blatt, $titel) {
  $ps = $blatt.PageSetup
  $ps.Orientation = 2; $ps.Zoom = $false; $ps.FitToPagesWide = 1; $ps.FitToPagesTall = $false
  $ps.PrintTitleRows = '$1:$1'; $ps.CenterHeader = $titel; $ps.CenterFooter = 'Seite &P von &N'; $ps.RightFooter = 'Stand 11.12.2026'
}
function Set-Kopf($blatt, $n) {
  $k = $blatt.Range("A1").Resize(1, $n); $k.Font.Bold = $true; $k.Interior.Color = $blau; $k.Font.Color = $weiss; $k.WrapText = $true
}

# ---------- Blatt 2: Stand heute (Baum) ----------
$ws = $wb.Worksheets.Item(2); $ws.Name = "Stand heute (Baum)"
$n = $knoten.Count
$daten = New-Object 'object[,]' ($n + 1), 5
$daten[0,0] = "Nr."; $daten[0,1] = "Rundgang"; $daten[0,2] = "Kategorie"; $daten[0,3] = "Abschnitt"; $daten[0,4] = "Prüfpunkt"
$stufe = @(); $art = @(); $aktA = $false; $i = 1; $pn = 0
foreach ($kn in $knoten) {
  switch ($kn.Art) {
    'R' { $daten[$i,1] = $kn.Name; $aktA = $false; $stufe += 1 }
    'K' { $daten[$i,2] = $kn.Name; $aktA = $false; $stufe += 2 }
    'A' { $daten[$i,3] = $kn.Name; $aktA = $true;  $stufe += 3 }
    'P' { $pn++; $daten[$i,0] = [double]$pn; $daten[$i,4] = $kn.Name; $stufe += $(if ($aktA) { 4 } else { 3 }) }
  }
  $art += $kn.Art; $i++
}
$ws.Range("A1").Resize($n + 1, 5).Value2 = $daten
Set-Kopf $ws 5
$b = @(6, 32, 36, 36, 80); for ($c = 0; $c -lt 5; $c++) { $ws.Columns.Item($c+1).ColumnWidth = $b[$c] }
$ws.Columns.Item(5).WrapText = $true
$ws.Outline.SummaryRow = 0
for ($r = 0; $r -lt $n; $r++) {
  $zr = $r + 2
  switch ($art[$r]) {
    'R' { $ws.Rows.Item($zr).Font.Bold = $true; $ws.Rows.Item($zr).Font.Size = 12; $ws.Range("A${zr}:E${zr}").Interior.Color = $hell }
    'K' { $ws.Cells.Item($zr,3).Font.Bold = $true }
    'A' { $ws.Cells.Item($zr,4).Font.Italic = $true }
  }
  if ($stufe[$r] -gt 1) { $ws.Rows.Item($zr).OutlineLevel = $stufe[$r] }
}
$ws.Activate(); $xl.ActiveWindow.SplitRow = 1; $xl.ActiveWindow.FreezePanes = $true
Set-Druck $ws 'Prüfpunkte – Stand heute (Reihenfolge wie in der App)'

# ---------- Blatt 3: Stand heute (Liste) ----------
$wl = $wb.Worksheets.Item(3); $wl.Name = "Stand heute (Liste)"
$p = $pn
$fl = New-Object 'object[,]' ($p + 1), 5
$fl[0,0] = "Nr."; $fl[0,1] = "Rundgang"; $fl[0,2] = "Kategorie"; $fl[0,3] = "Abschnitt"; $fl[0,4] = "Prüfpunkt"
$nR = ""; $nK = ""; $nA = ""; $j = 1
foreach ($kn in $knoten) {
  switch ($kn.Art) {
    'R' { $nR = $kn.Name; $nK = ""; $nA = "" }
    'K' { $nK = $kn.Name; $nA = "" }
    'A' { $nA = $kn.Name }
    'P' { $fl[$j,0] = [double]$j; $fl[$j,1] = $nR; $fl[$j,2] = $nK; $fl[$j,3] = $nA; $fl[$j,4] = $kn.Name; $j++ }
  }
}
$wl.Range("A1").Resize($p + 1, 5).Value2 = $fl
Set-Kopf $wl 5
$b = @(6, 32, 36, 36, 80); for ($c = 0; $c -lt 5; $c++) { $wl.Columns.Item($c+1).ColumnWidth = $b[$c] }
$wl.Columns.Item(5).WrapText = $true
$null = $wl.Range("A1").Resize($p + 1, 5).AutoFilter()
$wl.Activate(); $xl.ActiveWindow.SplitRow = 1; $xl.ActiveWindow.FreezePanes = $true
Set-Druck $wl 'Prüfpunkte – Stand heute (Liste)'

# ---------- Blatt 4: Laufweg-Vorschlag ----------
$wv = $wb.Worksheets.Item(4); $wv.Name = "Laufweg-Vorschlag"
$kopf = @("Nr.", "Station", "Raum", "Station im alten MoreApp-Formular", "Rundgang", "Kategorie in der App", "Abschnitt", "Prüfpunkt", "Tage in MoreApp", "Neuer Raum", "Neue Reihenfolge", "Bemerkung")
$m = $lauf.Count
$lv = New-Object 'object[,]' ($m + 1), 12
for ($c = 0; $c -lt 12; $c++) { $lv[0,$c] = $kopf[$c] }
$i = 1
foreach ($x in $lauf) {
  $v = @([double]$x.N, [double]$x.St, $x.Raum, $x.UF, $x.R, $x.K, $x.A, $x.P, $x.Tage, "", "", "")
  for ($c = 0; $c -lt 12; $c++) { $lv[$i,$c] = $v[$c] }; $i++
}
$wv.Range("A1").Resize($m + 1, 12).Value2 = $lv
Set-Kopf $wv 12
$wv.Range("J1:L1").Interior.Color = 0x00C0FF; $wv.Range("J1:L1").Font.Color = 0
$b = @(6, 9, 28, 42, 14, 38, 30, 62, 10, 18, 19, 30); for ($c = 0; $c -lt 12; $c++) { $wv.Columns.Item($c+1).ColumnWidth = $b[$c] }
$wv.Range("A2").Resize($m, 12).WrapText = $false; $wv.Columns.Item(8).WrapText = $true; $null = $wv.Range("A2").Resize($m, 12).Rows.AutoFit()
$wv.Range("J2").Resize($m, 3).Interior.Color = 0xE0F8FF
# Raum abwechselnd hinterlegen, Linie bei jedem Stationswechsel
$aR = ""; $farbe = $false; $aS = -1
for ($r = 0; $r -lt $m; $r++) {
  $x = $lauf[$r]; $zr = $r + 2
  if ($x.Raum -ne $aR) { $farbe = -not $farbe; $aR = $x.Raum }
  if ($farbe) { $wv.Range("A${zr}:I${zr}").Interior.Color = $hell }
  if ($x.St -ne $aS) { $wv.Range("A${zr}:L${zr}").Borders.Item(8).Weight = -4138; $wv.Range("B${zr}:D${zr}").Font.Bold = $true; $aS = $x.St }
}
$null = $wv.Range("A1").Resize($m + 1, 12).AutoFilter()
$wv.Activate(); $xl.ActiveWindow.SplitRow = 1; $xl.ActiveWindow.FreezePanes = $true
Set-Druck $wv 'Prüfpunkte – Laufweg-Vorschlag (Reihenfolge wie im alten MoreApp-Formular)'

# ---------- Blatt 1: Info ----------
$wi = $wb.Worksheets.Item(1); $wi.Name = "Info"
$h = @(
 'Prüfpunkte der Rundgänge TGI MMS',
 'Stand 11.12.2026, direkt aus der Rundgang-App',
 '',
 'Was ist drin?',
 'Alle 206 Prüfpunkte der 5 Rundgänge, genau so, wie sie heute in der App stehen:',
 '   Infrastruktur 77 · Brandschutz 46 · Haustechnik 73 · Legionellen Prävention 3 · Gefahrstoffschränke 7',
 '',
 'Die Blätter',
 '   Stand heute (Baum)    Reihenfolge wie in der App, Rundgang › Kategorie › Abschnitt › Prüfpunkt. Links mit + / – auf- und zuklappen.',
 '   Stand heute (Liste)   Dasselbe als Tabelle mit Filter.',
 '   Laufweg-Vorschlag     Dieselben 206 Punkte, aber nach Räumen sortiert statt nach Rundgängen –',
 '                         so wie im alten MoreApp-Formular „Objektrundgang TGI MMS“. Gedacht als Startpunkt für die neue Route.',
 '                         Die gelben Spalten „Neuer Raum“, „Neue Reihenfolge“ und „Bemerkung“ sind zum Ausfüllen.',
 '',
 'Die Nr. ist in allen Blättern dieselbe. Damit ist jeder Punkt eindeutig, auch wenn man umsortiert.',
 '',
 'Gut zu wissen zum Laufweg-Vorschlag',
 '   Station: die Blöcke aus dem alten MoreApp-Formular, in der Reihenfolge von damals.',
 '   Raum: grobe Zusammenfassung mehrerer Stationen am selben Ort (Vorschlag, kann geändert werden).',
 '   Tage in MoreApp: an welchen Tagen der Punkt in MoreApp abgefragt wurde. „Mo“ = nur montags (die ganze Haustechnik),',
 '      „Mo–Mi“ = an allen fotografierten Tagen. Donnerstag und Freitag wurden nicht fotografiert.',
 '   Legionellen Prävention: Wo diese Station montags im Ablauf stand, ist nicht sicher belegt.',
 '   Produktionshalle: Schon in MoreApp standen Brandschutz und Infrastruktur als zwei Blöcke hintereinander',
 '      (beide z. B. mit AV, Analysebüro, „Allgemein“). Hier lässt sich am meisten Weg sparen.',
 '   Station 19 „Bemerkungen“: je Rundgang ein freies Feld am Schluss, kein Prüfpunkt in einem Raum.',
 '',
 'Noch nicht enthalten',
 '   Die neuen Brandschutz-Punkte „Regale und Sprinkler (TP2, Wareneingang)“ (7 Punkte). Sie kommen dazu, sobald sie freigegeben sind.'
)
for ($r = 0; $r -lt $h.Count; $r++) { $wi.Cells.Item($r+1, 1).Value2 = $h[$r] }
$wi.Columns.Item(1).ColumnWidth = 140
$wi.Cells.Item(1,1).Font.Bold = $true; $wi.Cells.Item(1,1).Font.Size = 16; $wi.Cells.Item(1,1).Font.Color = $blau
foreach ($r in @(4, 8, 17, 27)) { $wi.Cells.Item($r,1).Font.Bold = $true; $wi.Cells.Item($r,1).Font.Size = 12 }
$wi.PageSetup.Orientation = 2; $wi.PageSetup.Zoom = $false; $wi.PageSetup.FitToPagesWide = 1; $wi.PageSetup.FitToPagesTall = 1
$wi.Activate(); $xl.ActiveWindow.DisplayGridlines = $false; $wi.Range("A1").Select() | Out-Null

if (Test-Path -LiteralPath $Out) { Remove-Item -LiteralPath $Out -Force -Confirm:$false }
$wb.SaveAs($Out, 51)
$wb.Close($false); $xl.Quit()
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($xl) | Out-Null
"gespeichert: $Out  (Baum: $n Zeilen, Liste: $p, Laufweg: $m)"
