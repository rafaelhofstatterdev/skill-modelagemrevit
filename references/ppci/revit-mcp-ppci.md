# Revit via MCP para PPCI: técnicas e armadilhas

Revit 2025 (.NET 8). O código roda dentro de `Execute(Document document, ...)`, **já dentro de uma Transaction**. Ver também `references/comum/revit-mcp-tecnicas.md` e `references/comum/pranchas-diagramacao.md`.

## Execução
- Chamadas > ~2 min dão timeout. **Trabalho pesado vai para um handler de `Idling`** que abre suas próprias transações, grava log em arquivo e termina com a linha `fim`. Depois da chamada que registra o handler, mande uma chamada "ping" (`return "ping";`) para disparar o Idling e espere o log com `until grep -q fim`.
  ```csharp
  var uiapp = new Autodesk.Revit.UI.UIApplication(document.Application);
  EventHandler<Autodesk.Revit.UI.Events.IdlingEventArgs> h = null;
  h = (s, e) => { uiapp.Idling -= h; Document doc = /* por título */;
    using (var t = new Transaction(doc, "x")) { t.Start(); /* ... */ t.Commit(); }
    System.IO.File.WriteAllText(log, sb + "fim\r\n"); };
  uiapp.Idling += h; return "agendado";
  ```
- Supressão de avisos: `t.GetFailureHandlingOptions().SetFailuresPreprocessor((IFailuresPreprocessor)Activator.CreateInstance(tipo "RevitMCPSDK.API.Utils.DeleteWarningSuperUtils"))`.
- Código com mais de ~9 mil caracteres ou com strings Unicode longas trava: **dados em arquivo** (CSV/TXT UTF-8) lidos pelo C#. Textos de notas e memoriais: gerar em Python e ler com `File.ReadAllText(..., Encoding.UTF8)`; separador de parágrafo `\r`.
- Localize o documento pelo título (`d.Title == "Projeto PPCI Ocean Hotel"`); o vínculo arquitetônico via `RevitLinkInstance.GetLinkDocument()`.
- Exceção genérica "target of an invocation" → envolver em try/catch por etapa.

## Leitura da arquitetura (vínculo)
- Ambientes: `room.GetBoundarySegments(Finish)` → tessele cada curva e salve `R;elev;nome;x,y ...` (m).
- Lajes: faces planas com normal −Z de cada `Floor` "Laje": loop 0 = contorno, demais = furos (escada, elevador). Salve `S;z_inferior;id_k;pontos`. Isso define **onde há laje por cima** (cobertura) e os **vazios** (rasgos, prismas) que não aparecem como ambiente.
- Para ver se um ponto tem laje acima no Revit: `ReferenceIntersector(filtro Floors/Roofs, Element, view3D){FindReferencesInRevitLinks=true}.FindNearest(p, +Z)`; crie uma View3D temporária e apague no fim.
- `linkDoc.GetRoomAtPoint(p)` com z = nível + 1 m para saber o ambiente.

## Famílias PPCI (IN 21) em 3D
- Equipamentos como famílias de **modelo sem hospedeiro** ("PPCI - *.rfa" em `MCPRevit\Familias_IN21`), geradas por script a partir de `specs3d.txt`; símbolo IN 21 desenhado com **curvas simbólicas** (`NewSymbolicCurve`) na vista de planta da família; preenchimentos simulados por hachura de linhas a cada 12 mm.
  - Anotação genérica aninhada em família 3D **não mostra preenchimento**; família de modelo não aceita FilledRegion nem máscara.
  - Subcategoria por cor com nome único ("IN21 Vermelho/Azul/Laranja"); nome repetido entre famílias mistura as cores no projeto.
  - Linha < 0,8 mm de papel falha (ShortCurveTolerance): aumente os segmentos pequenos.
