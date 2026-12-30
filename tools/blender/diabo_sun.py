# DIABO SUN (30/12, diretor): primeira mulher do elenco principal. Modelo enviado pelo diretor: "Scarlet the Demoness", SAB64 (Sketchfab), CC BY 4.0.
# Rosto, cabelo, chifres, asas, rabo e tridente são os do modelo, passados pra PS1; roupa FECHADA (couro preto e carmim) e corpo menos exagerado.
# O esqueleto sai com os nomes e as orientações do Gusta, então os clipes do elenco servem (só os giros: elenco4 `soGiro`). Ossos a mais: jaw, eye.*, lid.*, asa*.*, rabo.0–7
#   python tools/blender/diabo_sun.py <modelo_original.glb>
import bpy, sys, os, re, math, logging, numpy as np
from mathutils import Vector, Matrix, Quaternion
from mathutils.bvhtree import BVHTree
from scipy import ndimage as ndi
from PIL import Image
logging.disable(50); R0 = os.getcwd(); ORIG = os.path.abspath(sys.argv[1]); D = R0 + '/material/producao/personagens/diabo_sun'
GUSTA = R0 + '/material/producao/modelos-pagos/simple_character_psx/gusta_anim_v2.glb'; E = 1.024 / .846; N = 1024; K = N // 512
bpy.ops.wm.read_factory_settings(use_empty=True)
def importar(f):
    a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); return [o for o in bpy.data.objects if o not in a]
novos = importar(ORIG); [bpy.data.objects.remove(o) for o in novos if o.name.startswith('Icosphere')]; novos = list(bpy.data.objects); arm = next(o for o in novos if o.name == 'GLTF_created_0'); arm2 = next(o for o in novos if o.name == 'GLTF_created_1')
num = lambda n: int(re.search(r'_(\d+)$', n).group(1)) if re.search(r'_(\d+)$', n) else -1
B = {num(b.name): b.name for b in arm.data.bones}; H = {'O': arm.matrix_world.copy()}
up = lambda: bpy.context.view_layer.update()
up()
# tridente em relação à mão direita, na pose do modelo
mao_pose = arm.matrix_world @ arm.pose.bones[B[131]].matrix; tri = next(o for o in novos if o.type == 'MESH' and 'Material.001' in o.data.materials[0].name)
tri_v = [mao_pose.inverted() @ (tri.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world @ v.co) for v in tri.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices]
for pb in arm.pose.bones: pb.matrix_basis = Matrix()
up()
def mirar(i, d):                                                           # gira o osso i pra apontar pra d (mundo)
    pb = arm.pose.bones[B[i]]; a = (pb.tail - pb.head).normalized(); q = a.rotation_difference(Vector(d).normalized()); m = q.to_matrix().to_4x4() @ pb.matrix.to_quaternion().to_matrix().to_4x4(); m.translation = pb.head; pb.matrix = m; up()
for L, s, br in (('L', 1, (113, 112, 111)), ('R', -1, (133, 132, 131))):
    for i, d in zip(br, ((.228, 0, -.046), (.349, -.03, -.028), (.34, -.02, -.03))): mirar(i, (d[0] * s, d[1], d[2]))
dg = bpy.context.evaluated_depsgraph_get()
J = {i: (E * (arm.matrix_world @ arm.pose.bones[n].head)) for i, n in B.items()}
mao = arm.matrix_world @ arm.pose.bones[B[131]].matrix; tri_v = np.array([E * (mao @ v) for v in tri_v]); tc = tri_v.mean(0); tx_ = np.linalg.svd(tri_v - tc, full_matrices=False)[2][0]; tp = (tri_v - tc) @ tx_; tx_ = tx_ if (tp > np.percentile(tp, 0) + np.ptp(tp) * .75).sum() > (tp < tp.min() + np.ptp(tp) * .25).sum() else -tx_; tri_v = tri_v - tx_ * .52; tri_f = [tuple(p.vertices) for p in tri.data.polygons]
# ══ malhas densas: posição (T), grupos → ossos do Gusta
MAPA = {173: 'spine', 168: 'spine', 167: 'spine', 40: 'spine', 166: 'spine.001', 165: 'spine.002', 164: 'spine.003', 94: 'spine.004', 163: 'spine.003', 57: 'jaw', 53: 'jaw', 56: 'jaw', 55: 'jaw', 54: 'jaw', 50: 'jaw', 51: 'jaw', 52: 'jaw'}
for L, t in (('L', (7, 4, 3, 2, 12, 5, 6, 8, 9, 10, 11, 114, 113, 112, 111, 110)), ('R', (18, 15, 14, 13, 23, 16, 17, 19, 20, 21, 22, 134, 133, 132, 131, 130))):
    for i, n in zip(t, ('thigh', 'shin', 'foot', 'toe') + ('spine',) * 7 + ('shoulder', 'upper_arm', 'forearm', 'hand', 'hand')): MAPA[i] = n if n == 'spine' else n + '.' + L
    for k, (n, z) in enumerate((('thumb', 98), ('f_index', 95), ('f_middle', 101), ('f_ring', 104), ('f_pinky', 107))):
        for j in range(3): MAPA[(z + 2 - j) + (20 if L == 'R' else 0)] = f'{n}.0{j + 1}.{L}'
ASA = {'L': dict(zip((150, 149, 142, 141, 140, 139, 145, 144, 143, 148, 147, 146), range(12))), 'R': dict(zip((162, 161, 154, 153, 152, 151, 157, 156, 155, 160, 159, 158), range(12)))}
for L in 'LR': MAPA.update({i: f'asa{k:02d}.{L}' for i, k in ASA[L].items()})
MAPA.update({38 - k: f'rabo.{k // 2}' for k in range(15)}); MAPA[39] = 'spine'
MAPA.update({135: 'spine.003', 136: 'spine.003', 137: 'spine.003', 138: 'spine.003', 66: 'lid.L', 67: 'lid.R'}); MAPA.update({i: 'eye.L' for i in (46, 47, 48, 49)}); MAPA.update({i: 'eye.R' for i in (42, 43, 44, 45)})
CANTO = (61, 62); SEIO = (135, 136, 137, 138); QUADRIL = (5, 8, 10, 16, 19, 21)
OSS = []; 
def idx(n):
    if n not in OSS: OSS.append(n)
    return OSS.index(n)
