# Técnicas Revit via MCP (`send_code_to_revit`)

Revit 2025 (.NET 8). O código vai para dentro de um método `Execute(Document document, object[] parameters)` e **já roda dentro de uma Transaction aberta** em `document`. Retorne uma string.

## Comportamento do executor

- **Não abra `Transaction` em `document`** (dá "Starting a new transaction is not permitted"). Para outro documento aberto (ex.: cópia do original), `new Transaction(outroDoc, ...)` às vezes funciona. Teste antes com `outroDoc.IsModifiable`: em 17/12/2026 os dois projetos abertos (Silitá ativo, Piçarras não) já estavam com transação aberta (`IsModifiable = True`). Nesse caso edite direto, sem `Transaction`.
- `document` é o **documento ativo**. Se o usuário abrir uma família ou outro projeto, `document` muda. Para segurança, localize o projeto pelo título:
  `foreach (Document d in document.Application.Documents) if (d.Title == "Projeto Arquitetonico Ocean") D = d;`
- **Timeout** (~2 min): chamadas longas podem "dar timeout" e **mesmo assim terminar e confirmar**. Antes de repetir, consulte se os elementos já existem (ex.: por comentário em `ALL_MODEL_INSTANCE_COMMENTS`). Divida trabalho pesado por vista/pavimento.
- Exceção genérica "Exception has been thrown by the target of an invocation" esconde o erro real → envolva em `try/catch` e retorne `stage + e.Message`.
- Compile errors: tipos de `Autodesk.Revit.DB.Architecture` precisam do nome completo (`Autodesk.Revit.DB.Architecture.Room`, `.Railing`, `.Stairs`, `.StairsRun`, `.RoomTag`). `RampType` não existe — use `OfCategory(BuiltInCategory.OST_Ramps)`.
- Arrays numéricos: `new double[]{...}` explícito (senão vira `int[]`).
- Marcar elementos criados com comentário (`ALL_MODEL_INSTANCE_COMMENTS`) para achá-los depois.

## Operações que exigem sair da transação (ex.: StairsEditScope)

Agende para o próximo Idling e grave o resultado em arquivo de log:

```csharp
var fpType = AppDomain.CurrentDomain.GetAssemblies()
  .Select(a=>a.GetType("RevitMCPSDK.API.Utils.DeleteWarningSuperUtils")).First(t=>t!=null); // IFailuresPreprocessor pronto
var uiapp = new Autodesk.Revit.UI.UIApplication(document.Application);
EventHandler<Autodesk.Revit.UI.Events.IdlingEventArgs> h = null;
h = (s, e) => {
  uiapp.Idling -= h;
  Document doc = /* localizar por título */;
  using (var es = new StairsEditScope(doc, "Escada")) {
    es.Start(stairsId);
    using (var t = new Transaction(doc, "x")) { t.Start(); /* editar */ t.Commit(); }
    es.Commit((IFailuresPreprocessor)Activator.CreateInstance(fpType)); // null não é aceito
  }
  System.IO.File.AppendAllText(log, "...fim\r\n");
};
uiapp.Idling += h;
```
Depois, leia o log (Bash com loop `until grep -q fim`).

### Escadas por componente (lições)
- `StairsRun.BaseElevation/TopElevation` e parâmetros relativos **não movem** o 2º lance de forma confiável. Solução que funcionou: **apagar o 2º lance e o patamar**, recriar com `StairsRun.CreateStraightRun(doc, stairsId, Line(z = elevação ABSOLUTA de início do lance), Center)`, ajustar `ActualRunWidth` e criar `StairsLanding.CreateAutomaticLanding(doc, run1, run2)`.
- 1º lance: `SetLocationPathForStraightRun(run, Line com z = base da escada)` e `TopElevation`.
- Comprimento do caminho = (nº espelhos − 1) × piso. Ajustar `StairsType.MinTreadDepth` antes se reduzir o piso.
- Guarda-corpos hospedados acompanham; confira a contagem depois.
- Verifique avisos: "extremidade superior da escada…" e "componentes não conectados" devem zerar.

