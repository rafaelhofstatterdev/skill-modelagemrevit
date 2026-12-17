# Padrão de projeto hidrossanitário do escritório (referência: Residencial Silitá aprovado)

O Silitá (Balneário Piçarras, Leo Souza Arquitetura, R02 de 17/09/2026) é o projeto-modelo. O Rafael quer que todo hidrossanitário "pareça feito pela mesma pessoa" que fez o Silitá. A pasta do Silitá tem o .rvt (abra uma **cópia**, nunca o original) e o `SILITÁ_HIDSAN_MEMORIAL.docx`.

## Jogo de pranchas (A0, selo do Leo Souza)

Adapte o número de folhas ao prédio, mas mantenha a sequência. Cada folha leva, na coluna direita: legenda de peças/conexões, legenda de tubos e indicadores, notas gerais, legenda de pontos hidráulicos e selo.

| Folha | Conteúdo | Escalas |
|---|---|---|
| 1 | Planta do térreo com a implantação das redes enterradas, marcas de todas as caixas e cotas da ETE às divisas; quadro de dimensionamento; quadro de caixas; fluxograma dos sistemas; notas, declarações e manutenção; isométrico do térreo (redes enterradas) | 1:50, ISO 1:100 |
| 2 | Plantas G1 e Lazer + isométrico de cada uma | 1:50, ISO 1:75 |
| 3 | Planta do tipo + cobertura (pluvial) + isométrico geral (esgoto, ventilação e pluvial) | 1:50, ISO 1:75 |
| 4 | Ampliações dos núcleos sanitários (planta com tags de diâmetro) + isométrico de cada núcleo + isométrico do pavimento tipo | 1:20, ISO 1:25 / 1:75 |
| 5 | Implantação da ETE (CI antes/depois, PEAD, afastamentos); detalhes CGE, CA e CI (corte + planta, cotados) com intervalo de limpeza em vermelho acima de cada um; CGE em perspectiva de corte; lixeira (planta, corte AA, perspectiva em corte); entrada de água/hidrômetro (isométrico) | 1:25, 1:20, 1:10 |

Hidráulico (água fria/quente, cisterna, bombas, reservatórios) é um projeto e um .rvt separados, com o mesmo padrão: planta + isométrico + corte cotado da cisterna e casa de bombas.

## Vistas obrigatórias

- **Plantas** de todos os pavimentos com redes.
- **Ampliação** de cada tipo de núcleo sanitário diferente.
- **Isométricos:** um geral, um por pavimento e um por núcleo, com o modelo de vista 3D da disciplina (filtros de cor) e o vínculo arquitetônico em meio-tom transparente.
- **Detalhes:** de cada tipo de caixa, de cada equipamento de tratamento e da lixeira.
- **Perspectivas em corte** da CGE e da lixeira.
- **Fluxograma:** aparelhos → TQ/caixas → CI antes → ETE (TS → FA → desinfecção) → CI depois → PEAD → rede pluvial; gordura: pias → TG → CGE → CI; pluvial: AP → CA tampa hermética → rede pluvial ("ligação independente - não passa pela ETE").

## Detalhes (copiar do Silitá)

Os detalhes CGE, CA e CI do Silitá são vistas de desenho/legenda. Copie com `ElementTransformUtils.CopyElements(vistaOrigem, ids, vistaDestino, null, new CopyPasteOptions())`, entre documentos abertos. Depois ajuste as dimensões e o volume ao projeto. Mantenha o texto vermelho do intervalo de limpeza acima de cada detalhe:

| Detalhe | Intervalo de limpeza |
|---|---|
| CGE | "a cada 3 meses" |
| CA | "6 meses e após chuvas fortes" |
| CI | "1 ano" |

A CGE leva o volume útil, a fórmula (2N+20) e as dimensões úteis no próprio detalhe.

## Cores e legendas

| Sistema | Cor (filtro de vista) | Material |
|---|---|---|
| Esgoto sanitário | verde 0,128,0 | PVC esgoto série normal |
| Gordura | laranja 255,128,0 | PVC esgoto |
| Ventilação | roxo 128,0,255 | PVC soldável/esgoto |
| Águas pluviais | ciano 0,255,255 | PVC |
| Efluente tratado | marrom | PEAD DN 110 |

