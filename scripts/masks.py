"""Mascaras de passagem por pavimento (grade 0,10 m) a partir de geo.txt (ambientes + lajes do vinculo)."""
import os, heapq, math
S = os.path.dirname(os.path.abspath(__file__))
NX, NY, X0, Y0, RES = 440, 400, 2319.0, 1154.0, 0.10
VIEW = {0.0: 3707872, 2.88: 4101894, 5.58: 4525197, 8.28: 4525207, 37.08: 4525217, 39.96: 4525227}

def parse():
    rooms, slabs = [], []
    for ln in open(os.path.join(S, 'geo.txt'), encoding='utf-8'):
        p = ln.rstrip('\n').split(';')
        if len(p) < 4: continue
        pts = [tuple(map(float, q.split(','))) for q in p[3].split()]
        if p[0] == 'R': rooms.append((float(p[1]), p[2], pts))
        else: slabs.append((float(p[1]), p[2], pts))
    return rooms, slabs

def raster(poly, grid, val):
    ys = [p[1] for p in poly]
    j0 = max(0, int((min(ys) - Y0) / RES)); j1 = min(NY - 1, int((max(ys) - Y0) / RES) + 1)
    n = len(poly)
    for j in range(j0, j1 + 1):
        y = Y0 + (j + .5) * RES; xs = []
        for k in range(n):
            (xa, ya), (xb, yb) = poly[k], poly[(k + 1) % n]
            if (ya <= y < yb) or (yb <= y < ya): xs.append(xa + (y - ya) * (xb - xa) / (yb - ya))
        xs.sort()
        for a, b in zip(xs[0::2], xs[1::2]):
            i0 = max(0, int(math.ceil((a - X0) / RES - .5))); i1 = min(NX - 1, int(math.floor((b - X0) / RES - .5)))
            for i in range(i0, i1 + 1): grid[i][j] = val(grid[i][j]) if callable(val) else val

def load_occ(vid):
    b = open(os.path.join(S, 'grid', '%d.bin' % vid), 'rb').read()
    return [[b[i * NY + j] == 1 for j in range(NY)] for i in range(NX)]

ROOMS, SLABS = parse()

def build(zl, forbid, cover_from=None, extra_cover=(), allow_rooms=None):
    """Retorna (cost grid: None=proibido, 1=livre, 4=parede), roomname grid."""
    rn = [[None] * NY for _ in range(NX)]
    for z, name, pts in ROOMS:
        if abs(z - zl) < .03: raster(pts, rn, name)
    cov = [[False] * NY for _ in range(NX)]
    if cover_from is None:   # laje imediatamente acima
        cand = sorted(set(z for z, _, _ in SLABS if zl + 1.5 < z < zl + 4.5))
        zc = cand[0] if cand else None
    else: zc = cover_from
    for z, nm, pts in SLABS:
        if zc is not None and abs(z - zc) < .03 and nm.endswith('_0'): raster(pts, cov, True)
    for z, nm, pts in SLABS:
        if zc is not None and abs(z - zc) < .03 and not nm.endswith('_0'): raster(pts, cov, False)
    for z, name, pts in ROOMS:
        if abs(z - zl) < .03 and any(name.startswith(e) for e in extra_cover):
            xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; d = 0.25
            raster([(min(xs) - d, min(ys) - d), (max(xs) + d, min(ys) - d), (max(xs) + d, max(ys) + d), (min(xs) - d, max(ys) + d)], cov, True)
    occ = load_occ(VIEW[min(VIEW, key=lambda k: abs(k - zl))])
    cost = [[None] * NY for _ in range(NX)]
    for i in range(NX):
        for j in range(NY):
            if not cov[i][j]: continue
            r = rn[i][j]
            if r is not None and any(r.startswith(f) for f in forbid) and not (allow_rooms and r in allow_rooms): continue
            if r is None:
                wall = any(occ[a][c] for a in range(max(0, i - 1), min(NX, i + 2)) for c in range(max(0, j - 1), min(NY, j + 2)))
                cost[i][j] = 4 if wall else 1.5   # vazio coberto (hall sem ambiente) ou parede
            else:
                cost[i][j] = 4 if occ[i][j] else 1
    return cost, rn

