# Instala a skill Modelagem-Revit no Claude Code e gera o .zip para claude.ai
$src  = Split-Path -Parent $MyInvocation.MyCommand.Path
$dest = Join-Path $env:USERPROFILE ".claude\skills\modelagem-revit"
if (Test-Path $dest) { Remove-Item $dest -Recurse -Force }
New-Item -ItemType Directory -Force $dest | Out-Null
foreach ($item in @("SKILL.md","references","scripts","templates")) { Copy-Item (Join-Path $src $item) $dest -Recurse -Force }
$dist = Join-Path $src "dist"; New-Item -ItemType Directory -Force $dist | Out-Null
$zip = Join-Path $dist "modelagem-revit.zip"; if (Test-Path $zip) { Remove-Item $zip }
$tmp = Join-Path $env:TEMP "modelagem-revit-zip"; if (Test-Path $tmp) { Remove-Item $tmp -Recurse -Force }
New-Item -ItemType Directory -Force "$tmp\modelagem-revit" | Out-Null
Copy-Item "$dest\*" "$tmp\modelagem-revit" -Recurse
Compress-Archive -Path "$tmp\modelagem-revit" -DestinationPath $zip
Remove-Item $tmp -Recurse -Force
"Instalada em $dest"; "Zip para claude.ai: $zip"
