# Normas CBMSC: referência rápida (conferir sempre no texto da IN)

Textos completos: `C:\Users\Rafael\Documents\Codigos\MCPRevit\InstrucoesBombeirosSC\_texto\IN x.pdf.txt` (índice `INDICE_INs.md`). Use `grep -n` no .txt e leia o artigo inteiro antes de aplicar. Os números abaixo foram usados e conferidos no PPCI do Ocean (nov/2026).

## Enquadramento: IN 1 Parte 2, IN 3, IN 9
- **Altura** (IN 1 P2 art. 8º): piso do pavimento de descarga até o piso do último pavimento habitável; casa de máquinas e reservatório não contam. Se a altura ficar perto de um limite (30, 40, 60, 75 m), avise: qualquer contrapiso a mais muda o enquadramento.
- **Ocupação**: hotel com cozinha própria nas unidades (apart-hotel, flat) = **B-2**; hotel sem cozinha = B-1. Residencial multifamiliar = A-2. Comércio C-1, garagem G-1, salão de festas/lazer subsidiário F-6.
- **Ocupação mista** (IN 1 P2 art. 11 III): a área menor pode ser enquadrada à parte se compartimentada (paredes e laje TRRF 120, sem comunicação, acesso exclusivo pela rua).
- **Tabela 4** (B, H > 30 m): extintores, SHP, SDAI com detecção em todos os ambientes (exceto banheiros), iluminação e sinalização, saídas, **chuveiros automáticos**, compartimentação horizontal e vertical, CMAR, **brigada (IN 28)** e **plano de emergência (IN 31)**, segurança estrutural; acima de 60 m há outras exigências.
- **Carga de incêndio** (IN 3): B-1/B-2 = 500 MJ/m²; A-2 = 300 MJ/m².
- **População** (IN 9 tab. 7): B = 2 pessoas por dormitório; C-1 1 pessoa / 7 m²; garagem 1 / 40 vagas. Lotação de lazer limitada por cálculo reverso (art. 21 §5º): 2 UP × 45 = 90 pessoas com escada de 1,25 m.

## Saídas de emergência: IN 9
- **Tab. 6**: B com 30 < H ≤ 75 m → **2 EEV ou 1 EPF** (nota 3).
- **Tab. 8**: distâncias máximas (ex.: B, pavimento elevado, saída única, sem chuveiros e sem detecção = 30 m; descarga 40 m; garagens 45/50 m). Medir a partir da porta da unidade mais distante (art. 31 §2º), pelo traçado real através das portas.
- **EEV** (arts. 55–56): DEA e DEF com área ≥ 0,105 m² × nº de pavimentos (ex.: 15 pav = 1,575 m²), largura ≥ 0,80 m, TRRF 120, ligados à antecâmara; topo do DEF ≥ 1 m acima de qualquer elemento da cobertura.
- **EPF** (arts. 92–105; NBR 14880): pressurização em 2 estágios (15 Pa normal / 50 Pa emergência), antecâmara 45 Pa, diferencial máx. 60 Pa, força de abertura ≤ 100 N, 1,0 m/s nas portas abertas.
  - art. 94: escada, antecâmara e casa de máquinas TRRF 180; VI: área de resgate PcD 0,80 × 1,20 m fora da circulação.
  - **art. 96: tomada de ar no nível do solo** (≤ 20 cm), fora da projeção, ≥ 5 m de outras aberturas; **proibido captar na cobertura**.
  - art. 98: grelhas de insuflação no térreo, a cada 2 pavimentos e no último.
  - art. 99: 2 dampers de alívio em faces distintas.
  - art. 102: fonte de energia de emergência (gerador), testes; autonomia 3 h.
  - art. 103: integração com o SDAI.
  - Dutos de tomada e insuflação TRRF 90, v ≤ 8 e 10 m/s; 2 motoventiladores (principal + reserva) com inversor "fire mode".
- **Hall dos elevadores no térreo** separado da garagem com PCF (art. 134 §1º).

## Chuveiros automáticos: IN 15 + NBR 10897
- Método hidráulico. Hotel e áreas comuns = **risco leve**: 4,1 mm/min, área de operação 139 m², 30 min; garagens = **OH1**: 6,1 mm/min, 139 m².
- Bico K = 80 (Ø15 mm), 68 °C, pressão mínima 0,5 bar; espaçamento máx. 4,6 m; área por bico ≤ 20,9 m² (RL) e 12,1 m² (OH1). Banheiros ≤ 5,1 m² dispensados.
- Hazen-Williams C = 120: J [bar/m] = 6,05×10^5 · Q^1,85 / (C^1,85 · d^4,87), Q em L/min, d em mm; +25% para conexões.
- **RTI única** somada à do SHP (art. 11–12), tomadas independentes; 2 bombas (principal + reserva, art. 15) e fonte reserva de energia (art. 16); válvula de controle seccional, chave de fluxo e dreno de teste por pavimento; tubulação aparente em vermelho.

