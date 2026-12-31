# PSX_LIB (31/12): passa um modelo pronto pra PSX e liga no esqueleto do elenco (nomes e orientações do Gusta; usar com `soGiro` no elenco4).
# Cada peça = vértices, faces, pesos por osso e uma função de cor por POSIÇÃO; a lib abre o mapa, assa luz, sombra e pontilhado de 15 bits, monta ossos (+ jaw, eye.*, lid.*) e exporta.
import bpy, bmesh, math, os, logging, numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from scipy import ndimage as ndi; from scipy.spatial import cKDTree; from scipy.interpolate import PchipInterpolator
from PIL import Image, ImageDraw, ImageFont
logging.disable(50); R0 = os.getcwd(); GUSTA = R0 + '/material/producao/modelos-pagos/simple_character_psx/gusta_anim_v2.glb'; F_ = '/usr/share/fonts/'
FT = lambda n, t: ImageFont.truetype({'i': F_ + 'opentype/inter/Inter-ExtraBold.otf', 's': F_ + 'truetype/liberation/LiberationSans-Bold.ttf', 'r': F_ + 'truetype/dejavu/DejaVuSerif-Bold.ttf'}[n], t)
ss = lambda a, b, x: (lambda k: k * k * (3 - 2 * k))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)); A3 = lambda *v: np.array(v, float)
rng = np.random.default_rng(31); RU = ndi.zoom(rng.random((90, 90, 90)), 1, order=1)
def ruido(p, f=60): return ndi.map_coordinates(RU, [(p[:, k] * f) % 89 for k in range(3)], order=1, mode='wrap')
def mist(*pp):
    d = {}
    for o, k in pp: d[o] = d.get(o, 0) + float(k)
    return {o: k for o, k in d.items() if k > .003}
def limpa(): bpy.ops.wm.read_factory_settings(use_empty=True)
def importar(f): a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); return [o for o in bpy.data.objects if o not in a]
def obj(nome, V, F): me = bpy.data.meshes.new(nome); me.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(map(int, f)) for f in F]); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); return o
def ativa(o): bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
def compacta(V, F): u, i = np.unique(F, return_inverse=True); return V[u], i.reshape(np.shape(F))
def tris(o): o.data.calc_loop_triangles(); return np.array([v.co for v in o.data.vertices]), np.array([t.vertices for t in o.data.loop_triangles])
def reduz(V, F, n, solda=.0003, voxel=None, liso=0, sim=False):           # malha densa → n triângulos
    V, F = compacta(V, F); o = obj('t', V, F); ativa(o)
    if voxel: o.data.remesh_voxel_size = voxel; bpy.ops.object.voxel_remesh()
    else: m = o.modifiers.new('s', 'WELD'); m.merge_threshold = solda; bpy.ops.object.modifier_apply(modifier='s')
    if liso: m = o.modifiers.new('l', 'SMOOTH'); m.iterations = liso; m.factor = .5; bpy.ops.object.modifier_apply(modifier='l')
    for _ in range(4):
        k = sum(len(p.vertices) - 2 for p in o.data.polygons)
        if k <= n * 1.03: break
        m = o.modifiers.new('d', 'DECIMATE'); m.ratio = n / k; m.use_collapse_triangulate = True; m.use_symmetry = sim; bpy.ops.object.modifier_apply(modifier='d')
    v, f = tris(o); bpy.data.objects.remove(o); return v, f
