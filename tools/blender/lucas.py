# LUCAS (31/12, diretor): modelo da Frieren (enviado pelo diretor), corpo e rosto dela, só passado pra PSX. Troca única: a capa sai e entra a camisa do CENTRAL de Caruaru (listrada de 2025, desenhada à mão).
#   python tools/blender/lucas.py <frieren.npz>      npz: V, T, U (uv por canto), tex — malha original; ficha da separação por cor no mesmo arquivo (s)
import bpy, sys, os; sys.path.insert(0, 'tools/blender'); sys.dont_write_bytecode = True
from psx_lib import *
d = np.load(sys.argv[1]); H = 1.60; V, T, U, tex, sg = d['V'].astype(float), d['T'], d['U'].astype(float), d['tex'], d['s']; V[:, 2] -= V[:, 2].min(); V = np.stack([V[:, 1], -V[:, 0], V[:, 2]], 1); c = V[T].mean(1); u = U.mean(1); C = tex[np.clip(((1 - u[:, 1]) * 2048).astype(int), 0, 2047), np.clip((u[:, 0] * 2048).astype(int), 0, 2047)].astype(int)
x, y, z = c.T; ax = np.abs(x); fundo = np.interp(z, (.60, .68, .72, .76, .80, .83, .85), (-.045, -.045, -.040, -.026, -.016, .03, .08)); mecha = (z < .868) & (z > .55) & (sg > 8.5) & (y < fundo) & (ax > np.interp(z, (.6, .8, .86), (.05, .045, .040))) & (ax < np.interp(z, (.62, .68, .72, .775, .80, .86), (.140, .128, .114, .099, .096, .102))) & (C.min(1) > 138)
dour = (C[:, 0] - C[:, 2] > 40) & (C[:, 1] > 90); verm = (C[:, 0] - C[:, 1] > 90); cab = ((z > .866) & ~(dour & (z < .872) & (ax < .05))) | mecha | (verm & (z > .85) & (ax > .045)); baixo = (z < .694) & ~mecha & (ax < .20) & ~((sg > 8.5) & (ax > .07) & (z > .56) & (y < -.03)) & ~((C.max(1) < 95) & (z > .475) & (z < .655) & (ax > .024))
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc
def grandes(m, n):                                                        # tira farelo solto do recorte
    f = T[m]; _, l = cc(coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), shape=(len(V),) * 2), directed=False); k = l[f[:, 0]]; q = np.bincount(k); return np.nonzero(m)[0][q[k] > n]
