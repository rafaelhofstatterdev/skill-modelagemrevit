# Scripts da skill Modelagem-Revit (originalmente do PPCI)

Copie para a pasta de trabalho (scratchpad) antes de usar; os caminhos e coordenadas são do Ocean e precisam ser ajustados.

| Script | Uso | Entradas / saídas |
|---|---|---|
| `masks.py` | Máscara de passagem por pavimento (laje acima, ambientes proibidos, paredes), `lpath`, `astar`, `path_ok` | lê `geo.txt` e `grid/{viewId}.bin` da mesma pasta; ajustar `NX, NY, X0, Y0` e o dicionário `VIEW` (elevação → id da planta) |
| `spk_design.py` | Rede de chuveiros (árvore em L na máscara + A*), diâmetros, hidráulica, bombas, RTI | `spk/heads.csv` → `pipes2.csv`, `heads_removed.txt`, `spk_calc2.json`; ajustar `RX, RY`, `PUMP`, `ZRES`, `FORBID` |
| `gas_design.py` | Rede de GLP (ramais no contrapiso, derivação, prumada, primária, central) e cálculo IN 8 | pontos de consumo no código → `gas_pipes2.csv`, `gas_calc2.json` |
| `clash.py` | Colisões entre redes | `python clash.py a.csv b.csv ...` |
| `iso_annot.py` | Textos e tags dos isométricos sem sobreposição | CSVs + JSON de cálculo → `annot.txt` (ler no C#) |
| `xlsx_edit.py` | Editar .xlsx pelo XML preservando tudo | `python xlsx_edit.py pasta_unzip edits.json saida.xlsx` |
| `crop2.ps1` | Recorte de PNG exportado por coordenadas de modelo | `-Prefix -Out -X0 -Ytop -W -H [-CX0 -CY1 -CW -MaxW]`; ajustar `$d` |
| `fcrop.ps1` | Recorte por frações da imagem | `-Prefix -Out -fx0 -fy0 -fx1 -fy1 -MaxW` |
| `pdf2png.ps1` | Renderizar página de PDF (Windows.Data.Pdf) | `-Pdf -Out -Width -PageIndex` |
| `grid_routes_revit.cs.txt` | C# (Idling) que monta a grade de paredes/portas por planta e as rotas de fuga | grava `grid/{viewId}.bin` |

Formato CSV de tubos: `nivel;x1;y1;z1;x2;y2;z2;DN[;P|R]` em metros (P = aço/primária, R = PEX/ramal).
