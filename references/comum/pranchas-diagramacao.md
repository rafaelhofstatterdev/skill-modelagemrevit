# Pranchas profissionais: diagramação, títulos, quadros e conferência

Vale para arquitetônico, hidrossanitário e PPCI. A primeira versão do sanitário do Fiji (dez/2026) foi recusada pelo Rafael ("horrível, não parece feita por profissional"). Os motivos foram folhas vazias, textos verticais, cotas diagonais vermelhas, títulos cortados, quadro ilegível e detalhes apertados num canto. Esta referência é o que corrigiu isso.

## Princípios de diagramação

1. **Ocupar a folha.** Uma folha A0 com 60% de branco é reprovada pelo Rafael. Divida a área útil em colunas e linhas e preencha cada célula com uma vista no maior tamanho que caiba. Se sobrar espaço:
   - aumente a escala (1:100 → 1:75, 1:25 → 1:20);
   - acrescente um isométrico ou detalhe;
   - ou redistribua as vistas entre as folhas.
2. **Mudar o número de folhas e de vistas por folha é permitido** quando melhora o conjunto. A ordem lógica é sempre de baixo para cima: térreo/implantação → G1 → lazer → tipo → cobertura → ampliações → detalhes.
3. **Toda planta acompanhada do seu 3D.** O padrão do escritório é planta + isométrico do mesmo pavimento lado a lado ou empilhados.
4. **Alinhamento.** As vistas partem de uma margem comum (ex.: x = −305 mm na A0 do Leo Souza). Os topos ficam alinhados (y = 815). Os títulos ficam todos ~4 mm abaixo da vista, alinhados à esquerda dela.
5. **Coluna fixa à direita.** Legendas, notas gerais, legenda de pontos e selo ficam sempre no mesmo lugar em todas as folhas (no Leo Souza A0, x ≈ 660–830).
6. **Texto sempre horizontal** (ver "Plantas giradas"). Nada de texto girado acompanhando o eixo do prédio.
7. **Nada sobreposto**: texto, tag, cota, título de vista e marca de caixa. Confira por imagem ampliada, não só pela folha inteira.
8. **Cotas de verificação** (afastamentos exigidos, ex. ETE × divisas) ficam no tipo de cota normal, com texto auxiliar (`Below`), nunca como linhas vermelhas soltas.

## Folha A0 do Leo Souza (selo "Viver de Bim A0 2")

- Folha: x −348…841, y −1…840 mm (coordenadas da folha).
- Área livre para vistas: x −320…640, y 10…825.
- Coluna de legendas: x ≈ 660–830. Selo: x ≈ 658–841, y 0–133.
- A data 14/07/2025 está **fixa dentro da família do selo**: só muda editando a família (EditFamily no Idling, procurar o TextNote pelo conteúdo).

## Colocar vista pelo canto superior esquerdo (função testada)

Para plantas (crop ativo), o `GetBoxOutline` inclui margens e o título. Use o **retângulo de recorte projetado na folha**. Para 3D, vistas de desenho e legendas, use o `GetBoxOutline`.

```csharp
double mm = 1/304.8;
void Fix(long viewId, double x, double y){
 var vp = new FilteredElementCollector(document).OfClass(typeof(Viewport)).Cast<Viewport>().First(q=>q.ViewId.Value==viewId);
 var v = document.GetElement(vp.ViewId) as View;
 bool crop = v.CropBoxActive && !(v is View3D) && v.ViewType!=ViewType.Legend && v.ViewType!=ViewType.DraftingView;
 Func<double[]> vis = () => {
  if(crop){ var tr=vp.GetProjectionToSheetTransform(); var c=v.CropBox; double s=1.0/v.Scale;
   var pts=new[]{c.Min,c.Max,new XYZ(c.Min.X,c.Max.Y,0),new XYZ(c.Max.X,c.Min.Y,0)}
     .Select(p=>tr.OfPoint(new XYZ(p.X*s,p.Y*s,0))).ToList();          // pontos LOCAIS do crop ÷ escala
   return new[]{pts.Min(p=>p.X),pts.Max(p=>p.X),pts.Min(p=>p.Y),pts.Max(p=>p.Y)}; }
  var o=vp.GetBoxOutline(); return new[]{o.MinimumPoint.X,o.MaximumPoint.X,o.MinimumPoint.Y,o.MaximumPoint.Y}; };
 var a=vis(); vp.SetBoxCenter(vp.GetBoxCenter()+new XYZ(x*mm-a[0], y*mm-a[3], 0)); document.Regenerate();
 a=vis(); var lo=vp.GetLabelOutline();                                   // título 4 mm abaixo, alinhado à esquerda
 vp.LabelOffset = vp.LabelOffset + new XYZ(a[0]-lo.MinimumPoint.X, (a[2]-4*mm)-lo.MaximumPoint.Y, 0);
 document.Regenerate(); }
```