V *= H; verm &= (z > .85) & (ax > .045); cab, baixo = np.concatenate([grandes(cab & ~verm, 1500), grandes(verm, 150)]), grandes(baixo, 1500); limpa()
Dc, Db = Densa(V, T[cab], U[cab], tex), Densa(V, T[baixo], U[baixo], tex)
B = Boneco('lucas', R0 + '/material/producao/personagens/lucas', {'spine': (0, 0, .93), 'spine.001': (0, -.01, 1.02), 'spine.002': (0, -.012, 1.12), 'spine.003': (0, -.005, 1.22), 'spine.004': (0, .010, 1.35), 'spine.005': (0, .012, 1.395), 'thigh.L': (.070, .0, .86), 'shin.L': (.103, .0, .445), 'foot.L': (.128, .012, .115), 'toe.L': (.133, -.075, .03)})
PELE = Dc.perto([(s * .02, -.09, 1.43) for s in (1, -1)]).mean(0); print('pele', PELE)
# ── cabeça, cabelo, orelhas e brincos: do modelo
v, f = reduz(V, T[cab], 2900); m = v[f].mean(1); face = (np.abs(m[:, 0]) < .072) & (m[:, 2] > 1.385) & (m[:, 2] < 1.535) & (m[:, 1] < -.02); t = arvore(v, f)
def w_cab(p): k = float(ss(1.37, 1.06, p[2])) * .85; return mist(('spine.005', 1 - k), ('spine.003', k))
def cor_cab(p, n): fr = (n[:, 1] < -.2) & (np.abs(p[:, 0]) < .085) & (p[:, 2] > 1.38); r = np.zeros((len(p), 3)); r[fr] = Dc.frente(p[fr]); r[~fr] = Dc.perto(p[~fr]); e = (p[:, 2] < 1.40) & (np.abs(p[:, 0]) > .060) & (r.max(1) < np.interp(p[:, 2], (1.30, 1.38), (182, 135))) & (r.max(1) - r.min(1) < 60); r[e] = A3(196, 188, 203) * (.9 + .15 * ruido(p[e], 80))[:, None]; return r * .93   # fiapo de forro da capa no cabelo
B.peca('cabeca', v, f, w_cab, cor_cab, dens=1.15, plano=.25, alvo=(face, 2.6), ao=.45, liso=lambda p: (.85 * float(ss(1.525, 1.50, p[2]) * ss(-.030, -.050, p[1]) * ss(.080, .066, abs(p[0]))), p - A3(0, .05, 1.45)))
# ── saia, cinto, meia-calça e botas: do modelo
from mathutils.bvhtree import BVHTree; from mathutils import Vector
Tb = T[baixo]; cb = V[Tb].mean(1); kb = Db.perto(cb); eixo = lambda p: np.stack([np.sign(p[:, 0]) * np.interp(p[:, 2], (.72, 1.0), (.088, .062)), np.full(len(p), -.004)], 1); rp = np.linalg.norm(cb[:, :2] - eixo(cb), axis=1)
pano = (cb[:, 2] > .69) & (cb[:, 2] < 1.0) & ((kb.max(1) > 100) | (rp > .080)) & ~((kb.max(1) < 62) & (np.hypot(cb[:, 0], cb[:, 1]) < .122) & (np.abs(cb[:, 0]) < .05)) | (cb[:, 2] >= 1.0) & (cb[:, 2] < 1.045) & (kb.max(1) > 135) & (np.ptp(kb, axis=1) < 30) & (np.abs(cb[:, 0]) > .012); fiapo = (cb[:, 2] > .52) & (cb[:, 2] < .78) & (kb.max(1) > 118); print('pano', pano.sum(), 'z', cb[pano, 2].min())
v, f = reduz(V, Tb[~pano & ~fiapo], 1150)
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
_, rot = connected_components(coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), shape=(len(v), len(v))), directed=False); qt = np.bincount(rot[f[:, 0]], minlength=rot.max() + 1); cz = v[f].mean(1); solto = (qt[rot[f[:, 0]]] < 30) & (cz[:, 2] > .55) & (cz[:, 2] < .99); print('solto', solto.sum(), sorted(qt[qt > 0])[-8:]); f = f[~solto]
kp = (ss(.755, .815, v[:, 2]) * .30 * (v[:, 2] < 1.0) * (np.abs(v[:, 0]) > .03))[:, None]; v[:, :2] = v[:, :2] * (1 - kp) + eixo(v) * kp   # coxa mais fina embaixo do pano
# saia: grade limpa medida por raio em cima da original, com a fenda na frente (o pano original tem forro e furo que aparecem andando)
tp = BVHTree.FromPolygons([Vector(q) for q in V], [tuple(int(i) for i in q) for q in Tb[pano]]); Zs = np.array([1.056, 1.018, .985, .955, .92, .88, .84, .80, .77, .752]); NC = 42
def bate(a, z):
    d = Vector((math.sin(a), -math.cos(a), 0)); h = tp.ray_cast(Vector((0, 0, z)) + d * .6, -d, .55)[0]; return None if h is None else math.hypot(h.x, h.y)
barra = np.array([min([z for z in np.arange(.70, .80, .004) if bate(a, z) and bate(a, z) > .13] or [.752]) for a in np.linspace(.25, 2 * math.pi - .25, NC)]); barra = np.convolve(np.pad(barra, 2, 'edge'), np.ones(5) / 5, 'valid')
RG = np.zeros((len(Zs), NC)); AG = np.zeros_like(RG); ZG = np.zeros_like(RG)
for q, z0 in enumerate(Zs):
    ab = float(np.interp(z0, (.75, 1.0), (.022, .008))); r0 = bate(.25, min(z0, .98)) or .14; a0 = ab / r0
    for c, a in enumerate(np.linspace(a0, 2 * math.pi - a0, NC)):
        z = z0 if q < 7 else float(np.interp(z0, (.752, .84), (barra[c], .84))); h = [bate(a + da, min(max(z, barra[c] + .006), 1.022)) for da in (-.05, 0, .05)]; h = [k for k in h if k and k > .08]; RG[q, c] = np.median(h) if h else np.nan; AG[q, c] = a; ZG[q, c] = z
