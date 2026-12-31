# ERMAC (31/12, diretor): modelo da Rukia (enviado pelo diretor) passado pra PSX: rosto, cabelo, pescoço, camiseta preta e meia são dela.
# O modelo veio sem a roupa de baixo: hakama preta com pregas, faixa branca com laço, haori branco e sandália são desenho próprio, pela imagem de referência dele.
#   python tools/blender/ermac.py <pasta com ru.npz, eye_2.png e RUKIA_SKIN_1.png>
import bpy, sys, os; sys.path.insert(0, 'tools/blender'); sys.dont_write_bytecode = True
from psx_lib import *
P0 = sys.argv[1]; Z_ = np.load(P0 + '/ru.npz'); f_ = 1.60 / 5.30; M = lambda k: (Z_[k + '|V'].astype(float) - (0, .10, .29)) * f_; limpa()
pele_t = np.array(Image.open(P0 + '/RUKIA_SKIN_1.png').convert('RGB').resize((1024, 1024))); olho_t = np.array(Image.open(P0 + '/eye_2.png').convert('RGB').resize((512, 512))).astype(float); lu = olho_t.mean(2, keepdims=True) / 255; olho_t = np.where(lu > .8, olho_t, np.clip(A3(70, 58, 128) * (.35 + 1.9 * lu), 0, 255)).astype(np.uint8)   # íris violeta da referência
def junta(*pp):                                                           # (nome, cor ou textura, filtro) → densa única
    V, F, U, Q, C, b = [], [], [], [], [], 0; T = []
    for k, c, fil in pp:
        v, f = M(k), Z_[k + '|F']; u = Z_[k + '|U'] if k + '|U' in Z_.files else np.zeros((len(f), 3, 2)); m = np.ones(len(f), bool) if fil is None else fil(v[f].mean(1)); f, u = f[m], u[m]; V.append(v); F.append(f + b); U.append(u); b += len(v); tex = isinstance(c, np.ndarray)
        if tex: T.append(c)
        Q += [len(T) - 1 if tex else 0] * len(f); C += [(-1, -1, -1) if tex else c] * len(f)
    D = Densa(np.concatenate(V), np.concatenate(F), np.concatenate(U), T or [pele_t], C); D.qual = Q; return D
PR, BRO, ESC = A3(34, 33, 42), (242, 240, 244), (26, 24, 34); cabeca = lambda c: (c[:, 2] > 1.305) & (np.abs(c[:, 0]) < np.where(c[:, 2] < 1.36, .050, .115))
De = junta(('body', pele_t, cabeca), ('eyesocket', BRO, None), ('eyes.001', olho_t, None), ('eye folds.001', (150, 104, 92), None), ('eyelashes.001', ESC, None), ('EYE BROWS.001', ESC, None), ('mouth outline', (120, 78, 88), None), ('head.003', (196, 140, 124), None), ('eye shine', (255, 255, 255), None))
B = Boneco('ermac', R0 + '/material/producao/personagens/ermac', {'spine': (0, 0, .90), 'spine.001': (0, 0, .97), 'spine.002': (0, 0, 1.06), 'spine.003': (0, .005, 1.17), 'spine.004': (0, .010, 1.325), 'spine.005': (0, .014, 1.375), 'thigh.L': (.070, 0, .82), 'shin.L': (.082, 0, .44), 'foot.L': (.092, .002, .085), 'toe.L': (.100, -.125, .025)})
S, E, H = B.braco((.115, .016, 1.246), .205, .184, .67); PELE = De.frente([(s * .03, -.04, 1.415) for s in (1, -1)]).mean(0); print('pele', PELE)
def esp(z): zs = (.90, .97, 1.06, 1.17, 1.325, 1.375); ns = ('spine', 'spine.001', 'spine.002', 'spine.003', 'spine.004', 'spine.005'); i = int(np.clip(np.searchsorted(zs, z) - 1, 0, 4)); k = float(np.clip((z - zs[i]) / (zs[i + 1] - zs[i]), 0, 1)); return {ns[i]: 1 - k, ns[i + 1]: k}
def w_tor(p): k = float(ss(.055, .115, abs(p[0])) * ss(1.15, 1.23, p[2])) * .85; return mist(*[(o, q * (1 - k)) for o, q in esp(p[2]).items()], ('shoulder.' + ('L' if p[0] > 0 else 'R'), k))
def w_perna(p, topo=.88, base=.62, mx=.95, lx=.06):
    x, y, z = p; L = .5 + .5 * float(np.clip(x / lx, -1, 1)); k = float(ss(topo, base, z)) * mx; sh = float(ss(.52, .36, z)); r = [('spine', 1 - k)]
    for s, l in (('L', L), ('R', 1 - L)): r += [(f'thigh.{s}', k * l * (1 - sh)), (f'shin.{s}', k * l * sh)]
    return mist(*r)