## Hidrantes / mangotinhos: IN 7
- Tipo II (mangotinho) Ø25 mm, mangueira semirrígida 30 m, esguicho regulável, válvula de abertura rápida; 80 L/min no mais desfavorável; 4 em uso simultâneo; válvula globo angular 45° Ø40 com storz. Não misturar hidrante e mangotinho (Silitá foi indeferido por isso).
- RTI pela tab. 4 (ex.: 15 m³). Bomba de reforço (by-pass): compartimento próprio (art. 99: pé-direito ≥ 1,50 m, porta ≥ 0,80 m), afogada (art. 94), registro + retenção (art. 96), placa (art. 100), circuito independente "BOMBA DE INCÊNDIO - NÃO DESLIGUE" (art. 102). Hidrante de recalque Ø65 no muro frontal.

## Gás combustível: IN 8 (2024)
- **Consumo**: C [kcal/min] = Σ potências / 60. FS = 100 / (1 + 0,4705·(C − 1055)^0,19931) para 9.612 ≤ C < 20.000 (outras faixas na IN). Vazão = potência adotada / 24.000 kcal/m³ (GLP); kg/h ≈ m³/h × 1,8. Vaporização P-190 ≈ 3,5 kg/h → nº em uso; + igual nº de reserva.
- **Perda de carga** (NBR 15526, baixa pressão): ΔP [Pa] = 467.765 · S · L · Q^1,82 / D^4,82 (S = 1,8 GLP; L em m; Q em m³/h; D em mm); ≤ 10% de 2,8 kPa.
- **Tab. 2** (transportáveis, P-190 = 0,45 m³): até 2,0 m³ (≤ 4 P-190) → 0 m de edificações/divisas e 3 m do passeio; 2,1–3,5 m³ (5–7) → 1,5 / 3; 3,51–5,5 m³ (8–11) → 3 / 3; 5,51–8,0 m³ (12–16) → 7,5 / 3; > 8 até 10 m³ → 15 / 15. A tabela por quantidade é mais restritiva que por volume: use a quantidade.
  - **Nota p**: cabine RF (art. 32) interposta → distâncias pela **metade**. **Nota b / art. 11**: subdividir com paredes TRRF 2 h em **até 4 células**, cada uma com porta própria; afastamento pela carga de cada célula.
- art. 10: válvula de bloqueio manual do lado de fora. art. 12 + **tab. 5**: 91–270 kg = 1 u.e.; 271–1.000 = 2; 1.001–3.000 = 3 (10-B:C, 4 kg). art. 13: proteção mecânica 0,6 m se houver tráfego (cabine de alvenaria vale). art. 14: placa "PERIGO - INFLAMÁVEL - NÃO FUME". art. 15: nada combustível dentro.
- art. 17: central no exterior, ventilada; **proibida** em fosso, garagem, subsolo, cota negativa, rebaixo, **laje de cobertura/terraço**, local de difícil acesso.
- arts. 30–32: abrigo/cabine construído fora da edificação em cota ≥ terreno. **Cabine RF**: paredes TRRF 2 h, teto de concreto com caimento, altura interna ≥ 1,80 m, piso de concreto, espaço para operação, portas ≥ 0,90 × 1,70 venezianadas, regulador e registro de corte do lado de fora; ≤ 10 m³ (22 P-190).
- **art. 50** (rede): proibido em escadas e antecâmaras (e seus dutos), poço de elevador, dutos de ar, vazios sem tubo-luva, forro sem ventilação, **dormitórios e banheiros**, captação de ar, compartimento elétrico, garagem em cota negativa. §1º: lofts/estúdios → tubulação embutida até o ponto.
- **art. 51**: passagem por espaço fechado (shaft) em **tubo-luva** estanque, 2 aberturas para a atmosfera fora da edificação, seção ≥ 1,5× a do tubo.
- **art. 52**: aparente GLP = **alumínio**; GN = amarelo.
- **art. 63**: PEX-AL-PEX **embutido no contrapiso**; só o trecho vertical embutido na parede; proibido no teto e em trechos horizontais de parede.
- arts. 66–69: caixa de medidores/reguladores obrigatória entre primária e secundária; identificação por unidade; **entrada por cima, saída pelo piso** (art. 69).

## Outras
- **IN 6** extintores: PQS ABC 4 kg (2-A:20-B:C), ≥ 2 por pavimento, caminhamento ≤ 30 m (lazer 19,7 etc.), alça ≤ 1,60 m; garagens com sinalização de piso 1,00 × 1,00; casa de máquinas CO2 6 kg (5-B:C).
- **IN 10** art. 24: ventilação de garagem natural (faces opostas) ou mecânica 300 m³/h por vaga com sensores de CO (40 ppm).
- **IN 11**: blocos autônomos, 3 lux plano / 5 lux desnível, autonomia ≥ 1 h, 1 por lance de escada.
- **IN 12**: SDAI; acionadores a 0,90–1,35 m, caminhamento ≤ 30 m; avisadores 90–115 dBA.
- **IN 13**: placas fotoluminescentes NBR 16820; indicação de pavimento no patamar.
- **IN 14**: TRRF por tab. 1 (B, 30 < h ≤ 80 m = 120 min); compartimentação horizontal ≤ 1.500 m² (tab. 2); verga-peitoril ≥ 1,20 m; selagem de shafts.
- **IN 18** CMAR tab. 4. **IN 19** circuitos de segurança independentes. **IN 28** brigada. **IN 31** plano de emergência.
- **IN 21** (representação gráfica): cores por sistema — SDAI/detecção em **azul** (RGB 0,0,210–220), hidráulico em vermelho; símbolos padronizados (art. 5º §1º; art. 12 placas como desenho).