### Escada desenhada por croqui (Sketched run) — mudar largura dos lances (Fiji, 09/12/2026)
- `SketchEditScope` **não edita** croqui de escada ("Sketch does not support editing"). Um único lance em U com poço central falha ("o caminho precisa passar por todas as linhas de espelho").
- O que funcionou: no Idling, `StairsEditScope` + `StairsRun.CreateSketchedRun` duas vezes (lance A com 8 espelhos na base; lance B com 9 espelhos começando em `landEl = 8·espelho`) + `StairsLanding.CreateSketchedLanding(doc, stairsId, CurveLoop, landEl)` + apagar o lance antigo. Use `es.Start(st.Id)`. Coloque o `IFailuresPreprocessor` (que resolve os erros de referência de cota inválida) **na transação interna**, não só no `es.Commit`; senão aparece um modal e o MCP trava.
- Guarda-corpos e cotas que referenciavam o lance antigo se perdem: refaça as cotas.
- **Guarda-corpo que acompanha a inclinação:** `Railing.Create(doc, CurveLoop, tipo, nívelBase)` com o caminho na cota do nível e depois `railing.HostId = stairs.Id`. Faça **um guarda-corpo por lance**: um caminho único que passa de um lance para o outro pelo patamar sai torto no 2º lance. Não ponha o caminho exatamente sobre a borda do croqui do lance: no lance B, sobre a linha de contorno (s = +0,050) o Revit calculou alturas erradas (guarda-corpo quase plano e 1,1 m alto demais). Com 1 mm para dentro (s = +0,051) ficou correto. Confira medindo o Z máximo da geometria (railing + TopRail) em várias estações do lance e numa vista 3D ortogonal com caixa de corte girada (`BoundingBoxXYZ.Transform` com eixos do lance) mostrando só um lado.

### Cotas que referenciam escadas (lições do Fiji)
- As linhas de croqui ficam tortas uns 0,04°, e referências tiradas de linhas/sólidos da escada dão valor −30 ou "não paralelas". Crie **linhas de detalhe exatamente paralelas** (ao longo do eixo do lance ou perpendiculares a ele) sobre as linhas da escada e cote nelas (`dl.GeometryCurve.Reference`, ou `GetEndPointReference(i)` quando a linha é paralela à cota).
- Copie as linhas da geometria (`Line.CreateBound`) **antes** de alterar o documento (senão dá "managed exception").
- Transação com `fo.SetForcedModalHandling(false)` + preprocessor que retorna `ProceedWithRollBack` em erro: falha vira rollback silencioso, sem modal.
- Reconstruir uma cadeia degradada: alinhe as posições atuais com os valores originais (tolerância 1,5 cm), reaproveite só refs estáveis (Wall com face paralela, DetailCurve) pela posição geométrica, substitua o resto por linhas de detalhe e compare segmento a segmento antes de apagar a cota antiga. Refs reaproveitadas de FamilyInstance, Floor ou Stairs costumam cair.
- A cota nova perde as posições de texto ajustadas: confira por imagem e mova `Segments[i].TextPosition` ao longo da linha quando o texto cair sobre um rótulo.

## Editar famílias carregadas (fórmulas, parâmetros) pelo MCP

- `doc.EditFamily(fam)` falha dentro da transação do executor ("document is currently modifiable") → rodar no **Idling** (padrão acima), editar com `new Transaction(fd, ...)`, depois `fd.LoadFamily(doc, opts)` e `fd.Close(false)`.
- `fd.LoadFamily(doc)` **sem opções falha** ("Family loading failed") para família já existente. É preciso `IFamilyLoadOptions`; o executor aceita **injetar classe** fechando o método:
  ```csharp
  /* código */ return "ok";
  }
  }
  public class HsOpts : IFamilyLoadOptions {
    public bool OnFamilyFound(bool inUse, out bool o) { o = true; return true; }
    public bool OnSharedFamilyFound(Family f, bool inUse, out FamilySource s, out bool o) { s = FamilySource.Family; o = true; return true; }
  }
  public class HsDummyX {
  public static void Dummy() {
  ```
