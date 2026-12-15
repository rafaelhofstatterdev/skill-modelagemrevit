# Correção de projeto legal reprovado pela prefeitura (atualizado 02/12/2026)

Usado na Casa Garden (Barra Velha, 1º protocolo). Vale para qualquer parecer de pendências.

## Fluxo
1. **Ler o parecer** (docx: extrair `word/document.xml`; PDF: PyMuPDF). Separar em três grupos: **projeto arquitetônico** (corrigir no modelo), **documentos** (procuração, RG/CNH, contrato social, ART/RRT: são do requerente, só listar) e **outros projetos** (sanitário etc.: fora do escopo, só avisar).
2. **Ler as regras do município**: código de obras + check-list do portal (Barra Velha: ver abaixo). Se o site exigir verificação humana (Cloudflare), peça o PDF ao usuário; não tente burlar.
3. **Auditar o modelo** (folhas, vistas, ambientes, esquadrias com área e cômodo de/para) e calcular cada item do parecer (ex.: 1/6 e 1/8 por ambiente).
4. **Perguntar** o que não é objetivo, em um único AskUserQuestion com opções e uma recomendação (ex.: maxim-ar × duto, posição da lixeira, método construtivo, aterro, se pode baixar o check-list).
5. **Prints ANTES**: exportar todas as folhas e vistas das folhas (`ExportImage`, folhas 7000 px, vistas 4000 px) ANTES de editar. Pasta `antes/`.
6. **Corrigir no modelo** (soluções-padrão abaixo). Marcar os elementos com comentário (`PREF01 …`, `PREF02 …`).
7. **Verificar por imagem**: recortes das áreas editadas, sem texto sobreposto; contagem de avisos igual à de antes.
8. **Prints DEPOIS** (mesmas vistas) + recortes por item + vista 3D da frente do lote.
9. **Relatório de atendimento às correções** (formato abaixo) e **pacote para o arquiteto**.
10. Não salvar o .rvt; lembrar no fim. Atualizar a memória (Obsidian) e `projeto-<nome>.md`.

## Soluções-padrão (já aprovadas pelo Rafael)
- **Banheiro encravado** com parede no afastamento obrigatório: **janela maxim-ar 80×80, peitoril 1,40** (0,64 m² ≥ 1/8 de banheiros de até ~5 m²). Duto (art. 168) só se não houver parede externa. Banheiro sem nome ("Ambiente") deve ser renomeado (ex.: BWC02).
- **Iluminação 1/6 e 1/8**: incluir **quadro de verificação** (vista de desenho, tabela com detail lines + textos) com estas colunas: ambiente, classificação (arts. 155–157), área, fração, mínimo, aberturas, área e situação. Use as regras do código: aberturas para varanda coberta contam se profundidade ≤ largura livre e ≤ 2× altura livre (art. 163, BV); ambiente iluminado por outro (pé-direito duplo, closet aberto) é dimensionado pela soma das áreas (art. 164). Closet aberto para a suíte entra assim: suíte/6 + closet/8.
- **Piso tátil** (padrão pedido pelo Rafael, igual ao Ilhas de Fiji): **MODELADO** como piso de 1 cm sobre a calçada, nunca como região preenchida.
  - **Direcional** amarelo de 25 cm **no eixo do passeio**.
  - **Alerta** vermelho de 50 cm de largura nas **duas extremidades do rebaixo do meio-fio**, atravessando o passeio do alinhamento até **antes da rampa do rebaixo**, para não flutuar sobre a parte inclinada.
  - **Não há direcional no trecho do acesso de veículos** (entre os dois alertas). O Rafael corrigiu isso à mão.
  - Materiais com cor sólida (vistas realistas não mostram padrões de desenho); padrões de modelo: barras (direcional) e pontos (alerta).
  - Texto: "PISO TÁTIL DIRECIONAL NO EIXO DO PASSEIO (NBR 16537), L = 25 cm / PISO TÁTIL DE ALERTA NAS EXTREMIDADES DO REBAIXO DO MEIO-FIO, L = 50 cm", fora da faixa amarela.
