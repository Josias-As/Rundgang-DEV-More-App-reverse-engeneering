param([string]$Datei)
$xl = New-Object -ComObject Excel.Application; $xl.DisplayAlerts = $false
$wb = $xl.Workbooks.Open($Datei, 0, $true)
($wb.Worksheets | ForEach-Object { $_.Name }) -join ' | '
$L = $wb.Worksheets.Item("Stand heute (Liste)").Range("A2:E207").Value2
$V = $wb.Worksheets.Item("Laufweg-Vorschlag").Range("A2:L207").Value2
$kurz = @{ "Infrastruktur"="Infrastrukturrundgang TGI MMS"; "Brandschutz"="Brandschutzrundgang TGI MMS"; "Haustechnik"="Haustechnikrundgang TGI MMS"; "Legionellen"="Legionellen Prävention TGI MMS"; "Gefahrstoffschränke"="Sichtprüfung Gefahrstoffschränke TGI MMS" }
$map = @{}
for ($r = 1; $r -le 206; $r++) { $map[[int]$L[$r,1]] = @([string]$L[$r,2], [string]$L[$r,3], [string]$L[$r,4], [string]$L[$r,5]) }
$fehler = 0; $nrs = @{}
for ($r = 1; $r -le 206; $r++) {
  $nr = [int]$V[$r,1]; $nrs[$nr] = 1; $soll = $map[$nr]
  $rgV = $kurz["" + $V[$r,5]]; $kV = "" + $V[$r,6]; $aV = "" + $V[$r,7]; $pV = "" + $V[$r,8]
  $abschnittOk = ($soll[2] -eq $aV) -or ($V[$r,2] -eq 19)
  if ($soll[0] -ne $rgV -or $soll[1] -ne $kV -or -not $abschnittOk -or $soll[3] -ne $pV) { $fehler++; "ABW: $nr | " + ($soll -join ' / ') + " <> $rgV / $kV / $aV / $pV" }
}
"Laufweg: verschiedene Nr = $($nrs.Count), Abweichungen = $fehler"
foreach ($r in @(1, 40, 120, 206)) { (1..12 | ForEach-Object { $V[$r,$_] }) -join ' | ' }
$wb.Close($false); $xl.Quit(); [Runtime.Interopservices.Marshal]::ReleaseComObject($xl) | Out-Null
