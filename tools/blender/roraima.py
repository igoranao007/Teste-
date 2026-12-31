# RORAIMA (30/12, diretor): o das fichas do EP1 (pele verde, olhão preto com borda branca, cabelo tigela, facão), modelado do ZERO aqui.
# Camisa: titular do São Raimundo-RR (azul-royal, gola e punho listrado em branco, escudo S.R.E.C.), desenhada à mão a partir de fotos de jogo; nenhuma foto na textura.
# Facão: "PBR Machete (CC0)", Lucian Pavel (OpenGameArt), alargado e repintado. Só o esqueleto vem da base do elenco (por isso o GLB fica fora do git).
#   python tools/blender/roraima.py <facao.npz>      (npz = vértices/triângulos do FBX do facão)
import bpy, sys, os, math, logging, numpy as np
from mathutils import Vector, Matrix
from scipy import ndimage as ndi
from scipy.interpolate import PchipInterpolator as Pc
from PIL import Image, ImageDraw, ImageFont
logging.disable(50); R0 = os.getcwd(); D = R0 + '/material/producao/personagens/roraima'; N = 1024; rng = np.random.default_rng(95)
GUSTA = R0 + '/material/producao/modelos-pagos/simple_character_psx/gusta_anim_v2.glb'; F_ = '/usr/share/fonts/'
FT = lambda n, t: ImageFont.truetype({'i': F_ + 'opentype/inter/Inter-ExtraBold.otf', 's': F_ + 'truetype/liberation/LiberationSans-Bold.ttf'}[n], t)
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=GUSTA); ga = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o is not ga]
ga.animation_data_clear(); [bpy.data.actions.remove(a) for a in list(bpy.data.actions)]
for pb in ga.pose.bones: pb.matrix_basis = Matrix()
bpy.context.view_layer.update(); J = {b.name: np.array(ga.matrix_world @ b.head_local) for b in ga.data.bones}
# ══ peças em grade: pts[linha][coluna], pesos[linha][coluna], retângulo no atlas; o pixel sabe onde está no corpo
P = []; lin = lambda x, xs, ys: float(np.interp(x, xs, ys)); ss = lambda a, b, x: (lambda k: k * k * (3 - 2 * k))(np.clip((x - a) / (b - a), 0, 1))
def mist(*pp):
    d = {}
    for o, k in pp: d[o] = d.get(o, 0) + k
    return {o: k for o, k in d.items() if k > .001}
def esp(z):                                                               # coluna: peso por altura
    zs, ns = (.996, 1.143, 1.307, 1.501, 1.70, 1.76), ('spine', 'spine.001', 'spine.002', 'spine.003', 'spine.004', 'spine.005'); i = int(np.clip(np.searchsorted(zs, z) - 1, 0, 4)); k = float(np.clip((z - zs[i]) / (zs[i + 1] - zs[i]), 0, 1)); return {ns[i]: 1 - k, ns[i + 1]: k}
def peca(nome, pts, W, rect, fecha=True, u=None, v=None, tampa=(0, 0), fora=None, pinta=True):
    pts = np.array(pts, float); R, C = pts.shape[:2]; u = np.linspace(0, 1, C + fecha) if u is None else np.array(u); v = np.linspace(0, 1, R) if v is None else np.array(v)
    fs, uv = [], []
    for i in range(R - 1):
        for j in range(C if fecha else C - 1):
            a, b = j, (j + 1) % C; fs.append([i * C + a, i * C + b, (i + 1) * C + b, (i + 1) * C + a]); uv.append([(u[j], v[i]), (u[j + 1], v[i]), (u[j + 1], v[i + 1]), (u[j], v[i + 1])])
    for lado, i in ((0, 0), (1, R - 1)):
        if tampa[lado]:
            for j in range(1, C - 1): fs.append([i * C, i * C + j, i * C + j + 1]); uv.append([(u[q], v[i]) for q in (0, j, j + 1)])
    P.append(dict(nome=nome, V=pts.reshape(-1, 3), W=[w for l in W for w in l], F=fs, UV=uv, rect=rect, pts=pts, u=u, v=v, fecha=fecha, fora=fora, pinta=pinta)); return P[-1]
def anel(z, rx, ry, cy, angs, e=2.3, cx=0): return [(cx + rx * np.sign(math.sin(a)) * abs(math.sin(a)) ** (2 / e), cy - ry * np.sign(math.cos(a)) * abs(math.cos(a)) ** (2 / e), z) for a in angs]
def tubo(cs, rs, n, up=(0, 0, 1), fase=0.):                               # anéis em volta de uma linha
    cs = np.array(cs, float); out = []
    for i, c in enumerate(cs):
        t = cs[min(i + 1, len(cs) - 1)] - cs[max(i - 1, 0)]; t /= np.linalg.norm(t); a = np.cross(up, t); a /= np.linalg.norm(a); b = np.cross(t, a); r = rs[i] if isinstance(rs[i], (tuple, list)) else (rs[i], rs[i]); out.append([c + a * math.sin(q) * r[0] + b * math.cos(q) * r[1] for q in np.linspace(0, 2 * math.pi, n, False) + fase])
    return out
def espelha(p): q = np.array(p, float); q[..., 0] *= -1; return q
def troca(W, a, b): return [[{(k[:-2] + b if k.endswith(a) else k): x for k, x in w.items()} for w in l] for l in W]
# ── camisa: frente e costas (costura do lado)
TZ = [.872, .95, 1.06, 1.16, 1.26, 1.36, 1.44, 1.51, 1.57, 1.615, 1.650, 1.680, 1.700]; RX = [.238, .226, .206, .196, .201, .212, .221, .229, .228, .212, .172, .122, .086]; RY = [.154, .146, .134, .130, .132, .140, .142, .134, .118, .103, .090, .078, .072]; CY = [.004, .002, 0, 0, .002, .006, .010, .015, .022, .025, .024, .021, .019]
def torso(angs):
    pts = [anel(z, a, b, c, angs, 2.5 if z < 1.6 else 2.2) for z, a, b, c in zip(TZ, RX, RY, CY)]; W = []
    for i, k in ((-1, .040), (-2, .026), (-3, .010)): pts[i] = [(x, y, z - k * max(0, math.cos(a))) for (x, y, z), a in zip(pts[i], angs)]      # decote redondo
    for i, z in enumerate(TZ):
        l = []
        for x, y, _ in pts[i]:
            w = esp(z); k = float(ss(.10, .21, abs(x)) * ss(1.44, 1.61, z)) * .85; L = 'L' if x > 0 else 'R'; h = .28 * float(ss(1.0, .87, z)) * float(ss(.02, .12, abs(x))); l.append(mist(*[(o, q * (1 - k - h)) for o, q in w.items()], ('shoulder.' + L, k), ('thigh.' + L, h)))
        W.append(l)
    return pts, W
