# Casa Garden — decisões e estado (atualizado 02/12/2026)

Residência unifamiliar, 2 pavimentos. Rua Antônio Ramos Alvim, 115 – Unidade/Lote 84, Cond. Residencial Garden House – Centro – Barra Velha/SC. Requerente: S.A Pride Construtora e Incorporadora Ltda. (CNPJ 46.787.316/0001-76). Arquiteto/RT: Leonardo Vargas de Souza (Leo Souza Arquitetura, CAU A165487-0). ZP4; inscrição 01.03.501.1010; matrícula 47.354 (área de matrícula 570,84 m²; terreno da unidade 329,64 m²); viabilidade nº 001041/2026 (13/08/2026).

## Arquivos
- Modelo: `G:\...\SA PRIDE\CASA GARDEN\Projeto Revit\ARQUITETONICO\Projeto Arquitetonico Casa Gaden.rvt` (projeto criado a partir de um template com muitos ambientes não colocados e vistas sobrando; só os ambientes com área > 0 são da casa).
- Parecer do 1º protocolo: `...\CASA GARDEN\PREFEITURA\1º PROTOCOLO\Pendencia prefeitura.docx`. Documentos do 2º envio: `...\1º PROTOCOLO\PROTOCOLO 02\`.
- Relatório: `...\ARQUITETONICO\Relatorio_Correcoes_Casa_Garden.pdf`. Prints: `...\ARQUITETONICO\Prints correcoes prefeitura\antes|depois` (+ check-list de Barra Velha em PDF). Pacote ao arquiteto: `...\ARQUITETONICO\Envio arquiteto\`.

## Geometria útil (coordenadas internas em m)
Testada na frente em y = 12,14, de x = 86,32 a 100,34 (14,02 m). Passeio de 2,00 m (meio-fio em y = 10,14), calçada com topo 0,00, rua em −0,20, gramado em −0,10 e térreo em 0,00. Rebaixo do meio-fio (acesso de veículos) de x 87,36 a 91,94. Acesso de pedestres em paver de x 93,79 a 95,55. Fachada lateral esquerda em x = 88,86.

## Decisões (1º protocolo → R01, 01/12/2026)
- Banheiros encravados (banheiro do gourmet, BWC01 e banheiro da Suíte 01, renomeado de "Ambiente" para BWC02): maxim-ar J05 80×80, peitoril 1,40, na fachada lateral esquerda.
- Living atende 1/6 com J09 + P32 (art. 163); Sala Íntima atende pela J28 do pé-direito duplo (art. 164). J09 não foi ampliada.
- Piso tátil modelado: direcional de 25 cm no eixo do passeio (y 11,015–11,265), **sem direcional no trecho do acesso de veículos** (o Rafael removeu à mão); alerta de 50 cm em x 86,86–87,36 e 91,94–92,44, com y de 10,55 a 12,14.
- Lixeira modelada em x 95,70–96,90 × y 12,14–12,94; detalhe 1:20.
- Método: concreto armado + alvenaria de vedação sem função estrutural (nota 1 + selo).
- Projeto mantido em **2 pranchas**; a 2/2 tem Locação e Cobertura 1:75, Situação e Localização do Terreno recortadas, quadro de iluminação, tabelas de esquadrias, notas e detalhe da lixeira. Selo R01, 01/12/2026.

## Pendências
- **Pavimentação da rua / aterro** (quadro vermelho na 2/2 com as opções A/B/C, a definir pelo arquiteto). O Street View (out/2025) mostra a rua sem pavimentação, e a portaria exige o lote 50 cm acima da via; hoje o térreo está só 15 cm acima do passeio. Depois da decisão: trocar o quadro pelas declarações, ajustar cotas se for A, e gerar os PDFs finais.
- Nº do processo e data do parecer no relatório ("[a preencher]").
- Documentos (procuração, RG/CNH, contrato social, ART/RRT): com o requerente. Projeto sanitário: corrigido em 02/12/2026 (ver abaixo).
- Elevação frontal: o check-list pede, mas a vista "ELEVAÇÃO FRONTAL" do modelo está vazia e não está nas pranchas (a prefeitura não cobrou).
- Linha em branco nas tabelas de esquadrias (remover manualmente na aba Aparência).
- O .rvt não foi salvo pelo Claude.

## Hidrossanitário (02/12/2026, R01)
- Modelo: `...\CASA GARDEN\Projeto Revit\HIDROSSANITÁRIO\Projeto hidrossanitario Casa Garden.rvt` (link do arquitetônico; template HS com planilhas e tabelas NBR que não estavam nas pranchas; os textos "Dimensionamento" do template trazem "N = 224 pessoas", sobra de outro projeto).
- Decisões do Rafael:
  - N = 8 pessoas em alto padrão (C = 160, Lf = 1); K = 65; T = 1 d;
  - Ci = 90 L/m²·dia (areia, sem ensaio de percolação);
  - 1 CGS Ø0,40 para cozinha + gourmet;
  - reservatório de 1000 L **mantido sem comentar**: o art. 150 do Código pediria cerca de 2.400 L, mas a prefeitura não cobrou;
  - **tudo em 1 prancha**: 2º pavimento e cobertura em 1:75; tanque e filtro em 1:25; sumidouro em 1:35; CG em 1:15.
- Feito:
  - setas de fluxo (tag "Seta, Diâmetro e Declividade") nos coletores do térreo, em vez de planta separada;
  - CG modelada em (98,70; 28,05), com pias religadas em DN50 e saída DN75;
  - filtro redimensionado para 2,00×1,30 e sumidouro para 2,00×2,00;
  - detalhes novos do sumidouro e da CG, memorial, declarações e notas;
  - moldura das NOTAS corrigida;
  - selo R01 (02/12/2026).
- Pendências: nº do processo; confirmar Ci em obra; .rvt hidro não salvo.
