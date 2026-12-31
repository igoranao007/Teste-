# MIFI (31/12, diretor): pela foto que o diretor mandou: cabelo rosa curto e espetado com risca, olho verde-água caído, camisa 10 branca de gola rosa, segunda pele preta até a mão, meião e chuteira brancos.
# Corpo e rosto por baixo: Isagi (rocklee.ff, CC-BY-4.0). A versão anterior (camisa 9 vermelha) está em mifi_camisa9.py.
#   python tools/blender/mifi.py <isa.npz>            (modelo já reposado em T, com pesos)
import bpy, sys, os; sys.path.insert(0, 'tools/blender'); sys.dont_write_bytecode = True
from psx_lib import *; from scipy.spatial import cKDTree
D = np.load(sys.argv[1]); K = 1.78; limpa(); N = {k: k for k in ('73', '75', '77', '79', '81')}; X = lambda n, k: D[f'Object_{n}|{k}']; J = {k[2:]: D[k] * K for k in D.files if k.startswith('J|')}; j = lambda s: next(v for k, v in J.items() if k.startswith('bone_' + s + '_'))
zs = [.885, .985, 1.115, 1.265, j('Neck')[2], j('Head')[2]]; ns = ('spine', 'spine.001', 'spine.002', 'spine.003', 'spine.004', 'spine.005')
B = Boneco('mifi', R0 + '/material/producao/personagens/mifi', {**{n: (0, y, z) for n, y, z in zip(ns, (0, .004, .012, .022, .032, .022), zs)}, 'thigh.L': j('LeftLegUpper'), 'shin.L': j('LeftLeg'), 'foot.L': j('LeftAnkle'), 'toe.L': j('LeftToe')})
sL = j('LeftArm'); S, E, H = B.braco(sL, np.linalg.norm(j('LeftForeArm') - sL), np.linalg.norm(j('LeftHand') - j('LeftForeArm')), .86); print('punho', H, j('LeftHand'))
def esp(z): i = int(np.clip(np.searchsorted(zs, z) - 1, 0, 4)); k = float(np.clip((z - zs[i]) / (zs[i + 1] - zs[i]), 0, 1)); return {ns[i]: 1 - k, ns[i + 1]: k}
DE = {'Hips': None, 'Spine': None, 'Spine1': None, 'Neck': 'spine.004', 'Head': 'spine.005', 'Clav': 'shoulder', 'Arm': 'upper_arm', 'ForeArm': 'forearm', 'Hand': 'hand', 'LegUpper': 'thigh', 'Leg': 'shin', 'Ankle': 'foot', 'Toe': 'toe'}
def pesos(n):                                                             # pesos do próprio modelo, com os nomes do elenco
    t = cKDTree(X(n, 'V') * K); W = X(n, 'W'); g = [q.split('_')[1] for q in X(n, 'G')]
    def w(p):
        d_, i_ = t.query(p, 4); r = {}
        for d, i in zip(d_, i_):
            for q, v in zip(g, W[i]):
                if v < .01: continue
                l = 'L' if q.startswith('Left') else 'R' if q.startswith('Right') else ''; b = q[4:] if l == 'L' else q[5:] if l == 'R' else q; o = DE.get(b, 'hand'); v = v / (d + 1e-4)
                for a, k in (((o + ('.' + l if l else '')), 1),) if o else esp(p[2]).items(): r[a] = r.get(a, 0) + v * k
        s = sum(r.values()); return mist(*[(a, v / s) for a, v in r.items()])
    return w