for q in range(len(Zs)): ok = ~np.isnan(RG[q]); RG[q] = np.interp(np.arange(NC), np.where(ok)[0], RG[q][ok])
RG[0] = RG[1] * .985; RG[1] = np.minimum(RG[1], RG[2]); SV = np.stack([RG * np.sin(AG), -RG * np.cos(AG), ZG], -1).reshape(-1, 3); ix = np.arange(len(Zs) * NC).reshape(len(Zs), NC); q0, q1, q2, q3 = ix[:-1, :-1].ravel(), ix[1:, :-1].ravel(), ix[1:, 1:].ravel(), ix[:-1, 1:].ravel(); SF = np.concatenate([np.stack([q0, q1, q2], 1), np.stack([q0, q2, q3], 1)]); print('raio', RG.min().round(3), RG.max().round(3), 'barra', barra.min().round(3), barra.max().round(3))
def cor_saia(p, n):
    a = np.arctan2(p[:, 0], -p[:, 1]) % (2 * math.pi); r = np.hypot(p[:, 0], p[:, 1]); bz = np.interp(a, np.linspace(.25, 2 * math.pi - .25, NC), barra); da = np.minimum(a, 2 * math.pi - a) * r - np.interp(p[:, 2], (.75, 1.0), (.022, .008)); y = p[:, 2] - bz; pr = np.cos(a * 11) * .04
    c = A3(232, 230, 233) * (.95 + pr * ss(1.0, .80, p[:, 2]) + .03 * ruido(p, 40))[:, None]; o = (y < .030) | (da < .017); c[o] = (A3(186, 150, 92) * (.93 + .12 * ruido(p[o], 120))[:, None]); l = o & (((y > .021) & (y < .025) & (da > .012)) | ((da > .011) & (da < .0135) & (y > .021))); c[l] = A3(128, 92, 52); return c
def w_baixo(p):
    x, y, z = p; L = .5 + .5 * float(np.clip(x / .055, -1, 1)); k = float(ss(1.05, .80, z)); sh = float(ss(.50, .39, z)); pe = float(ss(.17, .09, z)); to = float(ss(-.055, -.085, y)) * pe; r = [('spine', 1 - k)]
    for s, l in (('L', L), ('R', 1 - L)): r += [(f'thigh.{s}', k * l * (1 - sh)), (f'shin.{s}', k * l * sh * (1 - pe)), (f'foot.{s}', k * l * pe * (1 - to)), (f'toe.{s}', k * l * to)]
    return mist(*r)
def cor_baixo(p, n): r = Db.perto(p); e = (r.max(1) < 110) & (p[:, 2] > .76) & (p[:, 2] < 1.04) & (np.abs(p[:, 0]) > .05) & (np.linalg.norm(p[:, :2] - np.stack([np.sign(p[:, 0]) * np.interp(p[:, 2], (.72, 1.0), (.088, .062)), np.full(len(p), -.004)], 1), axis=1) > .062); r[e] = A3(226, 222, 222); return r * .95
B.peca('baixo', v, f, w_baixo, cor_baixo, dens=.95)
def w_saia(p):                                                             # atrás o pano pesa pra baixo: acompanha a coxa só pela metade (senta e agacha sem virar argola)
    x, y, z = p; L = .5 + .5 * float(np.clip(x / .075, -1, 1)); k = float(ss(1.05, .80, z)) * (1 - .55 * float(ss(.02, .16, y))); return mist(('spine', 1 - k), ('thigh.L', k * L), ('thigh.R', k * (1 - L)))
