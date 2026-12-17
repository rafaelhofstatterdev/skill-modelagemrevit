# Projeto Ilhas de Fiji — estado e decisões (arquitetônico, hidráulico, sanitário)

Construtora JEL · Leo Souza Arquitetura · Rua 5130 Geraldo Cardoso, Balneário Piçarras/SC. Registro completo no Obsidian: `G:\Meu Drive\MemoriaIA\work\grupo-empire\ilhas-de-fiji.md` (leia antes de mexer).

Pasta base: `G:\.shortcut-targets-by-id\18R--v7ADYiLhlxhIzjhCAJKj6xzNxqql\1. GRUPO EMPIRE\6. Projetos\CONSTRUTORA JEL\PROJETO ILHAS FIJI\PROJETOS REVIT\`

| Disciplina | Modelo |
|---|---|
| Arquitetônico | `ARQUITETONICO\GERALDO CARDOSO 08-07-25.rvt` |
| Hidráulico | `HIDRÁULICO\Projeto Hidraulico Piçarras.rvt` |
| Sanitário | `SANITÁRIO\Projeto Sanitário Piçarras.rvt` (arquitetura vinculada, sem alterar) |

## Dados

- 9 pavimentos tipo × 2 apartamentos × 2 dormitórios = 36 dormitórios → **72 pessoas**. 18 UH.
- Áreas (alinhadas ao PPCI aprovado, atestado CBMSC 05/12/2025):

  | Pavimento | Área (m²) |
  |---|---|
  | Térreo | 374,92 |
  | G1 | 334,00 |
  | Lazer | 334,00 |
  | Tipo | 174,65 × 9 |
  | **Total** | **2.614,77** |

  Terreno 468,22 m².
- Parecer sanitário 15195/2026 (análise 02, 18/09/2026), itens a corrigir: 3.2, 3.3, 3.4, 3.6, 3.8, 3.9, 3.10, 3.11, 3.18, 3.24. Todos foram atendidos na revisão de 15/12/2026.

## Hidráulico

- Cisterna enterrada de concreto armado com 15.000 L úteis (2,50 × 2,50 × 2,40 m), modelada com elementos reais.
- Casa de bombas enterrada ao lado (1,50 × 2,50 m, fundo −2,85), com 2 motobombas afogadas.
- Reservatório superior: 2 células de 17,35 m³ (RTI 5,05 + consumo 12,30 cada).
- Pendente: família de válvula de retenção.

## Sanitário — revisão R02 (15/12/2026, .rvt não salvo ao fim da sessão)

- **ETE:**
  - ETE-01 compacta enterrada (TS + FA + cloro), reserva de 3,00 × 2,00 m na frente do lote, Q = 11,52 m³/dia;
  - afastamentos: frente 4,72, direita 2,40, esquerda 13,15, fundos 16,92 m;
  - cotas com texto "ETE - divisa …";
  - CI-06 antes e CI-07 depois;
  - saída em PEAD DN 110 (marrom) para a rede pluvial.
- **Caixas:** CA-01…05 (CA-01 final com tampa hermética), CGE-01 tipo "80x60cm - CG" (192 L ≥ 164 L), CI-01…07. Marca e comentário (função) definidos em todas.
- **Lixeira:** existente no arquitetônico, 0,935 m² × 2,59 m = 2,42 m³ ≥ 0,90 m³. A proposta de avançar 42 cm foi descartada.
- **Pranchas** (A0, 1/5 a 5/5): o jogo é o de `padrao-hidrossanitario.md`.

  | Vista | ID |
  |---|---|
  | Térreo | 8058662 |
  | G1 | 8058652 |
  | Lazer | 8044319 |
  | Tipo | 8011739 |
  | Cobertura | 8047804 |
  | Núcleo A | 8126871 |
  | Núcleo B | 8126882 |
  | ETE | 8126113 |
  | Lixeira planta / corte AA / corte BB | 8126376 / 8128656 / 8129906 |
  | CGE corte 3D | 8126345 |
  | ISO 01 a 06 | 8128806 / 8128817 / 8128828 / 8128839 / 8128850 / 8128861 |
  | ISO 08 (lixeira) / ISO 09 (G1) | 8128948 / 8129289 |
  | Notas | 8128969 |
  | Fluxograma | 8128997 |
  | Quadro de dimensionamento | 8126147 |
  | Quadro de caixas | 8129218 |
  | Entrada de água | 8123086 |

  | Folha | ID |
  |---|---|
  | 01 | 7828231 |
  | 02 | 7844749 |
  | 03 | 8128633 |
  | 04 | 7841502 |
  | 05 | 8127063 |

- **Tipos:**
  - viewports: 324 "PLANTA" (título com escala), 10159 "SEM TÍTULO" (+ TextNote "Título de vista - 5mm Negrito Sublinhado"), 8129371 "PLANTA - SEM ESCALA";
  - modelo de vista 3D: ".3D Sanitário+Pluvial" (8007543).
- **Memorial:** `SANITÁRIO\Revisao R02\Memorial descritivo e de cálculo - Sanitário R02.docx/.pdf` (7 páginas).
- **Pendências:**
  - data 14/07/2025 fixa na família do selo "Viver de Bim A0 2";
  - assinatura do RT;
  - atestado da ETE (Anexo E) e projeto específico;
  - TS ≈ 11,4 m³ + FA ≈ 9,2 m³ pela NBR podem não caber em 3,00 × 2,00 m: confirmar com o fabricante;
  - critério de lixeira do Código de Obras a confirmar.

## Padrão Silitá transferido (17/12/2026, .rvt não salvo ao fim da sessão)

- **Colunas** (parâmetro "Coluna" dos tubos):
  - "TQ=8" (8111395) → TQ-14 e "A-15" → AP-15;
  - nomes propagados para todos os segmentos de TV-1/2/3/5/6, TQ-7/14/15/16/17, AP-18 e TG-1;
  - novas: AP-17 (8075334) e AP-23 (cobertura, 8048854);
  - prumada do tipo em (−0,52; 9,46) = **TQ-12** (desvia no teto do lazer para a TQ-5);
  - prumada em (7,09; 7,23) = **TQ-13** (o toco 8095280 tinha o nome; ligado à conexão 8093590, havia 2 cm de folga).
- **Tags:** cerca de 45 tags de coluna novas (G1, lazer, tipo, cobertura, núcleos) e cerca de 30 tags DN novas. Cerca de 23 trechos ficaram sem DN por falta de espaço livre.
  - A tag TQ-12 do lazer está no toco vertical 8109927. O topo da vista do lazer subiu de 2,30 para 2,45 m para o toco aparecer: a família gira com o componente e ficava inclinada no tubo oblíquo.
- **Térreo:**
  - notas vermelhas de manutenção (CA-01, CGE-01, CI, ETE), volume da CGE, bloco "Dimensionamento ETE", notas da lixeira, contribuintes, "TUBULAÇÃO PEAD DN 110" e "Conecta à rede pública…";
  - cotas da ETE refeitas perpendiculares às divisas: 472 / 240 / 1313 / 1691;
  - o rótulo da CI-05 passou para a direita da caixa.
- **Lixeira:**
  - o corte AA estava cortando a **central de gás** (y = −1,05). Foi movido para y = −1,62 dentro da lixeira, olhando a porta 70×210, e a região de corte foi estreitada;
  - novo **Corte BB** (8129906) pela porta, olhando o muro da divisa, com cotas 100 e 259 e textos;
  - números de detalhe "A" e "B" nas viewports; marcas visíveis só na ampliação;
  - a torneira LIX-01 (8129441) foi encostada na parede (x −8,75).
- **Tipo:** 11 linhas vermelhas de estudo (shaft) apagadas.
- **Folha 01:** viewports passaram de "Title w Line" para o padrão das outras folhas.

## Lições desta obra

- A 1ª versão das pranchas foi recusada por parecer amadora. Ver `references/comum/pranchas-diagramacao.md`.
- O modelo hidrossanitário "Lead" (Projeto Hidrossanitário Lead) é só fonte de detalhes. Não editar.
- Antes de qualquer decisão de projeto, o Rafael decide com prints antes/depois e relatório no padrão do arquitetônico.