- Use `overwriteParameterValues = true`; com `false` os valores de tipo do projeto prevalecem e a mudança "some". `doc.LoadFamily(path, opts, out f)` retorna `false` se o arquivo for idêntico ao carregado.
- **Limite de tamanho**: códigos de ~8 KB+ dão timeout **sem executar nada** → uma família por chamada (~5 KB).
- Números em fórmulas: `ToString(CultureInfo.InvariantCulture)` (pt-BR gera vírgula). Use `not(x < 4)` em vez de `>=`, e sempre `[nome]` entre colchetes.
- Parâmetros para tabelas multi-família precisam ser **compartilhados**: arquivo `C:\Users\Rafael\Documents\Codigos\MCPRevit\HS_Parametros_Compartilhados.txt`, grupo `HS_Dimensionamento` (troque `app.SharedParametersFilename` e restaure ao final).
- Campos calculados de tabela **não são criáveis pela API** → coloque o cálculo em fórmulas da família e a tabela só exibe; filtre por `ScheduleFilterType.HasParameter`.
- Yes/No novo nasce "Sim" → defina o valor padrão explicitamente.

## Compilar DLL dentro do Revit (sem SDK .NET) — usado no HS Motor
- O add-in MCP carrega **Roslyn 4.8** (`Microsoft.CodeAnalysis.CSharp`). Compile arquivos `.cs` do disco com `CSharpCompilation.Create(nome, trees, refs, new CSharpCompilationOptions(OutputKind.DynamicallyLinkedLibrary))`, referências = `AppDomain.CurrentDomain.GetAssemblies()` (deduplicar por nome, ignorar dinâmicos) e `comp.Emit(FileStream)` (`Emit(string)` não existe aqui). Depois `Assembly.LoadFrom` + reflexão.
- Assemblies não descarregam: em desenvolvimento use nome único por build (`HsMotor_devHHmmss`).
- Projeto: `C:\Users\Rafael\Documents\Codigos\MCPRevit\HS_Motor` (motor hidrossanitário + Dynamo Player). Ver `LEIA-ME.md` lá.
- `MechanicalFitting` está em `Autodesk.Revit.DB.Mechanical`. Conectores de conexões têm `PipeSystemType.Fitting`; de pontos genéricos, `UndefinedSystemType` → classifique pelo tubo ligado.
- O Revit divide redes conectadas em vários `PipingSystem`: para cálculo, percorra a **rede física** pelos conectores, não por sistema.
- **Janela de aviso trava o MCP** (timeout até o usuário fechar). Para criar/apagar muitos elementos, rode no Idling com `Transaction` própria + `IFailuresPreprocessor` que apaga avisos (`fa.DeleteWarning`).
- Ao apagar redes de teste, o Revit deixa buchas/luvas/anéis auto-inseridos sem marca → apague conexões com Id acima do primeiro Id do teste.
- `FormatOptions` de campo Número em tabela: use `UnitTypeId.Fixed` (com `General` a precisão é rejeitada).

## Ler PDFs e DWGs de referência

- PDF: `ImageType.Create(doc, new ImageTypeOptions(path, false, ImageTypeSource.Import){PageNumber=n, Resolution=150..300})` + `ImageInstance.Create(doc, vistaDesenho, it.Id, new ImagePlacementOptions(XYZ.Zero, BoxPlacement.BottomLeft))`. Recorte com `CropBox` e exporte PNG.
- DWG: `doc.Import(path, new DWGImportOptions{ThisViewOnly=true, Placement=Origin, ColorMode=BlackAndWhite}, vistaDesenho, out id)`.
- Use vistas de desenho nomeadas "TMP - ... (apagar)" e **apague** vistas, ImageTypes e CADLinkTypes temporários ao final.
- pdftoppm não existe na máquina; Python com **PIL e PyMuPDF (fitz)** está disponível (dez/2026): use PIL para recortar/miniaturizar PNG e fitz para PDF→PNG. PowerShell + `System.Drawing` continua como alternativa.

## Exportar imagens para conferência