- `GetProjectionToSheetTransform()` espera coordenadas **locais do crop divididas pela escala**. Pontos do mundo ou sem escala dão valores errados.
- Recolocar vistas em massa é mais confiável assim:
  1. apague todas as viewports (exceto legendas) e as `ScheduleSheetInstance` da folha;
  2. recrie com `Viewport.Create`, troque o tipo e regenere;
  3. aplique `Fix`.
- Viewport não muda de folha: crie na folha nova e apague a antiga.
- `ViewSheet.Create` já numera sozinho. Definir o mesmo `SheetNumber` gera um modal ("número já em uso") e trava o MCP. Só atribua se for diferente.
- Recorte de anotação (`GetCropRegionShapeManager().LeftAnnotationCropOffset` etc.) é em **pés de papel**: use 5 mm, não 5 mm × escala.

## Títulos de vista

- **Tipo de viewport com título:** "PLANTA" (família M_View Title, sublinhado + escala), usado para plantas, cortes, detalhes e 3D com escala.
- **Isométricos e vistas sem escala:** use o tipo do título com label que mostra só a descrição, ou o título "ISOMÉTRICO + descrição". Preencha `VIEW_DESCRIPTION` com um nome bonito, por exemplo:
  - "Geral - Esgoto, Ventilação e Pluvial";
  - "Núcleo Sanitário A";
  - "Perspectiva em Corte - Caixa de Gordura Especial".
- **Vistas de desenho em escala 1:1** (notas, fluxograma, quadros desenhados): o título padrão mostra "1:1" e cai sobre o conteúdo. Use o viewport **"SEM TÍTULO"** e crie um `TextNote` de título em tipo próprio (Arial negrito sublinhado 5 mm, fundo opaco) 4 mm abaixo da vista.
- O nome do título vem de `VIEW_DESCRIPTION` (Title on Sheet). Nunca deixe "Copiar 1", "ISO 05 - …" ou o nome técnico da vista aparecer na folha.

## Tipos de texto (padrão Silitá / Leo Souza)

| Tipo | Uso |
|---|---|
| Type Machine 2,5 mm Preto | corpo de notas e quadros |
| Type Machine 2,5 mm Preto Negrito | cabeçalhos e declarações |
| Type Machine 3 mm / 4 mm Negrito | títulos de bloco e de quadro |
| Type Machine 2,5 mm Vermelho | períodos de manutenção e alertas |
| Type 2,5 mm Preto OPACO (fundo opaco) | marcas de caixa sobre a planta (CI-01 / 60x60 cm) |

`TextNoteOptions.Rotation` é relativo à vista: use **0** para ficar horizontal na folha. Se usar `atan2` do eixo do prédio, o texto sai girado ~75°.

## Plantas giradas (prédio fora do eixo)

- Eixos do Fiji: A = (0,9734; −0,2292), B = (0,2292; 0,9734). Na planta, `RightDirection` = B.
- Desrotacione a vista (crop girado com o prédio) para os textos ficarem horizontais.
- Textos antigos girados: gire de volta com `ElementTransformUtils.RotateElement` em torno do próprio ponto.

## Marcas de caixas e etiquetas sem sobreposição

- Defina `ALL_MODEL_MARK` (CI-01…, CA-01…, CGE-01) e `ALL_MODEL_INSTANCE_COMMENTS` (função) em cada caixa. O quadro de caixas lê esses campos.
- Para a etiqueta, crie um `TextNote` "CI-01\r60x60 cm" em tipo opaco. Teste ~16 posições em volta da caixa e dê nota a cada uma:
  - −10 por cruzar tubo;
  - −20 por cruzar outra etiqueta, tag ou caixa;
  - −1 por metro de distância.
  
  Fique com a melhor. Depois confira por imagem ampliada.
