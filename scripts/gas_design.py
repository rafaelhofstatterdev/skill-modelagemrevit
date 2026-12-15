"""Rede GLP v2: ramais embutidos no contrapiso (IN 8 art. 63), sem passar por banheiro, dormitorio, escada,
antecamara, elevador, shaft ou outra unidade; primaria pela garagem do terreo."""
import math, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(D))
import masks as M
BOX = (2342.87, 1177.15); RISER = (2342.87, 1178.05); CENTRAL = (2351.70, 1162.90)
loft_ck = [(2329.77,1169.91),(2336.58,1167.21),(2345.49,1167.18),(2346.18,1167.21),(2335.89,1167.18),(2353.48,1170.02),(2335.59,1173.66),(2347.34,1174.16),(2329.80,1177.80),(2333.22,1179.15),(2337.28,1179.45),(2340.82,1179.15),(2344.88,1179.15),(2348.42,1179.15),(2352.65,1177.80)]
apt_ck = [(2331.90,1176.30),(2331.00,1166.20),(2343.20,1180.30),(2345.80,1183.20),(2352.00,1176.10)]
loft_levels = [(k, 8.28 + 2.88 * (k - 4)) for k in range(4, 14)]
APT_Z = 37.08; ZF = 0.03; ZPT = 0.75; ZBOX = 0.60; ZCEIL = 2.40
FORB = ['ESCADA', 'ANTEC', 'ELEVADOR', 'SHAFT', 'BANHEIRO', 'LAVABO', 'SUÍTE', 'DORM']
UNIT = ['LOFT', 'LIVING', 'SERVIÇO', 'SACADA']
pipes, problems = [], []

def floor_routes(zl, pts):
    base, rn = M.build(zl, FORB, cover_from=round(zl - 0.20, 2))
    routes = []
    n = len(pts)
    for k, ck in enumerate(pts):
        tgt_room = rn[M.gi(ck[0])][M.gj(ck[1])]
        cost = [[None if (c is not None and rn[i][j] and any(rn[i][j].startswith(u) for u in UNIT) and rn[i][j] != tgt_room) else c
                 for j, c in enumerate(col)] for i, col in enumerate(base)]
        start = (BOX[0] + (k - (n - 1) / 2) * 0.05, BOX[1])
        p = M.astar(cost, start, {(M.gi(ck[0]), M.gj(ck[1])): ck})
        if p is None: problems.append(('sem rota', zl, ck)); routes.append(None); continue
        if not M.path_ok(cost, p[1:-1] if len(p) > 3 else p): problems.append(('verificar', zl, ck))
        rooms = set()
        for a, b in zip(p, p[1:]):
            for t in range(0, 21):
                q = (a[0] + (b[0] - a[0]) * t / 20, a[1] + (b[1] - a[1]) * t / 20); r = rn[M.gi(q[0])][M.gj(q[1])]
                if r: rooms.add(r)
        routes.append((start, p, tgt_room, sorted(rooms)))
    return routes

def emit(lvl, zl, routes):
    for r in routes:
        if not r: continue
        start, p, _, _ = r
        pipes.append((lvl, start[0], start[1], zl + ZBOX, start[0], start[1], zl + ZF, 16, 'R'))   # saida da caixa pelo piso
        for a, b in zip(p, p[1:]): pipes.append((lvl, a[0], a[1], zl + ZF, b[0], b[1], zl + ZF, 16, 'R'))
        pipes.append((lvl, p[-1][0], p[-1][1], zl + ZF, p[-1][0], p[-1][1], zl + ZPT, 16, 'R'))   # subida embutida na parede
    pipes.append((lvl, RISER[0], RISER[1], zl + ZCEIL, BOX[0], BOX[1], zl + ZCEIL, 25, 'P'))   # derivacao da prumada
    pipes.append((lvl, BOX[0], BOX[1], zl + ZCEIL, BOX[0], BOX[1], zl + 1.20, 25, 'P'))        # entrada pela parte superior da caixa

