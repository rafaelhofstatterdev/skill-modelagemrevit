# Documentação e entrega

## Isométricos (vistas 3D travadas)
- Um isométrico com todos os pavimentos empilhados fica ilegível. Faça:
  - **prumada** (caixa de corte estreita em volta da prumada, de −1 a +51 m) com uma linha de texto por pavimento alinhada à derivação: "4º PAV - LOFTS - EL. +10,88 - Q = 1.056 L/min - P = 1,01 bar" e bloco das bombas/RTI;
  - **um isométrico por pavimento-tipo** (caixa de corte do nível − 0,2 ao nível + 2,9) com bloco de resumo (risco, nº de bicos, área de operação, Q, P, bico desfavorável, "trechos sem indicação: DN25") e tags de diâmetro;
  - gás: mostrar central, primária, prumada e só os ramais de um pavimento-tipo + 15º (ocultar os demais com `HideElements`), legenda por pavimento "idem";
  - SHP: um texto por mangotinho com a cota da válvula + reservatório, bomba de reforço e recalque.
- Geração: `scripts/iso_annot.py` projeta os pontos na vista (Right = (0,707; 0,707; 0), Up = (−0,408; 0,408; 0,816) para a isométrica SE padrão), escreve `annot.txt` com `T|vista|x|y|z|tipo|texto` e `G|vista|a|b|cabeça`, e faz seleção gulosa sem sobreposição (caixas em mm de papel: texto 2 mm ≈ 1,3 mm/caractere e 3,6 mm/linha; tag "DN100 MM" ≈ caixa conservadora ±(7×2,1+3) mm). Limite por diâmetro (4; DN25: 2).
- No C#: travar as vistas numa transação; noutra, apagar anotações antigas, criar textos e tags (tubo pelo menor desvio aos pontos a, b e ao meio).

## Pranchas
- Planta por sistema + isométricos + memorial na mesma prancha (memorial no canto superior direito, texto 1,5–2 mm).
- Prancha própria para detalhes grandes (central de GLP 1:25; isométricos dos pavimentos 1:200, 2 colunas × 3 linhas em A0).
- Depois de qualquer mudança: textos antigos (ex.: "DEPÓSITO - SEM ARMAZENAMENTO DE GLP", "PENDENTE", "703 bicos", "78 m³") → busque por conteúdo em todos os `TextNote` e corrija; quadros resumo (ex.: "B-2 > 30 m - 686 bicos") também.
- Exporte **todas** as folhas alteradas e examine em recortes: títulos de viewport fora da margem, textos sobre textos, vistas vazias, tubos escondidos pelo piso.

## Memoriais e notas
- Gerar o texto em Python a partir dos JSON de cálculo (nunca digitar números à mão) com formato pt-BR (milhar com ponto, decimal com vírgula) e gravar no `TextNote` por arquivo.
- Notas gerais: uma por sistema, citando IN/artigo; uma nota "ITENS A CONFIRMAR COM O PROJETO ARQUITETÔNICO" com letras (a), (b)...; quando o usuário mandar ignorar um tema (ex.: PcD, áreas), não deixe "PENDENTE" na prancha, mas mantenha na pauta.

## Planilha de cálculo (.xlsx)
- Edite o XML cru (`scripts/xlsx_edit.py`: descompacta, troca valores/fórmulas por célula, liga `fullCalcOnLoad`, preserva imagens e formatação): `python xlsx_edit.py <pasta_descompactada> edits.json saida.xlsx` com `{"sheet2.xml": {"D19": "texto", "B4": 156, "W31": "=1000*(2140/60000)*13.3/(75*0.65)"}}`.
- Mapa do Ocean: sheet1 Dados, sheet2 Medidas, sheet3 Áreas (oculta), sheet4 Saídas, sheet5 SPE, sheet6 Iluminação, sheet7 Alarme, sheet8 Gás, sheet9 SHP, sheet10 Bombas, sheet11 Ventilação.
- Backup antes; se o arquivo estiver aberto ("Device or resource busy"), grave com outro nome e avise; confira com openpyxl.

## Pauta de pendências (PDF)
- HTML com CSS de impressão (A4, margens 13–14 mm) → PDF pelo Edge headless:
  `msedge.exe --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf="saida.pdf" "file:///.../pauta.html"`.
- Conteúdo: tabela-resumo (nº, assunto, tipo: BLOQUEANTE / CONFIRMAR / PROPRIETÁRIO), "já decidido", e por item: situação, norma, opções, recomendação, prints do modelo (recortes das vistas) e linha "Decisão: ____".
- Conferir as páginas renderizando com `scripts/pdf2png.ps1 -Pdf ... -Out ... -Width 1100 -PageIndex n` (Windows.Data.Pdf; não há poppler na máquina).