[idx(n) for n in ['spine.005'] + sorted(set(MAPA.values()))]
def densa(o):
    me = o.evaluated_get(dg).data; me.calc_loop_triangles(); V = np.array([E * (o.matrix_world @ v.co) for v in me.vertices]); F = np.array([t.vertices for t in me.loop_triangles]); W = np.zeros((len(V), len(OSS))); g = {q.index: num(q.name) for q in o.vertex_groups}; se = np.zeros(len(V)); qd = np.zeros(len(V))
    for v in o.data.vertices:
        for q in v.groups:
            i = g[q.group]
            if i in CANTO: W[v.index, idx('jaw')] += q.weight * .5; W[v.index, 0] += q.weight * .5
            else: W[v.index, OSS.index(MAPA.get(i, 'spine.005'))] += q.weight
            if i in SEIO: se[v.index] += q.weight
            if i in QUADRIL: qd[v.index] += q.weight
    W /= np.maximum(W.sum(1, keepdims=True), 1e-6)
    # corpo de gente: busto e quadril menores, cintura menos fina
    y0 = .0; f = V[:, 1] < y0; V[:, 1] = np.where(f, y0 + (V[:, 1] - y0) * (1 - .27 * np.clip(se, 0, 1)), V[:, 1]); V[:, 0] *= 1 - .10 * np.clip(se, 0, 1); a = V[:, 1] > .05; V[:, 1] = np.where(a, .05 + (V[:, 1] - .05) * (1 - .27 * np.clip(qd, 0, 1)), V[:, 1])
    tronco = np.abs(V[:, 0]) < .30; c = np.exp(-((V[:, 2] - 1.25) / .075) ** 2) * tronco; V[:, 0] *= 1 + .13 * c; V[:, 1] *= 1 + .12 * c; q = np.exp(-((V[:, 2] - 1.03) / .09) ** 2) * tronco; V[:, 0] *= 1 - .06 * q
    m = o.data.materials[0].name
    if m in ('Irises', 'Pupils'):                                              # íris maior: olhar menos arregalado
        for sg in (1, -1): k = V[:, 0] * sg > 0; c = V[k].mean(0); V[k, 0] = c[0] + (V[k, 0] - c[0]) * 1.30; V[k, 2] = c[2] + .0045 + (V[k, 2] - c[2]) * 1.30
    return V, F, W
def sorriso(V):                                                            # torto: um canto da boca sobe mais (depois da redução, pra metade do rosto espelhar certo)
    V = V.copy()
    for i, dz, dx in ((61, .0105, .0045), (62, .0040, .0015)): c = np.array(J[i]); w = np.exp(-(((V[:, 0] - c[0]) / .017) ** 2 + ((V[:, 2] - c[2]) / .015) ** 2)) * (V[:, 1] < -.03) * (V[:, 2] > 1.49); V[:, 2] += dz * w; V[:, 0] += np.sign(c[0]) * dx * w
    return V
HI = {}
for o in novos:
    if o.type != 'MESH' or o is tri or not o.data.materials: continue
    m = o.data.materials[0].name
    if m in ('Underwear', 'Bikini_Top', 'Body_Hidden', 'Top_Mesh', 'Blush', 'Tears', 'Body_Shaded', 'Lips_Shaded', 'Eye_Highlight'): continue
    HI[m] = densa(o)
print('densas', {k: len(v[1]) for k, v in HI.items()})
ZP = 1.245 * E                                                            # corte do pescoço (fica dentro da gola)
def junta(ms, filtro=None):
    V, F, W, M = [], [], [], []; n = 0
    for m in ms:
        v, f, w = HI[m]; 
        if filtro is not None and m == 'Body': f = f[filtro(v[f].mean(1))]
        V.append(v); F.append(f + n); W.append(w); M += [m] * len(f); n += len(v)
    return np.concatenate(V), np.concatenate(F), np.concatenate(W), M
def obj(nome, V, F, W=None):
    me = bpy.data.meshes.new(nome); me.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(map(int, f)) for f in F]); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o)
    if W is not None:
        for k, n in enumerate(OSS):
            i = np.nonzero(W[:, k] > .004)[0]
            if len(i): g = o.vertex_groups.new(name=n); [g.add([int(j)], float(W[j, k]), 'REPLACE') for j in i]
    return o
def aplicar(o):
    bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
    for m in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=m.name)
def solda(o, d=.0004):
    m = o.modifiers.new('s', 'WELD'); m.merge_threshold = d; aplicar(o)
def reduz(o, n, sim=False):
    for _ in range(3):
        k = sum(len(p.vertices) - 2 for p in o.data.polygons)
        if k <= n * 1.04: break
        m = o.modifiers.new('d', 'DECIMATE'); m.ratio = n / k; m.use_collapse_triangulate = True
        if sim: m.use_symmetry = True; m.symmetry_axis = 'X'
        aplicar(o)
def arvore(V, F): return BVHTree.FromPolygons([tuple(v) for v in V], [tuple(map(int, f)) for f in F])
def bari(p, a, b, c):
    v0, v1, v2 = b - a, c - a, p - a; d00, d01, d11, d20, d21 = v0 @ v0, v0 @ v1, v1 @ v1, v2 @ v0, v2 @ v1; q = max(d00 * d11 - d01 * d01, 1e-14); v = (d11 * d20 - d01 * d21) / q; w = (d00 * d21 - d01 * d20) / q; r = np.clip([1 - v - w, v, w], 0, 1); return r / r.sum()
P = {}                                                                    # peça → (objeto, malha densa de cor)
# corpo + roupa numa casca só
cor_corpo = junta(['Body', 'Gloves', 'Shoes', 'Shoes_Heels', 'Shorts', 'material', 'Nails'], lambda c: c[:, 2] < 1.262 * E); V, F, W, M = cor_corpo
q = V[(np.abs(V[:, 0]) < .17) & (V[:, 2] > 1.335) & (V[:, 2] < 1.468) & (V[:, 1] < .06)]; import bmesh; bm = bmesh.new(); [bm.verts.new(p) for p in q[::3]]; h_ = bmesh.ops.convex_hull(bm, input=bm.verts); bmesh.ops.delete(bm, geom=list({g for g in list(h_['geom_interior']) + list(h_['geom_unused']) if isinstance(g, bmesh.types.BMVert)}), context='VERTS'); bm.verts.index_update(); hv = np.array([v.co for v in bm.verts]); hf = np.array([[v.index for v in f.verts] for f in bm.faces]); print('peitoral', len(hf))   # colete rígido: uma peça só na frente, sem dobra
o = obj('corpo', np.concatenate([V, hv]), np.concatenate([F, hf + len(V)])); o.data.remesh_voxel_size = .0042; bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.voxel_remesh()
m = o.modifiers.new('a', 'SMOOTH'); m.iterations = 2; m.factor = .4; aplicar(o)
g_ = o.vertex_groups.new(name='calca'); [g_.add([v.index], 1., 'REPLACE') for v in o.data.vertices if .70 < v.co.z < 1.10 and abs(v.co.x) < .3]; m = o.modifiers.new('b', 'SMOOTH'); m.iterations = 90; m.factor = .5; m.vertex_group = 'calca'; aplicar(o)   # a barra do short some: vira calça
v = np.array([q.co for q in o.data.vertices]); nn = [q.normal.copy() for q in o.data.vertices]; t = BVHTree.FromPolygons([tuple(q) for q in v], [tuple(p.vertices) for p in o.data.polygons]); rd = [Vector(d).normalized() for d in np.random.default_rng(5).normal(size=(16, 3))]   # tira a malha de dentro (corpo por baixo da roupa)
fora_v = np.array([any(t.ray_cast(Vector(p) + n * .001, d if d.dot(n) > 0 else -d)[0] is None for d in rd) for p, n in zip(v, nn)]); fs = [tuple(p.vertices) for p in o.data.polygons]; fs = [f for f in fs if fora_v[list(f)].sum() >= 2]; u = sorted({i for f in fs for i in f}); k = {j: i for i, j in enumerate(u)}; print('casca', len(v), '->', len(u)); bpy.data.objects.remove(o); o = obj('corpo', v[u], [[k[i] for i in f] for f in fs])
# mãos com mais triângulos: separa por x
def parte(o, cond, nome):
    v = np.array([q.co for q in o.data.vertices]); f = [tuple(p.vertices) for p in o.data.polygons]; f = [q for q in f if cond(v[list(q)].mean(0))]; u = sorted({i for q in f for i in q}); k = {j: i for i, j in enumerate(u)}; return obj(nome, v[u], [[k[i] for i in q] for q in f])