```csharp
var opt = new ImageExportOptions{ ExportRange=ExportRange.SetOfViews, FilePath=caminho, ZoomType=ZoomFitType.FitToPage,
  PixelSize=3000..6000, HLRandWFViewsFileType=ImageFileType.PNG, ShadowViewsFileType=ImageFileType.PNG, ImageResolution=ImageResolution.DPI_300 };
opt.SetViewsAndSheets(new List<ElementId>{ view.Id }); doc.ExportImage(opt);
```
Para 3D: `View3D.CreateIsometric` + `SetOrientation(new ViewOrientation3D(eye, up, forward))`, ocultar asfalto/calçada; apagar depois.

## Pisos a partir de ambientes

- `room.GetBoundarySegments(new SpatialElementBoundaryOptions{SpatialElementBoundaryLocation=Finish})` às vezes gera loop "aberto" por microdiferenças → **reconstrua o polígono** com os pontos iniciais de cada segmento (removendo pontos duplicados) e feche com `Line.CreateBound`.
- Recorte (cozinha × resto) com `GeometryCreationUtilities.CreateExtrusionGeometry` + `BooleanOperationsUtils` (Intersect/Difference) e pegue as arestas da face inferior.
- Ambientes pequenos (sacadas) exigem `NewRoomBoundaryLines` para fechar.

## Cotas

- Referências de parede por raio: `new ReferenceIntersector(new ElementClassFilter(typeof(Wall)), FindReferenceTarget.Face, view3D)` com `FindNearest`/`Find` a partir do centro do ambiente (cotas internas) ou varrendo o contorno (cadeias externas). Descartar cota interna cuja soma de distâncias passe da caixa do ambiente.
- Cadeias externas: incluir as faces extremas da laje (`Options{ComputeReferences=true}`) quando não houver paredes no lado.
- Cortes/fachadas: `level.GetPlaneReference()` de todos os níveis para a cadeia vertical.
- "COTA INTERNA PRETA" é **ordenada**: 2 segmentos (0,00 e valor); `Dimension.Origin`/`TextPosition` lançam exceção em multi-segmento — use `Segments[i].Origin`. O texto fica junto à extremidade final.

## Rótulos, níveis e tags

- `RoomTag`: `ChangeTypeId(id do "ESCALA 1 - 100 / Nome + Área")`, `HasLeader=false`, mover com `ElementTransformUtils.MoveElement` (atribuir `TagHeadPosition` fora do ambiente falha sem chamada).
- Nível em planta: raio vertical (`ReferenceIntersector` de `Floor`) num ponto abaixo do rótulo → `doc.Create.NewSpotElevation(view, ref, p, p, p, p, false)` e `ChangeTypeId("Nível em PLANTA")`.
- Tags: `IndependentTag.Create(doc, tipoId, viewId, new Reference(instancia), false, TagOrientation.Horizontal, ponto)`.
- **Tag que gira com o componente** (parâmetro de família "Rotacionar com componente = Sim"): num tubo oblíquo em planta, ela fica inclinada mesmo com `TagOrientation.Horizontal` ou `AnyModelDirection`. `EditFamily` não roda dentro da transação do executor. Saída: etiquetar um trecho vertical da mesma coluna, ajustando a faixa da vista se o trecho estiver fora dela (o Revit não mostra tag de elemento invisível).
- **Mover tag por pixels da imagem exportada:** `k = 1189/6000 × escala / 304,8` pés por pixel (A0 exportado com 6000 px). Depois `TagHeadPosition += RightDirection·dx·k − UpDirection·dy·k`.
- **Leader de TextNote:** o ponto de saída (`Anchor`) depende do texto e nem sempre fica na lateral escolhida (já saiu do meio do topo). Leia `GetLeaders()[0].Anchor` depois de criar. Use `Elbow` para contornar caixas e, se precisar, mova o texto para o anchor ficar em área livre.
- **Corte via `ViewSection.CreateSection`:** o Revit inverte a caixa. Para o observador em +X olhando −X, com plano de corte em x0, use `BasisZ = (−1,0,0)`, `BasisX = (0,−1,0)`, `BasisY = Z`, origem em x0 e `Min.Z = 0`, `Max.Z = profundidade`. Confira `ViewDirection` e `CropBox.Transform.Origin` logo depois. O corte nasce com escala 1:100: ajuste `Scale` (o modelo de vista não controla). **Confira em qual ambiente o plano cai**: o corte AA da lixeira do Fiji estava na central de gás.
- **Mover um corte existente:** `MoveElement` na `ViewSection` não faz nada. Mova o elemento marcador (`OST_Viewers` com o mesmo `Name`). As linhas de detalhe da vista acompanham; textos e cotas ficam no lugar projetado e precisam ser deslocados se as paredes mudaram de posição no novo plano.
- **Cota perpendicular a divisa inclinada:** faça duas linhas de detalhe paralelas à divisa, uma sobre ela e outra pelo canto mais próximo do equipamento. Crie a cota com a linha na direção normal e coloque o valor em área livre com `TextPosition`. `MoveElement` na cota desloca a linha de cota mantendo as referências.