arvore = lambda V, F: BVHTree.FromPolygons([tuple(v) for v in V], [tuple(map(int, f)) for f in F])
def bari(p, a, b, c): v0, v1, v2 = b - a, c - a, p - a; d00, d01, d11, d20, d21 = v0 @ v0, v0 @ v1, v1 @ v1, v2 @ v0, v2 @ v1; q = max(d00 * d11 - d01 * d01, 1e-16); v = (d11 * d20 - d01 * d21) / q; w = (d00 * d21 - d01 * d20) / q; r = np.clip([1 - v - w, v, w], 0, 1); return r / r.sum()
class Densa:                                                              # malha original com cor: textura (uv por canto) ou cor por face
    def __init__(s, V, F, uv=None, tex=None, cor=None): s.V, s.F, s.uv, s.tex, s.cor = V, F, uv, tex, cor; s.t = arvore(V, F)
    def em(s, p, f):
        if s.tex is None or (s.cor is not None and s.cor[f][0] >= 0): return s.cor[f]
        i = s.F[f]; u = bari(np.array(p), *s.V[i]) @ s.uv[f]; im = s.tex if not isinstance(s.tex, list) else s.tex[s.qual[f]]; h, w = im.shape[:2]; return im[min(h - 1, max(0, int((1 - u[1] % 1) * h))), min(w - 1, max(0, int((u[0] % 1) * w)))]
    def perto(s, P): return np.array([s.em(*(lambda q: (q[0], q[2]))(s.t.find_nearest(Vector(p)))) for p in P], float)
    def frente(s, P, y=-.5):                                              # o que se vê de frente (olho no fundo da órbita, cílio na frente da pele)
        r = []
        for p in P: h, _, f, _ = s.t.ray_cast(Vector((p[0], y, p[2])), Vector((0, 1, 0))); r.append(s.em(h, f) if h is not None and abs(h.y - p[1]) < .035 else s.em(*(lambda q: (q[0], q[2]))(s.t.find_nearest(Vector(p)))))
        return np.array(r, float)
def decalque(c, p, img, x, z, larg, alt, m=None, eixo=0, inv=False):      # desenho RGBA colado em (x, z)
    img = np.asarray(img, float); u = (p[:, eixo] - x) / larg * (-1 if inv else 1) + .5; v = .5 - (p[:, 2] - z) / alt; k = (u > 0) & (u < 1) & (v > 0) & (v < 1) & (True if m is None else m)
    if not k.any(): return c
    h, w = img.shape[:2]; f = max(1, int(h / 90)); g = np.stack([ndi.uniform_filter(img[..., i], f) for i in range(4)], -1); q = np.stack([ndi.map_coordinates(g[..., i], [v[k] * h - .5, u[k] * w - .5], order=1, mode='nearest') for i in range(4)], -1); a = q[:, 3:] / 255; c[k] = c[k] * (1 - a) + q[:, :3] * a; return c
def letra(t, cor, f='i', tam=160, borda=0, cb=(0, 0, 0, 255)): b = FT(f, tam).getbbox(t); i = Image.new('RGBA', (b[2] - b[0] + 20 + 2 * borda, b[3] - b[1] + 20 + 2 * borda), (0, 0, 0, 0)); ImageDraw.Draw(i).text((10 + borda - b[0], 10 + borda - b[1]), t, font=FT(f, tam), fill=cor, stroke_width=borda, stroke_fill=cb); return i
def anel(z, rx, ry, cy, angs, e=2.3, cx=0): return [(cx + rx * np.sign(math.sin(a)) * abs(math.sin(a)) ** (2 / e), cy - ry * np.sign(math.cos(a)) * abs(math.cos(a)) ** (2 / e), z) for a in angs]
def tubo(cs, rs, n, up=(0, 0, 1)):
    cs = np.array(cs, float); out = []; q0 = np.linspace(0, 2 * math.pi, n, False)
    for i, c in enumerate(cs):
        t = cs[min(i + 1, len(cs) - 1)] - cs[max(i - 1, 0)]; t /= np.linalg.norm(t); a = np.cross(up, t); a /= np.linalg.norm(a); b = np.cross(t, a); r = rs[i] if isinstance(rs[i], (tuple, list)) else (rs[i], rs[i]); out.append([c + a * math.sin(q) * r[0] + b * math.cos(q) * r[1] for q in q0])
    return np.array(out)
def grade(pts, fecha=True, tampa=(0, 0)):                                 # linhas × colunas → V, F
    pts = np.array(pts, float); R, C = pts.shape[:2]; F = [t for i in range(R - 1) for j in range(C if fecha else C - 1) for a, b in [(j, (j + 1) % C)] for t in ((i * C + a, i * C + b, (i + 1) * C + b), (i * C + a, (i + 1) * C + b, (i + 1) * C + a))]
    for l, i in ((0, 0), (1, R - 1)):
        if tampa[l]: F += [(i * C, i * C + j, i * C + j + 1) for j in range(1, C - 1)]
    return pts.reshape(-1, 3), np.array(F)