dn = lambda n, m=None: (lambda V, F, U: Densa(V, F if m is None else F[m(V[F].mean(1))], U if m is None else U[m(V[F].mean(1))], X(n, 'X')))(X(n, 'V') * K, X(n, 'F'), X(n, 'U').astype(float))
PELE, PRE, BRA, ROS, SEG, CAB = A3(242, 214, 184), A3(30, 30, 33), A3(236, 236, 238), A3(188, 58, 94), A3(56, 56, 62), A3(184, 98, 116); tec = lambda p, c, f=70: c * (.93 + .10 * ruido(p, f) + .03 * np.sin(p[:, 0] * 70 + p[:, 2] * 45 + 3 * ruido(p, 12)))[:, None]
# ── rosto: malha do modelo, queixo mais fino; tudo pintado aqui (olho preto grande de cílio pesado, sobrancelha fina, nariz de traço)
De = dn('73'); v, f = reduz(De.V, De.F, 1050, solda=.0004); kx = np.interp(v[:, 2], [1.486, 1.496, 1.515, 1.545, 1.580], [1, .86, .88, .95, 1]); v[:, 0] *= np.where(v[:, 1] < .035, kx, 1); t = arvore(v, f); m = v[f].mean(1); face = (np.abs(m[:, 0]) < .082) & (m[:, 2] > 1.492) & (m[:, 1] < .0); OX, OZ, RX_, RZ_ = .0385, 1.5850, .0222, .0088
def olho():                                                               # 1 cm = 100 px; lado de fora = direita. Pálpebra pesada: a íris aparece só da metade pra baixo
    w, h = 720, 520; i = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(i); cx, cy = 345, 270; q = np.linspace(-1, 1, 41); X = cx + q * 222; T = np.interp(q, [-1, -.8, -.5, 0, .6, 1], [306, 254, 226, 216, 222, 244]); B_ = np.interp(q, [-1, -.7, -.3, .2, .7, 1], [306, 336, 356, 362, 336, 250]); T, B_ = (ndi.gaussian_filter1d(a, 1.6, mode='nearest') for a in (T, B_)); fo = [*zip(X, T), *zip(X[::-1], B_[::-1])]
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon(fo, fill=255); g = Image.new('RGBA', (w, h), (240, 238, 238, 255)); e = ImageDraw.Draw(g); e.rectangle((0, 0, w, 252), fill=(192, 186, 190, 255)); e.ellipse((cx - 106, 146, cx + 98, 350), fill=(18, 92, 92, 255)); e.ellipse((cx - 92, 160, cx + 84, 336), fill=(44, 196, 178, 255)); e.ellipse((cx - 42, 210, cx + 34, 286), fill=(14, 84, 88, 255)); e.chord((cx - 92, 160, cx + 84, 336), 25, 155, fill=(120, 232, 212, 255)); e.ellipse((cx - 72, 250, cx - 40, 280), fill=(250, 252, 252, 255)); i.paste(g, (0, 0), m)
    k = (38, 24, 26, 255); d.polygon([(x, y - 16 - 12 * (a + 1) / 2) for a, x, y in zip(q, X, T)] + [(x, y + 14) for x, y in zip(X[::-1], T[::-1])], fill=k); d.polygon([(X[-1] - 20, T[-1] - 24), (X[-1] + 44, T[-1] + 2), (X[-1] - 6, T[-1] + 22)], fill=k)
    d.line([(x, y) for a, x, y in zip(q, X, B_) if a > -.55], fill=(120, 78, 74, 255), width=8, joint='curve'); c = (190, 146, 122, 255); d.line([(150, 196), (210, 158), (330, 142), (470, 152), (570, 186)], fill=c, width=10, joint='curve'); d.line([(176, 116), (240, 96), (330, 90)], fill=c, width=8, joint='curve'); return i