## Resolver sobreposições (algoritmo usado)

1. Coletar anotações da vista (`OwnerViewId == view.Id`): textos, rótulos, níveis (spots criados), tags, cotas.
2. Caixas 2D: `get_BoundingBox(view)` para textos/rótulos/spots/tags; para cotas, caixa estimada do texto a partir de `Segment.Origin`, altura do texto × escala (ordenada: caixa ancorada na extremidade).
3. Fixos: cotas externas e textos longos/gerais. Móveis, em ordem: cotas internas (deslocar perpendicular à linha), textos, rótulos (grade de deslocamentos de 0,1 a 2,6 m), níveis, tags (posições ao redor da esquadria: frente/trás × lado).
4. Restrições: rótulo, nível e cota interna devem continuar dentro do próprio ambiente; texto de guarda-corpo fica fora da edificação.
5. Várias passadas, limite de tempo por chamada (~60–80 s), processar uma vista por chamada.
6. Conferir por imagem (recortes em quadrantes). Ambientes minúsculos (lavabo < 2 m², sacadas) podem não comportar nível → reportar.

## Proteger folhas legais

- Para cada vista "OL -": `HideElements` de todo elemento de modelo novo (IDs maiores que o último ID do original) — exceto o que deve aparecer.
- Paredes/portas apagadas do modelo: redesenhar com `FilledRegion` (preto) + linhas de detalhe nas plantas OL; nos cortes/fachadas, retângulos projetados no plano da vista.
- Anotações perdidas: abrir uma **cópia** do .rvt original (`Application.OpenDocumentFile`) e copiar com `ElementTransformUtils.CopyElements(vistaOrigem, ids, vistaDestino, null, new CopyPasteOptions())`; cotas recriadas via `Reference.ConvertToStableRepresentation/ParseFromStableRepresentation`.
- Níveis aparecem nos cortes/fachadas/perspectiva legais se não ocultados → ocultar.

## Outras armadilhas

- Nome de nível deve ser único **também em relação a vistas** com o mesmo nome.
- Paredes sobrepostas: duplicadas colineares → apagar a contida; parede fina dentro de grossa hospedando porta → substituir a grossa por complemento no lado livre, abrindo os vãos das portas; sobreposição lateral pequena → criar tipo com a espessura real do vão. `JoinGeometry` não remove o aviso.
- Ao copiar instâncias por região, verifique duplicatas (`Há instâncias idênticas no mesmo local`).

## Lições da Casa Garden (02/12/2026)

### Quando a ferramenta `send_code_to_revit` não aparece na sessão
O add-in escuta em **TCP localhost:8080** (processo Revit.exe). Dá para chamar direto com um cliente Python: enviar JSON `{"jsonrpc":"2.0","method":"send_code_to_revit","params":{"code":..., "parameters":[]},"id":"..."}` e ler até o JSON fechar. A resposta vem em `result.result` (string) ou em `result.errorMessage` (erros de compilação aparecem aí; se o script só imprimir `result`, um erro de compilação aparece como `null`). Escreva o C# em arquivo (`cs/*.cs`) e passe o caminho. Use `/` nos caminhos dentro do C# (evita escapes). Saída em UTF-8: `sys.stdout.reconfigure(encoding="utf-8")`.

