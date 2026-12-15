# Redes (SPK, gás, SHP): método de projeto e roteamento

Princípio: **projetar em Python** (rápido, verificável) e **só então** criar no Revit a partir de CSV; depois verificar de novo no Revit. Scripts em `scripts/` (Python puro, sem numpy).

## 1. Dados de entrada
- `geo.txt` (do vínculo): linhas `R;elev;nome;x,y ...` (ambientes) e `S;z_inf;id_k;x,y ...` (lajes; `_0` contorno, demais furos).
- `grid/{viewId}.bin`: grade 0,10 m (440 × 400 células, origem X0 = 2319, Y0 = 1154 m no Ocean) com 1 = parede (linha de locação ± espessura, aberturas nas portas pela `HandOrientation`). Gerado pelo C# em `scripts/grid_routes_revit.cs.txt`.
- Bicos (`heads.csv`: id; nível; z_nível; x; y; h; risco; ambiente; área) e pontos de consumo de gás.

## 2. Máscara de passagem (`scripts/masks.py`, função `build`)
Para cada pavimento, cada célula recebe custo ou `None` (proibido):
- **Coberta**: dentro do contorno da laje logo acima (z entre nível+1,5 e nível+4,5) e fora dos furos. Sem laje por cima = vazio/área descoberta → proibido (pega rasgos de ventilação, faixas descobertas, deck sem telhado).
  - `cover_from=` força outra laje (ex.: lazer coberto por telhado não modelado → usar a própria laje do piso). Gás embutido: `cover_from = nível − 0,20` (a laje do próprio piso).
  - `extra_cover=` libera ambientes externos cobertos (depósito de lixo), com folga de 0,25 m para atravessar a parede.
- **Ambiente proibido**: prefixos em `forbid` (SPK: ESCADA, ANTEC, ELEVADOR, SHAFT, DEPÓSITO GÁS; gás: + BANHEIRO, LAVABO, SUÍTE, DORM e outras unidades; primária no térreo: + SALA, ACESSO, HALL).
- Parede = custo 4 (pode cruzar, evita correr dentro); célula sem ambiente mas coberta (hall sem room) = 1,5; ambiente livre = 1.
- `lpath` (caminho em L validado), `astar` (ortogonal com penalidade de curva, ajusta extremos aos pontos reais), `seg_ok`/`path_ok` para conferir.

## 3. Chuveiros (`scripts/spk_design.py`)
- Por pavimento: remove bicos em célula proibida (sem laje por cima); árvore de Prim a partir da prumada com arestas em L **válidas na máscara**; quem não liga em L entra por A* até o nó mais próximo.
- Diâmetros por nº de bicos a jusante (tabela NBR 10897 com troncos ampliados: RL 25/2, 32/3, 40/5, 50/10, 65/18, 80/40, 100; OH1 65/18, 80/35). Ampliar troncos reduziu a AMT de 26 para 13 mca.
- Hidráulica: área de 139 m² com os bicos de maior caminho até a prumada; bico remoto q0 = max(densidade × área do bico, K√0,5); soma de vazões pelo caminho com HW × 1,25; exigência na bomba = P_pav + perda na prumada + desnível até o fundo do reservatório.
- **Cota da rede**: bicos pendentes → rede a h_bico + 0,05 (logo abaixo da laje). Conferir folga: topo do tubo < fundo da laje.
- Prumada: afastar ≥ 30 cm de outra prumada na direção perpendicular às derivações (no Ocean a do SPK foi para y = 1176,60 porque a do SHP está em 1176,25 e as derivações saíam no mesmo alinhamento).
- Saídas: `pipes2.csv`, `heads_removed.txt` (apagar no Revit), `spk_calc2.json` (vazões, pressões, AMT, potência, RTI = Qmax × 30 min).

## 4. Gás (`scripts/gas_design.py`)
- Ramais PEX DN16 **no contrapiso** (z = nível + 0,03): saída da caixa de medidores pelo piso (vertical 0,60 → 0,03), A* até o cooktop com as outras unidades proibidas, subida embutida até +0,75.
- Derivação DN25 da prumada a +2,40 entrando pela parte de cima da caixa (até +1,20).
- Prumada DN32 no shaft (tubo-luva). Primária DN32 no teto da garagem do térreo, abaixo da rede de SPK (2,45 × 2,60) para não colidir.
- Central: coletor DN25 a +1,55 nas células → estação externa na face lateral → sobe ao teto → A* na garagem até a prumada.
- Dimensionamento: FS da IN 8, vazão, kg/h, nº de P-190, maior ramal e ΔP.

## 5. Colisões (`scripts/clash.py`)
`python clash.py spk.csv gas.csv shp.csv` — distância entre eixos < soma dos raios + 1 cm. Rodar **antes** de criar no Revit; incluir as prumadas e derivações do SHP. Meta: 0 colisões.

## 6. No Revit
1. Apagar tubos por comentário e os bicos removidos; recriar a partir do CSV (Idling).
2. Re-verificar no Revit: para cada tubo, amostras a cada 0,8 m → ambiente no vínculo e raio para cima (laje a < 1,5 m). Relatar trechos em ESCADA/ANTEC/SHAFT/ELEVADOR/vazio. Para gás, raio para baixo (piso existe).
3. Exceções aceitas devem virar nota para o arquiteto (ex.: telhado do lazer não modelado).

## 7. Central de GLP (dimensionamento do envelope)
- Com recuo frontal R entre fachada e alinhamento: afastamento ao passeio d (metade com cabine RF). Fileira de cilindros cabe se fachada − parede − folga − Ø ≥ alinhamento + d. Em 2 fileiras normalmente não cabe → 1 fileira e células de 3 P-190 (≤ 2,0 m³ → 0 m da fachada).
- Cabine Ocean: 4 células × (3 × 0,48 + folgas = 1,80 m) + 5 paredes de 0,15 = 7,95 m; profundidade 0,15 + 0,10 + 0,48 + 0,60 + 0,15 = 1,48 m; cilindros a 1,64 m do passeio.
- Desenhar em verde na planta (linhas de detalhe) + texto com o raciocínio + detalhe 1:25 (planta, corte, notas) em prancha própria.