xm = abs(J[131].x) + .012; mo = [parte(o, lambda c, s=s: c[0] * s > xm, 'mao') for s in (1, -1)]; tr = parte(o, lambda c: abs(c[0]) <= xm, 'tr'); bpy.data.objects.remove(o); [reduz(q, 150) for q in mo]; reduz(tr, 1180)
def une(L, nome):
    V, F, n = [], [], 0
    for q in L: V += [tuple(v.co) for v in q.data.vertices]; F += [[i + n for i in p.vertices] for p in q.data.polygons]; n = len(V); bpy.data.objects.remove(q)
    o = obj(nome, V, F); solda(o, .003); return o
o = une([tr] + mo, 'corpo'); t = arvore(V, F); lv = np.array([v.co for v in o.data.vertices]); lw = np.zeros((len(lv), len(OSS))); L0 = lv.copy()
for i, p in enumerate(lv): q, _, f, _ = t.find_nearest(Vector(p)); a, b, c = F[f]; r = bari(np.array(q), V[a], V[b], V[c]); lw[i] = r[0] * W[a] + r[1] * W[b] + r[2] * W[c]
k = [i for i, n in enumerate(OSS) if n.startswith(('jaw', 'eye', 'lid', 'asa', 'rabo'))]; lw[:, OSS.index('spine.004')] += lw[:, k].sum(1); lw[:, k] = 0
f_ = [tuple(p.vertices) for p in o.data.polygons]; bpy.data.objects.remove(o); P['corpo'] = (obj('corpo', lv, f_, lw), cor_corpo)
def pele(nome, ms, n, filtro=None, sim=False, corte=None):
    V, F, W, M = junta(ms, filtro); u = np.unique(F); k = np.full(len(V), -1); k[u] = range(len(u)); o = obj(nome, V[u], k[F], W[u]); solda(o); reduz(o, n, sim); P[nome] = (o, (V, F, W, M)); return o
o = pele('rosto', ['Body', 'Lips'], 640, lambda c: c[:, 2] > ZP, sim=True); [setattr(v, 'co', q) for v, q in zip(o.data.vertices, sorriso(np.array([v.co for v in o.data.vertices])).tolist())]
q = junta(['Body', 'Lips', 'Eyeshadow'], lambda c: c[:, 2] > ZP - .02); P['rosto'] = (o, (sorriso(q[0]),) + q[1:])
pele('sobr', ['Brows'], 48, sim=True); pele('olhos', ['Eyes'], 120); pele('iris', ['Irises'], 48); pele('pupila', ['Pupils'], 16); pele('boca', ['Mouth'], 60); pele('dentes', ['Upper_Teeth', 'Lower_Teeth'], 72)
pele('cabelo', ['Hair'], 560); pele('chifres', ['Horns'], 130); pele('asas', ['Wings', 'Wings_Flap'], 420); 
def eixo_(c):                                                             # direção "pra fora" de cada peça (pra luz não sair invertida)
    q = min((abs(c[0] - J[i].x) + abs(c[2] - J[i].z), i) for i in (4, 15))[1]; return q
def fora_(nome, c):
    if nome in ('casaco', 'gola'): return c - np.array((0, .04, c[2]))
    if nome == 'forro': return np.array((0, .04, c[2])) - c
    if nome == 'joelho': return c - np.array((J[eixo_(c)].x, .03, J[eixo_(c)].z))
    if nome in ('palp', 'cilios'): return np.array((0, -1., 0))
    if nome in ('ombro', 'braco'):
        i, k = {('ombro', True): (113, 112), ('ombro', False): (133, 132), ('braco', True): (112, 111), ('braco', False): (132, 131)}[nome, c[0] > 0]; a, b = np.array(J[i]), np.array(J[k]); d = (b - a) / np.linalg.norm(b - a); return c - a - d * ((c - a) @ d)
    return None
def feita(nome, V, F, pesos, mats=None):                                  # peça modelada aqui: vértices, faces (tri/quad), pesos por vértice {osso: p}
    V = np.array(V, float); F = [tuple(f) if (o_ := fora_(nome, V[list(f)].mean(0))) is None or np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]]) @ o_ >= 0 else tuple(f)[::-1] for f in F]; T = [t for f in F for t in ([f] if len(f) == 3 else [(f[0], f[1], f[2]), (f[0], f[2], f[3])])]; W = np.zeros((len(V), len(OSS)))
    for i, d in enumerate(pesos):
        for k, w in d.items(): W[i, OSS.index(k)] = w
    M = mats and [m for f, m in zip(F, mats) for _ in range(len(f) - 2)] or [nome] * len(T); P[nome] = (obj(nome, V, T, W), (V, np.array(T), W, M))
def grade(a, b, fecha=False): return [(i * b + j, i * b + (j + 1) % b, (i + 1) * b + (j + 1) % b, (i + 1) * b + j) for i in range(a - 1) for j in range(b if fecha else b - 1)]
yr = np.linspace(J[39].y - .02, J[24].y + .05, 18); V, W = [], []          # rabo: tubo que afina, com anéis de sobra pra curvar
for i, y in enumerate(yr):
    ra = .017 * (1 - .62 * i / 17); f = np.clip((y - J[38].y) / (J[24].y - J[38].y) * 7.5, 0, 7); a = int(min(6, f)); 
    for q in range(6): V.append((ra * math.cos(q * math.pi / 3), y, J[38].z + ra * math.sin(q * math.pi / 3))); W.append({'spine': 1} if y < J[38].y else {f'rabo.{a}': 1 - (f - a), f'rabo.{a + 1}': f - a})