gi = lambda x: int((x - X0) / RES); gj = lambda y: int((y - Y0) / RES)
cx = lambda i: X0 + (i + .5) * RES; cy = lambda j: Y0 + (j + .5) * RES

def seg_ok(cost, a, b):
    """trecho ortogonal a->b (pontos em metros) inteiramente em celulas permitidas; retorna custo ou None"""
    i0, j0, i1, j1 = gi(a[0]), gj(a[1]), gi(b[0]), gj(b[1])
    c = 0.0
    if j0 == j1 or abs(a[1] - b[1]) < 1e-6:
        for i in range(min(i0, i1), max(i0, i1) + 1):
            v = cost[i][j0]
            if v is None: return None
            c += v
    else:
        for j in range(min(j0, j1), max(j0, j1) + 1):
            v = cost[i0][j]
            if v is None: return None
            c += v
    return c * RES

def lpath(cost, a, b):
    """melhor caminho em L (2 orientacoes) -> (custo, [pts]) ou None"""
    best = None
    for corner in ((b[0], a[1]), (a[0], b[1])):
        c1 = seg_ok(cost, a, corner) if math.dist(a, corner) > 1e-6 else 0.0
        if c1 is None: continue
        c2 = seg_ok(cost, corner, b) if math.dist(corner, b) > 1e-6 else 0.0
        if c2 is None: continue
        pts = [a] + ([corner] if math.dist(a, corner) > 1e-6 and math.dist(corner, b) > 1e-6 else []) + [b]
        if best is None or c1 + c2 < best[0]: best = (c1 + c2, pts)
    return best

def astar(cost, A, targets):
    """A* ortogonal de A ate qualquer celula em targets (dict cell->ponto). Retorna pts (metros) A..alvo"""
    si, sj = gi(A[0]), gj(A[1])
    g = {(si, sj): 0.0}; par = {}; pq = [(0, si, sj)]; done = set(); end = None
    while pq:
        f, i, j = heapq.heappop(pq)
        if (i, j) in done: continue
        done.add((i, j))
        if (i, j) in targets: end = (i, j); break
        for a, c in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (i + a, j + c)
            if not (0 <= n[0] < NX and 0 <= n[1] < NY) or n in done: continue
            v = cost[n[0]][n[1]]
            if v is None and not (abs(n[0] - si) <= 1 and abs(n[1] - sj) <= 1): continue
            v = v or 1
            turn = 0.6 if (i, j) in par and (par[(i, j)][0] - i, par[(i, j)][1] - j) != (-a, -c) else 0
            ng = g[(i, j)] + v + turn
            if ng < g.get(n, 1e18): g[n] = ng; par[n] = (i, j); heapq.heappush(pq, (ng, n[0], n[1]))
    if end is None: return None
    cells = [end]
    while cells[-1] != (si, sj): cells.append(par[cells[-1]])
    cells.reverse()
    T = targets[end]
    if len(cells) == 1:
        return [A, (T[0], A[1]), T] if abs(A[0] - T[0]) > 1e-6 and abs(A[1] - T[1]) > 1e-6 else [A, T]
    pts = [(cx(c[0]), cy(c[1])) for c in cells]
    P = [pts[0]]
    for k in range(1, len(pts) - 1):
        a, b, c = P[-1], pts[k], pts[k + 1]
        if abs((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])) > 1e-9: P.append(b)
    P.append(pts[-1])
    if len(P) == 2:
        horiz = abs(P[0][1] - P[1][1]) < 1e-9
        if horiz: P = [A, (T[0], A[1])] if abs(A[1] - T[1]) < 1e-6 else [A, (T[0], A[1])]
        else: P = [A, (A[0], T[1])]
        if math.dist(P[-1], T) > 1e-6: P.append(T)
        return P
    h0 = abs(P[0][1] - P[1][1]) < 1e-9
    hl = abs(P[-1][1] - P[-2][1]) < 1e-9
    P[0] = A; P[1] = (P[1][0], A[1]) if h0 else (A[0], P[1][1])
    P[-1] = T; P[-2] = (P[-2][0], T[1]) if hl else (T[0], P[-2][1])
    out = [P[0]]
    for q in P[1:]:
        if math.dist(q, out[-1]) > 1e-6: out.append(q)
    return out

def path_ok(cost, pts):
    for a, b in zip(pts, pts[1:]):
        if seg_ok(cost, a, b) is None: return False
    return True