- **Lixeira**: **modelada em 3D** dentro do lote, no alinhamento, ao lado do acesso de pedestres, sem invadir o passeio.
  - Composição: base de concreto 20 cm (−0,10 a +0,10), paredes de alvenaria 10 cm com 0,70 de altura interna, tampa metálica 5 cm. Medidas internas 1,00×0,60×0,70 = 0,42 m³ (cálculo V = P×0,05).
  - Detalhe em vista de desenho 1:20: planta + corte A-A com cotas em cm inteiros e especificações.
  - Corrigir a unidade do cálculo (m³).
- **Tabela de esquadrias**: duas `ViewSchedule` (portas/janelas) com código, tipologia/material (preencher `Descrição` do tipo em português), largura, altura, peitoril (janelas) e quantidade. Agrupar sem itemizar. Ocultar elementos soltos com comentário "FORA DO PROJETO" + filtro.
- **Método construtivo** (Decreto 9.451/2018, art. 6º): nota "estrutura em concreto armado…; vedação lateral em alvenaria de blocos cerâmicos SEM FUNÇÃO ESTRUTURAL" + selo curto "Concreto armado e alvenaria / 2 Pavimentos". Texto longo no selo quebra linha e encosta na moldura: confira por imagem.
- **Declarações**: copiar o texto literal do check-list municipal. **O que depende do arquiteto vai num quadro vermelho "PENDENTE – DEFINIR COM O ARQUITETO ANTES DO PROTOCOLO (REMOVER ESTE QUADRO APÓS A DEFINIÇÃO)"**, com opções A/B/C (pedido do Rafael). Não decidir sozinho.
- **Pranchas**: manter o número de pranchas original (o Rafael prefere 2) e deixá-las bonitas: colunas alinhadas, títulos com linha do tamanho da vista. Para caber, vale passar a locação para 1:75 e recortar situação/localização. Atualizar a lista de conteúdo do selo, a revisão (R01) e a data. Distribuir as vistas na ordem padrão de pranchas do SKILL.md (situação/locação/cobertura → G1/lazer → tipo/corte AA → corte BB/fachadas), o mais próximo possível.
- **Revisão**: os textos do selo (data, revisão, método) costumam ser TextNotes da família da folha. Editar no Idling (ver técnicas).

## Barra Velha/SC (LC 68/2008 + check-list do portal)
- Código de Obras (PDF do usuário: `C:\Users\Rafael\Downloads\Código de Obras - Leis.org.pdf`):
  - **art. 155–157**: classificação dos compartimentos (prolongada: dormitórios, salas, copas e cozinhas; sem permanência: despensas, depósitos de lixo…; transitória: o resto).
  - **art. 161**: todo compartimento se comunica com o exterior.
  - **art. 162**: aberturas de 1/6 (prolongada) e 1/8 (transitória).
  - **art. 163**: varandas cobertas. **art. 164**: ambiente iluminado através de outro. **art. 165**: distância ≤ 3× pé-direito.
  - **art. 167–169**: prismas/dutos (banheiros podem usar duto; prisma térreo 1,20×1,20 só para ventilação).
  - **art. 200**: lixeira individual "em local conveniente". **art. 78**: passeio obrigatório.