B.peca('saia', SV, SF, w_saia, cor_saia, dens=1.0, plano=.25, ao=.35)
# ══ camisa do Central: desenho próprio
BR, PR, OU = A3(236, 237, 238), A3(24, 24, 27), A3(206, 156, 62)
def escudo():
    i = Image.new('RGBA', (520, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(i); p, b = (14, 14, 16, 255), (246, 246, 246, 255); oy = 150
    d.polygon([(260 + (62 if k % 2 == 0 else 26) * math.sin(k * math.pi / 5), 66 - (62 if k % 2 == 0 else 26) * math.cos(k * math.pi / 5)) for k in range(10)], (214, 166, 60, 255))
    fo = lambda k: [(260 + (x - 260) * k, oy + 300 + (y - 300) * k) for L in [[(260, 30), (330, 26), (400, 6), (500, 100), (470, 170), (480, 230), (508, 330), (490, 430), (430, 510), (340, 560), (260, 600)]] for x, y in L + [(520 - q[0], q[1]) for q in L[::-1]]]
    d.polygon(fo(1.13), b); d.polygon(fo(1), p); m = Image.new('L', i.size, 0); ImageDraw.Draw(m).polygon(fo(.95), 255); q = Image.new('RGBA', i.size, b); g = ImageDraw.Draw(q)
    for k in (-2, -1, 0, 1, 2): g.rectangle((260 + k * 92 - 25, oy + 262, 260 + k * 92 + 25, oy + 640), fill=p)
    g.rectangle((0, oy + 170, 520, oy + 262), fill=p); g.rectangle((0, oy + 180, 520, oy + 252), fill=b); g.text((260, oy + 216), 'CENTRAL SC', font=FT('i', 62), fill=p, anchor='mm')
    g.polygon([(120, oy + 78), (165, oy + 58), (205, oy + 74), (250, oy + 84), (330, oy + 50), (400, oy + 46), (318, oy + 96), (412, oy + 104), (404, oy + 120), (300, oy + 124), (250, oy + 140), (205, oy + 126), (168, oy + 100)], fill=p); i.paste(q, (0, 0), m); return i     # a andorinha (patativa)
def lwga(c=(20, 20, 24, 255)): i = Image.new('RGBA', (300, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(i); [d.line(l, fill=k, width=w_, joint='curve') for k, w_ in (((240, 240, 242, 255), 58), (c, 24)) for l in ([(20, 60), (80, 150), (140, 60), (100, 24), (60, 84)], [(150, 60), (200, 150), (276, 60), (226, 24), (180, 90)])]; return i
num = letra('19', (212, 162, 66, 255), 'i', 300, 14, (20, 18, 16, 255)); nome = letra('LUCAS', (212, 162, 66, 255), 'i', 150, 8, (20, 18, 16, 255)); esc, lw = escudo(), lwga()
Z = [1.075, 1.105, 1.140, 1.180, 1.220, 1.255, 1.285, 1.312, 1.334, 1.350]; RX = [.080, .083, .090, .099, .107, .112, .108, .092, .066, .052]; RY = [.074, .075, .080, .087, .089, .084, .075, .062, .052, .047]; CY = [-.040, -.038, -.034, -.029, -.024, -.016, -.008, 0, .005, .008]; an = np.linspace(0, 2 * math.pi, 20, False)
for s in (1, -1):                                                        # o modelo tem a mecha rasgada na altura da manga: uma mecha lisa por cima, no mesmo caminho
    cs, rs = [], []; hv = V[np.unique(T[cab])]
    for i, z_ in enumerate(np.linspace(1.36, 1.03, 10)): q = hv[(hv[:, 0] * s > .066) & (np.abs(hv[:, 2] - z_) < .016)]; a_, b_ = np.percentile(q, 8, 0), np.percentile(q, 92, 0); cs.append((a_ + b_) / 2 + (0, -.003, 0)); rs.append(((b_[0] - a_[0]) * .46, (b_[1] - a_[1]) * .46 + .002))
    cs, rs = ndi.gaussian_filter1d(np.array(cs), 1., axis=0, mode='nearest'), ndi.gaussian_filter1d(np.array(rs), 1.2, axis=0, mode='nearest') * np.array([.55, .85, 1, 1, 1, .95, .86, .72, .45, .10])[:, None]; print('mecha', s, np.round(cs[[0, 5, 9]], 3).tolist(), np.round(rs[[0, 5]], 3).tolist())
    q = tubo(cs, [tuple(r) for r in rs], 9, up=(0, 1, 0)); V1, F1 = grade(q, tampa=(1, 1)); B.peca('mechaL' if s > 0 else 'mechaR', V1, orienta(V1, F1, eixo_de(q)), w_cab, lambda p, n: A3(206, 199, 212) * (.90 + .14 * ruido(p * (1.6, 1.6, .12), 130) - .10 * (np.sin(np.arctan2(n[:, 0], -n[:, 1]) * 7 + 3 * ruido(p * (1, 1, .2), 40)) > .86))[:, None], ao=.35)
S, E, W_ = B.braco((.104, .004, 1.268), .222, .200, .62)
def esp(z): zs = (.93, 1.02, 1.12, 1.22, 1.33, 1.38); ns = ('spine', 'spine.001', 'spine.002', 'spine.003', 'spine.004', 'spine.005'); i = int(np.clip(np.searchsorted(zs, z) - 1, 0, 4)); k = float(np.clip((z - zs[i]) / (zs[i + 1] - zs[i]), 0, 1)); return {ns[i]: 1 - k, ns[i + 1]: k}
def w_tor(p): k = float(ss(.045, .105, abs(p[0])) * ss(1.20, 1.28, p[2])) * .85; return mist(*[(o, q * (1 - k)) for o, q in esp(p[2]).items()], ('shoulder.' + ('L' if p[0] > 0 else 'R'), k))
def cor_camisa(p, n):
    x, y, z = p.T; cy = np.interp(z, Z, CY); a = np.arctan2(x, -(y - cy)); fr = y < cy; c = np.where((np.cos(10 * a) > 0)[:, None], PR, BR); om = (z > 1.300) & (np.abs(x) > .035); c[om] = BR
    c = decalque(c, p, esc, .052, 1.222, .048, .070, fr); c = decalque(c, p, lw, -.050, 1.230, .036, .024, fr & (np.cos(10 * a) < 9)); c = decalque(c, p, nome, 0, 1.262, .115, .028, ~fr, inv=True); c = decalque(c, p, num, 0, 1.188, .105, .100, ~fr, inv=True); return c * (.92 + .10 * ruido(p, 90) + .05 * np.sin(z * 90 + a * 3))[:, None]
pts = np.array([anel(z_, a, b_, c_, an, 2.25) for z_, a, b_, c_ in zip(Z, RX, RY, CY)])
for i, k in ((-1, .034), (-2, .020), (-3, .006)): pts[i][:, 2] -= k * np.maximum(0, np.cos(an)) ** 2.6                                     # decote em V
V1, F1 = grade(pts); B.peca('camisa', V1, orienta(V1, F1, eixo_de(pts)), w_tor, cor_camisa, dens=1.9, plano=.3)
q = np.array([np.concatenate([[0], np.linspace(.35, 2 * math.pi - .35, 15)])]).ravel(); go = [np.array(anel(1.350, .055, .050, .008, q, 2)), np.array(anel(1.362, .056, .051, .009, q, 2)), np.array(anel(1.352, .062, .057, .008, q, 2))]
for r_, dz in zip(go, (.036, .037, .044)): r_[:, 2] -= dz * np.maximum(0, np.cos(q)) ** 2.6
V1, F1 = grade(go); B.peca('gola', V1, orienta(V1, F1, lambda m: m * (0, 0, 1) + (0, .008, 0)), lambda p: w_tor((0, p[1], 1.33)), lambda p, n: BR * (.95 + .08 * ruido(p, 90))[:, None], dens=1.6)
pts = [anel(z_, r_, r_ * 1.02, c_, np.linspace(0, 2 * math.pi, 10, False), 2) for z_, r_, c_ in ((1.300, .046, .002), (1.335, .041, .008), (1.370, .038, .010), (1.405, .040, .008))]; V1, F1 = grade(pts); B.peca('pescoco', V1, orienta(V1, F1, eixo_de(pts)), lambda p: esp(p[2]), lambda p, n: np.tile(PELE * .80, (len(p), 1)))
dB = (E - S) / np.linalg.norm(E - S); ts = [-.062, -.036, 0, .035, .075, .112, .124, .121]; rs = [.022, .040, .050, .050, .051, .054, .054, .036]; pm = tubo([S + dB * t_ + A3(0, 0, -.004) for t_ in ts], rs, 12); wm = [mist(('spine.003', .3), ('shoulder.L', .7)), mist(('shoulder.L', .75), ('upper_arm.L', .25)), mist(('shoulder.L', .25), ('upper_arm.L', .75))] + [{'upper_arm.L': 1}] * 5
def cor_manga(p, n): t_ = np.abs(p[:, 0]) - S[0]; c = np.tile(BR, (len(p), 1)); c[(n[:, 2] > .25) & (n[:, 1] < .75) & (t_ < .100)] = PR; c[t_ > .114] = PR; return c * (.93 + .10 * ruido(p, 90))[:, None]
V1, F1 = grade(pm, tampa=(1, 0)); B.par('manga', V1, orienta(V1, F1, eixo_de(pm)), [w for w in wm for _ in range(12)], cor_manga, dens=1.5)
br = tubo([S + dB * .085, S + dB * .13, E - dB * .03, E, *[E + (W_ - E) * k for k in (.12, .35, .65, .88, 1.03)]], [.030, .029, .0255, .025, .0262, .0265, .0225, .0188, (.0195, .0160)], 9); wb = [{'upper_arm.L': 1}] * 2 + [mist(('upper_arm.L', .8), ('forearm.L', .2)), mist(('upper_arm.L', .5), ('forearm.L', .5)), mist(('upper_arm.L', .15), ('forearm.L', .85))] + [{'forearm.L': 1}] * 3 + [mist(('forearm.L', .5), ('hand.L', .5))]
V1, F1 = grade(br); B.par('braco', V1, orienta(V1, F1, eixo_de(br)), [w for w in wb for _ in range(9)], lambda p, n: np.tile(PELE * .97, (len(p), 1)))
B.maos(PELE * .97, (246, 214, 208))
B.rosto_vivo(t, dict(x=.0385, z=1.4615, rx=.0190, rz=.0120), dict(z=1.4068, hw=.0125), PELE * .93, (46, 40, 52)); B.fecha()
