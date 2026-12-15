param([string]$Prefix, [string]$Out, [double]$X0, [double]$Ytop, [double]$W, [double]$H, [double]$CX0 = 2321, [double]$CY1 = 1192, [double]$CW = 40, [int]$MaxW = 1400)
# Recorta exportacao de vista em planta por coordenadas de modelo (m). Crop da vista: X de CX0 a CX0+CW, Y topo CY1.
Add-Type -AssemblyName System.Drawing
$d = "C:\Users\Rafael\AppData\Local\Temp\claude\644e7d3ed99fced4\4c0ac010-aa8b-49d4-8822-f220349d3720\scratchpad\reuniao"
$src = Get-ChildItem $d -Filter "$Prefix*.png" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
$b = [System.Drawing.Bitmap]::FromFile($src.FullName)
$ppm = $b.Width / $CW
$x = [int](($X0 - $CX0) * $ppm); $y = [int](($CY1 - $Ytop) * $ppm)
$w = [int]($W * $ppm); $h = [int]($H * $ppm)
if ($x -lt 0) { $x = 0 }; if ($y -lt 0) { $y = 0 }
if ($x + $w -gt $b.Width) { $w = $b.Width - $x }; if ($y + $h -gt $b.Height) { $h = $b.Height - $y }
$c = $b.Clone((New-Object System.Drawing.Rectangle $x, $y, $w, $h), $b.PixelFormat)
if ($c.Width -gt $MaxW) { $nh = [int]($c.Height * $MaxW / $c.Width); $s = New-Object System.Drawing.Bitmap $MaxW, $nh; $g = [System.Drawing.Graphics]::FromImage($s); $g.InterpolationMode = 'HighQualityBicubic'; $g.DrawImage($c, 0, 0, $MaxW, $nh); $s.Save("$d\$Out"); $s.Dispose() } else { $c.Save("$d\$Out") }
$c.Dispose(); $b.Dispose()