- Check-list (portal barravelha.atende.net → Alvarás de Construção → link "CHECK-LIST DE PROJETO", PDF; cópia em `CASA GARDEN\Projeto Revit\ARQUITETONICO\Prints correcoes prefeitura\`):
  - **Selo**: endereço, inscrição, nº de pavimentos, uso, **método de construção**, declarações, quadro de áreas, requerente e RT.
  - **Declarações do arquitetônico**:
    - ciência de que a aprovação não reconhece a propriedade;
    - uma via da planta na obra;
    - acesso adequado às vagas;
    - rua **PAVIMENTADA**, ou **NÃO PAVIMENTADA** com terreno 50 cm acima da via (Portaria 1.386/2017).
  - Terreno não aterrado: declaração "O terreno onde será construída a edificação não será aterrado"; se houver aterro, autorização do FUNDEMA.
  - **Locação**: rebaixo do meio-fio, local da lixeira e **piso tátil direcional quando não há muro frontal**.
  - Também exigidos: plantas com dimensões das aberturas, **detalhe da lixeira**, **elevações das faces voltadas para a rua**, detalhe do passeio e cortes (mín. 2) com pé-direito.
  - Rua pavimentada ⇒ a ART/RRT deve incluir a execução do passeio (NBR 9050) como atividade técnica.

## Relatório de atendimento às correções (padrão Leo Souza)
- Modelo: `CONSTRUTORA JEL\PROJETO ILHAS FIJI\PROJETOS REVIT\ARQUITETONICO\Relatorio_Correcoes_Ilhas_de_Fiji.pdf`. Logo extraído dele (PyMuPDF, imagem 0 da página 1).
- **HTML → PDF** com Edge headless (`msedge --headless=new --no-pdf-header-footer --print-to-pdf=…`), A4, fonte Liberation Sans/Arial. Rodapé "Leo Souza Arquitetura – Página X/N" inserido depois com PyMuPDF (`insert_text`).
- Estrutura:
  - cabeçalho com logo e endereço do escritório;
  - título "RELATÓRIO DE ATENDIMENTO ÀS CORREÇÕES" e subtítulo;
  - tabela (projeto, requerente, endereço, inscrição, matrícula/área, viabilidade, processo, RT, revisão) e parágrafo de introdução;
  - por item: número em caixa preta + título, "APONTAMENTO DA PREFEITURA" (citação literal em caixa cinza), "CORREÇÃO REALIZADA" (o que estava errado, o que foi feito, artigo/norma) e figuras "Antes – …" / "Depois – …" lado a lado;
  - item final "Outros ajustes" e assinatura (local, data, RT, CAU).
- Pendências internas: caixa vermelha "PENDENTE (interno – remover antes do protocolo)". Dado desconhecido (nº do processo): marcador vermelho "[a preencher]".
- Salvar na pasta ARQUITETONICO do projeto + `Prints correcoes prefeitura/antes|depois`.

## Pacote para o arquiteto
Pasta `ARQUITETONICO\Envio arquiteto` com:
- `01 - Folha 1-2`, `02 - Folha 2-2`, `03 - Vista 3D frente do lote`;
- `04 - Pendente` (recorte do quadro vermelho) e `05 - evidência`, por exemplo o print do Street View;
- `06 - Relatorio…pdf` e `Mensagem para o arquiteto.txt`.

A mensagem tem saudação, lista numerada do que foi corrigido, a pergunta com as opções A/B/C, outras pendências e o próximo passo.

## Projeto sanitário (parecer "planta de fluxo, detalhamento e memorial")
- **Planta de fluxo**: preferir as tags de seta + DN + declividade direto nos coletores do térreo (1:50), em vez de uma planta separada, quando a prancha está cheia. Conferir trechos com declividade 0% e ramais de pia de cozinha (mínimo DN 50).
- **Caixa de gordura**: se as pias descarregam direto em CI, modelar CG (NBR 8160): até 2 cozinhas = CGS Ø0,40, septo submerso 0,20, retenção 31 L, saída DN 75. Colocar a CG antes de uma CI que recebe outros efluentes.
- **Memorial** (vista de desenho em 1:1, largura ≈ 0,25 m):
  - NBR 7229: V = 1000 + N(C·T + K·Lf);
  - NBR 13969, filtro: Vu = 1,6·N·C·T, leito de no máximo 1,20 m, incluindo o fundo falso;
  - NBR 13969, sumidouro: A = N·C/Ci;
  - NBR 8160: caixa de gordura.
  - Perguntar ao usuário N, padrão (C) e se há ensaio de percolação.
- **Conferir a planta contra o detalhe** (medidas do filtro, "saída para o clorador" quando o sistema é sumidouro, diâmetros de entrada e saída).
- O Rafael prefere **o menor número de pranchas**: se preciso, reduzir 2º pavimento e cobertura para 1:75 e detalhes para 1:25 a 1:35, e conferir os textos por imagem depois de cada mudança de escala.
- Folha nova: o carimbo nasce em outra origem; mova-o para a mesma posição da folha existente antes de diagramar.
- Código acima de ~8 KB por chamada dá "Invalid JSON": dividir em partes. Heredoc do bash quebra com alguns caracteres: grave o .cs com a ferramenta Write.
