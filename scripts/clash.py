"""Checagem de colisao entre redes (csv no formato: nivel;x1;y1;z1;x2;y2;z2;DN[;tipo]) em metros.
Uso: python clash.py spk/pipes2.csv gas/gas_pipes2.csv [shp.csv]
Considera colisao quando a distancia entre eixos < soma dos raios + 1 cm."""
import math, sys

def load(f):
    out = []
    for ln in open(f, encoding='utf-8'):
        p = ln.strip().split(';')
        if len(p) < 8: continue
        out.append((p[0], tuple(map(float, p[1:4])), tuple(map(float, p[4:7])), float(p[7]) / 2000 + 0.01))
    return out

def segdist(p1, p2, q1, q2, n=40):
    best = 1e9
    d = [q2[k] - q1[k] for k in range(3)]; L2 = sum(x * x for x in d)
    for i in range(n + 1):
        a = [p1[k] + (p2[k] - p1[k]) * i / n for k in range(3)]
        t = 0 if L2 == 0 else max(0, min(1, sum((a[k] - q1[k]) * d[k] for k in range(3)) / L2))
        best = min(best, math.dist(a, [q1[k] + d[k] * t for k in range(3)]))
    return best

def bbox(a, b, r): return [min(a[k], b[k]) - r for k in range(3)], [max(a[k], b[k]) + r for k in range(3)]
def ov(A, B): return all(A[0][k] <= B[1][k] and B[0][k] <= A[1][k] for k in range(3))

nets = [(f, load(f)) for f in sys.argv[1:]]
for i in range(len(nets)):
    for j in range(i + 1, len(nets)):
        n = 0
        for la, a1, a2, ra in nets[i][1]:
            ba = bbox(a1, a2, ra)
            for lb, b1, b2, rb in nets[j][1]:
                if ov(ba, bbox(b1, b2, rb)) and segdist(a1, a2, b1, b2) < ra + rb:
                    n += 1
                    if n <= 20: print('COLISAO', nets[i][0], nets[j][0], la, a1, a2, '|', b1, b2)
        print(nets[i][0], 'x', nets[j][0], ':', n, 'colisoes')