A legenda de tubos de todas as folhas deve listar exatamente essas linhas. Inclua também os símbolos de coluna (TQ, AP, TV) e o sentido de fluxo.

## Notas, declarações e manutenção (vista de desenho 1:1, 3 colunas)

1. **Número de contribuintes:** critério de 2 pessoas por dormitório e a conta (ex.: 36 dorm × 2 = 72).
2. **Sistema de tratamento adotado:** ETE compacta (TS + FA + cloro), CI antes/depois, PEAD DN 110 para a rede pluvial, afastamentos indicados.
3. **Águas pluviais:** não vão para a ETE; passam por caixa de areia com tampa hermética; ligação separada do esgoto; caixas com grelha de escoamento rápido; condutores até o solo e canalização sob o passeio.
4. **Declarações**, em negrito e com o texto exato do formulário:
   - "Quando da manutenção do tanque séptico, deixar no seu interior aproximadamente 10% de seu volume de lodo digerido para acelerar o processo de digestão do lodo fresco."
   - "Fazer a manutenção anual do filtro anaeróbio, ou antes, caso seja observada a obstrução do leito filtrante."
   - "Não colocar a brita no filtro anaeróbio antes da vistoria."
   - "Os sistemas deverão estar totalmente abertos e secos para fins de vistoria."
5. **Períodos de manutenção, em vermelho:**
   - CGE: 3 meses;
   - TS: anual, deixando 10% do lodo;
   - FA: anual;
   - cloro: mensal;
   - CA: 6 meses e após chuvas;
   - CI: anual;
   - lixeira: lavagem semanal.
6. **Cores das tubulações.**
7. **Abastecimento de água:** rede pública, hidrômetro, cisterna, reservatório superior e torneira junto à lixeira.
8. **Lixeira:** volume útil × exigido (critério 0,05 m³/UH ou o do Código de Obras), ponto de água, ralo, piso e paredes laváveis, ventilação.
9. **Observações:** unidades, declividades (2% até DN 75, 1% DN 100+) e normas.

## Anotação das plantas (padrão Silitá, conferido lado a lado em 17/12/2026)

O nível de "capricho" do Silitá vem destas anotações. Toda planta com rede precisa ter todas elas.

| Item | Como fazer (famílias e tipos do template) |
|---|---|
| DN + declividade em **todo** trecho horizontal | Tag `tag_hidro1.5mm / DN + Seta 1-1` ("Ø100 1%" com seta de fluxo). Use em trechos ≥ 0,55 m (1:50) ou ≥ 0,22 m (1:20). A tag fica sobre o tubo: teste 50/35/65/22/78 % do comprimento e descarte posições que colidam com textos, tags ou caixas. |
| Tag circular de **toda** prumada, em **todas** as plantas | `Tag_Tubos 2_Rodrigo MEP / Coluna Manual` (lê o parâmetro de projeto **"Coluna"**: TQ-n, TV-n, AP-n, TG-n). Com leader, horizontal, em área livre. Ampliações 1:20: tags em coluna, alinhadas, fora do banheiro. |
| Numeração das colunas | Um nome por prumada, igual em todos os segmentos e pavimentos. TQ = tubo de queda, TV = ventilação, AP = águas pluviais, TG = gordura. Sem nomes duplicados, sem erro de digitação ("TQ=8", "A-15"). Desvios no teto do pavimento inferior recebem o nome da coluna que desviam. |
| Período de manutenção | Texto vermelho 4 mm ("Type - 4mm - Vermelho"; versão OPACO quando cobre hachura) com leader até a caixa: CGE "3 meses", CA "6 meses e após chuvas fortes", CI "1 ano", ETE "TS e FA anual, desinfecção (cloro) mensal". |
| Volume e dimensões úteis | Preto 2,5 mm junto da CGE: "Volume útil: 192 L (mín. 164 L) / Dimensões úteis: 80x60x40 cm". |
| Dimensionamento da ETE | Bloco com título em negrito e leader até a ETE: contribuintes, Q = P × 200 × 0,80, área reservada, "Equipamento: projeto específico (Anexo E)". |
| Lixeira na planta | Leaders "Ralo sifonado" e "Dimensionamento Lixeira / Vmín = Nº UH × 0,05 / = 18 × 0,05 = 0,90 m³ / Volume utilizado / Dimensões úteis". Marcas de corte A e B visíveis na ampliação; corte AA e corte BB a 1:20 com "Cota Vermelha" (largura livre e altura livre) e textos "V = x m³ Lixeira", "Ponto de água para lavagem", "Porta veneziana", "Paredes e piso lisos, laváveis e impermeáveis". |
| Tubulação PEAD | Texto grande negrito ("3.5mm Arial OPACO NEGRITO") "TUBULAÇÃO PEAD DN 110" ao longo do tubo e "Conecta à rede pública de drenagem pluvial" na saída. Também "Conecta à rede pública" na saída pluvial. |
| Contribuintes | Texto negrito na planta do térreo: "Número de contribuintes utilizado para o dimensionamento dos componentes: 02 pessoas por dormitório". |
| Afastamentos da ETE | "Cota Vermelha" às 4 divisas, medida perpendicular à divisa (referências paralelas à divisa passando pelo canto mais próximo da ETE). Texto do valor em área livre (`Dimension.TextPosition`), nunca sobre tag ou rótulo de caixa. |
| Tubos no teto | "Tubulação suspensa sob a laje" (ou "pelo forro", se houver forro) com leader nos desvios aparentes. |
| Títulos | Mesmo tipo de viewport em todas as folhas: plantas e cortes "PLANTA" (título + escala), isométricos "PLANTA - SEM ESCALA" (prefixo ISOMÉTRICO), quadros e notas "SEM TÍTULO" + TextNote "Título de vista - 6,5mm Negrito Sublinhado" 4 mm abaixo. Não misturar "Title w Line" com os outros. |