- Edição de família: `EditFamily` → alterar → `LoadFamily(doc, IFamilyLoadOptions)` com `RFAToAXMAddon.FamilyLoadOption` via Activator, dentro de Idling.
- `CopyElements` entre documentos abre o diálogo "Duplicar tipos": clicar OK por Win32 (PowerShell EnumWindows/EnumChildWindows + BM_CLICK) em paralelo.
- Luminárias, detectores e avisadores como **Modelo genérico** (aparece acima do plano de corte); faixa de vista das plantas com topo em 2,80 m; detectores com elevação 2,65 m; abrigos com elevação 0,40 m e sinalização de piso 0,15 m (senão a laje do vínculo encobre).
- **Armadilha**: `NewFamilyInstance(ponto, símbolo, nível, NonStructural)` já soma a cota do nível → passe z = 0 e use `INSTANCE_ELEVATION_PARAM` para a altura.
- Encoste no elemento do vínculo com `ReferenceIntersector` (paredes/pilares) e gire para o ambiente.
- Placas NBR 16820 em 3D ("PPCI - Placa Sx/Px/Mx/Ex") com base a 1,80 m; nas plantas as placas continuam como imagem/desenho.

## Tubulações
- Criação: `Pipe.Create(doc, sistemaTipoId, tipoTuboId, nívelId, p1, p2)` + `RBS_PIPE_DIAMETER_PARAM` (mm/304,8) + comentário (`ALL_MODEL_INSTANCE_COMMENTS` = "SPK"/"GAS") para achar e refazer depois. Sem conexões: a rede é refeita inteira (apagar por comentário e recriar a partir do CSV) — ~1.000 tubos levam 1–2 min no Idling.
- Para alterar um trecho com conexões (SHP): apague tubo e cotovelos, ajuste `LocationCurve.Curve` dos vizinhos, crie os novos e `NewElbowFitting(conA, conB)` nos cantos.
- Pipe com `RBS_START_LEVEL_PARAM` dá o nível; filtros de vista por comentário ("Tubos não SPK" oculto) separam as redes por vista.

## Vistas e pranchas
- Plantas por sistema (forro refletido para SPK, planta para gás) duplicadas das plantas base. Tubo embutido no contrapiso fica **escondido pelo piso do vínculo**: oculte a categoria Pisos nessas vistas.
- Vistas 3D (isométricos): ocultar Níveis, Grades, **linhas de centro de tubo e conexão** (senão aparecem linhas cinza de redes ocultas), sprinklers onde não interessam, equipamentos alheios.
- **Anotar em 3D** (textos e tags): a vista precisa estar **travada antes** (`SaveOrientationAndLock`) e numa transação **anterior** — tags criadas na mesma transação que trava a vista somem no commit. `TextNote.Create(doc, vista3D, ponto3D, texto, tipo)` funciona em vista travada.
- Tag de diâmetro: família "M_Pipe Size Tag" (a "Anotacao_Tubo/Diâmetro" do template sai vazia). Formato do tamanho: `Units.SetFormatOptions(SpecTypeId.PipeSize, precisão 1, sem símbolo)`.
- Viewports: `LabelOffset` em pés relativo ao canto inferior esquerdo da caixa; use (3 mm, −8 mm) e `LabelLineLength` ≤ largura da caixa, senão o título sai da margem.
- Linhas novas de detalhe: crie subcategoria de Linhas (`NewSubcategory`) com cor e espessura (ex.: "PPCI - Verde" RGB 0,153,0, peso 3) para destacar propostas ao arquiteto.
- Vista de desenho (detalhes): `ViewDrafting.Create`, escala 25; FilledRegion "Concreto" para cortes; cotas com `NewDimension(view, linha, ReferenceArray de DetailCurve.GeometryCurve.Reference)`.
- Nova prancha: `ViewSheet.Create(doc, carimboId)` + `Viewport.Create` + `ChangeTypeId(tipo de viewport padrão)`. Carimbo "PRANCHA REVIR LÉO" (A0, área útil x ≈ −330…430 mm).

## Exportar e conferir
- `ImageExportOptions{ExportRange=SetOfViews, ZoomType=FitToPage, PixelSize=3000–6000, PNG}`; folhas inteiras em 6000 px. Recortar com `scripts/crop2.ps1` (coordenadas de modelo) ou `scripts/fcrop.ps1` (frações) e **olhar** as imagens.
- Export de vista 3D com crop desligado corta anotações fora da extensão do modelo; confira na folha.