### Idling
- `Idling` só dispara quando o Revit recebe outra chamada ou interação: mande um "ping" (`return "ping";`) depois de agendar.
- **Folha ativa não pode ser apagada** ("ElementId cannot be deleted"). `uidoc.ActiveView = …` falha no Idling ("temporarily disabled"). O que funcionou: no Idling, `RequestViewChange(outra)` (best effort) + `UIView.Close()` da vista ativa + `Transaction` com `doc.Delete`.
- Família da folha (selo): `EditFamily` no Idling, editar `TextNote` **localizando por conteúdo** (os Ids mudam depois de cada `LoadFamily`), `fd.LoadFamily(doc, new HsOpts())`, `fd.Close(false)`.

### Pisos e tipos
- `CompoundStructure.CreateSingleLayerCompoundStructure` dá erro "wrong EndCap condition" para piso. O que funciona: `cs = tipoExistente.GetCompoundStructure(); cs.SetLayers(new List<CompoundStructureLayer>{ new CompoundStructureLayer(esp, MaterialFunctionAssignment.Structure, mat) }); cs.StructuralMaterialIndex = 0; tipo.SetCompoundStructure(cs);`.
- Piso fino sobre outro piso sem aviso de sobreposição: base encostada no topo do piso existente (ex.: topo +0,01 e espessura 0,01 sobre calçada com topo 0,00).
- Padrão de modelo novo: `new FillPattern(nome, FillPatternTarget.Model, FillPatternHostOrientation.ToHost)` + `FillGrid` (pontos = segmentos curtos; barras = linhas com tracejado e juntas a 90°). Material: duplicar um existente, depois `Color`, `SurfaceForegroundPatternId`, `UseRenderAppearanceForShading=false`.
- Vista com estilo **realista** não mostra padrão de desenho de região preenchida: use fundo sólido colorido, ou modele.

### Janelas e etiquetas
- Conferir dimensões reais do tipo: o tipo "Janela maxim-ar - 80X80 cm" estava com 0,60×0,60 (corrigir `Largura`/`Altura` do tipo).
- `NewFamilyInstance(ponto, simbolo, parede, nivel, NonStructural)` na fachada: confira `FacingOrientation` e use `flipFacing()` para ficar como as vizinhas. Etiqueta: `IndependentTag.Create` com o mesmo tipo e a mesma posição relativa das etiquetas existentes.

### Anotações e sobreposições
- **Nunca mover cota de nível (SpotDimension) para resolver sobreposição**: ela mede o novo ponto e o valor muda (6,38 → 6,37). Mova os textos em volta dela.
- Cota em cadeia: mover só o texto do segmento com `dim.Segments[i].TextPosition`. Em cota de segmento único, `dim.TextPosition`.
- Mudar a escala de uma vista (1:50 → 1:75) aumenta as anotações no modelo: refaça a checagem de sobreposição dessa vista.
- `TextNote.Create(..., width, ...)` em vista de desenho: a largura é limitada pela escala. Em 1:20 use `largura_papel/20` (senão dá "width is not valid").
- Tabela em vista de desenho em escala 1:1 (medidas = papel) facilita o desenho. Use chamadas "(1)", "(2)": os sobrescritos ¹²³ saem errados em algumas fontes.
- `ViewSchedule`: `BodyTextTypeId`/`HeaderTextTypeId`/`TitleTextTypeId` e `GridColumnWidth` funcionam. A "linha em branco antes dos dados" **não é acessível pela API** (só pela aba Aparência).
- Cota com decimais indesejados ("120,00"): duplicar o tipo de cota e usar `SetUnitsFormatOptions(new FormatOptions(UnitTypeId.Centimeters){UseDefault=false, Accuracy=1})`.

### Pranchas
- `Viewport.get_BoundingBox(folha)` inclui a linha do título: ajuste `vp.LabelLineLength` (≈ largura do `GetBoxOutline()`) e `vp.LabelOffset` antes de diagramar. Diagramar por colunas com uma função "top-left" (mover pelo bbox).
- Viewport e `ScheduleSheetInstance` não mudam de folha: crie de novo na folha nova antes de apagar a antiga.
- Imagens exportadas de vista não cobrem exatamente o `CropBox` quando o recorte de anotação está desligado. Para os prints do relatório, recorte pela **folha** (coordenadas da folha → fração da imagem) ou calibre visualmente.