feita('rabo', V, grade(18, 6, True), W)
y0, z0 = yr[-1] - .01, J[38].z; V = [(0, y0 + .03, z0), (0, y0 + .012, z0 + .062), (0, y0 + .012, z0 - .062), (0, y0 + .15, z0), (.014, y0 + .05, z0), (-.014, y0 + .05, z0)]; F = [(0, 1, 4), (1, 3, 4), (3, 2, 4), (2, 0, 4), (1, 0, 5), (3, 1, 5), (2, 3, 5), (0, 2, 5)]
feita('seta', V, F, [{'rabo.7': 1}] * 6)
V, F, W = [], [], []; n_ = 17; an = np.radians(np.linspace(38, 322, n_))      # casaco: aberto na frente, barra rasgada
for i, (z, rx, ry, cy) in enumerate(((1.150, .148, .120, .012), (1.03, .206, .168, .030), (.88, .212, .188, .052), (.68, .218, .210, .085), (.42, .245, .245, .125))):
    for j, a in enumerate(an): dob = 1 + .05 * (i / 4) * (1 if j % 2 else -1); zz = z + (.13 * (j % 2) + .05 * math.sin(j * 2.3) if i == 4 else 0) + (.14 * abs(math.cos(a / 2)) ** 3 * i / 4); V.append((rx * dob * math.sin(a), cy - ry * dob * math.cos(a), zz)); g = i / 4; l = np.clip(.5 + math.sin(a) * 1.2, 0, 1); k = .62 * min(1, g * 1.5); W.append({'spine': 1 - k, 'thigh.L': k * l, 'thigh.R': k * (1 - l)})
feita('casaco', V, grade(5, n_), W); V = [(x * .93, (y - .05) * .93 + .05, z + .004) for x, y, z in V]; feita('forro', V, [q[::-1] for q in grade(5, n_)], W)
V, F, W = [], [], []; n_ = 13; an = np.radians(np.linspace(30, 330, n_))      # gola alta, aberta na frente, pontas pra cima
for i, (z, r1, cy) in enumerate(((1.468, .078, .020), (1.530, .098, .024), (1.592, .128, .030))):
    for j, a in enumerate(an): V.append((r1 * 1.05 * math.sin(a), cy - r1 * math.cos(a), z + (.030 if i == 2 and j % 2 == 0 else 0) - .02 * (i == 0) * abs(math.sin(a)))); W.append({'spine.003': 1} if i < 1 else {'spine.003': .6, 'spine.004': .4})
feita('gola', V, grade(3, n_), W)
# olhos desenhados do zero (iguais dos dois lados): pálpebra que cobre a órbita toda + delineado gatinho com três cílios. Tudo sai das mesmas curvas, então fecha junto
from scipy.interpolate import PchipInterpolator as Pc
CX = [.0160, .022, .030, .039, .049, .059, .069, .0765, .0825, .0885]                       # do canto do nariz até a ponta do gatinho
CZ = Pc(CX, [1.6125, 1.6200, 1.6300, 1.6380, 1.6425, 1.6432, 1.6415, 1.6405, 1.6450, 1.6520]); CE = Pc(CX, [.0012, .0024, .0034, .0042, .0050, .0057, .0064, .0068, .0046, .0002])
CY = Pc(CX, [-.0868, -.0890, -.0925, -.0945, -.0940, -.0905, -.0862, -.0810, -.0765, -.0715]); CP = Pc(CX, [.10, .45, .82, 1., 1., .92, .68, .34, .20, .16])   # frente do olho; quanto cada ponto desce ao piscar
BX = [.0160, .022, .030, .039, .049, .059, .067, .074, .0800]; BZ = Pc(BX, [1.6124, 1.6116, 1.6112, 1.6114, 1.6127, 1.6157, 1.6207, 1.6285, 1.6395]); BE = Pc(BX, [.0010, .0014, .0016, .0018, .0020, .0024, .0030, .0036, .0040]); BY = Pc(BX, [-.0862, -.0862, -.0858, -.0852, -.0845, -.0825, -.0800, -.0770, -.0765])
PV, PF, PW, PM, KV, KF, KW = [], [], [], [], [], [], []
def pz(L, w): return {'lid.' + L: float(w), 'spine.005': float(1 - w)}
for L, s in (('L', 1), ('R', -1)):
    NX = 12; b0 = len(PV); ALT = Pc([.0105, .024, .050, .070, .0840], [.10, .7, 1, .85, .25])
    for x in [.0105, *np.linspace(.0135, .0840, NX - 1)]:
        xc = max(x, .0160); z, y, w, h = float(CZ(xc)), float(CY(xc)) + .0022, float(CP(xc)), float(ALT(x)); y += .006 * max(0, (.0160 - x) / .0025) if x > .012 else .022
        for dz, dy, q in ((0, 0, 1), (.0085 * h, 0, 1), (.0165 * h, .0008, .8)): PV.append((s * x, y + dy, z + dz)); PW.append(pz(L, w * q))
        PV.append((s * x, y + .012, 1.660 if x < .012 else 1.671)); PW.append(pz(L, 0))
    PF += [[b0 + q for q in t_] for t_ in grade(NX, 4)]; PM += ['Sombra', 'Sombra2', 'Body'] * (NX - 1)
    b0 = len(KV); xs = [.0160, .022, .029, .037, .046, .055, .064, .072, .0765, .0825, .0885]
    for x in xs:
        for q in (0, 1): KV.append((s * x, float(CY(x)) - .0004 * q, float(CZ(x)) + q * float(CE(x)))); KW.append(pz(L, CP(x)))
    KF += [[b0 + q for q in t_] for t_ in grade(len(xs), 2)]
    b0 = len(KV); xs = np.linspace(.0160, .0800, 9)
    for x in xs:
        for q in (0, 1): KV.append((s * x, float(BY(x)) + .0004 * q, float(BZ(x)) - q * float(BE(x)))); KW.append(pz(L, 0))
    KF += [[b0 + q for q in t_] for t_ in grade(len(xs), 2)]
    for x, l, dx, dz in ((.054, .0036, .0060, .0075), (.0625, .0036, .0080, .0072), (.0705, .0036, .0095, .0062)):   # três cílios puxados pra fora
        b0 = len(KV); z = lambda a: float(CZ(a)) + .7 * float(CE(a))
        KV += [(s * (x - l), float(CY(x - l)) - .0004, z(x - l)), (s * (x + l), float(CY(x + l)) - .0004, z(x + l)), (s * (x + dx), float(CY(min(x + dx, .0885))) - .0010, z(x) + dz + .003)]; KW += [pz(L, CP(x))] * 3; KF.append((b0, b0 + 1, b0 + 2))
