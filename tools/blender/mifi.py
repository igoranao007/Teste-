# MIFI (31/12, diretor): corpo e rosto do Isagi (rocklee.ff, CC-BY-4.0) vestidos como na imagem dele: cabelo ondulado em mechas, olho preto de cílio pesado, uniforme 9 de ombro listrado, munhequeira.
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
PELE, PRE, VER, CAB = A3(242, 204, 174), A3(26, 24, 29), A3(150, 26, 38), A3(92, 50, 50); tec = lambda p, c, f=70: c * (.92 + .13 * ruido(p, f) + .04 * np.sin(p[:, 0] * 70 + p[:, 2] * 45 + 3 * ruido(p, 12)))[:, None]
# ── rosto: malha do modelo, queixo mais fino; tudo pintado aqui (olho preto grande de cílio pesado, sobrancelha fina, nariz de traço)
De = dn('73'); v, f = reduz(De.V, De.F, 1050, solda=.0004); kx = np.interp(v[:, 2], [1.486, 1.496, 1.515, 1.545, 1.580], [1, .86, .88, .95, 1]); v[:, 0] *= np.where(v[:, 1] < .035, kx, 1); t = arvore(v, f); m = v[f].mean(1); face = (np.abs(m[:, 0]) < .082) & (m[:, 2] > 1.492) & (m[:, 1] < .0); OX, OZ, RX_, RZ_ = .0365, 1.5865, .0226, .0126
def olho():                                                               # 1 cm = 100 px; lado de fora = direita
    w, h = 720, 520; i = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(i); cx, cy = 340, 270; q = np.linspace(-1, 1, 41); ar = np.sqrt(1 - np.abs(q) ** 2.4); X = cx + q * 232; T = cy - 150 * ar - 14 * q; B_ = cy + 128 * ar - 14 * q; fo = [*zip(X, T), *zip(X[::-1], B_[::-1])]
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon(fo, fill=255); g = Image.new('RGBA', (w, h), (236, 230, 228, 255)); e = ImageDraw.Draw(g); e.rectangle((0, 0, w, cy - 66), fill=(196, 182, 186, 255)); e.ellipse((cx - 172, cy - 190, cx + 142, cy + 132), fill=(16, 11, 15, 255)); e.chord((cx - 104, cy - 30, cx + 74, cy + 104), 20, 160, fill=(84, 34, 44, 255)); e.ellipse((cx - 84, cy - 92, cx - 34, cy - 42), fill=(250, 246, 246, 255)); e.ellipse((cx + 18, cy + 34, cx + 40, cy + 56), fill=(208, 180, 184, 255)); i.paste(g, (0, 0), m)
    k = (20, 13, 17, 255); up = [(x, y - 6 - 20 * (.35 + .65 * (a + 1) / 2) - (10 if a > .4 else 0)) for a, x, y in zip(q, X, T)]; dn_ = [(x, y + 12 + 6 * (a + 1)) for a, x, y in zip(q, X, T)]; d.polygon(up + dn_[::-1], fill=k)
    for a, b_, c in (((548, 176), (626, 132), (580, 214)), ((562, 206), (640, 184), (582, 246)), ((566, 236), (622, 242), (572, 272)), ((500, 134), (566, 66), (534, 166)), ((440, 112), (476, 46), (476, 128))): d.polygon([a, b_, c], fill=k)
    d.line([(x, y + 3) for a, x, y in zip(q, X, B_) if a > -.25], fill=k, width=11, joint='curve')
    for a, b_, c in (((520, 334), (574, 376), (498, 356)), ((478, 366), (512, 420), (454, 380)), ((428, 384), (444, 434), (404, 390))): d.polygon([a, b_, c], fill=k)
    d.line([(150, 92), (240, 58), (350, 48), (460, 66)], fill=(176, 122, 104, 255), width=9, joint='curve'); return i