def orienta(V, F, centro):                                                # normal pra fora; centro = ponto fixo, eixo (grade) ou função
    c = V[F].mean(1); n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); q = np.array([centro(p) for p in c]) if callable(centro) else np.asarray(centro)
    m = np.einsum('ij,ij->i', n, c - q) < 0; F = F.copy(); F[m] = F[m][:, ::-1]; return F
def eixo_de(pts): G = np.array(pts, float).mean(1); return lambda m: G[int(np.argmin(np.linalg.norm(G - m, axis=1)))]
def mechas(C, R, L):                                                      # cabelo em mechas grossas sobre o crânio (centro C, raios R). L: (az0, az1, el0, el1, larg, esp, puxa pra fora, onda) em graus e metros
    C, R = A3(*C), A3(*R); Vs, Fs, b = [], [], 0; s = np.linspace(0, 1, 8); pf = np.array([.55, .90, 1, .98, .88, .68, .40, .03])
    def ponto(az, el, k): a = math.radians(az); q = A3(math.sin(a), -math.cos(a), 0); return C + (R + k) * (q * math.cos(el) + A3(0, 0, math.sin(el))) if el >= 0 else C + (R + k) * (q * (1 - .10 * el * el)) + A3(0, 0, R[2] * el * 1.25)
    for az0, az1, e0, e1, lg, es, fl, on in L:
        e0, e1 = math.radians(e0), math.radians(e1); P = np.array([ponto(az0 + (az1 - az0) * k ** .8 + on * math.sin(k * 5.2 + az0), e0 + (e1 - e0) * k, .002 + es * .5 * math.sin(math.pi * min(1, k * 1.2)) + fl * k ** 3) for k in s]); P[:, 2] += max(0, fl) * .55 * s ** 4; r = []
        for i, p in enumerate(P):
            t = P[min(i + 1, 7)] - P[max(i - 1, 0)]; t /= np.linalg.norm(t); n = (p - C) * (1, 1, .6 if p[2] > C[2] else 0); n -= t * (n @ t); n /= np.linalg.norm(n) + 1e-9; w = np.cross(t, n); r.append([p - w * lg * pf[i] / 2, p + n * es * pf[i], p + w * lg * pf[i] / 2, p - n * es * .5 * pf[i]])
        V, F = grade(np.array(r), tampa=(1, 0)); F = orienta(V, F, eixo_de(r)); Vs.append(V); Fs.append(F + b); b += len(V)
    return np.concatenate(Vs), np.concatenate(Fs)
def casca(C, R, z0, nseg=18, nr=6):                                       # couro do cabelo por baixo das mechas; z0(az em rad) = até onde desce
    an = np.linspace(0, 2 * math.pi, nseg, False); r = []
    for k in np.linspace(.12, 1, nr): r.append([(lambda e, a: (C[0] + R[0] * math.cos(e) * math.sin(a), C[1] - R[1] * math.cos(e) * math.cos(a), C[2] + R[2] * math.sin(e)))(math.pi / 2 + (math.asin(np.clip((z0(a) - C[2]) / R[2], -.95, .95)) - math.pi / 2) * k, a) for a in an])
    V, F = grade(np.array(r), tampa=(1, 0)); return V, orienta(V, F, lambda m: A3(*C))