Cotas de caixa (10/60/10) na planta 1:50 só entram se houver espaço livre ao redor. Quando as caixas estão agrupadas, as cotas ficam nos detalhes 1:20 da folha de detalhes e a planta leva só a etiqueta "CI-06 / 60x60 cm".

## Quadros

- **Quadro de dimensionamento** (vista de desenho ou tabela): população, reservação (exigida × adotada), cisterna, superior, RTI, consumo, vazão da ETE (média diária e horária), CGE (exigido × adotado), lixeira.
- **Quadro de caixas** (`ViewSchedule` de Plumbing Fixtures, família contém "Alvenaria"): CAIXA (Marca), TIPO, FUNÇÃO (Comentários), PROFUNDIDADE (cm), ordenado pela marca. Formatação em `pranchas-diagramacao.md`.

## Marcas das caixas

CI-01… (inspeção de esgoto), CI antes da ETE e CI após a ETE, CA-01… (areia/pluvial, a última antes da rede pública "tampa hermética"), CGE-01 (gordura especial), CGD (gordura dupla), CS (sifonada). A etiqueta na planta fica em texto opaco: "CI-06 / 60x60 cm". Ver o algoritmo de posição em `pranchas-diagramacao.md`.

## Modelagem

- **Caixas:** as famílias de alvenaria (CI/CA/CG) do template têm fórmulas NBR (`Familias_HS`). Trocar o tipo (ex.: CG 60x60 → 80x60) mantém os tubos ligados se os conectores coincidirem. Confira a conexão depois.
- **Tubos:** use sistemas corretos (esgoto, gordura, ventilação, pluvial, efluente tratado) para que os filtros de cor funcionem. A rede real é percorrida pelos conectores (o Revit divide sistemas).
- **ETE:** área reservada modelada ou desenhada (retângulo + texto "ETE-01 / ETE compacta enterrada / Q = xx m³/dia / reserva a × b m"). Cotas reais às divisas (tipo de cota normal com texto `Below` "ETE - divisa frontal").
- **Cisterna, casa de bombas e reservatórios:** elementos reais (paredes e lajes de concreto, aberturas), nunca só tracejado.
- **Template e cálculo:** `Empire - Template Hidrossanitário` + HS Motor (DLL + Dynamo) em `C:\Users\Rafael\Documents\Codigos\MCPRevit\HS_Motor` (ver `LEIA-ME.md`). O STED pela NBR 17076:2024 depende do PDF da norma: **não inventar** valores.
