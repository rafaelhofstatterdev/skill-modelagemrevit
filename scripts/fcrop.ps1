param([string]$Prefix, [string]$Out, [double]$fx0, [double]$fy0, [double]$fx1, [double]$fy1, [int]$MaxW = 1600)
Add-Type -AssemblyName System.Drawing
$d = "C:\Users\Rafael\AppData\Local\Temp\claude\644e7d3ed99fced4\4c0ac010-aa8b-49d4-8822-f220349d3720\scratchpad\img"
$src = Get-ChildItem $d -Filter "$Prefix*.png" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
$b = [System.Drawing.Bitmap]::FromFile($src.FullName)
$r = New-Object System.Drawing.Rectangle ([int]($fx0*$b.Width)), ([int]($fy0*$b.Height)), ([int](($fx1-$fx0)*$b.Width)), ([int](($fy1-$fy0)*$b.Height))
$c = $b.Clone($r, $b.PixelFormat)
if ($c.Width -gt $MaxW) { $h=[int]($c.Height*$MaxW/$c.Width); $s=New-Object System.Drawing.Bitmap $MaxW,$h; $g=[System.Drawing.Graphics]::FromImage($s); $g.InterpolationMode='HighQualityBicubic'; $g.DrawImage($c,0,0,$MaxW,$h); $s.Save("$d\$Out"); $s.Dispose() } else { $c.Save("$d\$Out") }
$c.Dispose(); $b.Dispose()