def madeixas(C, R, L, ns=9):                                             # cabelo desenhado mecha a mecha. L: ([(az, el, folga)…], largura, espessura, onda em graus). Devolve V, F e tinta(p, base, risco, brilho): traço de nanquim na borda, fio e luz por mecha
    C, R = A3(*C), A3(*R); Vs, Fs, b, KP, KW, KI = [], [], 0, [], [], []; pf = np.interp(np.linspace(0, 1, ns), [0, .12, .35, .6, .8, .92, 1], [.50, .85, 1, .92, .66, .36, .02])
    def ponto(az, el, k): a = math.radians(az); e = math.radians(el); q = A3(math.sin(a), -math.cos(a), 0); return C + (R + k) * (q * math.cos(e) + A3(0, 0, math.sin(e))) if e >= 0 else C + (R + k) * q * (1 - .06 * e * e) + A3(0, 0, R[2] * e * 1.25)
    for im, (ct, lg, es, on) in enumerate(L):
        ct = np.array(ct, float); t0 = np.linspace(0, 1, len(ct)); tt = np.linspace(0, 1, ns); g = np.stack([PchipInterpolator(t0, ct[:, k])(tt) for k in range(3)], 1); P = np.array([ponto(a + on * math.sin(k * 7.5 + im * 1.7) * k, e, f) for (a, e, f), k in zip(g, tt)]); r = []
        for i, p in enumerate(P):
            t = P[min(i + 1, ns - 1)] - P[max(i - 1, 0)]; t /= np.linalg.norm(t) + 1e-9; n = (p - C) * (1, 1, .7 if p[2] > C[2] else 0); n -= t * (n @ t); n /= np.linalg.norm(n) + 1e-9; w = np.cross(t, n); l = lg * pf[i]; r.append([p - w * l / 2, p - w * l * .22 + n * es * pf[i] * .8, p + w * l * .16 + n * es * pf[i], p + w * l / 2, p - n * es * .4 * pf[i]])
            KP.append(p); KW.append((*w, max(l, .004))); KI.append((im, tt[i]))
        V, F = grade(np.array(r), tampa=(1, 0)); F = orienta(V, F, eixo_de(r)); Vs.append(V); Fs.append(F + b); b += len(V)
    KP, KW, KI = map(np.array, (KP, KW, KI)); tr = cKDTree(np.concatenate([KP[:-1] * (1 - q) + KP[1:] * q for q in (0, .25, .5, .75)])); m_ = len(KP) - 1
    def tinta(p, base, risco, brilho, onde=.34, larg=.085):
        _, i = tr.query(p); i = i % m_; u = np.einsum('ij,ij->i', p - KP[i], KW[i][:, :3]) / KW[i][:, 3]; k = KI[i, 1]; im = KI[i, 0]; h = np.modf(np.abs(np.sin(im * 12.98)) * 43.7)[0]; f = ruido(np.stack([u * 1.4 + im * 3.1, k * .5, im * .77], 1), 6)
        c = np.asarray(base, float) * (.80 + .26 * h + .26 * (f - .5) + .16 * np.clip(1 - np.abs(u + .12) * 3, 0, 1))[:, None]; q = (((np.abs(u) > .40) | (np.abs(u - .20 + .1 * h) < .030) & (k > .30)) & (k > .16))[:, None]; c = np.where(q, np.asarray(risco, float), c)
        l = (np.abs(k - onde - .10 * (h - .5) - .05 * np.sin(u * 9)) < larg * (.35 + f)) & (np.abs(u) < .36) & (np.sin(u * 46 + im) > -.35); return np.where(l[:, None], np.asarray(brilho, float), c)
    return np.concatenate(Vs), np.concatenate(Fs), tinta