feita('palp', PV, PF, PW, PM); feita('cilios', KV, KF, KW, ['Lashes'] * len(KF))
V, F, W, MT = [], [], [], []                                                 # ombreiras: três placas sobrepostas e três espinhos
for L, s in (('L', 1), ('R', -1)):
    ce = np.array(J[113 if L == 'L' else 133]); 
    for c_, (dx, ra, la) in enumerate(((-.020, .074, .062), (.030, .068, .056), (.076, .060, .050))):
        b0 = len(V)
        for i in range(3):
            for j in range(6): a = math.radians(-98 + j * 196 / 5); rr = ra * (.93, 1.06, .96)[i]; V.append((ce[0] + s * (dx + la * i / 2), ce[1] + .004 + rr * math.sin(a), ce[2] - .010 + rr * math.cos(a) * (1.02 if abs(a) < 1.5 else 1) - .010 * c_)); W.append({f'upper_arm.{L}': .75, f'shoulder.{L}': .25} if c_ == 0 else {f'upper_arm.{L}': 1})
        f = [[b0 + k for k in q] for q in grade(3, 6)]; F += f if s > 0 else [q[::-1] for q in f]; MT += ['Placa'] * len(f)
        b1 = len(V); bx = ce[0] + s * (dx + la * .5); tz = ce[2] - .010 - .010 * c_ + ra * 1.0; h = (.085, .070, .052)[c_]; V += [(bx - .016, ce[1] - .012, tz), (bx + .016, ce[1] - .012, tz), (bx, ce[1] + .022, tz), (bx + s * .030, ce[1] + .012, tz + h)]; W += [{f'upper_arm.{L}': 1}] * 4; F += [(b1, b1 + 1, b1 + 3), (b1 + 1, b1 + 2, b1 + 3), (b1 + 2, b1, b1 + 3)]; MT += ['Espinho'] * 3
feita('ombro', V, F, W, MT)
V, F, W, MT = [], [], [], []                                                 # joelheiras com bico
for L, i in (('L', 4), ('R', 15)):
    q = np.array(J[i]); b0 = len(V); V += [tuple(q + d) for d in ((-.050, -.030, .050), (0, -.066, .092), (.050, -.030, .050), (-.056, -.022, -.030), (0, -.098, .010), (.056, -.022, -.030), (0, -.060, -.095))]; W += [{f'shin.{L}': .7, f'thigh.{L}': .3}] * 7; F += [[b0 + k for k in f] for f in ((0, 4, 1), (1, 4, 2), (0, 3, 4), (4, 5, 2), (3, 6, 4), (4, 6, 5))]; MT += ['Placa'] * 6
feita('joelho', V, F, W, MT)
V, F, W, MT = [], [], [], []                                                 # braçadeiras: metal claro com aba no cotovelo, pra mão e braço lerem na frente do casaco
for L, c0, m0, s in (('L', 112, 111, 1), ('R', 132, 131, -1)):
    a, b = np.array(J[c0]), np.array(J[m0]); b0 = len(V)
    for i, (t_, ra) in enumerate(((.20, .062), (.34, .049), (.62, .043), (.93, .037))):
        for j in range(8): g = j * math.pi / 4; q = a + (b - a) * t_; ab = .022 * max(0, math.cos(g)) if i == 0 else 0; V.append((q[0] - s * ab, q[1] + ra * math.sin(g), q[2] + ra * math.cos(g) + ab * .7)); W.append({f'forearm.{L}': 1})
    f = [[b0 + k for k in q] for q in grade(4, 8, True)]; F += f if s > 0 else [q[::-1] for q in f]; MT += ['Placa'] * len(f)
feita('braco', V, F, W, MT)
if 'Metal' in HI:                                                         # só a ponta do rabo e a fivela
    v, f, w = HI['Metal']; c = v[f].mean(1); s = (c[:, 1] > .5); HI['PontaRabo'] = (v, f[s], w); HI['Fivela'] = (v, f[(np.abs(c[:, 0]) < .05) & (c[:, 2] < 1.18) & (c[:, 2] > 1.0) & (c[:, 1] < 0)], w); pass