# ── rosto e pescoço
v, f = reduz(De.V, np.concatenate([De.F[[i for i, c in enumerate(De.cor) if c[0] < 0 and De.qual[i] == 0 or tuple(c) == BRO]]]), 1500, solda=.0006); t = arvore(v, f); m = v[f].mean(1); face = (np.abs(m[:, 0]) < .066) & (m[:, 2] > 1.372) & (m[:, 1] < .02)
def frente_y(x, z): h = t.ray_cast(Vector((x, -.6, z)), Vector((0, 1, 0)))[0]; return h.y if h else None
for q in v:                                                               # o olho do modelo fica num buraco fundo (de 3/4 a íris sumia): sobe o fundo até a linha entre a sobrancelha e a bochecha
    if .012 < abs(q[0]) < .060 and 1.428 < q[2] < 1.486 and q[1] < .0:
        a_, b_ = frente_y(q[0], 1.427), frente_y(q[0], 1.488)
        if a_ is not None and b_ is not None: k = (q[2] - 1.427) / .061; q[1] = min(q[1], a_ * (1 - k) + b_ * k + .0035)
t = arvore(v, f)
def cor_rosto(p, n): fr = (n[:, 1] < -.15) & (p[:, 2] > 1.365); r = np.zeros((len(p), 3)); r[fr] = De.frente(p[fr]); r[~fr] = PELE * (.84 + .11 * ss(1.335, 1.385, p[~fr][:, 2:])); return r * .97
B.peca('rosto', v, f, lambda p: {'spine.005': 1} if p[2] > 1.375 else esp(p[2]), cor_rosto, plano=.2, alvo=(face, 2.8), ao=.35, liso=lambda p: (.85 * float(ss(1.372, 1.385, p[2])), p - A3(0, .055, 1.44)))
# ── cabelo: preto com brilho azulado da referência
Dh = junta(('hair', ESC, None), ('hairbags', ESC, None)); v, f = reduz(Dh.V, Dh.F, 2300, voxel=.0042, liso=1); Dm = junta(('middlestrand', ESC, None)); vm, fm = reduz(Dm.V, Dm.F, 130, solda=.0008)
def cor_cab(p, n):
    a = np.arctan2(p[:, 0], -(p[:, 1] - .03)); fio = ruido(np.stack([a * 6, np.zeros(len(p)), p[:, 2] * .6], 1), 9); z0 = 1.497 - .012 * np.abs(np.sin(a * 5)); lz = .030 * (.35 + fio); k = np.clip(1 - np.abs(p[:, 2] - z0) / lz, 0, 1) * (np.abs(np.sin(a)) ** .6) * (n[:, 2] > -.45); c = A3(30, 28, 38) * (.78 + .5 * fio)[:, None]; k = np.where(k > .28, .35 + .65 * k, 0)[:, None]; return c * (1 - k) + A3(138, 152, 206) * k
B.peca('cabelo', v, f, lambda p: {'spine.005': 1}, cor_cab, dens=.9, ao=.6); B.peca('mecha', vm, fm, lambda p: {'spine.005': 1}, cor_cab, ao=.4)
# ── camiseta preta do modelo (sem a manga: o haori cobre)
Ds = junta(('shirt', PR, lambda c: (np.abs(c[:, 0]) < .112) & (c[:, 2] > 1.035))); ti = arvore(Ds.V, Ds.F); an = np.linspace(0, 2 * math.pi, 26, False); pts = []            # malha limpa na forma da camiseta: raio de fora pra dentro
for z in (1.035, 1.065, 1.095, 1.125, 1.155, 1.185, 1.215, 1.245, 1.270, 1.292, 1.310):
    l = []
    for a in an: d = A3(math.sin(a), -math.cos(a), 0); h = ti.ray_cast(Vector(A3(0, 0, z) + d * .4), Vector(-d), .4)[0]; l.append(np.linalg.norm(np.array(h)[:2]) if h is not None else .09)
    l = np.array(l); l = np.median([np.roll(l, k) for k in (-1, 0, 1)], 0) * np.interp(z, (1.03, 1.13), (.80, 1)); mx = np.interp(z, (1.17, 1.24, 1.31), (.110, .098, .078)); pts.append([(np.clip(math.sin(a) * r, -mx, mx), -math.cos(a) * r, z) for a, r in zip(an, l)])