rL = floor_routes(8.28, loft_ck)
rA = floor_routes(APT_Z, apt_ck)
for k, z in loft_levels: emit('%dº Pav - Lofts' % k, z, rL)
emit('15º Pav - Apartamentos', APT_Z, rA)
# primaria no terreo (teto da garagem, z = 2,60), sem passar pelas salas/hall
costT, rnT = M.build(0.0, ['ESCADA', 'ANTEC', 'ELEVADOR', 'SHAFT', 'SALA', 'ACESSO', 'HALL', 'DEP. LIXO'], extra_cover=('DEPÓSITO GÁS',))
# central: coletor Ø1" (z=1,55) ao longo do fundo das 4 celulas -> estacao externa na face leste -> sobe a 2,60 -> garagem
XL, XR = 2346.015, 2353.965; YC = 1163.855; ST = (2354.15, 1163.40)
pipes.append(('1º Pav - Térreo', XL + 0.25, YC, 1.55, ST[0], YC, 1.55, 25, 'P'))
pipes.append(('1º Pav - Térreo', ST[0], YC, 1.55, ST[0], ST[1], 1.55, 32, 'P'))
pipes.append(('1º Pav - Térreo', ST[0], ST[1], 1.55, ST[0], ST[1], 2.45, 32, 'P'))
GIN = (ST[0], 1164.45)
pipes.append(('1º Pav - Térreo', ST[0], ST[1], 2.45, GIN[0], GIN[1], 2.45, 32, 'P'))
prim = M.astar(costT, GIN, {(M.gi(RISER[0]), M.gj(RISER[1])): RISER})
if prim is None: problems.append(('primaria sem rota',))
else:
    for a, b in zip(prim, prim[1:]): pipes.append(('1º Pav - Térreo', a[0], a[1], 2.45, b[0], b[1], 2.45, 32, 'P'))
    primrooms = sorted({rnT[M.gi(a[0] + (b[0] - a[0]) * t / 20)][M.gj(a[1] + (b[1] - a[1]) * t / 20)] or '-' for a, b in zip(prim, prim[1:]) for t in range(21)})
pipes.append(('1º Pav - Térreo', RISER[0], RISER[1], 2.45, RISER[0], RISER[1], APT_Z + ZCEIL, 32, 'P'))
# dimensionamento (IN 8 / NBR 15526)
pot_ck = 6400.0
n_ck = 15 * 10 + len(apt_ck) + 1
C = n_ck * pot_ck; Cmin = C / 60.0
FS = 100 / (1 + 0.4705 * (Cmin - 1055) ** 0.19931) if Cmin < 20000 else 23
A = C * FS / 100; Qm3 = A / 24000.0; kgh = Qm3 * 1.8; n_uso = math.ceil(kgh / 3.5)
def dp_baixa(Q, L, Dmm, S=1.8): return 467765 * S * L * Q ** 1.82 / Dmm ** 4.82
lens = [sum(math.dist(a, b) for a, b in zip(r[1], r[1][1:])) + (ZBOX - ZF) + (ZPT - ZF) for r in rL + rA if r]
Lmax = max(lens)
res = dict(n_pontos=n_ck, C_kcalh=C, FS=FS, A_kcalh=A, Q_m3h=Qm3, kgh=kgh, n_P190_uso=n_uso, n_P190_total=2 * n_uso,
           Lmax_ramal=Lmax, dp_ramal_Pa=dp_baixa(pot_ck / 24000.0, Lmax * 1.2, 12.0), problems=problems,
           L_prim=sum(math.dist(a, b) for a, b in zip(prim, prim[1:])) if prim else None, prim_rooms=primrooms if prim else None,
           rooms_L=[r[3] for r in rL if r], rooms_A=[r[3] for r in rA if r])
json.dump(res, open(os.path.join(D, 'gas_calc2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(os.path.join(D, 'gas_pipes2.csv'), 'w', encoding='utf-8') as f:
    for p in pipes: f.write(';'.join([p[0]] + ['%.3f' % v for v in p[1:7]] + [str(p[7]), p[8]]) + '\n')
print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in res.items()}, ensure_ascii=False, indent=0))
print('tubos', len(pipes))