tw = np.zeros((len(tri_v), len(OSS))); tw[:, OSS.index('hand.R')] = 1; HI['Tridente'] = (tri_v, np.array([(p[0], p[i], p[i + 1]) for p in tri_f for i in range(1, len(p) - 1)]), tw); pele('tridente', ['Tridente'], 190)
print({k: len(o.data.polygons) for k, (o, _) in P.items()}, sum(len(o.data.polygons) for o, _ in P.values()))
# ══ UV
R_ = {'corpo': (0, 0, 300, 440), 'rosto': (300, 0, 212, 160), 'cabelo': (300, 160, 212, 100), 'asas': (300, 260, 212, 104), 'casaco': (300, 364, 212, 66), 'ombro': (300, 430, 72, 50), 'joelho': (300, 480, 40, 32), 'palp': (488, 454, 24, 14), 'forro': (0, 442, 170, 70), 'braco': (172, 442, 126, 70), 'gola': (340, 480, 60, 32), 'chifres': (372, 430, 48, 50), 'rabo': (420, 430, 30, 30), 'seta': (420, 460, 20, 20), 'ponta': (440, 460, 10, 20), 'olhos': (450, 430, 30, 24), 'iris': (480, 430, 32, 24), 'pupila': (450, 454, 14, 14), 'boca': (464, 454, 24, 14), 'dentes': (440, 460, 10, 20), 'cilios': (450, 468, 32, 12), 'sobr': (482, 468, 30, 12), 'tridente': (400, 480, 112, 32)}
R_ = {k: tuple(q * K for q in v) for k, v in R_.items()}
for nome, (o, _) in P.items():
    x0, y0, w, h = R_[nome]; uv = o.data.uv_layers.new(name='UVMap').data; v = np.array([q.co for q in o.data.vertices]); mg = 2
    if nome in ('casaco', 'forro', 'gola'):
        c_ = 13 if nome == 'gola' else 17; l_ = len(v) // c_
        for p in o.data.polygons:
            for l, i in zip(p.loop_indices, p.vertices): uv[l].uv = ((i % c_) / (c_ - 1), 1 - (i // c_) / (l_ - 1))
    elif nome in ('rosto', 'asas'):
        if nome == 'rosto': a = np.arctan2(v[:, 0], -(v[:, 1] - .01)); u = .5 + np.sign(a) * np.where(np.abs(a) < 1.25, np.abs(a) * .30, .375 + (np.abs(a) - 1.25) * .066); t_ = (v[:, 2] - v[:, 2].min()) / np.ptp(v[:, 2])
        else: d = np.hypot(np.abs(v[:, 0]), v[:, 1]); u = (d - d.min()) / np.ptp(d); t_ = (v[:, 2] - v[:, 2].min()) / np.ptp(v[:, 2])
        for p in o.data.polygons:
            us = [u[i] for i in p.vertices]
            if nome == 'rosto' and max(us) - min(us) > .5: us = [q if q > .5 else 1. for q in us]
            for l, q, i in zip(p.loop_indices, us, p.vertices): uv[l].uv = (q, t_[i])
    else:
        bpy.context.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.006 if nome == 'corpo' else .02); bpy.ops.object.mode_set(mode='OBJECT'); uv = o.data.uv_layers['UVMap'].data
    for q in uv: q.uv = ((x0 + mg + q.uv[0] * (w - 2 * mg)) / N, 1 - (y0 + mg + (1 - q.uv[1]) * (h - 2 * mg)) / N)
# ══ pintura: cada pixel sabe onde está no corpo; a cor vem da malha densa e a roupa fechada é pintada por posição
rng = np.random.default_rng(3); gr = lambda k: ndi.zoom(rng.random((N // k + 3, N // k + 3)), k, order=1)[:N, :N]; ru = .5 * gr(3) + .5 * gr(17)
PELE = np.array((176, 40, 40.)); COURO = np.array((40, 36, 44.)); CARM = np.array((122, 18, 26.)); OURO = np.array((214, 164, 66.))
FERRO = np.array((58, 52, 62.)); GEN = lambda a, w: 1 - min(1, abs(a) / w)
COR = {'Sombra': (66, 10, 30), 'Sombra2': (112, 16, 30), 'forro': CARM, 'Placa': FERRO, 'Espinho': (170, 152, 128), 'casaco': COURO, 'gola': COURO, 'rabo': (44, 34, 40), 'seta': (140, 20, 26), 'joelho': FERRO, 'ombro': FERRO, 'Body': PELE, 'Gloves': (34, 31, 38), 'Shoes': (34, 31, 38), 'Shoes_Heels': (20, 18, 22), 'Shorts': COURO, 'material': COURO, 'Nails': (22, 16, 20), 'Lips': (30, 14, 22), 'Eyeshadow': (58, 16, 60), 'Lashes': (14, 10, 14), 'Brows': (14, 10, 14), 'Eyes': (240, 234, 214), 'Irises': (232, 186, 20), 'Pupils': (12, 8, 8), 'Mouth': (60, 8, 14), 'Upper_Teeth': (232, 226, 206), 'Lower_Teeth': (220, 214, 194), 'Hair': (30, 27, 36), 'Horns': (150, 22, 22), 'Wings': (36, 31, 38), 'Wings_Flap': (128, 20, 26), 'PontaRabo': OURO, 'Tridente': (128, 20, 24)}
def detalhe(c, s, mt, p, n):                                              # botas e luvas: tiras com fivela, costura, placa e ilhoses
    x, y, z = p; ax = abs(x)
    if mt == 'Shoes':
        for zt in (.62, .47, .34, .21):
            d = z - zt - .02 * math.sin(math.atan2(y, ax - .08))
            if abs(d) < .013: c = CARM * (.55 if abs(d) > .010 else .95); c = OURO * .9 if y < .01 and abs(ax - .078) < .013 and (abs(ax - .078) > .007 or abs(d) > .008) else c
        if y < .01 and abs(ax - .074) < .002 and z > .12: c = np.array((14, 12, 16.))
    if mt == 'Gloves' and ax > .30:
        for xt in ():
            d = ax - xt
            if abs(d) < .009: c = CARM * (.6 if abs(d) > .006 else 1.0); c = OURO * .9 if n[2] > .55 and abs(y - .03) < .011 and (abs(y - .03) > .006 or abs(d) > .005) else c
        if n[2] > .3 and .30 < ax < .35 and (ax * 60 + y * 60) % 1 < .14: c = c * 1.8
    return c, s
im = np.zeros((N, N, 3)); feito = np.zeros((N, N), bool); todos = [junta([m for m in HI if m not in ('Metal', 'Fivela', 'Tridente')])]; tot = arvore(todos[0][0], todos[0][1]); DIR = [Vector(d).normalized() for d in np.random.default_rng(1).normal(size=(40, 3))]
for nome, (o, (V, F, W, M)) in P.items():
    t = arvore(V, F); v = np.array([q.co for q in o.data.vertices]); nv = np.array([q.normal for q in o.data.vertices]); uv = o.data.uv_layers['UVMap'].data; o.data.calc_loop_triangles()
    ao = np.array([sum(tot.ray_cast(Vector(p + n * .008), d if d.dot(Vector(n)) > 0 else -d, .22)[0] is None for d in DIR) / len(DIR) for p, n in zip(v, nv)]) if nome not in ('tridente', 'palp', 'cilios') else np.ones(len(v))
    if nome == 'corpo': k_ = (v[:, 2] > 1.34) & (v[:, 2] < 1.47) & (np.abs(v[:, 0]) < .09) & (v[:, 1] < 0); ao[k_] = np.maximum(ao[k_], .82); nv[k_] = nv[k_] * .3 + np.array((0, -.95, .1)) * .7; nv[k_] /= np.linalg.norm(nv[k_], axis=1, keepdims=True)
    for lt in o.data.loop_triangles:
        q = np.array([[uv[l].uv[0] * N, (1 - uv[l].uv[1]) * N] for l in lt.loops]); a = max(0, int(q[:, 0].min()) - 1), max(0, int(q[:, 1].min()) - 1); b = min(N, int(q[:, 0].max()) + 2), min(N, int(q[:, 1].max()) + 2); X, Y = np.meshgrid(np.arange(a[0], b[0]) + .5, np.arange(a[1], b[1]) + .5); d = (q[1, 1] - q[2, 1]) * (q[0, 0] - q[2, 0]) + (q[2, 0] - q[1, 0]) * (q[0, 1] - q[2, 1])
        if abs(d) < 1e-9: continue
        l0 = ((q[1, 1] - q[2, 1]) * (X - q[2, 0]) + (q[2, 0] - q[1, 0]) * (Y - q[2, 1])) / d; l1 = ((q[2, 1] - q[0, 1]) * (X - q[2, 0]) + (q[0, 0] - q[2, 0]) * (Y - q[2, 1])) / d; l2 = 1 - l0 - l1; e = -1.2 / max(1, min(np.linalg.norm(q[0] - q[1]), np.linalg.norm(q[1] - q[2]), np.linalg.norm(q[2] - q[0])))
        for j, i in zip(*np.nonzero((l0 >= e) & (l1 >= e) & (l2 >= e))):
            if min(l0[j, i], l1[j, i], l2[j, i]) < 0 and feito[a[1] + j, a[0] + i]: continue
            L = np.array((l0[j, i], l1[j, i], l2[j, i])); vi = list(lt.vertices); p = L @ v[vi]; n = L @ nv[vi]; n /= np.linalg.norm(n) + 1e-9; k = L @ ao[vi]; py, px = a[1] + j, a[0] + i
            fora = .03 if nome in ('rosto', 'corpo') else .012; h = t.ray_cast(Vector(p + n * fora), Vector(-n), fora * 2.2); fi = h[2] if h[0] is not None else t.find_nearest(Vector(p))[2]; mt = M[fi]; c = np.array(COR.get(mt, (128, 128, 128)), float); x, y, z = p; ax = abs(x); s = 1.; r = ru[py, px]
            if nome == 'corpo':
                couro = mt not in ('Nails',) and not (mt == 'Body' and ax > .175 and z > 1.2)        # tudo fechado, menos ombro/braço e dedos
                if couro and mt not in ('Gloves', 'Shoes', 'Shoes_Heels'): 
                    c = COURO * 1.; fr = y < .03
                    if z > 1.475: c = COURO * .8
                    elif 1.175 < z < 1.345:                                                      # placas da barriga: escuras, com chanfro claro e bronze na quina
                        g = ((z - 1.175) / .0425 + (ax * 3.4 if fr else ax * .6)) % 1; lat = ax > .088; c = (CARM * .75 if lat else FERRO * 1.) * (1.55 if g > .90 else .38 if g < .13 else .80 + .35 * g)
                        if fr and ax < .004: c = c * .45
                    elif z >= 1.345:                                                             # colete de couro fechado: recortes, pesponto e emblema (sol com chifres)
                        c = COURO * 1.; c = COURO * .35 if fr and (abs(ax - .078 - .35 * (z - 1.40)) < .0028) else c; c = np.array((150, 128, 100.)) * .8 if fr and abs(ax - .086 - .35 * (z - 1.40)) < .0016 and (z * 95) % 1 > .45 else c; c = CARM * .8 if ax - .35 * (z - 1.40) > .095 else c
                        if z > 1.440: c = np.array((74, 15, 23.)); 
                        if abs(z - 1.440) < .0035: c = OURO * .75
                        dx, dz = x, z - 1.405; rr = math.hypot(dx, dz); an_ = math.atan2(dz, dx)
                        if fr and rr < .030 and (rr < .0095 or .0125 < rr < .0165 or (rr < .019 + .010 * max(0, math.cos(an_ * 8)) ** 2 and rr > .0165)): c = OURO * .95
                    elif 1.115 < z < 1.155:                                                      # cinto com ilhós e fivela
                        c = CARM * (.45 if z > 1.150 or z < 1.120 else .95); c = OURO * .8 if ax > .045 and (math.atan2(x, -y) * 7) % 1 < .16 and abs(z - 1.135) < .005 else c
                        if fr and ax < .032: c = OURO if ax > .023 or not 1.121 < z < 1.149 else CARM * .35
                        if fr and ax < .003 and 1.121 < z < 1.149: c = OURO * .9
                    else:                                                                        # calça: joelho e coxa com costura, tira de carmim na lateral
                        lado = math.atan2(y - .02, ax - .10); c = COURO * .95; c = CARM * .8 if abs(lado) < .20 else c; c = COURO * .35 if .20 <= abs(lado) < .24 else c
                        d_ = (z + ax * .5 * (1 if fr else -1)) % .085; c = c * (.55 if d_ < .004 else 1.35 if d_ < .008 else 1) if z < 1.02 and abs(lado) >= .24 else c
                    s *= .78 + .40 * r + .55 * max(0, float(n @ np.array((-.35, -.75, .55)))) ** 5
                elif mt == 'Body': s *= .90 + .2 * r
                else: s *= .82 + .4 * r + .5 * max(0, float(n @ np.array((-.35, -.75, .55)))) ** 6; c = CARM * .8 if mt == 'Shoes' and z > .722 else c; c, s = detalhe(c, s, mt, p, n)
            elif nome == 'cabelo': s *= .75 + .5 * r; s *= 1 + 1.1 * GEN(z + .010 * math.sin(math.atan2(x, -y) * 9) - 1.672, .022); fio = math.atan2(x, -y) * 34 + 2 * math.sin(z * 25); s *= .72 + .30 * (math.sin(fio) > -.2) + .30 * (math.sin(fio * 2.7) > .75)
            elif nome == 'rosto': 
                s *= .95 + .1 * r
                if mt == 'Body': zq = np.clip((z - 1.505) / .07, 0, 1); s *= .55 + .45 * zq; fr = y < -.03; s *= 1 - .22 * math.exp(-((ax - .056) / .016) ** 2 - ((z - 1.585) / .022) ** 2) * fr; s *= 1 + .20 * math.exp(-((ax - .045) / .016) ** 2 - ((z - 1.608) / .010) ** 2) * fr; s *= 1 + .16 * math.exp(-(ax / .006) ** 2 - ((z - 1.600) / .025) ** 2) * fr; s *= 1 - .25 * math.exp(-(ax / .012) ** 2 - ((z - 1.578) / .004) ** 2) * fr; s *= 1 - .3 * math.exp(-(ax / .018) ** 2 - ((z - 1.546) / .004) ** 2) * fr
                if mt == 'Body' and abs(ax - .052 - .10 * abs(z - 1.595)) < .0022 and 1.570 < z < 1.612 and y < 0: c = c * .45       # risca de guerra na bochecha
            elif nome == 'olhos':                                              # o globo acima do delineado fica na cor da sombra: nada de branco vazando de lado
                if ax < .0168 or z > float(CZ(min(max(ax, .0160), .0885))) + .0030: c = np.array((96, 14, 24.))
            elif nome == 'chifres': g = (math.hypot(ax - .10, y + .02) * 95) % 1; c = np.array((118, 20, 22.)) * (1.35 if g > .55 else .75 + g * .8 if g > .16 else .45); s *= .9 + .2 * r
            elif nome == 'casaco':
                a_ = px / K - 300; b_ = (py / K - 364) / 66; c = COURO * 1.25 * (1.05 + .22 * math.sin(a_ / 212 * 16 * math.pi)); c = CARM * .85 if b_ > .90 or a_ < 6 or a_ > 206 else c; c = OURO * .7 if .875 < b_ < .895 or 6 <= a_ < 7.5 or 204.5 < a_ <= 206 else c; c = c * (.6 if abs((a_ * .5 + b_ * 66) % 24 - 12) < .6 and r > .55 else 1); s *= .75 + .5 * r - .25 * b_
            elif nome == 'forro': s *= (.85 + .3 * math.sin(px / K / 170 * 16 * math.pi)) * (.7 + .5 * r)
            elif nome == 'gola': b_ = (py / K - 480) / 32; c = CARM * .9 if b_ < .40 else COURO; c = OURO * .8 if .36 < b_ < .44 else c; s *= .8 + .4 * r
            elif nome in ('ombro', 'joelho', 'braco'):
                s *= .75 + .5 * r + .4 * max(0, float(n @ np.array((-.35, -.6, .7)))) ** 4; b_ = min(L); 
                if mt == 'Placa' and nome == 'ombro':
                    w_ = [abs(ax - q) for q in (.111 - .02 + .062, .111 + .03 + .056, .111 + .076 + .050)]; c = OURO * .75 if min(w_) < .006 else c
                if mt == 'Placa' and nome == 'joelho': c = OURO * .7 if ax > .115 or ax < .022 else c
                if nome == 'braco':
                    ja, jb = J[112 if x > 0 else 132], J[111 if x > 0 else 131]; q_ = (ax - abs(ja.x)) / (abs(jb.x) - abs(ja.x)); c = np.array((112, 104, 116.)); c = OURO * .85 if q_ < .24 or q_ > .885 or abs(q_ - .60) < .018 else c; c = c * .5 if abs(q_ - .27) < .012 or abs(q_ - .86) < .012 or abs(q_ - .64) < .012 else c; c = CARM * 1.1 if .32 < q_ < .55 and abs(y - ja.y) < .020 * (1 - abs(q_ - .435) / .125) and n[2] > 0 else c
                if mt == 'Espinho': s *= .55 + (z - 1.49) * 7
            elif nome == 'asas': s *= .70 + .6 * r
            elif nome in ('rabo', 'tridente', 'ponta', 'seta'): s *= .75 + .5 * r
            if nome == 'palp': s *= .66 if mt == 'Body' else .9
            if nome == 'corpo' and ax > .125 and 1.43 < z < 1.60 and mt not in ('Body',): c = COURO * .8   # ombro por baixo da ombreira: couro liso
            if nome not in ('palp', 'cilios', 'olhos', 'iris', 'pupila', 'dentes', 'tridente'): s *= .45 + .65 * k; s *= .92 + .14 * float(n[2])
            im[py, px] = c * s; feito[py, px] = True; 
i = ndi.distance_transform_edt(~feito, return_distances=False, return_indices=True); im = im[tuple(i)]
By = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - .5; im = np.clip(im + np.tile(By, (N // 4, N // 4))[..., None] * 7, 0, 255); im = (im.astype(int) >> 3) << 3
Image.fromarray(im.astype(np.uint8)).save(D + '/texturas/diabo_sun.png')
# ══ esqueleto: o do Gusta com as juntas nela
[bpy.data.objects.remove(o) for o in novos]; g = importar(GUSTA); ga = next(o for o in g if o.type == 'ARMATURE'); [bpy.data.objects.remove(o) for o in g if o is not ga]
ga.animation_data_clear(); [bpy.data.actions.remove(a) for a in list(bpy.data.actions)]
for pb in ga.pose.bones: pb.matrix_basis = Matrix()
inv = ga.matrix_world.inverted(); bpy.context.view_layer.objects.active = ga; bpy.ops.object.mode_set(mode='EDIT'); eb = ga.data.edit_bones; pos = {}
for b in eb: b.use_connect = False
m1 = {v: k for k, v in reversed(list(MAPA.items())) if not v.startswith(('spine', 'jaw', 'eye', 'lid', 'asa', 'rabo'))}
for n, i in m1.items(): pos[n] = J[i]
for L, i in (('L', (7, 4, 3, 2, 114, 113, 112, 111)), ('R', (18, 15, 14, 13, 134, 133, 132, 131))):
    for n, k in zip(('thigh', 'shin', 'foot', 'toe', 'shoulder', 'upper_arm', 'forearm', 'hand'), i): pos[f'{n}.{L}'] = J[k]
    for k, f in (('01', 'f_index'), ('02', 'f_middle'), ('03', 'f_ring'), ('04', 'f_pinky')): pos[f'palm.{k}.{L}'] = J[i[7]].lerp(pos[f'{f}.01.{L}'], .4)
pos.update({'spine.001': J[166], 'spine.002': J[165], 'spine.003': J[164] + (J[94] - J[164]) * .25, 'spine.004': J[94], 'spine.005': J[93]})
for n, p in pos.items(): b = eb[n]; d = inv @ p - b.head; h, t_ = b.head.copy(), b.tail.copy(); b.head = h + d; b.tail = t_ + d
def osso(n, pai, h, t_, z=None): b = eb.new(n); b.head = inv @ h; b.tail = inv @ t_; b.parent = eb[pai]; z and b.align_roll(inv.to_3x3() @ Vector(z))
osso('jaw', 'spine.005', J[57], J[57] + Vector((0, -.06, 0)), (0, 0, -1))
for L, e, l in (('L', 48, 66), ('R', 44, 67)): osso('eye.' + L, 'spine.005', J[e], J[e] + Vector((0, 0, .03)), (0, -1, 0)); osso('lid.' + L, 'spine.005', J[l], J[l] + Vector((0, 0, .03)), (0, -1, 0))
for L in 'LR':
    inw = {k: i for i, k in ASA[L].items()}
    for k, pai in ((0, None), (1, 0), (2, 1), (3, 2), (4, 3), (5, 4), (6, 1), (7, 6), (8, 7), (9, 1), (10, 9), (11, 10)): p = J[inw[k]]; osso(f'asa{k:02d}.{L}', 'spine.003' if pai is None else f'asa{pai:02d}.{L}', p, p + Vector((0, 0, .06)), (0, -1, 0))
for k in range(8): p = J[38 - 2 * k]; osso(f'rabo.{k}', 'spine' if k == 0 else f'rabo.{k - 1}', p, p + Vector((0, 0, .05)), (0, -1, 0))
bpy.ops.object.mode_set(mode='OBJECT'); up()
img = bpy.data.images.load(D + '/texturas/diabo_sun.png'); img.pack(); mt = bpy.data.materials.new('diabo_sun'); mt.use_backface_culling = False; mt.use_nodes = True; nt = mt.node_tree; ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = img; ti.interpolation = 'Closest'; bs = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); nt.links.new(ti.outputs[0], bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = 1
fim = {'diabo_sun': [k for k in P if k != 'tridente'], 'tridente': ['tridente']}
for nome, ks in fim.items():
    bpy.ops.object.select_all(action='DESELECT'); L = [P[k][0] for k in ks]; [q.select_set(True) for q in L]; bpy.context.view_layer.objects.active = L[0]
    if len(L) > 1: bpy.ops.object.join()
    o = L[0]; o.name = o.data.name = nome; o.data.materials.clear(); o.data.materials.append(mt); [setattr(p, 'use_smooth', True) for p in o.data.polygons]
    bpy.ops.object.vertex_group_limit_total(limit=4); bpy.ops.object.vertex_group_normalize_all(lock_active=False); o.parent = ga; o.matrix_parent_inverse = ga.matrix_world.inverted(); o.modifiers.new('a', 'ARMATURE').object = ga
print('TRI', sum(len(P[k][0].data.polygons) for ks in fim.values() for k in ks[:1]))
[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o is not ga and o.parent is not ga]
bpy.ops.export_scene.gltf(filepath=D + '/exports/diabo_sun_v1.glb', export_format='GLB', export_animations=False); print('OK')
