"""Gera anotacoes (textos e tags) para os isometricos, sem sobreposicao (estimativa em mm de papel)."""
import json, math, os
S = os.path.dirname(os.path.abspath(__file__))
R = (0.70710678, 0.70710678, 0.0); U = (-0.40824829, 0.40824829, 0.81649658); F = (-0.57735027, 0.57735027, -0.57735027)
dot = lambda a, b: sum(x * y for x, y in zip(a, b))
def uv(p): return dot(p, R), dot(p, U)
def P(u, v, ref):
    w = dot(ref, F); return tuple(u * R[k] + v * U[k] + w * F[k] for k in range(3))
TT = 2208094            # texto 2,0 mm
TTB = 3709975           # texto 2,5 mm (titulos)
CW, LH = 1.30, 3.6      # mm de papel por caractere / altura de linha (2,0 mm)
out = []; boxes = {}

def fmt(x, d=2):
    t = '{:,.{}f}'.format(x, d)
    return t.replace(',', 'X').replace('.', ',').replace('X', '.')
def add_text(vid, scale, u, v, text, ref, t=TT, check=True):
    k = scale / 1000.0
    lines = text.split('\n'); w = max(len(l) for l in lines) * CW * k * (1.25 if t == TTB else 1); h = len(lines) * LH * k * (1.25 if t == TTB else 1)
    b = (u, v - h, u + w, v)
    if check:
        for o in boxes.get(vid, []):
            if b[0] < o[2] and o[0] < b[2] and b[1] < o[3] and o[1] < b[3]:
                print('AVISO sobreposicao texto', vid, text[:40]); break
    boxes.setdefault(vid, []).append(b)
    p = P(u, v, ref); out.append('T|%d|%.4f|%.4f|%.4f|%d|%s' % (vid, p[0], p[1], p[2], t, text.replace('\n', '\\n')))
    return b

def try_tag(vid, scale, a, b, ref, label_len=7):
    k = scale / 1000.0
    mid = tuple((a[i] + b[i]) / 2 for i in range(3)); u, v = uv(mid)
    w = (label_len * 2.1 + 3.0) * k; h = 5.0 * k
    v += 0.9 * h
    bx = (u - w, v - h / 2, u + w, v + h / 2)   # ancoragem do rotulo incerta: caixa conservadora
    for o in boxes.get(vid, []):
        if bx[0] < o[2] and o[0] < bx[2] and bx[1] < o[3] and o[1] < bx[3]: return False
    boxes.setdefault(vid, []).append(bx)
    hp = P(u, v, mid)
    out.append('G|%d|%.4f|%.4f|%.4f|%.4f|%.4f|%.4f|%.4f|%.4f|%.4f' % (vid, *a, *b, *hp))
    return True

def load(f):
    r = []
    for ln in open(os.path.join(S, f), encoding='utf-8'):
        p = ln.strip().split(';')
        if len(p) >= 8: r.append((p[0], tuple(map(float, p[1:4])), tuple(map(float, p[4:7])), int(float(p[7])), p[8] if len(p) > 8 else ''))
    return r
spk = load('spk/pipes2.csv'); gas = load('gas/gas_pipes2.csv')
calc = json.load(open(os.path.join(S, 'spk/spk_calc2.json'), encoding='utf-8'))
RX, RY = 2338.75, 1176.60

# ---------------- SPK por pavimento
FLOORS = [(5369040, '1º Pav - Térreo', 'TÉRREO'), (5369051, '2º Pav - G1', 'G1'), (5369062, '3º Pav - G2', 'G2'),
          (5369073, '4º Pav - Lofts', 'TIPO LOFTS (4º AO 13º - REPETE)'), (5369084, '15º Pav - Apartamentos', '15º PAV - APARTAMENTOS'),
          (5369095, '16º Pav - Lazer', '16º PAV - LAZER')]