class Boneco:
    def __init__(s, nome, pasta, J):                                      # J: juntas novas (só .L; o .R espelha)
        s.nome, s.D, s.P = nome, pasta, []; os.makedirs(pasta + '/texturas', exist_ok=True); os.makedirs(pasta + '/exports', exist_ok=True); g = importar(GUSTA); s.ga = next(o for o in g if o.type == 'ARMATURE'); [bpy.data.objects.remove(o) for o in g if o is not s.ga]
        s.ga.animation_data_clear(); [bpy.data.actions.remove(a) for a in list(bpy.data.actions)]; [setattr(pb, 'matrix_basis', Matrix()) for pb in s.ga.pose.bones]; bpy.context.view_layer.update(); s.G = {b.name: np.array(s.ga.matrix_world @ b.head_local) for b in s.ga.data.bones}; s.J = {k: A3(*v) for k, v in J.items()}
    def braco(s, S, L1, L2, h):                                           # ombro + comprimentos; a direção é a da base. h = tamanho da mão
        G, d = s.G, lambda a, b: (s.G[b] - s.G[a]) / np.linalg.norm(s.G[b] - s.G[a]); S = A3(*S); E = S + d('upper_arm.L', 'forearm.L') * L1; H = E + d('forearm.L', 'hand.L') * L2; s.hm = h; s.J.update({'shoulder.L': A3(S[0] * .30, S[1] - .02, S[2] + .012), 'upper_arm.L': S, 'forearm.L': E, 'hand.L': H})
        for n, p in G.items():
            if n.endswith('.L') and n.startswith(('f_', 'thumb', 'palm')): s.J[n] = H + (p - G['hand.L']) * h
        return S, E, H
    def peca(s, nome, V, F, W, cor, dens=1., plano=None, ao=True, luz=1., alvo=None, liso=None): # alvo: faces (máscara) que ganham dens×k e mapa de frente · W: função(ponto) → {osso: peso} ou lista; plano: ângulo mínimo pra abrir o mapa de frente
        V = np.asarray(V, float); W = [W(p) for p in V] if callable(W) else W; s.P.append(dict(nome=nome, V=V, F=np.asarray(F, int), W=W, cor=cor, dens=dens, plano=plano, ao=ao, luz=luz, alvo=alvo, liso=liso))   # liso: ponto → (quanto, normal) pra tirar mancha de luz do rosto
    def par(s, nome, V, F, W, cor, **k):                                  # peça do lado esquerdo + espelho
        V = np.asarray(V, float); F = np.asarray(F, int); W = [W(p) for p in V] if callable(W) else W; s.peca(nome + 'L', V, F, W, cor, **k); s.peca(nome + 'R', V * (-1, 1, 1), F[:, ::-1], [{(o[:-2] + '.R' if o.endswith('.L') else o[:-2] + '.L' if o.endswith('.R') else o): q for o, q in w.items()} for w in W], cor, **k)
    def maos(s, cor, unha, dens=1.3):                                     # palma e dedos com osso, no tamanho s.hm
        G, H0, H1 = s.G, s.G['hand.L'], s.J['hand.L']; T = lambda pts: H1 + (np.array(pts) - H0) * s.hm; pele = lambda p, n: np.tile(np.array(cor, float), (len(p), 1)) * (.94 + .1 * ruido(p))[:, None]
        pc = tubo([(.795, -.010, 1.533), (.825, -.012, 1.531), (.858, -.014, 1.528), (.886, -.014, 1.525), (.897, -.014, 1.524)], [(.032, .026), (.042, .025), (.054, .024), (.057, .020), (.050, .012)], 10); W = [mist(('forearm.L', .4), ('hand.L', .6))] * 10 + [{'hand.L': 1}] * 40; V, F = grade(T(pc), tampa=(0, 1)); s.par('palma', V, orienta(V, F, eixo_de(T(pc))), W, pele, dens=dens)
        for f, r0, dy in (('f_index', .0165, -.003), ('f_middle', .0172, 0), ('f_ring', .0165, .002), ('f_pinky', .0148, .004), ('thumb', .0195, 0)):
            a, b, c = (G[f'{f}.0{i}.L'] + A3(0, dy, 0) for i in (1, 2, 3)); d = (c - b) / np.linalg.norm(c - b); c0 = a - (b - a) * .35 if f != 'thumb' else A3(.822, -.030, 1.524); ft = c + d * .026; pp = [c0, a, (a + b) / 2, b, (b + c) / 2 if f != 'thumb' else b * .4 + c * .6, c, ft, ft + d * .010]; rr = A3(.9, 1.02, 1, 1, .97, .95, .86, .45) * r0; n = lambda i: f'{f}.0{i}.L'
            ww = [{'hand.L': 1}, mist(('hand.L', .45), (n(1), .55)), {n(1): 1}, mist((n(1), .5), (n(2), .5)), {n(2): 1}, mist((n(2), .5), (n(3), .5)), {n(3): 1}, {n(3): 1}]; pf = T(tubo(pp, rr, 6, up=(0, 0, 1) if f != 'thumb' else (1, 0, .3))); V, F = grade(pf, tampa=(0, 1)); pt = T([ft])[0]
            s.par(f, V, orienta(V, F, eixo_de(pf)), [w for w in ww for _ in range(6)], lambda p, n_, pt=pt, th=f == 'thumb': np.where(((np.linalg.norm(p * (1, 1, 1) - pt * np.stack([np.sign(p[:, 0]), np.ones(len(p)), np.ones(len(p))], 1), axis=1) < .013 * s.hm) & ((n_[:, 1] < -.4) if th else (n_[:, 2] > .45)))[:, None], np.array(unha, float), pele(p, n_)), dens=dens)
    def rosto_vivo(s, face, olho, boca, cor_palp, cor_cilio, cor_boca=(92, 26, 34)):    # olho: x, z, rx, rz · boca: z, hw. Pálpebra em casca (osso escala em y) e boca que abre com o jaw
        t = face; y = lambda x, z: (lambda h: h.y if h else -.10)(t.ray_cast(Vector((x, -.6, z)), Vector((0, 1, 0)))[0]); tx = np.linspace(-1, 1, 9)
        for L, sg in (('L', 1), ('R', -1)):
            top = olho['z'] + olho['rz']; pts = []
            for k in (0, .34, .68, .90, 1): pts.append([(sg * olho['x'] + olho['rx'] * u, 0, olho['z'] + olho['rz'] * c * (1 - 2 * k) + olho.get('inc', 0) * u * sg) for u, c in zip(tx, np.sqrt(np.maximum(0, 1 - np.abs(tx) ** 2.4)))])
            pts = np.array(pts); pts[..., 1] = [[min(y(q[0], q[2]), y(q[0], olho['z'])) - olho.get('dy', .0045) for q in l] for l in pts]; V, F = grade(pts, False); F = orienta(V, F, lambda m: m + (0, .1, 0)); s.J['lid.' + L] = A3(sg * olho['x'], pts[0, 4, 1], top); s.J['eye.' + L] = A3(sg * olho['x'], pts[0, 4, 1], olho['z'])
            ci = np.repeat([0, 0, 0, 1, 1], 9); vi = {tuple(np.round(v, 5)): c for v, c in zip(V, ci)}; zb = lambda p, sg=sg: olho['z'] - olho['rz'] * np.sqrt(np.maximum(0, 1 - np.abs((p[:, 0] - sg * olho['x']) / olho['rx']) ** 2.4)) + olho.get('inc', 0) * (p[:, 0] - sg * olho['x']) / olho['rx'] * sg
            s.peca('palp' + L, V, F, lambda p, L=L: {'lid.' + L: 1}, lambda p, n, zb=zb: np.where((p[:, 2] < zb(p) + olho['rz'] * .20)[:, None], np.array(cor_cilio, float), np.array(cor_palp, float)), dens=2., ao=False, liso=lambda p: (1, (p[0] * 4, -1, .15)))
        tx = np.linspace(-1, 1, 7); hw = boca['hw']; pts = np.array([[(hw * u, y(hw * u, boca['z']) - .0022, boca['z'] + boca.get('curva', 0) * u * u - dz) for u in tx] for dz in (0, .0004, .0008)]); V, F = grade(pts, False); arc = 1 - tx ** 2; W = [{'spine.005': 1}] * 7 + [mist(('jaw', .5 * a), ('spine.005', 1 - .5 * a)) for a in arc] + [mist(('jaw', a), ('spine.005', 1 - a)) for a in arc]
        s.peca('boca', V, orienta(V, F, lambda m: m + (0, .1, 0)), W, lambda p, n: np.tile(np.array(cor_boca, float), (len(p), 1)), dens=1.5, ao=False); s.J['jaw'] = A3(0, .015, boca['z'] + .02)
    def fecha(s, dens=1., brilho=None):
        Vs, Fs, Pi, b = [], [], [], 0
        for i, p in enumerate(s.P): Vs.append(p['V']); Fs.append(p['F'] + b); Pi += [i] * len(p['F']); b += len(p['V'])
        V, F, Pi = np.concatenate(Vs), np.concatenate(Fs), np.array(Pi); W = [w for p in s.P for w in p['W']]; ar = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1); k = ar > 1e-10; manter = k; m0 = np.cumsum([0] + [len(p['F']) for p in s.P]); F, Pi = F[k], Pi[k]; o = obj(s.nome, V, F); me = o.data; me.uv_layers.new(name='UVMap'); ativa(o); [setattr(q, 'use_smooth', True) for q in me.polygons]
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT'); uv = np.empty(len(me.loops) * 2, 'f'); L_ = me.uv_layers[0].data; L_.foreach_get('uv', uv); uv = uv.reshape(-1, 3, 2).astype(float)
        n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); a3 = np.linalg.norm(n, axis=1); n /= a3[:, None] + 1e-15; e1, e2 = uv[:, 1] - uv[:, 0], uv[:, 2] - uv[:, 0]; a2 = np.abs(e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]); esc = math.sqrt(a2.sum() / a3.sum())
        for i, p in enumerate(s.P):
            m = Pi == i
            if p['plano'] is not None:
                q = m & (n[:, 1] < -p['plano'])
                if p['alvo'] is not None: q[np.nonzero(m)[0][~p['alvo'][0][manter[m0[i]:m0[i] + len(p['F'])]]]] = False
                uv[q] = V[F[q]][:, :, [0, 2]] * esc
                if p['alvo'] is not None: uv[q] *= p['alvo'][1]
            uv[m] *= p['dens']
        L_.foreach_set('uv', uv.astype('f').ravel()); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(rotate=True, scale=True, margin_method='FRACTION', margin=.0022); bpy.ops.object.mode_set(mode='OBJECT'); L_ = me.uv_layers[0].data; q = np.empty(len(me.loops) * 2, 'f'); L_.foreach_get('uv', q); uv = q.reshape(-1, 3, 2).astype(float)
        nv = np.array([q.normal for q in me.vertices]); b = 0
        for p in s.P:
            if p['liso']:
                for i in range(len(p['V'])): k, q = p['liso'](p['V'][i]); q = nv[b + i] * (1 - k) + np.array(q) / np.linalg.norm(q) * k; nv[b + i] = q / np.linalg.norm(q)
            b += len(p['V'])
        if any(p['liso'] for p in s.P): me.normals_split_custom_set_from_vertices([tuple(q) for q in nv])
        tot = arvore(V, F); DIR = [Vector(d).normalized() for d in np.random.default_rng(1).normal(size=(28, 3))]; aov = np.ones(len(V)); b = 0
        for p in s.P:
            if p['ao']: aov[b:b + len(p['V'])] = [sum(tot.ray_cast(Vector(a + m * .006), d if d.dot(Vector(m)) > 0 else -d, .20)[0] is None for d in DIR) / len(DIR) for a, m in zip(p['V'], nv[b:b + len(p['V'])])]
            b += len(p['V'])
        im = np.zeros((N_, N_, 3)); feito = np.zeros((N_, N_)); Y_, X_, T_, B_ = [], [], [], []                                       # rasteriza
        for t, q in enumerate(uv):
            q = np.stack([q[:, 0] * N_, (1 - q[:, 1]) * N_], 1); a = np.maximum(0, q.min(0).astype(int) - 1); e = np.minimum(N_, q.max(0).astype(int) + 2); X, Y = np.meshgrid(np.arange(a[0], e[0]) + .5, np.arange(a[1], e[1]) + .5); d = (q[1, 1] - q[2, 1]) * (q[0, 0] - q[2, 0]) + (q[2, 0] - q[1, 0]) * (q[0, 1] - q[2, 1])
            if abs(d) < 1e-9 or X.size == 0: continue
            l0 = ((q[1, 1] - q[2, 1]) * (X - q[2, 0]) + (q[2, 0] - q[1, 0]) * (Y - q[2, 1])) / d; l1 = ((q[2, 1] - q[0, 1]) * (X - q[2, 0]) + (q[0, 0] - q[2, 0]) * (Y - q[2, 1])) / d; l2 = 1 - l0 - l1; m = np.minimum(np.minimum(l0, l1), l2); g = -1.1 / max(1, min(np.linalg.norm(q[0] - q[1]), np.linalg.norm(q[1] - q[2]), np.linalg.norm(q[2] - q[0]))); j, i = np.nonzero(m >= g); w = m[j, i]; yy, xx = a[1] + j, a[0] + i; k = (w >= 0) | (feito[yy, xx] == 0); j, i, yy, xx, w = j[k], i[k], yy[k], xx[k], w[k]
            feito[yy, xx] = np.maximum(feito[yy, xx], np.where(w >= 0, 2, 1)); Y_.append(yy); X_.append(xx); T_.append(np.full(len(yy), t)); B_.append(np.stack([l0[j, i], l1[j, i], l2[j, i]], 1))
        Y_, X_, T_, B_ = map(np.concatenate, (Y_, X_, T_, B_)); o_ = np.argsort(B_.min(1), kind='stable'); Y_, X_, T_, B_ = Y_[o_], X_[o_], T_[o_], B_[o_]; k = Y_ * N_ + X_; _, u = np.unique(k[::-1], return_index=True); u = len(k) - 1 - u; Y_, X_, T_, B_ = Y_[u], X_[u], T_[u], B_[u]
        p3 = np.einsum('ij,ijk->ik', B_, V[F[T_]]); n3 = np.einsum('ij,ijk->ik', B_, nv[F[T_]]); n3 /= np.linalg.norm(n3, axis=1)[:, None] + 1e-9; ao = np.einsum('ij,ij->i', B_, aov[F[T_]]); pi = Pi[T_]
        for i, p in enumerate(s.P):
            m = pi == i
            if not m.any(): continue
            c = np.asarray(p['cor'](p3[m], n3[m]), float)
            if p['ao']: fa_ = float(p['ao']); c = c * ((1 - fa_ * (.50 - .55 * np.clip(ao[m] * 1.15, 0, 1))) * (.93 + .12 * n3[m][:, 2]) * p['luz'])[:, None]
            im[Y_[m], X_[m]] = c
        i = ndi.distance_transform_edt(feito == 0, return_distances=False, return_indices=True); im = im[tuple(i)]; By = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - .5; im = np.clip(im + np.tile(By, (N_ // 4, N_ // 4))[..., None] * 7, 0, 255); arq = f'{s.D}/texturas/{s.nome}.png'; Image.fromarray(((im.astype(int) >> 3) << 3).astype(np.uint8)).save(arq)
        ga = s.ga; inv = ga.matrix_world.inverted(); J = dict(s.J); [J.setdefault(k[:-2] + '.R', v * (-1, 1, 1)) for k, v in list(J.items()) if k.endswith('.L')]; bpy.context.view_layer.objects.active = ga; bpy.ops.object.mode_set(mode='EDIT'); eb = ga.data.edit_bones; [setattr(q, 'use_connect', False) for q in eb]
        for n_, p in J.items():
            if n_ in eb: q = eb[n_]; d = inv @ Vector(p) - q.head; h, t = q.head.copy(), q.tail.copy(); q.head = h + d; q.tail = t + d
        def osso(n_, h, d, z): q = eb.new(n_); q.head = inv @ Vector(h); q.tail = inv @ (Vector(h) + Vector(d)); q.parent = eb['spine.005']; q.align_roll(inv.to_3x3() @ Vector(z))
        if 'jaw' in J: osso('jaw', J['jaw'], (0, -.06, 0), (0, 0, -1)); [osso(q + L, J[q + L], (0, 0, .03), (0, -1, 0)) for L in 'LR' for q in ('eye.', 'lid.')]
        bpy.ops.object.mode_set(mode='OBJECT'); fa = sorted({q for w in W for q in w} - {q.name for q in ga.data.bones}); assert not fa, fa; gs = {}
        for i, w in enumerate(W):
            w = sorted(w.items(), key=lambda q: -q[1])[:4]; t = sum(q for _, q in w)
            for q, k in w: (gs.get(q) or gs.setdefault(q, o.vertex_groups.new(name=q))).add([i], k / t, 'REPLACE')
        img = bpy.data.images.load(arq); img.pack(); mt = bpy.data.materials.new(s.nome); mt.use_backface_culling = False; mt.use_nodes = True; nt = mt.node_tree; ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = img; ti.interpolation = 'Closest'; bs = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); nt.links.new(ti.outputs[0], bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = 1; me.materials.append(mt)
        o.parent = ga; o.matrix_parent_inverse = ga.matrix_world.inverted(); o.modifiers.new('a', 'ARMATURE').object = ga; [bpy.data.objects.remove(q) for q in list(bpy.data.objects) if q is not ga and q is not o]; print('TRI', len(me.polygons), {p['nome']: len(p['F']) for p in s.P}); bpy.ops.export_scene.gltf(filepath=f'{s.D}/exports/{s.nome}_v1.glb', export_format='GLB', export_animations=False); print('OK')
N_ = 1024