- Tag de tubo que cai sobre a etiqueta: apague a tag (as outras já informam o diâmetro) ou mova a etiqueta.

## Quadros (ViewSchedule)

```csharp
s.BodyTextTypeId = tipoTypeMachine25; s.HeaderTextTypeId = tipoNegrito25; s.TitleTextTypeId = tipo3mmNegrito;
var f = s.Definition.GetField(i); f.GridColumnWidth = 22*mm; f.HorizontalAlignment = ScheduleHorizontalAlignment.Center;
f.ColumnHeading = "PROFUNDIDADE (cm)";
```

- Larguras do quadro de caixas: CAIXA 22, TIPO 32, FUNÇÃO 78 (esquerda), PROFUNDIDADE 30 mm.
- A linha em branco antes dos dados não é acessível pela API.
- Coloque a `ScheduleSheetInstance` pelo bbox na folha (`get_BoundingBox(folha)`) e ajuste `Point`.

## Isométricos e 3D detalhados

- **Criação.** Use `View3D.CreateIsometric`, aplique o modelo de vista 3D da disciplina (filtros de cor por sistema) e ative a caixa de corte com `Transform` nos eixos do prédio (BasisX = A, BasisY = B).
- **Escopo.** Faça um 3D por pavimento ou núcleo e um geral. Limite cada caixa de corte à rede (z do pavimento, ±0,15 m em planta).
- **Recorte.** Recorte a vista 3D na caixa de corte: transforme os 8 cantos da caixa para o sistema do `CropBox` (`crop.Transform.Inverse`), pegue min/max + 0,15 m, `CropBoxActive = true`, `CropBoxVisible = false`. Sem isso o viewport fica enorme e vazio. Se o recorte cortar a rede, desligue `CropBoxActive`.
- **Vínculo de arquitetura.** Fica em meio-tom com 55% de transparência nos 3D de detalhe. No geral, fica oculto (com topografia e linhas também ocultas).
- **Câmeras e caixas de corte.** Oculte a categoria nas plantas e nos modelos de vista.
- **Perspectiva em corte de caixa/equipamento** (CGE, lixeira):
  - caixa de corte cortando o elemento no meio (A ±0,62 m; B do centro −0,75 até o centro; z −1,30…+0,30);
  - câmera de frente para o corte;
  - escala 1:10–1:20, linhas ocultas.
- **Escalas usadas:**
  - geral 1:75–1:100;
  - pavimento 1:75;
  - núcleo sanitário 1:25 (3D) e 1:20 (planta ampliada);
  - detalhes 1:10–1:20.

## Vistas de desenho (notas, fluxograma)

- Escala 1:1 (medida = papel). Distribua o conteúdo em colunas de ~130 mm.
- **Fluxograma.** Caixas de linhas de detalhe, setas coloridas por sistema com ponta em região preenchida "Solid Black" (triângulo) e uma linha por sistema (esgoto / gordura / pluvial). A ETE fica num quadro destacado.
- **Notas.** Títulos em negrito, declarações exigidas com o texto exato do parecer, manutenção em vermelho.

## Conferência por imagem (obrigatória)

1. Exporte todas as folhas (chamada separada das edições):
   ```csharp
   var op=new ImageExportOptions{ExportRange=ExportRange.SetOfViews,FilePath=dir+@"\z",HLRandWFViewsFileType=ImageFileType.PNG,ZoomType=ZoomFitType.FitToPage,PixelSize=3200};
   op.SetViewsAndSheets(ids); document.ExportImage(op);
   ```
   Apague as exportações antigas antes (`z - *`): o Revit acrescenta o nome da folha ao arquivo.
2. Gere miniaturas com PIL (1600 px) e um mosaico de todas as folhas para ver o equilíbrio.
3. Recorte em resolução total os pontos críticos: títulos, quadros, etiquetas e detalhes pequenos.
4. Procure:
   - título cortado ou longe da vista;
   - vista saindo da margem;
   - texto sobre linha ou tubo;
   - quadro ilegível;
   - espaço vazio grande;
   - "1:1" em vista de desenho;
   - nomes técnicos de vista na folha.
5. Repita até não haver problema. Diga ao usuário o que não foi verificado.