for vid, lvl, nome in FLOORS:
    sc = 200; c = calc['floors'][lvl]
    ps = [p for p in spk if p[0] == lvl and abs(p[1][2] - p[2][2]) < 3.0]
    us = [uv(q)[0] for p in ps for q in (p[1], p[2])]; vs = [uv(q)[1] for p in ps for q in (p[1], p[2])]
    ref = ((RX), (RY), c['z'])
    k = sc / 1000.0
    txt = ('%s - %s - %d bicos pendentes K = 80 (68 °C), rede a %s m do piso\n'
           'Área de operação 139 m²: %d bicos - Q = %s L/min - P = %s bar na derivação da prumada\n'
           'Bico mais desfavorável: q = %s L/min a %s bar (mín. 0,5 bar) - densidade %s mm/min\n'
           'Alimentação: prumada DN100 com válvula de controle seccional, chave de fluxo e dreno de teste\n'
           'Diâmetros nominais (aço carbono SCH 40) indicados em mm; trechos sem indicação: DN25') % (
        nome, 'risco leve' if c['haz'] == 'RL' else 'risco ordinário grupo 1', c['nbicos'], fmt(c['z'] - c['zl']), c['nsel'], fmt(c['q'], 0),
        fmt(c['p_floor']), fmt(c['q0'], 1), fmt(c['p0']), '4,1' if c['haz'] == 'RL' else '6,1')
    add_text(vid, sc, min(us), max(vs) + 5 * LH * k + 4 * k, txt, ref)
    cand = [p for p in ps if abs(p[1][2] - p[2][2]) < 0.01 and math.dist(p[1], p[2]) >= 1.0]
    cand.sort(key=lambda p: (-p[3], -math.dist(p[1], p[2])))
    cnt = {}
    for p in cand:
        if cnt.get(p[3], 0) >= (4 if p[3] > 25 else 2): continue
        if try_tag(vid, sc, p[1], p[2], ref, 5): cnt[p[3]] = cnt.get(p[3], 0) + 1
    print(lvl, 'tags', cnt)

# ---------------- SPK prumada (5357059)
vid = 5357059; sc = 200; k = sc / 1000.0
box = [(x, y, z) for x in (2336.3, 2345) for y in (1173.6, 1177.6) for z in (-1, 51)]
umax = max(uv(q)[0] for q in box) + 1.0
order = sorted(calc['floors'].items(), key=lambda kv: kv[1]['zl'])
for lvl, c in order:
    if lvl == 'Cobertura': continue
    u0, v0 = uv((RX, RY, c['z']))
    nm = lvl.replace(' Pav - ', ' PAV - ').upper()
    add_text(vid, sc, umax, v0 + LH * k / 2, '%s - EL. +%s - Q = %s L/min - P = %s bar' % (nm, fmt(c['z']), fmt(c['q'], 0), fmt(c['p_floor'])), (RX, RY, c['z']))
uP, vP = uv((2342.65, 1174.90, 43.30))
add_text(vid, sc, umax, vP + 7.5 * LH * k,
         'BOMBAS DO SPK NA COBERTURA (EL. +43,30): principal + reserva, Q = 2.140 L/min, AMT = 13,3 mca, 10 cv cada\n'
         '(alimentação também pelo grupo motogerador). Barrilete e prumada DN100, descendo até o térreo.\n'
         'Sucção no reservatório superior (fundo +49,84): RTI do SPK 64,2 m³ + RTI do SHP 15,0 m³ = 79,2 m³.\n'
         'Em cada derivação: válvula de controle seccional supervisionada, chave detectora de fluxo e dreno de teste DN25.', (RX, RY, 43.3))
try_tag(vid, sc, (RX, RY, 20.0), (RX, RY, 24.0), (RX, RY, 22.0))

# ---------------- GLP (5357070)
vid = 5357070; sc = 250; k = sc / 1000.0
RG = (2342.87, 1178.05)
gas_vis = [p for p in gas if not (p[4] == 'R' and p[0] not in ('4º Pav - Lofts', '15º Pav - Apartamentos'))]
gus = [uv(q)[0] for p in gas_vis for q in (p[1], p[2])]; gvs = [uv(q)[1] for p in gas_vis for q in (p[1], p[2])]
uR = max(gus) + 1.0
for kk in list(range(4, 14)) + [15]:
    z = 8.28 + 2.88 * (kk - 4) if kk < 15 else 37.08
    u0, v0 = uv((RG[0], RG[1], z + 2.40))
    t = ('%dº PAV - derivação DN25 a +%s; caixa de medidores na circulação' % (kk, fmt(z + 2.40))) if kk in (4, 13, 15) else ('%dº PAV - idem (+%s)' % (kk, fmt(z + 2.40)))
    add_text(vid, sc, uR, v0 + LH * k / 2, t, (RG[0], RG[1], z))
uc, vc = uv((2350.0, 1163.6, 0.0))
add_text(vid, sc, min(gus) - 2.0, vc - 4.0,
         'CENTRAL DE GLP - 12 P-190 (6 uso + 6 reserva) em cabine RF de 4 células (ver prancha 12)\n'
         'Coletor DN25 a +1,55; estação externa (bloqueio manual, regulador 1º estágio, VBA e plugue de teste)\n'
         'Rede primária em aço galvanizado DN32 no teto da garagem do térreo (+2,45) até a prumada', (2350, 1163.6, 0))
