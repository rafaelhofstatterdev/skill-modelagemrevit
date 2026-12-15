"""Rede SPK v2: arvore por pavimento respeitando mascara (sem escada/antecamara/elevador/shaft/vazio descoberto)."""
import csv, math, json, os, sys
from collections import defaultdict
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(D))
import masks as M
rows = [r for r in csv.reader(open(os.path.join(D, 'heads.csv'), encoding='utf-8-sig'), delimiter=';') if r]
heads = [dict(id=r[0], lvl=r[1], zl=float(r[2]), x=float(r[3]), y=float(r[4]), h=float(r[5]), haz=r[6], room=r[7], area=float(r[8])) for r in rows]
RX, RY = 2338.75, 1176.60
PUMP = (2342.65, 1174.90, 43.30); ZRES = 49.84; K = 80.0; C = 120.0
TAB = {'RL': [(25, 2), (32, 3), (40, 5), (50, 10), (65, 18), (80, 40), (100, 100)],
       'OH1': [(25, 2), (32, 3), (40, 5), (50, 10), (65, 18), (80, 35), (100, 100)]}   # tabela NBR 10897 com aumento hidraulico dos troncos
DI = {25: 26.6, 32: 35.1, 40: 40.9, 50: 52.5, 65: 62.7, 80: 77.9, 100: 102.3}
FORBID = ['ESCADA', 'ANTEC', 'ELEVADOR', 'SHAFT', 'DEPÓSITO GÁS']
def dn_for(n, haz):
    for d, mx in TAB[haz]:
        if n <= mx: return d
    return 100
def hw(q, d): return 6.05e5 * q ** 1.85 / (C ** 1.85 * d ** 4.87)
def plen(p): return sum(math.dist(a, b) for a, b in zip(p, p[1:]))

floors = defaultdict(list)
for h in heads: floors[h['lvl']].append(h)
pipes, removed, calc, problems = [], [], {}, []
for lvl, hs in floors.items():
    zl = hs[0]['zl']
    if lvl == 'Cobertura':
        cost = None
    else:
        kw = {}
        if abs(zl - 0) < .05: kw = dict(extra_cover=('DEP. LIXO',))
        if abs(zl - 39.96) < .05: kw = dict(cover_from=39.76)
        cost, rn = M.build(zl, FORBID, **kw)
        keep = []
        for h in hs:
            if cost[M.gi(h['x'])][M.gj(h['y'])] is None: removed.append((h['id'], lvl, h['room'], h['x'], h['y']))
            else: keep.append(h)
        hs = keep
    # cobertura de cada bico (area do comodo / n bicos remanescentes)
    byroom = defaultdict(list)
    for h in hs: byroom[h['room']].append(h)
    for k, lst in byroom.items():
        for h in lst: h['cov'] = min(h['area'] / len(lst), 20.9 if h['haz'] == 'RL' else 12.1)
    z = zl + max(x['h'] for x in hs) + 0.05   # rede logo acima dos bicos pendentes (sob a laje)
    haz = 'OH1' if any(x['haz'] == 'OH1' for x in hs) else 'RL'
    nodes = [(RX, RY)] + [(x['x'], x['y']) for x in hs]
    n = len(nodes)
    par = [-1] * n; poly = [None] * n; inT = [False] * n; inT[0] = True
    # Prim com caminhos em L validados na mascara
    best = [None] * n
    def upd(u):
        for v in range(1, n):
            if inT[v]: continue
            if cost is None:
                lp = (abs(nodes[u][0] - nodes[v][0]) + abs(nodes[u][1] - nodes[v][1]), [nodes[u], (nodes[v][0], nodes[u][1]), nodes[v]])
            else:
                lp = M.lpath(cost, nodes[u], nodes[v])
            if lp and (best[v] is None or lp[0] < best[v][0]): best[v] = (lp[0], u, lp[1])
    upd(0)
    while True:
        cand = [v for v in range(1, n) if not inT[v] and best[v] is not None]
        if not cand: break
        v = min(cand, key=lambda v: best[v][0])
        inT[v] = True; par[v] = best[v][1]; poly[v] = best[v][2]; upd(v)
    # restantes: A* ate o no da arvore mais proximo
    for v in range(1, n):
        if inT[v]: continue
        targets = {(M.gi(nodes[u][0]), M.gj(nodes[u][1])): nodes[u] for u in range(n) if inT[u]}
        p = M.astar(cost, nodes[v], targets)
        if p is None: problems.append(('sem rota', lvl, hs[v - 1]['id'])); continue
        u = [u for u in range(n) if inT[u] and nodes[u] == p[-1]][0]
        inT[v] = True; par[v] = u; poly[v] = list(reversed(p)); upd(v)
    children = defaultdict(list)
    for v in range(1, n):
        if par[v] >= 0: children[par[v]].append(v)
    down = [0] * n
    sys.setrecursionlimit(10000)
    def cnt(u):
        s = 1 if u > 0 else 0
        for c in children[u]: s += cnt(c)
        down[u] = s; return s
    cnt(0)
    for v in range(1, n):
        if par[v] < 0: continue
        dn = dn_for(down[v], haz); pl = poly[v]
        for a, b in zip(pl, pl[1:]):
            if math.dist(a, b) > 0.005: pipes.append((lvl, a[0], a[1], z, b[0], b[1], z, dn))
            if cost is not None and M.seg_ok(cost, a, b) is None: problems.append(('trecho proibido', lvl, a, b))
    # hidraulica (mesmo criterio da v1, comprimentos reais)
    pathlen = [0.0] * n
    def pl_(u):
        for c in children[u]: pathlen[c] = pathlen[u] + plen(poly[c]); pl_(c)
    pl_(0)
    dens = 4.1 if haz == 'RL' else 6.1
    order = sorted([i for i in range(1, n) if par[i] >= 0], key=lambda i: -pathlen[i])
    area = 0; sel = []
    for i in order:
        if area >= 139.0: break
        sel.append(i); area += hs[i - 1]['cov']
    r0 = sel[0]; q0 = max(dens * hs[r0 - 1]['cov'], K * math.sqrt(0.5)); p0 = (q0 / K) ** 2
    selset = set(sel); p = p0; q = q0; u = r0; flows = {r0: q0}
    while u != 0:
        pu = par[u]; L = plen(poly[u]) * 1.25 + (1.0 if u == r0 else 0)
        p += hw(q, DI[dn_for(down[u], haz)]) * L
        for c in children[pu]:
            if c != u:
                st = [c]
                while st:
                    w = st.pop()
                    if w in selset and w not in flows: qw = K * math.sqrt(p); flows[w] = qw; q += qw
                    st.extend(children[w])
        u = pu
    for w in sel:
        if w not in flows: qw = K * math.sqrt(p); flows[w] = qw; q += qw
    calc[lvl] = dict(haz=haz, nbicos=len(hs), area=round(area, 1), nsel=len(sel), q=q, p_floor=p, z=z, zl=zl, q0=q0, p0=p0)