def sombrancelha(): i = Image.new('RGBA', (600, 220), (0, 0, 0, 0)); ImageDraw.Draw(i).polygon([(30, 176), (150, 118), (300, 66), (440, 50), (580, 92), (440, 78), (310, 100), (170, 156), (50, 206)], fill=(44, 24, 28, 255)); return i
def nariz(): i = Image.new('RGBA', (300, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(i); c = (188, 128, 106, 255); d.polygon([(150, 20), (206, 250), (196, 306), (150, 316), (176, 250)], fill=(224, 176, 148, 255)); d.line([(176, 210), (204, 268), (186, 308)], fill=c, width=13, joint='curve'); d.line([(116, 318), (150, 332), (184, 318)], fill=(150, 92, 78, 255), width=15, joint='curve'); return i
OLI, SOB, NAR = olho(), sombrancelha(), nariz()
def cor_rosto(p, n):
    x, y, z = p.T; ax = np.abs(x); fr = n[:, 1] < -.10; c = PELE * (.97 + .05 * ruido(p, 40))[:, None]; g = lambda a, b, l, h: np.exp(-((ax - a) / l) ** 2 - ((z - b) / h) ** 2)[:, None]
    c = c * (1 - .16 * ss(.060, .080, ax)[:, None] * (y < .02)[:, None]); c = c + A3(8, -13, -12) * g(.044, 1.556, .015, .009) * .9; c = c + A3(10, 12, 12) * (g(0, 1.505, .012, .008) + g(0, 1.625, .040, .018)) * .8; c = c * (1 - .10 * g(.034, 1.604, .024, .010)); c = np.where((z < 1.497)[:, None], c * .74, c); c = c * (1 - .12 * ss(1.512, 1.498, z) * ss(.02, .05, ax))[:, None]
    ore = (ax > .078) & (y > -.012) & (z > 1.53) & (z < 1.625); c = np.where((ore & (np.hypot((y - .016) / .010, (z - 1.580) / .018) < 1))[:, None], c * A3(.74, .60, .58), c)
    for s in (1, -1): c = decalque(c, p, OLI, s * (OX + .0010), OZ - .0006, 0.0700, .0438, fr, inv=s < 0); c = decalque(c, p, SOB, s * .0385, OZ + .0225, .054, .0198, fr, inv=s < 0)
    c = decalque(c, p, NAR, 0, 1.5575, .0225, .0300, fr); return np.where((fr & (ax < .009) & (np.abs(z - 1.5185) < .0016))[:, None], c * .82, c)
B.peca('rosto', v, f, lambda p: {'spine.005': 1} if p[2] > 1.50 else esp(p[2]), cor_rosto, plano=.2, alvo=(face, 3.3), ao=.22, liso=lambda p: (.92 * float(ss(1.492, 1.505, p[2]) * ss(.010, -.03, p[1])), p - A3(0, .08, 1.575)))
# ── cabelo da imagem: comprido em camadas, partido, ondulado, pontas virando pra fora; por baixo a nuca preta
C, R = (0, -.006, 1.650), (.090, .108, .098); r_ = np.random.default_rng(12); u_ = r_.uniform; L = []
for i, a in enumerate(np.linspace(100, 260, 9)): L.append(([(180 + (a - 180) * .5, 74, .006), (a, 40, .022), (a + u_(-5, 5), 4, .024), (a + u_(-8, 8), -26, .018), (a + u_(-12, 12), -52 + u_(-8, 8), .040 + u_(0, .016))], .088, .022, 4))
for i, a in enumerate(np.linspace(122, 238, 6)): L.append(([(180 + (a - 180) * .5, 80, .012), (a, 50, .034), (a + u_(-6, 6), 18, .036), (a + u_(-9, 9), -8, .034), (a + u_(-14, 14), -28 + u_(-6, 6), .056 + u_(0, .014))], .082, .020, 5))
for s, pr in ((1, 12), (-1, 2)):                                          # lados: três camadas
    for a, e, lf, lg in ((104, -50, .050, .076), (88, -60, .046, .072), (74, -48, .044, .064)): L.append(([(pr + s * 22, 80, .008), (s * a * .80, 46, .024), (s * a, 12, .024), (s * (a + 2), -20, .016), (s * (a + 10 + u_(-4, 4)), e, lf)], lg, .018, 5))
    for a, e, lf, lg in ((98, -24, .058, .070), (80, -32, .050, .064)): L.append(([(pr + s * 14, 84, .014), (s * a * .74, 54, .036), (s * a, 24, .038), (s * (a + 3), -2, .032), (s * (a + 16), e, lf)], lg, .017, 7))
    L.append(([(pr + s * 6, 80, .012), (pr + s * 26, 58, .030), (s * 50, 36, .034), (s * 62, 8, .024), (s * 65, -20, .014), (s * 74, -46, .030)], .062, .018, 4)); L.append(([(pr + s * 3, 78, .012), (pr + s * 12, 62, .030), (s * 34, 44, .036), (s * 48, 22, .028), (s * 52, 0, .018), (s * 60, -18, .028)], .058, .017, 5))
    L.append(([(pr + s * 1, 76, .010), (pr + s * 6, 60, .026), (s * 21, 42, .032), (s * 34, 18, .024), (s * 44, -8, .014), (s * 54, -34, .024)], .052, .015, 5))
    L.append(([(pr + s * 4, 86, .012), (s * 40, 70, .034), (s * 78, 52, .040), (s * 100, 34, .044), (s * 112, 18, .062)], .060, .018, 5))
L += [([(8, 78, .012), (0, 60, .030), (-9, 42, .036), (-15, 20, .028), (-14, -4, .018), (-6, -22, .016)], .046, .014, 5), ([(10, 77, .013), (13, 58, .032), (17, 42, .036), (20, 20, .028), (19, 0, .018), (12, -14, .018)], .040, .013, 5), ([(4, 77, .012), (-10, 60, .030), (-24, 42, .036), (-33, 18, .026), (-37, -6, .016), (-34, -26, .018)], .040, .013, 5), ([(6, 84, .010), (-10, 66, .036), (-30, 50, .044), (-44, 40, .054), (-52, 33, .070)], .030, .012, 4), ([(170, 84, .014), (150, 70, .036), (128, 56, .046), (112, 46, .064)], .048, .015, 4), ([(190, 84, .014), (212, 70, .036), (234, 56, .046), (250, 46, .064)], .048, .015, 4)]
RIS, BRI = A3(46, 24, 27), A3(146, 88, 80); V, F, tin = madeixas(C, R, L); B.peca('cabelo', V, F, lambda p: {'spine.005': 1}, lambda p, n: tin(p, CAB, RIS, BRI), ao=.40)
z0 = lambda a: 1.636 if abs((a + math.pi) % (2 * math.pi) - math.pi) < .95 else 1.555 if abs((a + math.pi) % (2 * math.pi) - math.pi) > 1.9 else 1.60
V, F = casca((0, -.004, 1.652), (.088, .100, .094), z0); B.peca('couro', V, F, lambda p: {'spine.005': 1}, lambda p, n: np.where(((p[:, 1] < -.030) & (p[:, 2] < 1.697 - .30 * np.abs(p[:, 0])))[:, None], PELE * (.97 + .05 * ruido(p, 40))[:, None], tec(p, CAB * .48)), dens=1.2, ao=.12)
L2 = [([(a, 6, .002), (a, -30, .004), (a + u_(-5, 5), -66, .000), (a + u_(-10, 10), -104 + abs(a - 180) * .62 + u_(-8, 8), .006)], .046, .012, 3) for a in np.linspace(104, 256, 10)]; V, F, ti2 = madeixas((0, -.008, 1.650), (.080, .096, .092), L2); B.peca('nuca', V, F, lambda p: {'spine.005': 1}, lambda p, n: ti2(p, A3(38, 24, 29), A3(14, 9, 12), A3(74, 46, 52)), dens=.7, ao=.35)
# ── camisa: tronco do modelo; braço de fora, pele
Dt = dn('81', lambda c: np.abs(c[:, 0]) < H[0] + .007); v, f = reduz(Dt.V, Dt.F, 1350, solda=.0004); v_t, f_t = v, f; wt = pesos('81'); GO = j('Neck')[2] + .004
def logo(): i = Image.new('RGBA', (240, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(i); w, b = (238, 236, 230, 255), (18, 18, 20, 255); d.polygon([(8, 150), (150, 8), (222, 150)], fill=b); d.polygon([(28, 142), (146, 24), (166, 64), (122, 142)], fill=w); d.polygon([(140, 142), (174, 80), (206, 142)], fill=w); d.text((120, 190), 'MIFI', font=FT('i', 58), fill=b, anchor='mm'); return i
def pufa(): i = Image.new('RGBA', (240, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(i); w, b = (236, 232, 220, 255), (18, 18, 20, 255); q = lambda k: [(120 + (x - 120) * k, 150 + (y - 150) * k) for x, y in ((20, 30), (90, 10), (120, 24), (150, 10), (220, 30), (212, 210), (120, 290), (28, 210))]; d.polygon(q(1), fill=b); d.polygon(q(.92), fill=w); d.ellipse((92, 40, 148, 96), fill=(198, 160, 70, 255)); d.polygon([(100, 96), (140, 96), (132, 150), (150, 170), (90, 170), (108, 150)], fill=(198, 160, 70, 255)); d.text((120, 214), 'PUFA', font=FT('i', 62), fill=b, anchor='mm'); return i
def crista(): i = Image.new('RGBA', (200, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(i); w, b = (238, 236, 230, 255), (18, 18, 20, 255); d.polygon([(10, 20), (100, 2), (190, 20), (180, 130), (100, 184), (20, 130)], fill=b); d.polygon([(24, 32), (100, 16), (176, 32), (166, 122), (100, 168), (34, 122)], fill=w); d.polygon([(100, 34), (154, 60), (118, 74), (146, 104), (100, 146), (58, 104), (84, 78), (48, 58)], fill=(172, 34, 42, 255)); [d.rectangle((16 + 42 * k, 202, 58 + 42 * k, 246), fill=(b, w, (172, 34, 42, 255), w)[k]) for k in range(4)]; return i
n9 = letra('9', (244, 243, 240, 255), 'i', 320, 20, (16, 16, 18, 255)); nm = letra('MIFI', (244, 243, 240, 255), 'i', 150, 9, (16, 16, 18, 255)); LG, PU, CR = logo(), pufa(), crista(); y0 = .015
def jersey(p, n):                                                         # peito liso em escudo, faixa preta em arco, listras deitadas acompanhando o ombro, costura preta do lado
    x, y, z = p.T; ax = np.abs(x); c = tec(p, VER); pt = tec(p, PRE); fr = y < y0; yo = np.where(fr, 1.392, 1.350) - .165 * np.clip((ax - .030) / .125, 0, 1) ** 2.1; om = z > yo; li = np.mod((z + .42 * ax - 1.402) / .0245, 1) < .46
    c = np.where((om & li)[:, None], pt, c); c = np.where(((np.abs(z - yo) < .0085) | ((ax > .147) & (ax < .160)))[:, None], pt, c); c = np.where((z < .930)[:, None], pt, c); c = np.where(((z > .934) & (z < .938))[:, None], tec(p, VER * .7), c)
    c = decalque(c, p, LG, -.074, 1.236, .066, .066, fr); c = decalque(c, p, PU, .004, 1.292, .054, .068, fr); c = decalque(c, p, CR, .076, 1.262, .046, .060, fr); c = decalque(c, p, n9, 0, 1.128, .140, .175, fr); c = decalque(c, p, nm, 0, 1.302, .150, .042, ~fr, inv=True); return decalque(c, p, n9, 0, 1.155, .180, .215, ~fr, inv=True)
def cor_tronco(p, n):
    x, y, z = p.T; ax = np.abs(x); c = jersey(p, n); pe = PELE * (.95 + .07 * ruido(p, 40))[:, None]; dec = 1.454 - .062 * np.clip(1 - ax / .036, 0, 1) * (y < y0); c = np.where((z > dec)[:, None] & ((ax < .058) | (z > 1.478))[:, None], pe * .92, c); br = ax > S[0] + .050; c = np.where(br[:, None], pe, c); pu = (x > H[0] - .052) & (x < H[0] - .008); c = np.where(pu[:, None], np.where((np.mod((x - H[0]) / .014, 1) < .25)[:, None], PRE, VER * .9), c); return c
B.peca('tronco', v, f, wt, cor_tronco, dens=1.15, plano=.3)
dB = (E - S) / np.linalg.norm(E - S); d2 = (H - E) / np.linalg.norm(H - E); ts = [-.075, -.040, .0, .045, .095, .135, .150, .146]; rs = [.052, .068, .073, .070, .070, .073, .074, .050]; pm = tubo([S + dB * a + A3(0, -.004, -.012) for a in ts], rs, 14); wm = [mist(('spine.003', .3), ('shoulder.L', .7)), mist(('shoulder.L', .7), ('upper_arm.L', .3)), mist(('shoulder.L', .25), ('upper_arm.L', .75))] + [{'upper_arm.L': 1}] * 5
V, F = grade(pm, tampa=(1, 0)); B.par('manga', V, orienta(V, F, eixo_de(pm)), [w for w in wm for _ in range(14)], lambda p, n: np.where((np.abs(p[:, 0]) - S[0] > .128)[:, None], tec(p, PRE), jersey(p, n)), dens=.9)
q = np.linspace(.30, 2 * math.pi - .30, 17); go = [np.array(anel(z, a, b, .030, q, 2)) for z, a, b in ((1.414, .074, .070), (1.464, .066, .062), (1.468, .060, .056), (1.430, .058, .054))]
tt = arvore(v_t, f_t)
for g, k in zip(go, (.005, .010, .004, .001)):
    rr = []; dd = []
    for i, p in enumerate(g):
        d_ = (p - A3(0, .030, 0)) * (1, 1, 0); d_ /= np.linalg.norm(d_); c_ = A3(0, .030, p[2]); h = tt.ray_cast(Vector(c_ + d_ * .125), Vector(-d_), .2)[0]
        rr.append(np.clip(np.linalg.norm(np.array(h) - c_) if h is not None else .07, .052, .086)); dd.append((c_, d_))
    rr = ndi.uniform_filter1d(ndi.median_filter(rr, 5, mode='nearest'), 3, mode='nearest') + k + .003; g[:] = [c_ + d_ * r for (c_, d_), r in zip(dd, rr)]
    g[:, 2] -= .034 * np.maximum(0, np.cos(q)) ** 2
V, F = grade(go, False); B.peca('gola', V, orienta(V, F, lambda m: m * (0, 0, 1) + (0, .03, -.02)), lambda p: esp(1.40), lambda p, n: tec(p, PRE * 1.15))
# ── calção, perna, meião e chuteira: malha do modelo, cor do uniforme
Dc = dn('77'); v, f = reduz(Dc.V, Dc.F, 900, solda=.0004); jz = j('LeftLeg')[2]; ZC = .32 * K
def cor_perna(p, n): l = Dc.perto(p).mean(1); so = np.clip(l / 118, .70, 1.12); z = p[:, 2]; ax = np.abs(p[:, 0]); c = np.where((z > ZC)[:, None], tec(p, A3(38, 37, 42)) * so[:, None], PELE * (.93 + .08 * ruido(p, 40))[:, None]); sg = np.sign(p[:, 0]); an_ = np.abs(np.arctan2(p[:, 1] - .012, sg * p[:, 0] - .085)); fx = (z > ZC) & (an_ < .30) & (ax > .10); c[fx] = tec(p[fx], VER); c[(z > ZC) & (an_ >= .30) & (an_ < .40) & (ax > .10)] = (214, 208, 204); c[(z > ZC) & (z < ZC + .012)] = VER; me = z < jz - .035; c[me] = tec(p[me], VER); c[me & (z > jz - .075) & (np.mod((z - jz) / .016, 1) < .5)] = PRE; return c
B.peca('pernas', v, f, pesos('77'), cor_perna, dens=.8)
Ds = dn('79'); v, f = reduz(Ds.V, Ds.F, 560, solda=.0004); B.peca('chuteira', v, f, pesos('79'), lambda p, n: (lambda l: np.where((p[:, 2] < .016)[:, None], A3(214, 208, 198), A3(18, 17, 20) + l[:, None] * A3(.36, .30, .31)))(Ds.perto(p).mean(1)), dens=.9)
q = tubo([H - d2 * .009, H - d2 * .002, H + d2 * .006, H + d2 * .018], [(.026, .019), (.0285, .0215), (.0285, .021), (.031, .021)], 10); V, F = grade(q); B.par('pulso', V, orienta(V, F, eixo_de(q)), lambda p: mist(('forearm.L', .5), ('hand.L', .5)), lambda p, n: np.tile(PELE * .96, (len(p), 1)))
B.maos(PELE * .97, np.clip(PELE * 1.06, 0, 255)); B.rosto_vivo(t, dict(x=OX, z=OZ, rx=RX_, rz=RZ_, dy=.0050), dict(z=1.5270, hw=.0135), PELE * .95, (20, 13, 17), (128, 48, 50)); B.fecha()