pts += [anel(1.326, .058, .054, .010, an, 2), anel(1.331, .047, .046, .012, an, 2), anel(1.318, .043, .042, .012, an, 2)]; v, f = grade(np.array(pts)); f = orienta(v, f, eixo_de(pts)); tc = arvore(v, f)
def fora(pts, folga=.009):                                                # empurra o pano pra fora da camiseta
    for l in pts:
        for i, p in enumerate(l):
            c = A3(np.clip(p[0], -.06, .06), .0, min(p[2], 1.30)); d = p - c + (1e-5, 2e-5, 0); r = np.linalg.norm(d); d /= r; h = tc.ray_cast(Vector(c + d * .4), Vector(-d), .4)[0]
            if h is not None: l[i] = c + d * max(r, np.linalg.norm(np.array(h) - c) + folga)
    return pts
v = v.copy(); v[:, 0] -= np.sign(v[:, 0]) * .012 * ss(.052, .070, np.abs(v[:, 0])); v[:, 1] *= 1 - .16 * ss(.046, .066, np.abs(v[:, 0])) * ss(1.31, 1.27, v[:, 2])      # por baixo do haori a camiseta encolhe (furava o pano)
B.peca('camiseta', v, f, w_tor, lambda p, n: PR * (.85 + .4 * ruido(p, 70))[:, None], dens=.8)
# ── hakama: um pano só com pregas, peso repartido nas pernas
an = np.linspace(0, 2 * math.pi, 32, False); Zh = [1.030, .985, .93, .84, .70, .54, .38, .24, .105]; RX = [.112, .122, .140, .158, .176, .192, .206, .217, .226]; RY = [.098, .106, .120, .132, .144, .154, .163, .170, .176]
pts = np.array([[(p_[0] * (1 + pr), -.012 + (p_[1] + .012) * (1 + pr), p_[2]) for p_, pr in zip(anel(z, rx, ry, -.012, an, 2.2), np.where(np.arange(32) % 2, 1, -1) * .035 * float(ss(1.0, .75, z)))] for z, rx, ry in zip(Zh, RX, RY)])
def cor_hak(p, n): a = np.arctan2(p[:, 0], -(p[:, 1] + .012)); c = A3(38, 37, 48) * (.72 + .30 * np.cos(a * 16 + math.pi) ** 2 * ss(1.0, .8, p[:, 2]) + .22 * ruido(p * (1, 1, .25), 60))[:, None]; return np.where((p[:, 2] < .118)[:, None], c * .7, c)
V, F = grade(pts); F = orienta(V, F, eixo_de(pts)); B.peca('hakama', V, F, w_perna, cor_hak); B.peca('forro', V * (.985, .985, 1), F[:, ::-1], w_perna, lambda p, n: np.tile(A3(14, 14, 18), (len(p), 1)), dens=.25, ao=False)
# ── faixa branca e laço
fx = lambda p, n: A3(236, 234, 240) * (.86 + .10 * np.sign(np.sin(p[:, 2] * 420 + p[:, 0] * 14)) * .5 + .14 * ruido(p, 80))[:, None]; an2 = np.linspace(0, 2 * math.pi, 18, False)
pts = np.array([anel(z, rx, ry, -.012, an2, 2.2) for z, rx, ry in ((.978, .118, .103), (.982, .128, .112), (1.005, .129, .113), (1.030, .125, .110), (1.052, .121, .108), (1.056, .110, .098))]); pts = fora(pts, .006); yf = pts[2][:, 1].min() - .009; V, F = grade(pts); wf = lambda p: esp(p[2] - .02); B.peca('faixa', V, orienta(V, F, eixo_de(pts)), wf, fx, dens=1.2)
def laco(cs, rs, n=6, tp=(1, 1)): q = tubo(cs, rs, n, up=(0, 1, 0)); V, F = grade(q, tampa=tp); return V, orienta(V, F, eixo_de(q))
for n_, cs, rs in (('no', [(-.013, yf, 1.014), (0, yf - .004, 1.014), (.013, yf, 1.014)], [(.011, .007), (.015, .011), (.011, .007)]),): V, F = laco(cs, rs); B.peca(n_, V, F, wf, fx)
V, F = laco([(.008, yf, 1.014), (.030, yf - .008, 1.028), (.058, yf - .006, 1.034), (.070, yf + .004, 1.022)], [(.006, .006), (.017, .010), (.020, .011), (.010, .006)]); B.par('asa', V, F, wf, fx)
V, F = laco([(.006, yf + .001, 1.008), (.016, yf - .010, .965), (.024, yf - .017, .905), (.030, yf - .021, .850)], [(.006, .004), (.012, .004), (.015, .004), (.017, .003)]); B.par('ponta', V, F, lambda p: w_perna(p, .92, .70, .6), fx)
# ── haori branco, vestido, aberto na frente
HA = lambda p, n: A3(233, 233, 242) * (.86 + .16 * ruido(p * (1, 1, .30), 55) + .05 * np.sin(np.arctan2(p[:, 0], -p[:, 1]) * 22) * ss(1.2, .8, p[:, 2]))[:, None]
Zc = [.66, .74, .84, .94, 1.04, 1.13, 1.20, 1.255, 1.292, 1.318, 1.335]; RX = [.200, .194, .186, .176, .166, .156, .160, .158, .128, .085, .060]; RY = [.178, .174, .170, .164, .158, .150, .150, .128, .100, .072, .056]; AB = [.46, .44, .42, .42, .46, .52, .58, .66, .74, .80, .85]; CY = [-.008] * 5 + [-.010, -.006, .002, .010, .014, .016]
def casaco(k): return fora(np.array([anel(z, rx - k, ry - k, cy, np.linspace(ab, 2 * math.pi - ab, 21), 2.3) for z, rx, ry, ab, cy in zip(Zc, RX, RY, AB, CY)]), .015 - k)
w_ha = lambda p: w_tor(p) if p[2] > .97 else w_perna(p, .97, .66, .80, .10); pf = casaco(0); V, F = grade(pf, False); F = orienta(V, F, lambda m: A3(0, 0, m[2])); B.peca('haori', V, F, w_ha, HA, dens=1.1); B.peca('haorid', casaco(.006).reshape(-1, 3), F[:, ::-1], w_ha, lambda p, n: HA(p, n) * .62, dens=.4, ao=False)
bd = pf[:, 0]; tan = np.array([(.022, -.004, 0)] * len(bd)); q = np.stack([bd + tan * .28 + (0, .003, 0), bd + tan * .20 + (0, -.0045, 0), bd - tan * .5 + (0, -.010, 0), bd - tan + (0, -.004, 0), bd - tan + (0, .006, 0)], 1); V, F = grade(q, False); B.par('barra', V, orienta(V, F, lambda m: m + A3(0, .1, 0)), w_ha, lambda p, n: A3(214, 213, 228) * (.94 + .1 * ruido(p, 60))[:, None])
pts = np.array([anel(z, r, r * .95, .016, np.linspace(.75, 2 * math.pi - .75, 13), 2) for z, r in ((1.318, .080), (1.350, .066), (1.352, .058), (1.325, .056))]); V, F = grade(pts, False); B.peca('golah', V, orienta(V, F, lambda m: m * (0, 0, 1) + (0, .016, -.02)), lambda p: esp(1.32), lambda p, n: np.tile(A3(214, 213, 228), (len(p), 1)))
d1, d2 = (E - S) / np.linalg.norm(E - S), (H - E) / np.linalg.norm(H - E); dn = A3(0, .25, -1) / np.linalg.norm((0, .25, -1)); cs = [S - d1 * .040, S, S + d1 * .07, S + d1 * .15, E, E + d2 * .045, E + d2 * .096, E + d2 * .098]; lar = [(.050, .040), (.056, .052), (.056, .058), (.060, .066), (.060, .070), (.062, .076), (.066, .082), (.058, .074)]; cai = [0, 0, .006, .010, .015, .020, .026, .026]
pm = np.array([tubo([c + dn * k - d * .01, c + dn * k, c + dn * k + d * .01], [r] * 3, 12)[1] for c, k, r, d in zip(cs, cai, lar, [d1] * 5 + [d2] * 3)]); wm = [mist(('spine.003', .3), ('shoulder.L', .7)), mist(('shoulder.L', .45), ('upper_arm.L', .55)), {'upper_arm.L': 1}, {'upper_arm.L': 1}, mist(('upper_arm.L', .5), ('forearm.L', .5))] + [{'forearm.L': 1}] * 3
V, F = grade(pm, tampa=(1, 0)); F = orienta(V, F, eixo_de(pm)); W = [w for w in wm for _ in range(12)]; B.par('manga', V, F, W, HA, dens=1.1); pi_ = pm.copy(); ce = pi_.mean(1, keepdims=True); pi_ = ce + (pi_ - ce) * .93; V, F = grade(pi_[3:]); B.par('mangad', V, orienta(V, F, eixo_de(pi_[3:]))[:, ::-1], W[36:], lambda p, n: HA(p, n) * .55, dens=.4, ao=False)
br = tubo([E - d1 * .02, E, E + d2 * .06, H - d2 * .03, H + d2 * .006], [.023, .0235, .0245, .0185, (.0190, .0155)], 9); V, F = grade(br); B.par('braco', V, orienta(V, F, eixo_de(br)), [w for w in [mist(('upper_arm.L', .6), ('forearm.L', .4)), mist(('upper_arm.L', .5), ('forearm.L', .5)), {'forearm.L': 1}, {'forearm.L': 1}, mist(('forearm.L', .5), ('hand.L', .5))] for _ in range(9)], lambda p, n: np.tile(PELE, (len(p), 1)))
B.maos(PELE, np.clip(PELE * 1.06, 0, 255))
# ── meia branca do modelo e sandália
v, f = M('socks'), Z_['socks|F']; f = f[v[f].mean(1)[:, 0] > 0]; v, f = reduz(v, f, 230, solda=.001); lo = v[:, 2].min(); w_pe = lambda p: mist(('shin.L', ss(.10, .16, p[2])), ('foot.L', (1 - ss(.10, .16, p[2])) * (1 - ss(-.105, -.140, p[1]))), ('toe.L', (1 - ss(.10, .16, p[2])) * ss(-.105, -.140, p[1])))
v[:, 2] += .018 - lo; q = v[v[:, 2] < .06]; print('pe', q.min(0), q.max(0)); B.par('meia', v, f, w_pe, lambda p, n: A3(236, 235, 240) * (.92 + .1 * ruido(p, 60))[:, None])
yy = np.linspace(q[:, 1].min() - .008, q[:, 1].max() + .010, 8); mei = [(lambda r: (r[:, 0].min(), r[:, 0].max()))(q[np.abs(q[:, 1] - np.clip(y, q[:, 1].min() + .012, q[:, 1].max() - .012)) < .022]) for y in yy]; fz = [.62, .92, 1, 1, .95, .92, .92, .60]
so = np.array([[((a + b) / 2 + s * ((b - a) / 2 + .006) * k, y, z) for s, z in ((-1, .020), (1, .020), (1, 0), (-1, 0))] for y, (a, b), k in zip(yy, mei, fz)]); V, F = grade(so, tampa=(1, 1)); B.par('sola', V, orienta(V, F, eixo_de(so)), w_pe, lambda p, n: np.where((n[:, 2] > .5)[:, None], A3(196, 164, 112), A3(120, 90, 58)) * (.9 + .15 * ruido(p, 80))[:, None])
yb = yy[0] + .055
for lado in (0, 1): r = q[(np.abs(q[:, 1] - yb) < .03)]; xa, xb = r[:, 0].min(), r[:, 0].max(); xm = (xa + xb) / 2 - .008; tp = r[:, 2].max() + .004; ex = (xa - .004, xb + .004)[lado]; V, F = laco([(xm, yb - .012, tp - .004), ((xm + ex) / 2, yb + .020, tp + .004), (ex, yb + .055, .024)], [(.006, .005)] * 3, 5); B.par(f'tira{lado}', V, F, w_pe, lambda p, n: np.tile(A3(38, 36, 46), (len(p), 1)))
B.rosto_vivo(t, dict(x=.0335, z=1.4570, rx=.0205, rz=.0118, dy=.003), dict(z=1.4035, hw=.0115), PELE * .95, ESC, (96, 40, 58)); B.fecha()