add_text(vid, sc, min(gus) - 2.0, max(gvs) + 6 * LH * k,
         'PRUMADA DN32 em aço galvanizado no shaft (tubo-luva ventilado - IN 8 art. 51)\n'
         'Ramais individuais PEX-AL-PEX DN16 EMBUTIDOS NO CONTRAPISO (IN 8 art. 63) até cada cooktop\n'
         '(subida embutida na parede até o ponto a +0,75 m, com registro de corte)\n'
         'Ramais desenhados no 4º pavimento (tipo - repete do 5º ao 13º) e no 15º pavimento\n'
         'Consumo: 156 pontos x 6.400 kcal/h, FS 23,7% = 236.441 kcal/h = 9,85 m³/h = 17,7 kg/h', (RG[0], RG[1], 25))
for p in sorted([p for p in gas_vis if p[4] == 'P' and math.dist(p[1], p[2]) > 2.0], key=lambda p: -math.dist(p[1], p[2]))[:6]:
    try_tag(vid, sc, p[1], p[2], p[1])
for p in sorted([p for p in gas_vis if p[4] == 'R' and abs(p[1][2] - p[2][2]) < .01 and math.dist(p[1], p[2]) > 3.0], key=lambda p: -math.dist(p[1], p[2]))[:3]:
    try_tag(vid, sc, p[1], p[2], p[1])

# ---------------- SHP (5357048)
vid = 5357048; sc = 250; k = sc / 1000.0
RS = (2338.95, 1176.25)
uS = max(uv((x, y, z))[0] for x in (2330, 2346) for y in (1160, 1180) for z in (0, 50)) - 6.0
ab = [(0.40, 'TÉRREO (garagem)'), (3.28, 'G1'), (5.98, 'G2')] + [(8.68 + 2.88 * i, '%dº PAV - LOFTS' % (4 + i)) for i in range(10)] + [(37.48, '15º PAV - APARTAMENTOS'), (40.36, '16º PAV - LAZER')]
for z, nm in ab:
    u0, v0 = uv((RS[0], RS[1], z + 0.90))
    add_text(vid, sc, uS, v0 + LH * k / 2, 'MANGOTINHO %s - válvula a +%s' % (nm, fmt(z + 0.90)), (RS[0], RS[1], z))
add_text(vid, sc, uS, uv((RS[0], RS[1], 49.84))[1] + 4 * LH * k,
         'RESERVATÓRIO SUPERIOR (fundo +49,84) - RTI do SHP 15 m³ (+ 64,2 m³ do SPK)\n'
         'Bomba de reforço (by-pass) na cobertura: 320 L/min - 21 mca - 3 cv\n'
         'Prumada em aço galvanizado DN65, aparente, pintada em vermelho', (RS[0], RS[1], 49.84))
u1, v1 = uv((2333.9, 1161.85, -0.3))
add_text(vid, sc, u1 - 11.0, v1 - 2.2, 'HIDRANTE DE RECALQUE DN65 no muro frontal\n(rede enterrada DN65 a -0,30)', (2333.9, 1161.85, -0.3))
u3, v3 = uv((2337.85, 1172.65, 0.4))
add_text(vid, sc, u3 - 13.0, v3 + 0.3, 'MANGOTINHO TÉRREO - hall de entrada', (2337.85, 1172.65, 0.4))
u2, v2 = uv((2341.84, 1163.55, 0.4))
add_text(vid, sc, u2 + 1.0, v2 - 1.5, 'MANGOTINHO MG-17 - setor comercial (fachada)', (2341.84, 1163.55, 0.4))

# ---------------- Abrigo (5357081)
vid = 5357081; sc = 20; k = sc / 1000.0
ua = max(uv((x, y, z))[0] for x in (2337.6, 2340.6) for y in (1175.6, 1178.6) for z in (7.9, 10.9)) - 0.8
va = uv((2339.45, 1176.33, 10.6))[1]
add_text(vid, sc, ua - 0.2, va,
         'DETALHE DO ABRIGO DO MANGOTINHO (típico - 4º pavimento)\n'
         '1 - prumada em aço galvanizado DN65, pintada em vermelho\n'
         '2 - derivação DN65 a +1,30 m do piso\n'
         '3 - válvula de esfera de abertura rápida Ø25 mm + válvula globo angular 45° Ø40 mm com adaptador storz\n'
         '4 - mangueira semirrígida Ø25 mm x 30 m em carretel axial\n'
         '5 - esguicho regulável Ø25 mm\n'
         '6 - abrigo metálico vermelho com porta de vidro e inscrição "INCÊNDIO", base a +0,40 m\n'
         '7 - vazão mínima de 80 L/min no esguicho mais desfavorável (4 em uso simultâneo)', (2339.45, 1176.33, 9.0))
open(os.path.join(S, 'annot.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(out), 'anotacoes')