q = np.radians([0, 12, 25, 39, 54, 72, 90]); af = np.concatenate([-q[:0:-1], q]); ab = np.radians([90, 112, 135, 158, 180, 202, 225, 248, 270])
for nome, a, rect in (('frente', af, (0, 0, 512, 600)), ('costas', ab, (512, 0, 300, 380))):
    pts, W = torso(a); p = np.array(pts); du = np.linalg.norm(np.diff(p[5], axis=0), axis=1); dv = np.linalg.norm(np.diff(p[:, len(a) // 2], axis=0), axis=1) * .5 + np.linalg.norm(np.diff(p[:, 2], axis=0), axis=1) * .5
    peca(nome, pts, W, rect, False, np.r_[0, np.cumsum(du)] / du.sum(), 1 - np.r_[0, np.cumsum(dv)] / dv.sum())
# ── gola branca: aberta na frente (as duas pontas não se encostam, como na camisa)
g = np.radians(np.linspace(22, 338, 15)); base = np.array(anel(1.682, .126, .086, .020, g)); topo = np.array(anel(1.728, .080, .074, .022, g)); dob = np.array(anel(1.712, .106, .090, .021, g)); 
for i, a in enumerate(g): k = max(0, math.cos(a)); base[i, 2] -= .030 * k; topo[i, 2] -= .040 * k; dob[i, 2] -= .042 * k; base[i, 1] -= .010 * k; dob[i, 1] -= .010 * k
peca('gola', [base, dob, topo], [[mist(*[(o, q) for o, q in esp(1.66).items()])] * 15] * 3, (812, 440, 212, 40), False)
# ── pescoço
an = np.linspace(0, 2 * math.pi, 10, False); peca('pescoco', [anel(z, r, r * .98, c, an, 2) for z, r, c in ((1.645, .080, .021), (1.70, .063, .019), (1.76, .060, .014))], [[esp(z)] * 10 for z in (1.66, 1.71, 1.80)], (812, 480, 212, 50))
# ── mangas, braços e mãos
S0, E0, H0 = J['upper_arm.L'], J['forearm.L'], J['hand.L']; dB = (E0 - S0) / np.linalg.norm(E0 - S0); C0 = np.array((.196, .032, 1.584)); eixo = lambda t: C0 * (1 - min(1, max(0, t + .07) / .12)) + (S0 + dB * t) * min(1, max(0, t + .07) / .12) + np.array((0, 0, -.006))
ts = [-.075, -.045, 0, .06, .13, .185, .208, .205]; rs = [.034, .060, .074, .079, .080, .083, .084, .060]; cs = [eixo(t) for t in ts]; cs[-1] = eixo(.200); pm = tubo(cs, rs, 12, fase=math.pi); wm = [mist(('spine.003', .3), ('shoulder.L', .7)), mist(('shoulder.L', .75), ('upper_arm.L', .25)), mist(('shoulder.L', .25), ('upper_arm.L', .75))] + [{'upper_arm.L': 1}] * 5; vm = [0, .06, .2, .42, .68, .88, .97, 1]
peca('mangaL', pm, [[w] * 12 for w in wm], (812, 0, 212, 130), v=vm, tampa=(1, 0)); peca('mangaR', espelha(pm), troca([[w] * 12 for w in wm], '.L', '.R'), (812, 130, 212, 130), v=vm, tampa=(1, 0))
cb = [S0 + dB * .14, S0 + dB * .19, E0 - dB * .035, E0, *[E0 + (H0 - E0) * k for k in (.10, .28, .55, .82, 1.02)]]; rb = [.046, .045, .041, .041, .043, .046, .039, .031, (.032, .026)]; wb = [{'upper_arm.L': 1}] * 2 + [mist(('upper_arm.L', .8), ('forearm.L', .2)), mist(('upper_arm.L', .5), ('forearm.L', .5)), mist(('upper_arm.L', .15), ('forearm.L', .85))] + [{'forearm.L': 1}] * 3 + [mist(('forearm.L', .5), ('hand.L', .5))]
pb_ = tubo(cb, rb, 10, fase=math.pi); W = [[w] * 10 for w in wb]; peca('bracoL', pb_, W, (812, 260, 212, 120)); peca('bracoR', espelha(pb_), troca(W, '.L', '.R'), (812, 260, 212, 120))
pc = tubo([(.795, -.010, 1.533), (.825, -.012, 1.531), (.858, -.014, 1.528), (.886, -.014, 1.525), (.897, -.014, 1.524)], [(.032, .026), (.042, .025), (.054, .024), (.057, .020), (.050, .012)], 10, fase=math.pi); W = [[mist(('forearm.L', .4), ('hand.L', .6))] * 10] + [[{'hand.L': 1}] * 10] * 4
peca('palmaL', pc, W, (812, 380, 106, 60), tampa=(0, 1)); peca('palmaR', espelha(pc), troca(W, '.L', '.R'), (812, 380, 106, 60), tampa=(0, 1))
for f, r0, dy in (('f_index', .0165, -.003), ('f_middle', .0172, 0), ('f_ring', .0165, .002), ('f_pinky', .0148, .004), ('thumb', .0195, 0)):
    a, b, c = (J[f'{f}.0{i}.L'] + np.array((0, dy, 0)) for i in (1, 2, 3)); d = (c - b) / np.linalg.norm(c - b); c0 = a - (b - a) * .35 if f != 'thumb' else np.array((.822, -.030, 1.524)); ft = c + d * .026; pp = [c0, a, (a + b) / 2, b, (b + c) / 2 if f != 'thumb' else b * .4 + c * .6, c, ft, ft + d * .010]; rr = np.array([.9, 1.02, 1, 1, .97, .95, .86, .45]) * r0
    n = lambda i: f'{f}.0{i}.L'; ww = [{'hand.L': 1}, mist(('hand.L', .45), (n(1), .55)), {n(1): 1}, mist((n(1), .5), (n(2), .5)), {n(2): 1}, mist((n(2), .5), (n(3), .5)), {n(3): 1}, {n(3): 1}]; pf = tubo(pp, rr, 6, up=(0, 0, 1) if f != 'thumb' else (1, 0, .3), fase=math.pi); W = [[w] * 6 for w in ww]
    peca(f + 'L', pf, W, (918, 380, 106, 60), tampa=(0, 1)); peca(f + 'R', espelha(pf), troca(W, '.L', '.R'), (918, 380, 106, 60), tampa=(0, 1))
# ── calção
an = np.linspace(0, 2 * math.pi, 16, False); pw = [(.80, .150, .100, 0), (.86, .186, .126, 0), (.94, .192, .132, 0), (1.02, .186, .128, 0)]; pts = [anel(*p[:4], an) for p in pw]; W = [[mist(('spine', 1 - k), ('thigh.L', k * (.5 + .5 * np.clip(x / .06, -1, 1))), ('thigh.R', k * (.5 - .5 * np.clip(x / .06, -1, 1)))) for x, _, _ in l] for l, k in zip(pts, (.75, .5, .25, .05))]; peca('quadril', pts, W, (512, 560, 300, 60), tampa=(1, 0))
an = np.linspace(0, 2 * math.pi, 14, False); pl = [(.955, .076, .112, .100, -.004), (.87, .094, .122, .112, -.006), (.78, .109, .126, .128, -.007), (.68, .113, .126, .139, -.004), (.585, .117, .128, .147, .002), (.560, .117, .128, .149, .003), (.572, .092, .100, .149, .003)]; pts = [anel(z, a, b, y, an, 2.2, x) for z, a, b, x, y in pl]; W = [[mist(('spine', 1 - k), ('thigh.L', k))] * 14 for k in (.45, .78, 1, 1, 1, 1, 1)]
v7 = [0, .20, .42, .66, .90, .97, 1]; peca('pernaL', pts, W, (512, 620, 300, 130), v=v7); peca('pernaR', espelha(pts), troca(W, '.L', '.R'), (512, 620, 300, 130), v=v7)
# ── joelho, meião, pé e chinelo
an = np.linspace(0, 2 * math.pi, 10, False); X_ = lambda z: lin(z, (.075, .464, 1.02), (.155, .158, .125)); Y_ = lambda z: lin(z, (.075, .20, .33, .464, .62), (.018, .020, .016, .008, .004))
wk = lambda z: mist(('shin.L', float(ss(.53, .40, z))), ('thigh.L', 1 - float(ss(.53, .40, z)))); zp = [(.66, .070), (.56, .061), (.50, .057), (.464, .056), (.42, .052), (.36, .053)]; pts = [anel(z, r, r * (1.06 if .43 < z < .52 else 1), Y_(z) - (.006 if .43 < z < .52 else 0), an, 2, X_(z)) for z, r in zp]; W = [[wk(z)] * 10 for z, _ in zp]; peca('pelePernaL', pts, W, (692, 750, 120, 80)); peca('pelePernaR', espelha(pts), troca(W, '.L', '.R'), (692, 750, 120, 80))
zp = [(.408, .050), (.410, .061), (.375, .062), (.365, .058), (.30, .062), (.23, .056), (.16, .046), (.10, .042), (.05, .043)]; pts = [anel(z, r, r * 1.04, Y_(z) + (.010 if .2 < z < .34 else 0), an, 2, X_(z)) for z, r in zp]; W = [[mist(('shin.L', 1 - k), ('foot.L', k))] * 10 for k in (0, 0, 0, 0, 0, 0, 0, .55, 1)]; v9 = [0, .03, .13, .16, .34, .53, .72, .88, 1]; peca('meiaL', pts, W, (512, 750, 180, 130), v=v9); peca('meiaR', espelha(pts), troca(W, '.L', '.R'), (512, 750, 180, 130), v=v9)
FX_ = [(.072, .018, .046, .024), (.060, .034, .034, .074), (.020, .038, .030, .084), (-.030, .040, .030, .080), (-.075, .045, .030, .066), (-.115, .049, .030, .055), (-.150, .044, .031, .048), (-.170, .026, .033, .042)]; an = np.linspace(0, 2 * math.pi, 10, False)
pe = lambda y: mist(('toe.L', float(ss(-.080, -.115, y))), ('foot.L', 1 - float(ss(-.080, -.115, y)))); cxp = lambda y: .155 + .012 * ss(.0, -.15, y)
pts = [[(cxp(y) + a * math.sin(q), y, (b + c) / 2 - (c - b) / 2 * math.cos(q)) for q in an] for y, a, b, c in [(y, a, min(b, c) - .004, max(b, c)) for y, a, b, c in FX_]]; W = [[pe(f[0])] * 10 for f in FX_]; peca('peL', pts, W, (692, 830, 120, 60), tampa=(1, 1)); peca('peR', espelha(pts), troca(W, '.L', '.R'), (692, 830, 120, 60), tampa=(1, 1))
ct = [(math.sin(a) * lin(math.cos(a), (-1, -.4, .45, 1), (.040, .040, .055, .052)), -.056 - .138 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 14, False)]; pts = [[(cxp(y) + x * k, -.056 + (y + .056) * k, z) for x, y in ct] for z, k in ((.0, .97), (.012, 1.02), (.030, 1.0), (.031, .90))]; W = [[pe(y) for _, y in ct]] * 4; peca('solaL', pts, W, (512, 880, 180, 40), tampa=(1, 1), v=[0, .3, .7, 1]); peca('solaR', espelha(pts), troca(W, '.L', '.R'), (512, 880, 180, 40), tampa=(1, 1), v=[0, .3, .7, 1])
def tira(y, f=0): a = lin(-y, (.02, .075, .115, .13), (.046, .051, .055, .056)) + f; h = lin(-y, (.02, .075, .115, .13), (.090, .075, .063, .058)) + f; return [(cxp(y) + a * (.90 if abs(math.sin(q)) > .99 else 1) * math.sin(q), y, .022 + max(0, (h - .022) * math.cos(q))) for q in np.radians((-90, -66, -40, -14, 14, 40, 66, 90))]
pts = [tira(-.034, -.010), tira(-.034, .002), tira(-.080, .003), tira(-.122, .002), tira(-.122, -.010)]; W = [[pe(p[0][1])] * 8 for p in pts]; peca('tiraL', pts, W, (812, 530, 212, 60), False); peca('tiraR', espelha(pts), troca(W, '.L', '.R'), (812, 530, 212, 60), False)
# ══ cabeça: redonda como no desenho, boca que abre, olho em casca, pálpebra que fecha
HZ = [1.700, 1.708, 1.728, 1.756, 1.784, 1.815, 1.855, 1.905, 1.960, 2.015, 2.065, 2.105, 2.135, 2.146]; HR = [.030, .074, .116, .147, .164, .177, .187, .193, .193, .187, .168, .138, .086, .020]; ZB = 1.784; IB = HZ.index(ZB)
fR = Pc(HZ, HR); fy = lambda x, z: .012 - float(fR(z)) * .94 * math.sqrt(max(.02, 1 - (x / float(fR(z))) ** 2))
q = np.radians([0, 5, 11, 18, 27, 38, 52, 70, 92, 118, 148]); ah = np.concatenate([[math.radians(-180)], -q[:0:-1], q]); nC = len(ah)
mx = lambda a: .0055 * float(np.clip(math.sin(a) / .19, -1, 1)) * float(np.exp(-(math.degrees(a) / 22) ** 2))        # boca torta, igual ao desenho
def crw(a, z, baixo):
    k = float(ss(100, 45, abs(math.degrees(a)))) * float(ss(ZB + .012, ZB - .020, z)) if not baixo else 1.; return mist(('jaw', k), ('spine.005', 1 - k)) if z > 1.70 or k else {'spine.005': 1}
linhas, W = [], []
for i, (z, r) in enumerate(zip(HZ, HR)):
    l = [(r * math.sin(a), .012 - r * .94 * math.cos(a), z + (mx(a) if abs(i - IB) < 2 else 0)) for a in ah]
    if i == IB:
        ab_ = [abs(math.degrees(a)) < 12 for a in ah]; W.append([mist(('jaw', .92), ('spine.005', .08)) if m else mist(('jaw', .5 * float(ss(100, 45, abs(math.degrees(a))))), ('spine.005', 1 - .5 * float(ss(100, 45, abs(math.degrees(a)))))) for a, m in zip(ah, ab_)]); linhas.append([(x, y, zz - (.0007 if m else 0)) for (x, y, zz), m in zip(l, ab_)])
        W.append([mist(('jaw', .04), ('spine.005', .96)) if m else w for m, w in zip(ab_, W[-1])]); linhas.append([(x, y, zz + (.0007 if m else 0)) for (x, y, zz), m in zip(l, ab_)])
    else: linhas.append(l); W.append([mist(('jaw', k), ('spine.005', 1 - k)) for k in [float(ss(105, 40, abs(math.degrees(a)))) * (1 if z < ZB else 0) for a in ah]])
uh = .5 + np.sign(ah) * np.where(np.abs(ah) < 1.35, np.abs(ah) / 1.35 * .43, .43 + (np.abs(ah) - 1.35) / (math.pi - 1.35) * .07); p = np.array(linhas); dv = np.linalg.norm(np.diff(p[:, 11], axis=0), axis=1); vh = 1 - np.r_[0, np.cumsum(dv)] / dv.sum()
cab = peca('cabeca', linhas, W, (0, 600, 512, 330), True, np.r_[uh, 1.], vh, tampa=(1, 1))
xs = np.linspace(-.034, .034, 7); peca('boca', [[(x, fy(x, ZB) + .052, ZB - .022) for x in xs], [(x, fy(x, ZB) + .024, ZB + .012) for x in xs]], [[{'jaw': 1}] * 7, [{'spine.005': 1}] * 7], (920, 690, 40, 40), False)
xs = np.linspace(-.024, .024, 5); peca('dentes', [[(x, fy(x, ZB) + .009, ZB + .010) for x in xs], [(x, fy(x, ZB) + .009, ZB - .0005) for x in xs]], [[{'spine.005': 1}] * 5] * 2, (970, 690, 40, 20), False)
KB, SOBE = .92, .016; EX, EZ, EA, EB = .083, 1.930, .056, .070; ae = np.linspace(0, 2 * math.pi, 16, False)
for L, s in (('L', 1), ('R', -1)):
    disco = lambda ks, a, b, o: [[(s * EX + a * k * math.sin(t), fy(s * EX + a * k * math.sin(t), EZ + b * k * math.cos(t)) - o * (1 if k < .99 else 0) + (.004 if k > .99 else 0), EZ + b * k * math.cos(t)) for t in ae] for k in ks]
    peca('branco' + L, disco((.02, .55, .94, 1.0), EA, EB, .0055), [[{'spine.005': 1}] * 16] * 4, (812, 600, 70, 80), v=[0, .5, .94, 1])
    peca('preto' + L, disco((.02, .5, .9, 1.0), EA * .80, EB * .82, .0085), [[{'eye.' + L: 1}] * 16] * 4, (882, 600, 70, 80), v=[0, .5, .9, 1])
    tx = np.linspace(-1, 1, 11); arco = np.sqrt(np.maximum(0, 1 - tx ** 2)); fr = (0, .25, .5, .75, 1, 1.0); pts, W = [], []                          # pálpebra: nasce recolhida na borda de cima; cada ponto desce o tanto certo pra bater na borda de baixo
    for i, k in enumerate(fr):
        pts.append([(s * EX + (EA + .003) * x, fy(s * EX + (EA + .003) * x, EZ + (EB + .003) * c * (1 - 2 * k)) - .012 + .022 / KB * k * c + (.006 if i in (0, 5) else 0), EZ + (EB + .003) * c + .004 - (.009 * k) * c) for x, c in zip(tx, arco)]); W.append([mist(('lid.' + L, k * float(c)), ('spine.005', 1 - k * float(c))) for c in arco])
    peca('palp' + L, pts, W, (812, 690, 100, 50), False)
# ── cabelo tigela, com espessura e franja irregular
q = np.radians([0, 9, 18, 27, 37, 48, 60, 74, 90, 110, 132, 156]); ac = np.concatenate([[math.radians(-180)], -q[:0:-1], q]); borda = [lin(abs(math.degrees(a)), (0, 30, 52, 66, 80, 100, 140, 180), (2.034, 2.030, 2.018, 1.972, 1.925, 1.900, 1.845, 1.825)) + (.0030 * (-1) ** i + .003 * math.sin(i * 2.7)) for i, a in enumerate(ac)]
def ch(a, z, f): r = float(fR(min(z, 2.146))) if z < 2.10 else 0; r = r + f; return (r * math.sin(a), .012 - r * .95 * math.cos(a), z)
pts = [[ch(a, b + .004, .000) for a, b in zip(ac, borda)], [ch(a, b, .022) for a, b in zip(ac, borda)], [ch(a, b * .55 + 2.075 * .45, .034) for a, b in zip(ac, borda)]]
for z, r in ((2.075, .206), (2.118, .186), (2.152, .146), (2.172, .086), (2.177, .022)): pts.append([(r * math.sin(a) * 1.02, .014 - r * .97 * math.cos(a), z) for a in ac])
peca('cabelo', pts, [[{'spine.005': 1}] * len(ac)] * len(pts), (512, 380, 300, 180), tampa=(0, 1), v=[1, .97, .72, .48, .34, .2, .08, 0])
# ══ pintura
im = np.zeros((N, N, 3)); feito = np.zeros((N, N), bool); gr = lambda k: ndi.zoom(rng.random((N // k + 3, N // k + 3)), k, order=1)[:N, :N]; ru = .5 * gr(3) + .5 * gr(19); fino = rng.random((N, N))
PELE, AZUL, BRANCO, CAB, PRETO = (np.array(c, float) for c in ((164, 182, 74), (24, 54, 178), (232, 236, 240), (18, 38, 17), (12, 13, 14)))
campo = {}
for p in P:
    x0, y0, w, h = p['rect']; G = p['pts']; G = np.concatenate([G, G[:, :1]], 1) if p['fecha'] else G; U, V_ = np.meshgrid((np.arange(w) + .5) / w, (np.arange(h) + .5) / h); v = p['v']; o = np.argsort(v); fi = np.interp(V_, v[o], o); fj = np.interp(U, p['u'], np.arange(len(p['u']))); p['pos'] = np.stack([ndi.map_coordinates(G[..., k], [fi, fj], order=1, mode='nearest') for k in range(3)], -1); p['U'], p['Vv'] = U, V_
    campo[p['nome']] = p
def cola(nome, img, x, z, larg, alt):                                      # cola um desenho (RGBA) centrado no ponto (x, z) do corpo, em metros
    p = campo[nome]; q = p['pos']; d = np.hypot(q[..., 0] - x, q[..., 2] - z); i, j = np.unravel_index(np.argmin(d), d.shape); e = 14; pu = 2 * e / np.linalg.norm(q[i, min(j + e, q.shape[1] - 1)] - q[i, max(j - e, 0)]); pv = 2 * e / np.linalg.norm(q[min(i + e, q.shape[0] - 1), j] - q[max(i - e, 0), j]); W_, H_ = int(round(larg * pu)), int(round(alt * pv)); m = np.array(img.resize((W_, H_), Image.LANCZOS)).astype(float); a = m[..., 3:] / 255
    a0, b0 = i - H_ // 2, j - W_ // 2; T = p['cor']; ii = slice(max(0, a0), min(T.shape[0], a0 + H_)); jj = slice(max(0, b0), min(T.shape[1], b0 + W_)); m, a = m[ii.start - a0:ii.stop - a0, jj.start - b0:jj.stop - b0], a[ii.start - a0:ii.stop - a0, jj.start - b0:jj.stop - b0]; T[ii, jj] = T[ii, jj] * (1 - a) + m[..., :3] * a
def escudo():
    W_, H_ = 600, 860; i = Image.new('RGBA', (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(i); az = (18, 44, 150, 255); br = (244, 246, 250, 255); oy = 190
    def forma(k):
        c = (300, oy + 330); L = [(300, 0), (380, 14), (452, 44), (512, 84), (500, 130), (506, 170), (540, 205), (556, 300), (540, 400), (492, 500), (410, 590), (300, 665)]; L = L + [(600 - x, y) for x, y in L[::-1]]; return [(c[0] + (x - c[0]) * k, c[1] + (y + oy - c[1]) * k) for x, y in L]
    d.polygon(forma(1.0), br); d.polygon(forma(.955), az); d.polygon(forma(.925), br); m = Image.new('L', (W_, H_), 0); ImageDraw.Draw(m).polygon(forma(.865), 255); f = Image.new('RGBA', (W_, H_), az); g = ImageDraw.Draw(f)
    g.polygon([(0, oy + 520), (600, oy + 120), (600, H_), (0, H_)], br)                                     # campo de baixo: raios azuis saindo da ponta
    for k in range(9): a0 = math.radians(-172 + k * 19.5); g.polygon([(300, oy + 640), (300 + 900 * math.cos(a0), oy + 640 + 900 * math.sin(a0)), (300 + 900 * math.cos(a0 + .19), oy + 640 + 900 * math.sin(a0 + .19))], az)
    g.polygon([(0, oy + 420), (600, oy + 50), (600, oy + 215), (0, oy + 585)], br); g.line([(0, oy + 590), (600, oy + 220)], az, 10); g.polygon([(0, 0), (600, 0), (600, oy + 50), (0, oy + 420)], az)
    def estrela(D_, x, y, r, c): D_.polygon([(x + (r if k % 2 == 0 else r * .42) * math.sin(k * math.pi / 5), y - (r if k % 2 == 0 else r * .42) * math.cos(k * math.pi / 5)) for k in range(10)], c)
    estrela(g, 235, oy + 150, 78, (250, 206, 40, 255)); t = Image.new('RGBA', (560, 150), (0, 0, 0, 0)); ImageDraw.Draw(t).text((280, 75), 'S.R.E.C', font=FT('i', 122), fill=az, anchor='mm'); t = t.rotate(31.7, expand=True, resample=Image.BICUBIC); f.alpha_composite(t, (300 - t.width // 2, oy + 318 - t.height // 2)); i.paste(f, (0, 0), m)
    for x, y in ((110, 150), (205, 95), (300, 70), (395, 95), (490, 150)): estrela(d, x, y, 44, br)
    return i
def letra(txt, cor, f='i', t=160, esp_=0): b = FT(f, t).getbbox(txt); i = Image.new('RGBA', (b[2] - b[0] + 20 + esp_ * 2, b[3] - b[1] + 20 + esp_ * 2), (0, 0, 0, 0)); ImageDraw.Draw(i).text((10 + esp_ - b[0], 10 + esp_ - b[1]), txt, font=FT(f, t), fill=cor, stroke_width=esp_, stroke_fill=(14, 34, 120, 255)); return i
def brasferro():                                                          # quadrinho vermelho e branco + nome
    i = Image.new('RGBA', (1240, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(i); d.rectangle((0, 20, 290, 280), fill=(240, 240, 242, 255)); d.rectangle((0, 20, 74, 280), fill=(206, 26, 34, 255)); d.polygon([(134, 20), (290, 20), (290, 280), (134, 280), (134, 216), (206, 216), (226, 190), (206, 164), (134, 164), (134, 132), (206, 132), (226, 108), (206, 84), (134, 84)], fill=(206, 26, 34, 255)); t = letra('Brasferro', (244, 246, 250, 255), 's', 210); i.alpha_composite(t.resize((900, 250)), (324, 26)); return i
def bw():
    i = Image.new('RGBA', (700, 620), (0, 0, 0, 0)); d = ImageDraw.Draw(i); d.rectangle((0, 0, 700, 320), fill=(240, 240, 242, 255)); d.rectangle((14, 14, 346, 306), fill=(20, 20, 24, 255)); d.rectangle((354, 14, 686, 306), fill=(206, 26, 34, 255)); [d.text((x, 160), c, font=FT('i', 280), fill=(244, 246, 250, 255), anchor='mm') for x, c in ((180, 'B'), (520, 'W'))]; [d.text((350, y), c, font=FT('s', 116), fill=(244, 246, 250, 255), anchor='mm') for y, c in ((400, 'ELÉTRICA'), (530, 'HIDRÁULICA'))]; return i
listra = lambda z, zs, l: np.min([np.abs(z - q) for q in zs], 0) < l / 2
for p in P:
    n = p['nome']; q = p['pos']; x, y, z = q[..., 0], q[..., 1], q[..., 2]; ax = np.abs(x); x0, y0, w, h = p['rect']; r = ru[y0:y0 + h, x0:x0 + w]; f = fino[y0:y0 + h, x0:x0 + w]; U, V_ = p['U'], p['Vv']; c = np.ones((h, w, 3)); s = .90 + .16 * r + .05 * (f - .5)
    if n in ('frente', 'costas'):
        c = c * AZUL; a = np.arctan2(x, -(y - .01)); s *= 1 + .11 * np.sin(a * 9 + 3 * np.sin(z * 9) + 2 * r) * ss(1.22, .92, z) + .07 * np.sin((z * 38 + ax * 60)) * ss(1.30, 1.42, z) * ss(1.60, 1.5, z) * ss(.09, .17, ax); s *= .80 + .20 * ss(.86, 1.0, z); s *= 1 - .22 * ss(.13, .20, ax) * ss(1.50, 1.40, z); s *= 1 + .10 * np.exp(-((ax - .09) / .06) ** 2 - ((z - 1.45) / .08) ** 2) * (n == 'frente'); s *= 1 - .28 * ss(1.66, 1.70, z); k = z < .884; c[k] = c[k] * .72; k = np.abs(z - .893) < .0022; c[k] = c[k] * .6
        p['cor'] = c
        if n == 'frente': cola(n, escudo(), .096, 1.480, .080, .115); cola(n, letra('AMAZÔNIA', (236, 240, 246, 255), 's'), -.090, 1.486, .078, .016); cola(n, brasferro(), 0, 1.335, .250, .060); cola(n, bw(), 0, 1.195, .125, .108)
        else: cola(n, letra('RORAIMA', (240, 243, 248, 255)), 0, 1.535, .215, .036); cola(n, letra('95', (240, 243, 248, 255), 'i', 300), 0, 1.36, .205, .215)
        c = p['cor']
    elif n.startswith('manga'):
        c = c * AZUL; k = listra(V_, (.735, .79, .845, .90), .026); c[k] = BRANCO; k = V_ > .955; c[k] = AZUL * .55; s *= 1 + .08 * np.sin(U * 40 + V_ * 9); s *= 1 - .22 * np.exp(-((U - .5) / .16) ** 2) * (V_ > .1); p['cor'] = c
        if n == 'mangaR': cola(n, (lambda i, d: (d.polygon([(120, 120), (230, 10), (210, 110)], (250, 190, 40, 255)), d.polygon([(220, 110), (330, 60), (230, 150)], (70, 170, 70, 255)), d.text((220, 200), 'BOA VISTA', font=FT('i', 72), fill=(240, 243, 248, 255), anchor='mm'), i)[-1])(*(lambda i: (i, ImageDraw.Draw(i)))(Image.new('RGBA', (440, 250), (0, 0, 0, 0)))), -.31, 1.66, .070, .050)
        c = p['cor']
    elif n == 'gola': c = c * BRANCO; s *= .94; k = np.abs(V_ - .30) < .05; c[k] = c[k] * .80
    elif n == 'quadril': c = c * AZUL * .92; s *= .8
    elif n.startswith('perna'): c = c * AZUL * .94; k = np.abs(U - .25) < .060; c[k] = BRANCO; k = np.abs(np.abs(U - .25) - .066) < .006; c[k] = c[k] * .55; s *= 1 + .10 * np.sin(U * 44 + 4 * r) * ss(.2, .9, V_); s *= .82 + .18 * ss(0, .4, V_); k = V_ > .955; c[k] = c[k] * .5; k = np.abs(V_ - .865) < .008; c[k] = c[k] * .65
    elif n.startswith('meia'): c = c * AZUL * .96; k = listra(V_, (.075, .125), .026); c[k] = BRANCO; s *= .92 + .12 * (np.sin(U * 2 * np.pi * 26) > 0); s *= 1 - .12 * ss(.5, 1, V_)
    elif n in ('peL', 'peR'): c = c * AZUL * .90; s *= .9
    elif n.startswith('sola'): c = c * np.array((34, 35, 40.)); k = np.abs(V_ - .5) < .08; c[k] = BRANCO * .85
    elif n.startswith('tira'): c = c * np.array((26, 27, 32.)); k = np.abs(V_ - .5) < .20; c[k & (np.abs(U - .5) < .30)] = BRANCO * .9; k = (np.abs(V_ - .5) < .13) & (np.abs(U - .5) < .27); c[k] = AZUL
    elif n == 'cabelo':
        c = c * CAB; a = np.arctan2(x, -(y - .01)); fio = np.sin(a * 46 + 2.5 * np.sin(z * 30 + a * 3)); s *= .82 + .26 * (fio > .1) + .30 * (np.sin(a * 23 + 5 * r) > .82); s *= 1 + .6 * np.exp(-((z - 2.095 - .010 * np.sin(a * 7)) / .014) ** 2) * (y < .09); s *= .72 + .28 * ss(.97, .80, V_)
    elif n == 'cabeca':
        c = c * PELE; fr = y < 0; s *= .97; s *= 1 - .34 * ss(1.735, 1.700, z); s *= 1 - .20 * ss(.08, .17, ax) * ss(1.88, 1.78, z) * fr; s *= 1 - .30 * ss(2.040, 2.015 + 0 * z, z + 0) * 0; s *= 1 - .30 * np.exp(-((z - 2.026) / .014) ** 2) * fr       # sombra da franja
        ro = np.hypot((ax - EX) / EA, (z - EZ) / EB); s *= 1 - .24 * np.exp(-((ro - 1.0) / .13) ** 2)                                      # olheira em volta
        ink = np.array((38, 48, 14.)); t = lambda d_, l: (np.abs(d_) < l) & fr
        k = t(z - (2.0135 - 3.2 * (ax - .076) ** 2 + .10 * (.09 - ax) * (x < 0)), .0030) & (np.abs(ax - .080) < .037); c[k] = ink          # sobrancelha fina
        for zz, l, am in ((1.848, .0021, .030), (1.838, .0016, .020)): k = t(z - (zz + 6 * (ax - .092) ** 2 - .05 * (ax - .092)), l) & (np.abs(ax - .092) < am); c[k] = ink * 1.25     # olheira de quem não dorme
        k = t(ax - .060 - .5 * (1.846 - z), .0020) & (np.abs(z - 1.842) < .007); c[k] = ink
        k = t(z - 1.838 + 60 * (ax - .010) ** 2 * .2, .0016) & (np.abs(ax - .0095) < .0050); c[k] = ink * 1.3; s *= 1 + .10 * np.exp(-(x / .012) ** 2 - ((z - 1.862) / .022) ** 2) * fr
        k = t(z - (ZB + .0055 * np.clip(x / .033, -1, 1)), .0030) & (ax < .036); c[k] = ink * .8; k = t(z - (1.768 + .10 * x), .0014) & (np.abs(x - .004) < .014); c[k] = PELE * .62
    elif n.startswith('branco'): c = c * np.array((246, 248, 244.)); k = V_ > .955; c[k] = ink; s = 1 - .0 * r
    elif n.startswith('preto'): c = c * np.array((9, 9, 11.)); e = np.hypot((x - np.sign(x) * EX + .016) / .0085, (z - EZ - .024) / .0115) < 1; c[e] = (120, 128, 124); s = 1 + 0 * r
    elif n.startswith('palp'): c = c * PELE * .80; k = V_ > .72; c[k] = np.array((38, 48, 14.)); s *= .95
    elif n == 'boca': c = c * np.array((58, 14, 18.))
    elif n == 'dentes': c = c * np.array((228, 224, 196.))
    else:                                                                   # pele: pescoço, braço, mão, perna
        c = c * PELE
        if n == 'pescoco': s *= .66 + .2 * V_ * 0
        if n.startswith('braco'): s *= 1 - .30 * ss(.14, .0, V_); k = (np.abs(V_ - .40) < .012) & (np.abs(U - .5) < .18); c[k] = c[k] * .72
        if n.startswith('palma'): k = (np.abs((U * 10) % 1 - .5) < .06) & (V_ > .6); s *= .97
        if n[:2] in ('f_', 'th'): k = (np.abs(V_ - .42) < .035) | (np.abs(V_ - .70) < .035); c[k] = c[k] * .80; k = (V_ > .84) & (np.abs(U - .0) < .16) | (V_ > .84) & (U > .84); c[k] = np.array((206, 214, 140.))
        if n.startswith('pelePerna'): s *= 1 - .30 * ss(.30, .0, V_); k = np.exp(-((V_ - .55) / .08) ** 2 - (np.minimum(U, 1 - U) / .10) ** 2); s *= 1 - .16 * k
    if n.endswith('R') and n not in ('mangaR',) and not n.startswith(('preto', 'branco')): continue                               # o par usa o mesmo pedaço do atlas
    im[y0:y0 + h, x0:x0 + w] = c * np.asarray(s)[..., None]; feito[y0:y0 + h, x0:x0 + w] = True
By = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - .5
def sai(im, arq): h, w = im.shape[:2]; im = np.clip(im + np.tile(By, (h // 4, w // 4))[..., None] * 7, 0, 255); Image.fromarray(((im.astype(int) >> 3) << 3).astype(np.uint8)).save(arq)
sai(im, D + '/texturas/roraima.png')
# ── facão: aço claro com fio polido, furo na ponta e cabo de madeira com rebites
z_ = np.load(sys.argv[1]); fv, ft_ = z_['v'], z_['T']; t = (fv[:, 2] - fv[:, 2].min()) / np.ptp(fv[:, 2]); l_ = -fv[:, 0]; l_ = l_ - np.median(l_[t < .2]); e_ = fv[:, 1] / np.ptp(fv[:, 1])
COMP = .76; ESC = COMP / np.ptp(fv[:, 2]); lam = ss(.235, .275, t); costa = l_[t > .3].min(); a_ = l_ * ESC; a_ = np.where(t > .25, (l_ - costa) * ESC * (1.45 + .35 * ss(.3, .85, t)) - .040, a_ * 1.05); a_ = np.where((t > .80) & (a_ < -.026), -.040, a_); 
oe = [(q, a_[np.abs(t - q) < .010]) for q in np.linspace(.27, 1, 74)]; oe = [(q, w.min(), w.max()) for q, w in oe if len(w) and np.ptp(w) > .015]; oq, ol, oh = map(np.array, zip(*oe)); c_ = np.clip((a_ - np.interp(t, oq, ol)) / (np.interp(t, oq, oh) - np.interp(t, oq, ol)), 0, 1)   # contorno do desenho: largo, barriga no fio e ponta cortada na diagonal
nl = np.interp(t, (.27, .80, 1), (-.036, -.052, .070)); nh = Pc((.25, .5, .75, .9, 1), (.066, .088, .101, .098, .078))(np.clip(t, .25, 1)); a_ = np.where(t > .262, nl + c_ * (nh - nl), a_)
grosso = e_ * np.where(t > .25, .012, .036)
FH, FW = 128, 512; FL = (-.075, .150); X, Y = np.meshgrid((np.arange(FW) + .5) / FW, FL[0] + (np.arange(FH) + .5) / FH * (FL[1] - FL[0])); r = ru[:FH, :FW]; f = fino[:FH, :FW]; 
env = [(q, a_[np.abs(t - q) < .012]) for q in np.linspace(0, 1, 90)]; tp = Pc((.25, .5, .75, .9, 1), (.066, .088, .101, .098, .078))(np.clip(X, .25, 1))
c = np.ones((FH, FW, 3)) * np.array((150, 154, 158.)); s = .88 + .16 * r + .10 * (f - .5) + .025 * np.sin(Y * 420 + X * 6); k = Y > tp - .030; c[k] = (206, 210, 214); k = np.abs(Y - tp + .031) < .0022; c[k] = (84, 88, 92); k = (gr(9)[:FH, :FW] > .80) & (fino[:FH, :FW] > .35) & (Y < tp - .03); c[k] = (118, 84, 58); k = np.hypot((X - .84) * COMP, Y + .006) < .0125; c[k] = (22, 24, 24); k = np.abs(np.hypot((X - .84) * COMP, Y + .006) - .0145) < .0018; c[k] = (96, 100, 104)
k = X < .245; c[k] = np.array((92, 58, 32.)); s = np.where(k, .78 + .22 * r + .20 * np.sin(Y * 700 + 5 * np.sin(X * 60) + 4 * r), s); c[(X > .228) & (X < .25)] = (52, 40, 30)
for q in (.055, .125, .195): d_ = np.hypot((X - q) * COMP, Y - np.median(a_[t < .2])); c[d_ < .0080] = (196, 176, 120); c[(d_ >= .0080) & (d_ < .0100)] = (36, 24, 16)
sai(c * s[..., None], D + '/texturas/facao.png')
# ══ malhas e esqueleto
up = lambda: bpy.context.view_layer.update(); inv = ga.matrix_world.inverted(); bpy.context.view_layer.objects.active = ga; bpy.ops.object.mode_set(mode='EDIT'); eb = ga.data.edit_bones
def osso(n, pai, h, d, z): b = eb.new(n); b.use_connect = False; b.head = inv @ Vector(h); b.tail = inv @ (Vector(h) + Vector(d)); b.parent = eb[pai]; b.align_roll(inv.to_3x3() @ Vector(z))
cb_ = lambda x, y, z: (x * KB, .012 + (y - .012) * KB, 1.70 + SOBE + (z - 1.70) * KB)
osso('jaw', 'spine.005', cb_(0, .02, 1.800), (0, -.06, 0), (0, 0, -1))
for L, s in (('L', 1), ('R', -1)): osso('eye.' + L, 'spine.005', cb_(s * EX, -.12, EZ), (0, 0, .03), (0, -1, 0)); osso('lid.' + L, 'spine.005', cb_(s * EX, -.13, EZ + EB), (0, 0, .03), (0, -1, 0))
bpy.ops.object.mode_set(mode='OBJECT'); up()
def material(nome): img = bpy.data.images.load(f'{D}/texturas/{nome}.png'); img.pack(); mt = bpy.data.materials.new(nome); mt.use_backface_culling = False; mt.use_nodes = True; nt = mt.node_tree; ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = img; ti.interpolation = 'Closest'; bs = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); nt.links.new(ti.outputs[0], bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = 1; return mt
def malha(nome, V, F, UV, W, mt, liso=True):
    me = bpy.data.meshes.new(nome); me.from_pydata([tuple(v) for v in V], [], [tuple(f) for f in F]); ul = me.uv_layers.new(name='UVMap').data; i = 0
    for p, uv in zip(me.polygons, UV):
        for li, q in zip(p.loop_indices, uv): ul[li].uv = q
    o = bpy.data.objects.new(nome, me); bpy.context.collection.objects.link(o); gs = {}
    for i, w in enumerate(W):
        for b, k in w.items(): (gs.get(b) or gs.setdefault(b, o.vertex_groups.new(name=b))).add([i], float(k), 'REPLACE')
    [setattr(p, 'use_smooth', liso) for p in me.polygons]; me.materials.append(mt); return o
def orienta(V, F, UV, centro):                                            # todo triângulo olhando pra fora da peça
    FF, UU = [], []
    for f, u in zip(F, UV):
        a = V[f[0]]; n = np.cross(V[f[1]] - a, V[f[2]] - a) if len(f) == 3 or np.linalg.norm(np.cross(V[f[1]] - a, V[f[2]] - a)) > 1e-12 else np.cross(V[f[2]] - a, V[f[3]] - a); m = V[list(f)].mean(0)
        if n @ (m - centro(m)) < 0: f, u = f[::-1], u[::-1]
        FF.append(f); UU.append(u)
    return FF, UU
mt = material('roraima'); objs = []
for p in P:
    V = p['V']; n = p['nome']; G = p['pts'].mean(1); x0, y0, w, h = p['rect']; mg = .6
    if n in ('frente', 'costas', 'gola', 'cabeca', 'cabelo', 'pescoco') or n.startswith('quadril'): ce = lambda m: np.array((0, .015, min(m[2], 1.95) if n in ('cabeca', 'cabelo') else m[2]))
    elif n.startswith(('branco', 'preto', 'palp', 'boca', 'dentes')): ce = lambda m: m + np.array((0, .1, 0))
    elif n.startswith('tira'): ce = lambda m, s=np.sign(V[0, 0]): np.array((s * .16, m[1], .0))
    else: ce = lambda m, G=G: (lambda i: G[i])(int(np.argmin(np.linalg.norm(G - m, axis=1))))
    if n.startswith('sola'): ce = lambda m, G=G: G[1] * np.array((1, 1, 0)) + np.array((0, 0, .015))
    F, UV = orienta(V, p['F'], [[((x0 + mg + u * (w - 2 * mg)) / N, 1 - (y0 + mg + v * (h - 2 * mg)) / N) for u, v in q] for q in p['UV']], ce); objs.append(malha(n, V, F, UV, p['W'], mt))
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in objs]; bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.join(); corpo = objs[0]
import bmesh
bm = bmesh.new(); bm.from_mesh(corpo.data); dl = bm.verts.layers.deform.active; hv = [v for v in bm.verts if v.co.z > 1.69]                       # cabeça um pouco menor (adulto): encolhe em volta do pescoço
for v in hv:
    if any(corpo.vertex_groups[g].name in ('spine.005', 'jaw', 'lid.L', 'lid.R', 'eye.L', 'eye.R') and k > .5 for g, k in v[dl].items()): v.co = Vector((0, .012, 1.70)) + (v.co - Vector((0, .012, 1.70))) * KB + Vector((0, 0, SOBE))
bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=2e-5); bm.to_mesh(corpo.data); bm.free(); corpo.name = corpo.data.name = 'roraima'
# facão na palma direita: cabo no eixo y, lâmina pra frente (−y), fio pra fora dos dedos
pega = np.array((-.878, -.012, 1.496)); o = malha('facao', fv, [], [], [], material('facao')); bpy.data.objects.remove(o); Vf = np.stack([pega[0] - (a_ - np.median(a_[t < .2])), pega[1] - (t - .125) * COMP, pega[2] + grosso], 1)
UVf = [[(t[i], 1 - (a_[i] - FL[0]) / (FL[1] - FL[0])) for i in f_] for f_ in ft_]; o = malha('facao', Vf, [tuple(map(int, f_)) for f_ in ft_], UVf, [{'hand.R': 1}] * len(Vf), bpy.data.materials['facao'], False)
bpy.context.view_layer.objects.active = o; m = o.modifiers.new('w', 'WELD'); m.merge_threshold = .0012; bpy.ops.object.modifier_apply(modifier='w'); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = 300 / len(o.data.polygons); bpy.ops.object.modifier_apply(modifier='d')
for q in (corpo, o): q.parent = ga; q.matrix_parent_inverse = ga.matrix_world.inverted(); q.modifiers.new('a', 'ARMATURE').object = ga
[q.data.calc_loop_triangles() for q in (corpo, o)]; print('TRI', len(corpo.data.loop_triangles), len(o.data.loop_triangles)); bpy.ops.export_scene.gltf(filepath=D + '/exports/roraima_v1.glb', export_format='GLB', export_animations=False); print('OK')