# prumada e bombas (desvio da escada da cobertura: sobe pelo lado do hall)
riser_top = PUMP[2]
pipes.append(('Cobertura', PUMP[0], PUMP[1], ZRES, PUMP[0], PUMP[1], riser_top, 100))
pipes.append(('Cobertura', PUMP[0], PUMP[1], riser_top, PUMP[0], RY, riser_top, 100))
pipes.append(('Cobertura', PUMP[0], RY, riser_top, RX, RY, riser_top, 100))
zmin = min(c['z'] for c in calc.values())
pipes.append(('1º Pav - Térreo', RX, RY, riser_top, RX, RY, zmin, 100))
worst = None
for lvl, c in calc.items():
    Lr = (riser_top - c['z']) + abs(PUMP[0] - RX) + abs(PUMP[1] - RY) + 15.0
    req = c['p_floor'] + hw(c['q'], DI[100]) * Lr + (c['z'] - ZRES) * 0.0981
    c['bomba_bar'] = req; c['bomba_mca'] = req * 10.197
    if worst is None or c['bomba_mca'] > worst[1]['bomba_mca']: worst = (lvl, c)
qmax = max(c['q'] for c in calc.values()); H = max(5.0, worst[1]['bomba_mca'] * 1.10)
pot = 1000 * 9.81 * (qmax / 60000) * H / 0.65 / 735.5
summary = dict(n_bicos=sum(c['nbicos'] for c in calc.values()), q_max_lmin=qmax, H_mca=H, pot_cv=pot, rti_spk_m3=qmax * 30 / 1000.0, worst=worst[0], floors=calc)
json.dump(summary, open(os.path.join(D, 'spk_calc2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=float)
with open(os.path.join(D, 'pipes2.csv'), 'w', encoding='utf-8') as f:
    for p in pipes: f.write(';'.join([p[0]] + ['%.3f' % v for v in p[1:7]] + [str(p[7])]) + '\n')
with open(os.path.join(D, 'heads_removed.txt'), 'w', encoding='utf-8') as f:
    for r in removed: f.write(';'.join(map(str, r)) + '\n')
print('bicos', summary['n_bicos'], 'removidos', len(removed), 'tubos', len(pipes), 'problemas', len(problems))
for pr in problems[:20]: print(pr)
for r in removed: print('REM', r)
for lvl, c in sorted(calc.items(), key=lambda kv: kv[1]['zl']):
    print('%-26s %s n=%3d area=%5.1f sel=%2d Q=%6.0f p_pav=%.2f bomba=%.1f mca' % (lvl, c['haz'], c['nbicos'], c['area'], c['nsel'], c['q'], c['p_floor'], c['bomba_mca']))
print('Qmax %.0f L/min  H %.1f mca  P %.1f cv  RTI %.1f m3 (pior %s)' % (qmax, H, pot, summary['rti_spk_m3'], worst[0]))