def sombrancelha(): i = Image.new('RGBA', (600, 160), (0, 0, 0, 0)); ImageDraw.Draw(i).polygon([(20, 128), (60, 76), (140, 46), (320, 36), (580, 34), (320, 66), (150, 80), (70, 118)], fill=(128, 52, 70, 255)); return i
def nariz(): i = Image.new('RGBA', (300, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(i); d.polygon([(150, 150), (206, 232), (190, 280), (150, 306), (110, 280), (94, 232)], fill=(206, 170, 140, 255)); d.line([(112, 282), (150, 308), (188, 282)], fill=(164, 116, 96, 255), width=12, joint='curve'); return i
def bico(): i = Image.new('RGBA', (300, 100), (0, 0, 0, 0)); ImageDraw.Draw(i).line([(20, 78), (80, 40), (150, 26), (220, 40), (280, 78)], fill=(128, 76, 70, 255), width=17, joint='curve'); return i
OLI, SOB, NAR, BIC = olho(), sombrancelha(), nariz(), bico()
def cor_rosto(p, n):
    x, y, z = p.T; ax = np.abs(x); fr = n[:, 1] < -.10; c = PELE * (.97 + .05 * ruido(p, 40))[:, None]; g = lambda a, b, l, h: np.exp(-((ax - a) / l) ** 2 - ((z - b) / h) ** 2)[:, None]
    c = c * (1 - .16 * ss(.060, .080, ax)[:, None] * (y < .02)[:, None]); c = c + A3(8, -13, -12) * g(.044, 1.556, .015, .009) * .9; c = c + A3(10, 12, 12) * (g(0, 1.505, .012, .008) + g(0, 1.625, .040, .018)) * .8; c = c * (1 - .10 * g(.034, 1.604, .024, .010)); c = np.where((z < 1.497)[:, None], c * .74, c); c = c * (1 - .12 * ss(1.512, 1.498, z) * ss(.02, .05, ax))[:, None]
    ore = (ax > .078) & (y > -.012) & (z > 1.53) & (z < 1.625); c = np.where((ore & (np.hypot((y - .016) / .010, (z - 1.580) / .018) < 1))[:, None], c * A3(.74, .60, .58), c)
    for s in (1, -1): c = decalque(c, p, OLI, s * (OX + .0010), OZ - .0006, 0.0700, .0438, fr, inv=s < 0); c = decalque(c, p, SOB, s * .0385, OZ + .0305, .046, .0123, fr, inv=s < 0)
    c = decalque(c, p, NAR, 0, 1.5520, .0225, .0300, fr); return decalque(c, p, BIC, 0, 1.5225, .0300, .0100, fr)
B.peca('rosto', v, f, lambda p: {'spine.005': 1} if p[2] > 1.50 else esp(p[2]), cor_rosto, plano=.2, alvo=(face, 3.3), ao=.22, liso=lambda p: (.92 * float(ss(1.492, 1.505, p[2]) * ss(.010, -.03, p[1])), p - A3(0, .08, 1.575)))
# ── cabelo da foto: risca do lado, topo penteado pra cima e pro lado, duas mechas compridas na frente da orelha, ponta espetada pra fora
C, R = (0, -.006, 1.650), (.088, .106, .096); r_ = np.random.default_rng(7); u_ = r_.uniform; L = []; PA = -20
for i, a in enumerate((-19, -13, -4, 6, 16, 26)): L.append(([(a, 17, .003), (a + 10, 27 + 2 * i, .018 + .002 * i), (a + 28, 41 + 2 * i, .032), (a + 50, 49 + i, .040), (a + 76, 40 + 2 * i, .058 + u_(0, .012))], .040, .015, 3))      # da risca pra direita, deitada, subindo da testa
for a, e in ((-21, 30), (-16, 44), (-4, 56)): L.append(([(a, e, .016), (a + 16, e + 12, .034), (a + 46, e + 20, .042), (a + 88, 66, .044), (a + 122, 54, .058)], .052, .016, 3))
for i, a in enumerate((-22, -32, -43)): L.append(([(a, 19, .004), (a - 7, 36, .020), (a - 20, 52, .032), (a - 44, 58, .040), (a - 66, 48, .056)], .042, .016, 3))
for s, k in ((1, 40), (-1, 42)):                                          # mechas da frente
    L.append(([(s * 24 if s > 0 else -23, 46, .024), (s * (k - 1), 28, .030), (s * (k + 7), 4, .020), (s * (k + 9), -22, .010), (s * (k + 2), -50, .013)], .044, .015, 3)); L.append(([(s * 34, 50, .026), (s * 52, 28, .030), (s * 60, 2, .022), (s * 61, -20, .012), (s * 55, -43, .015)], .046, .016, 3))
    for a, e0, e1, lf in ((68, 40, -20, .030), (82, 36, -14, .034), (96, 38, -20, .030)): L.append(([(s * a * .7, 66, .022), (s * a, e0, .030), (s * (a + 1), 14, .022), (s * (a + 4), e1, lf)], .054, .016, 4))   # por cima da orelha
    for a, e0, e1, lf, lg in ((70, 48, 34, .066, .036), (78, 30, 14, .062, .040), (92, 34, 22, .074, .040), (84, 12, -4, .056, .038), (100, 14, -2, .066, .040), (106, 44, 42, .066, .038), (112, -4, -20, .050, .040), (118, 20, 8, .066, .040)): L.append(([(s * (a - 26), e0 + 22, .016), (s * (a - 10), e0 + 10, .032), (s * a, e0, .040), (s * (a + 9), e1 + u_(-3, 3), lf)], lg, .014, 4))   # espetos do lado
L += [([(34, 58, .026), (30, 36, .034), (33, 12, .024), (35, -8, .016)], .020, .010, 3), ([(-20, 24, .010), (-26, 15, .018), (-27, 5, .018), (-22, -5, .017)], .015, .009, 2)]
for a, e, k in ((-60, 70, .062), (-10, 74, .056), (35, 72, .070), (80, 72, .060), (125, 66, .062), (-110, 66, .058), (170, 70, .056)): L.append(([(a * .6 + 12, 56, .022), (a * .8 + 6, 70, .034), (a, 76, .044), (a + 8, e, k)], .038, .015, 3))   # pontas do topo
for i, a in enumerate(np.linspace(112, 248, 7)): L.append(([(180 + (a - 180) * .4, 74, .020), (a, 48, .034), (a + u_(-5, 5), 24, .036), (a + u_(-9, 9), 2 + u_(-6, 6), .058 + u_(0, .012))], .066, .018, 4))
for i, a in enumerate(np.linspace(104, 256, 8)): L.append(([(a, 40, .022), (a, 16, .028), (a + u_(-5, 5), -8, .024), (a + u_(-9, 9), -28 + u_(-5, 5), .038 + u_(0, .012))], .060, .017, 4))
for i, a in enumerate(np.linspace(116, 244, 7)): L.append(([(a, 4, .010), (a, -20, .012), (a + u_(-5, 5), -44, .008), (a + u_(-8, 8), -64 + u_(-5, 5), .014)], .044, .013, 3))
RIS, BRI = A3(128, 54, 72), A3(208, 128, 144); V, F, tin = madeixas(C, R, L)
def cor_cab(p, n): k = np.clip(np.hypot(p[:, 0] / .150, (p[:, 1] + .006) / .175) ** 2 * 1.25 - .55, 0, 1)[:, None]; return tin(p, CAB * (1 - k) + A3(212, 150, 162) * k, RIS, BRI, larg=.055)
B.peca('cabelo', V, F, lambda p: {'spine.005': 1}, cor_cab, ao=.36)
z0 = lambda a: 1.640 if abs((a + math.pi) % (2 * math.pi) - math.pi) < .95 else 1.545 if abs((a + math.pi) % (2 * math.pi) - math.pi) > 1.9 else 1.605
V, F = casca((0, -.004, 1.652), (.088, .100, .094), z0); B.peca('couro', V, F, lambda p: {'spine.005': 1}, lambda p, n: np.where(((p[:, 1] < -.030) & (p[:, 2] < 1.684 - 6 * np.clip(np.abs(p[:, 0]) - .035, 0, 1) ** 2 * 6))[:, None], PELE * (.985 + .05 * ruido(p, 40))[:, None], tec(p, CAB * .62)), dens=1.2, ao=.10, liso=lambda p: (.92 if p[1] < -.02 and p[2] < 1.70 else 0, p - A3(0, .08, 1.575)))
# ── camisa: tronco do modelo; braço de fora, pele
Dt = dn('81', lambda c: np.abs(c[:, 0]) < H[0] + .007); v, f = reduz(Dt.V, Dt.F, 1350, solda=.0004); v_t, f_t = v, f; wt = pesos('81'); GO = j('Neck')[2] + .004
def dez(): i = Image.new('RGBA', (220, 270), (0, 0, 0, 0)); d = ImageDraw.Draw(i); c = (188, 58, 94, 255); d.polygon([(10, 10), (84, 10), (84, 260), (42, 260), (42, 26), (10, 26)], fill=c); d.rectangle((106, 10, 208, 260), fill=c); d.rectangle((144, 28, 172, 234), fill=(0, 0, 0, 0)); return i
def selo(): i = Image.new('RGBA', (200, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(i); c = (188, 58, 94, 255); d.polygon([(10, 20), (86, 20), (86, 220), (46, 220), (56, 40), (10, 40)], fill=c); d.rectangle((100, 20, 188, 220), fill=c); d.polygon([(118, 20), (140, 20), (126, 110), (150, 220), (128, 220), (108, 120)], fill=(236, 236, 238, 255)); return i
n10, SEL = dez(), selo(); nm = letra('MIFI', (188, 58, 94, 255), 'i', 150); y0 = .015
def risca(ax, z, pts):                                                    # distância até uma linha desenhada (|x|, z, meia largura) → máscara
    m = np.zeros(len(z), bool)
    for (a, b, r), (c, d, q) in zip(pts, pts[1:]): e = A3(c - a, d - b); k = np.clip(((ax - a) * e[0] + (z - b) * e[1]) / (e @ e), 0, 1); m |= np.hypot(ax - a - e[0] * k, z - b - e[1] * k) < r + (q - r) * k
    return m
OMB = [(.113, 1.470, .0055), (.112, 1.436, .0055), (.0945, 1.408, .0060), (.110, 1.384, .0060), (.128, 1.350, .0055), (.121, 1.290, .0070), (.131, 1.238, .0060), (.156, 1.180, .0085)]
def jersey(p, n):                                                         # branca, linha preta do ombro à cintura e a que fecha por baixo do número
    x, y, z = p.T; ax = np.abs(x); c = tec(p, BRA); fr = y < y0; m = risca(ax, z, OMB) | risca(ax, z, [(.0945, 1.408, .0050), (.071, 1.385, .0015)]) | risca(ax, z, [(.060, 1.134, .0010), (.094, 1.102, .0050), (.126, 1.080, .0075), (.160, 1.062, .0085)])
    c = np.where(m[:, None], tec(p, PRE), c); c = np.where(((z > .934) & (z < .938))[:, None], c * .84, c); c = decalque(c, p, n10, 0, 1.222, .134, .165, fr); c = decalque(c, p, nm, 0, 1.350, .130, .036, ~fr, inv=True); return decalque(c, p, n10, 0, 1.205, .168, .206, ~fr, inv=True)
def cor_tronco(p, n):
    x, y, z = p.T; ax = np.abs(x); c = jersey(p, n); pe = PELE * (.95 + .07 * ruido(p, 40))[:, None]; dec = 1.454 - .062 * np.clip(1 - ax / .036, 0, 1) * (y < y0); c = np.where((np.abs(z - dec) < .0085)[:, None] & (ax < .058)[:, None], tec(p, PRE), c); c = np.where((z > dec)[:, None] & ((ax < .058) | (z > 1.478))[:, None], pe * .92, c); return np.where((ax > S[0] + .105)[:, None], tec(p, SEG), np.where((ax > S[0] - .010)[:, None] & (z < 1.50)[:, None] & (z > S[2] - .12)[:, None], tec(p, BRA), c))
B.peca('tronco', v, f, wt, cor_tronco, dens=1.15, plano=.3)
dB = (E - S) / np.linalg.norm(E - S); d2 = (H - E) / np.linalg.norm(H - E); ts = [-.075, -.040, .0, .045, .095, .135, .150, .146]; rs = [.040, .060, .072, .070, .070, .073, .074, .050]; pm = tubo([S + dB * a + A3(0, -.004, -.012) for a in ts], rs, 14); wm = [mist(('spine.003', .3), ('shoulder.L', .7)), mist(('shoulder.L', .7), ('upper_arm.L', .3)), mist(('shoulder.L', .25), ('upper_arm.L', .75))] + [{'upper_arm.L': 1}] * 5
def cor_manga(p, n): a = np.abs(p[:, 0]) - S[0]; return np.where(((a > .122) & (a < .136))[:, None], tec(p, PRE), np.where((a > .147)[:, None], tec(p, BRA * .8), tec(p, BRA)))
V, F = grade(pm, tampa=(1, 0)); B.par('manga', V, orienta(V, F, eixo_de(pm)), [w for w in wm for _ in range(14)], cor_manga, dens=.9)
q = np.linspace(.02, 2 * math.pi - .02, 17); go = [np.array(anel(z, a, b, .030, q, 2)) for z, a, b in ((1.414, .074, .070), (1.464, .066, .062), (1.468, .060, .056), (1.430, .058, .054))]
tt = arvore(v_t, f_t)
for g, k in zip(go, (.005, .010, .004, .001)):
    rr = []; dd = []
    for i, p in enumerate(g):
        d_ = (p - A3(0, .030, 0)) * (1, 1, 0); d_ /= np.linalg.norm(d_); c_ = A3(0, .030, p[2]); h = tt.ray_cast(Vector(c_ + d_ * .125), Vector(-d_), .2)[0]
        rr.append(np.clip(np.linalg.norm(np.array(h) - c_) if h is not None else .07, .052, .086)); dd.append((c_, d_))
    rr = ndi.uniform_filter1d(ndi.median_filter(rr, 5, mode='nearest'), 3, mode='nearest') + k + .003; g[:] = [c_ + d_ * r for (c_, d_), r in zip(dd, rr)]
    g[:, 2] -= .034 * np.maximum(0, np.cos(q)) ** 2
V, F = grade(go, False); B.peca('gola', V, orienta(V, F, lambda m: m * (0, 0, 1) + (0, .03, -.02)), lambda p: esp(1.40), lambda p, n: np.where((p[:, 2] + .034 * np.maximum(0, np.cos(np.arctan2(p[:, 0], .030 - p[:, 1]))) ** 2 < 1.442)[:, None], tec(p, PRE), tec(p, ROS)))
# ── calção, perna, meião e chuteira: malha do modelo, cor do uniforme
Dc = dn('77'); v, f = reduz(Dc.V, Dc.F, 900, solda=.0004); jz = j('LeftLeg')[2]; ZC = .32 * K
def cor_perna(p, n):
    l = Dc.perto(p).mean(1); so = np.clip(l / 118, .80, 1.06); x, y, z = p.T; c = np.where((z > ZC)[:, None], tec(p, BRA) * so[:, None], PELE * (.93 + .08 * ruido(p, 40))[:, None]); c[(z > ZC + .016) & (z < ZC + .027)] = PRE; me = z < jz - .035; c[me] = tec(p[me], BRA * .97); c[(z > jz - .066) & (z < jz - .050)] = PRE; c[(z > jz - .040) & (z < jz - .035)] *= .8
    return decalque(c, p, SEL, .128, ZC + .062, .036, .043, (y < .02) & (z > ZC))
B.peca('pernas', v, f, pesos('77'), cor_perna, dens=.8)
def cor_chut(p, n):
    l = Ds.perto(p).mean(1); x, y, z = p.T; c = A3(212, 212, 216) + l[:, None] * .14; c = np.where((z < .012)[:, None], A3(150, 150, 156), c); lad = np.abs(n[:, 0]) > .55; r = np.mod((y + z * .7) / .030, 1) < .30; c = np.where((lad & r & (z > .024) & (z < .075) & (y > -.110) & (y < .010))[:, None], ROS, c); la = (n[:, 2] > .30) & (y > -.120) & (y < -.030) & (np.mod(y / .016, 1) < .28); return np.where(la[:, None], A3(150, 150, 158), c)
Ds = dn('79'); v, f = reduz(Ds.V, Ds.F, 560, solda=.0004); B.peca('chuteira', v, f, pesos('79'), cor_chut, dens=.9)
q = tubo([H - d2 * .009, H - d2 * .002, H + d2 * .006, H + d2 * .018], [(.026, .019), (.0285, .0215), (.0285, .021), (.031, .021)], 10); V, F = grade(q); B.par('pulso', V, orienta(V, F, eixo_de(q)), lambda p: mist(('forearm.L', .5), ('hand.L', .5)), lambda p, n: tec(p, SEG))
B.maos(SEG, SEG); B.rosto_vivo(t, dict(x=OX, z=OZ, rx=RX_, rz=RZ_, dy=.0050), dict(z=1.5245, hw=.0125, curva=-.0024), PELE * .91, (38, 24, 26), (92, 40, 42)); B.fecha()
