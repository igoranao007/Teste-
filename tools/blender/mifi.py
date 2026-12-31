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
PELE, PRE, VER, CAB = A3(250, 222, 196), A3(24, 23, 27), A3(172, 34, 42), A3(104, 64, 47); tec = lambda p, c, f=70: c * (.90 + .16 * ruido(p, f) + .05 * np.sin(p[:, 0] * 70 + p[:, 2] * 45 + 3 * ruido(p, 12)))[:, None]
# ── rosto: do modelo; olho preto de cílio pesado, como na imagem
De = dn('73'); v, f = reduz(De.V, De.F, 1050, solda=.0004); t = arvore(v, f); m = v[f].mean(1); face = (np.abs(m[:, 0]) < .082) & (m[:, 2] > 1.50) & (m[:, 1] < .0); OX, OZ = .0372, 1.5895
def cilios():
    i = Image.new('RGBA', (400, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(i); c = (14, 12, 16, 255); d.ellipse((128, 62, 262, 226), fill=(16, 14, 20, 255)); d.ellipse((150, 88, 176, 116), fill=(235, 235, 240, 255))
    d.line([(60, 150), (96, 92), (150, 62), (214, 54), (276, 72), (330, 128), (352, 160)], fill=c, width=17, joint='curve')
    for a, b in (((300, 90), (344, 66)), ((322, 112), (374, 92)), ((334, 134), (388, 126)), ((268, 70), (298, 42))): d.line([a, b], fill=c, width=10)
    for a, b in (((304, 192), (334, 210)),): d.line([a, b], fill=c, width=7)
    d.line([(330, 160), (300, 200), (236, 226), (176, 222)], fill=c, width=6); return i
CI = cilios()
def cor_rosto(p, n):
    fr = n[:, 1] < -.12; r = np.zeros((len(p), 3)); r[fr] = De.frente(p[fr]); r[~fr] = De.perto(p[~fr]); tan = (np.abs(r - (201, 159, 130)).max(1) < 34) & (p[:, 2] > 1.555); r[tan] = PELE * .97; tan = (np.abs(r - (201, 159, 130)).max(1) < 40) & (p[:, 2] <= 1.555); r[tan] = PELE * .90; esc_ = (r.max(1) < 205) & ~fr; r[esc_] = PELE * .90; esc_ = (r.max(1) < 205) & ((p[:, 2] < 1.522) | ((p[:, 2] < 1.562) & (np.abs(p[:, 0]) > .030)) | (p[:, 2] > 1.624)); r[esc_] = PELE * .93; az = (r[:, 2] > r[:, 0] + 12) & fr; r[az] = np.where(r[az].mean(1)[:, None] > 150, A3(232, 232, 236), A3(18, 16, 22))
    for s in (1, -1): r = decalque(r, p, CI, s * OX, OZ + .002, .062, .040, fr, inv=s < 0)
    return r
B.peca('rosto', v, f, lambda p: {'spine.005': 1} if p[2] > 1.50 else esp(p[2]), cor_rosto, plano=.2, alvo=(face, 2.8), ao=.3, liso=lambda p: (.8 * float(ss(1.495, 1.51, p[2]) * ss(.0, -.03, p[1])), p - A3(0, .04, 1.58)))
# ── cabelo novo: mechas onduladas, volume dos lados, pontas pra fora, testa aberta no meio
C, R = (0, -.010, 1.652), (.092, .112, .098); r_ = np.random.default_rng(9); L = []
z0 = lambda a: 1.622 if abs((a + math.pi) % (2 * math.pi) - math.pi) < 1.0 else 1.55 if abs((a + math.pi) % (2 * math.pi) - math.pi) > 1.9 else 1.60
for i, a in enumerate(np.linspace(62, 298, 13)): L.append((a + r_.uniform(-6, 6), a + r_.uniform(-14, 14), 46, -46 + r_.uniform(-16, 8), .062, .020, .040 + r_.uniform(-.01, .016), 7))
for i, a in enumerate(np.linspace(40, 320, 12)): L.append((a + r_.uniform(-8, 8), a + r_.uniform(-18, 18), 66, -14 + r_.uniform(-12, 10), .060, .020, .034 + r_.uniform(-.01, .014), 9))
for i, a in enumerate(np.arange(0, 360, 45)): L.append((a + 20, a + r_.uniform(-20, 20) + 20, 88, 26 + r_.uniform(-8, 8), .062, .018, .022, 10))
L += [(8, 40, 74, 6, .050, .017, .014, 6), (14, 58, 70, -16, .048, .016, .016, 7), (30, 74, 66, -34, .046, .016, .026, 7), (-6, -34, 76, 8, .050, .017, .016, 6), (-14, -54, 70, -14, .050, .016, .016, 7), (-32, -74, 66, -36, .046, .016, .026, 7), (4, 26, 80, -4, .050, .015, .012, 6), (-3, -24, 80, -2, .050, .015, .012, 6), (0, 11, 82, -3, .044, .014, .012, 7), (3, -9, 84, 3, .042, .014, .014, -7)]
V, F = mechas(C, R, L)
def cor_cab(p, n): d = np.linalg.norm((p - C) / R, axis=1); a = np.arctan2(p[:, 0], -p[:, 1]); fio = ruido(np.stack([a * 9, d * 2, p[:, 2] * .8], 1), 11); k = .50 + .42 * ss(.98, 1.22, d) + .34 * fio; br = np.clip(1 - np.abs(p[:, 2] - 1.715 + .012 * np.sin(a * 7)) / .013, 0, 1) * (fio > .45); return CAB * k[:, None] * (1 - .45 * br[:, None]) + A3(206, 150, 118) * .45 * br[:, None]
B.peca('cabelo', V, F, lambda p: {'spine.005': 1}, cor_cab, ao=.5); V, F = casca((0, -.004, 1.652), (.088, .100, .094), z0); B.peca('couro', V, F, lambda p: {'spine.005': 1}, lambda p, n: np.where(((p[:, 1] < C[1]) & (p[:, 2] < np.maximum(1.706 - 3.2 * p[:, 0] ** 2, 1.686)) & (p[:, 1] < -.030))[:, None], PELE * .97, tec(p, CAB * .42)), dens=.6, ao=.12, liso=lambda p: (.8 if p[1] < -.03 else 0, p - A3(0, .04, 1.58)))
L2 = [(a, a + r_.uniform(-10, 10), -8, -118 + abs(a - 180) * .55 + r_.uniform(-10, 10), .040, .013, .008, 4) for a in np.linspace(118, 242, 8)]; V, F = mechas((0, -.012, 1.652), (.080, .098, .09), L2); B.peca('nuca', V, F, lambda p: {'spine.005': 1}, lambda p, n: tec(p, CAB * .36), dens=.8, ao=.4)
# ── camisa: tronco do modelo; braço de fora, pele
Dt = dn('81', lambda c: np.abs(c[:, 0]) < H[0] + .007); v, f = reduz(Dt.V, Dt.F, 1350, solda=.0004); v_t, f_t = v, f; wt = pesos('81'); GO = j('Neck')[2] + .004
def logo(): i = Image.new('RGBA', (240, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(i); w, b = (238, 236, 230, 255), (18, 18, 20, 255); d.polygon([(8, 150), (150, 8), (222, 150)], fill=b); d.polygon([(28, 142), (146, 24), (166, 64), (122, 142)], fill=w); d.polygon([(140, 142), (174, 80), (206, 142)], fill=w); d.text((120, 190), 'MIFI', font=FT('i', 58), fill=b, anchor='mm'); return i
def pufa(): i = Image.new('RGBA', (240, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(i); w, b = (236, 232, 220, 255), (18, 18, 20, 255); q = lambda k: [(120 + (x - 120) * k, 150 + (y - 150) * k) for x, y in ((20, 30), (90, 10), (120, 24), (150, 10), (220, 30), (212, 210), (120, 290), (28, 210))]; d.polygon(q(1), fill=b); d.polygon(q(.92), fill=w); d.ellipse((92, 40, 148, 96), fill=(198, 160, 70, 255)); d.polygon([(100, 96), (140, 96), (132, 150), (150, 170), (90, 170), (108, 150)], fill=(198, 160, 70, 255)); d.text((120, 214), 'PUFA', font=FT('i', 62), fill=b, anchor='mm'); return i
def crista(): i = Image.new('RGBA', (200, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(i); w, b = (238, 236, 230, 255), (18, 18, 20, 255); d.polygon([(10, 20), (100, 2), (190, 20), (180, 130), (100, 184), (20, 130)], fill=b); d.polygon([(24, 32), (100, 16), (176, 32), (166, 122), (100, 168), (34, 122)], fill=w); d.polygon([(100, 34), (154, 60), (118, 74), (146, 104), (100, 146), (58, 104), (84, 78), (48, 58)], fill=(172, 34, 42, 255)); [d.rectangle((16 + 42 * k, 202, 58 + 42 * k, 246), fill=(b, w, (172, 34, 42, 255), w)[k]) for k in range(4)]; return i
n9 = letra('9', (244, 243, 240, 255), 'i', 320, 20, (16, 16, 18, 255)); nm = letra('MIFI', (244, 243, 240, 255), 'i', 150, 9, (16, 16, 18, 255)); LG, PU, CR = logo(), pufa(), crista(); y0 = .015
def jersey(p, n):
    x, y, z = p.T; ax = np.abs(x); c = tec(p, VER); fr = y < y0; yo = 1.335 - .10 * np.clip((ax - .035) / .135, 0, 1) ** 1.7 + np.where(fr, 0, -.035); om = (z > yo) & (ax < .152); li = np.mod((ax - .062) / .026, 1) < .52; c = np.where((om & li & (ax > .055))[:, None], tec(p, PRE), c); c = np.where(((np.abs(z - yo) < .0075) & (ax < .155))[:, None], tec(p, PRE), c); c = np.where(((z < .932) | (om & (ax < .056)))[:, None], tec(p, PRE), c)
    c = decalque(c, p, LG, -.082, 1.232, .062, .062, fr); c = decalque(c, p, PU, 0, 1.262, .048, .060, fr); c = decalque(c, p, CR, .082, 1.238, .046, .060, fr); c = decalque(c, p, n9, 0, 1.120, .135, .165, fr); c = decalque(c, p, nm, 0, 1.300, .150, .042, ~fr, inv=True); return decalque(c, p, n9, 0, 1.155, .180, .215, ~fr, inv=True)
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
def cor_perna(p, n): l = Dc.perto(p).mean(1); so = np.clip(l / 118, .70, 1.12); z = p[:, 2]; ax = np.abs(p[:, 0]); c = np.where((z > ZC)[:, None], tec(p, A3(38, 37, 42)) * so[:, None], PELE * (.93 + .08 * ruido(p, 40))[:, None]); fx = (z > ZC) & (n[:, 0] * np.sign(p[:, 0]) > .80); c[fx] = tec(p[fx], VER); c[(z > ZC) & (z < ZC + .014)] = VER; me = z < jz - .035; c[me] = tec(p[me], VER); c[me & (z > jz - .075) & (np.mod((z - jz) / .016, 1) < .5)] = PRE; return c
B.peca('pernas', v, f, pesos('77'), cor_perna, dens=.8)
Ds = dn('79'); v, f = reduz(Ds.V, Ds.F, 560, solda=.0004); B.peca('chuteira', v, f, pesos('79'), lambda p, n: (lambda l: np.where((p[:, 2] < .016)[:, None], A3(214, 208, 198), A3(18, 17, 20) + l[:, None] * A3(.36, .30, .31)))(Ds.perto(p).mean(1)), dens=.9)
q = tubo([H - d2 * .009, H - d2 * .002, H + d2 * .006, H + d2 * .018], [(.026, .019), (.0285, .0215), (.0285, .021), (.031, .021)], 10); V, F = grade(q); B.par('pulso', V, orienta(V, F, eixo_de(q)), lambda p: mist(('forearm.L', .5), ('hand.L', .5)), lambda p, n: np.tile(PELE * .96, (len(p), 1)))
B.maos(PELE * .97, (252, 226, 214)); B.rosto_vivo(t, dict(x=OX, z=OZ, rx=.0240, rz=.0128, dy=.0065), dict(z=1.5285, hw=.0165), PELE * .96, (16, 14, 18), (110, 40, 44)); B.fecha()
