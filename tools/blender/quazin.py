# QUAZIN — fantasia do GALO DO TREZE. Gera 3 arquivos: sem a cabeça (rosto do Quazin), com a cabeça do galo e a máscara solta (objeto de cena).
#   python tools/blender/quazin.py            (módulo bpy + numpy, pillow, scipy, scikit-image)
# Esqueleto = o do elenco (personagem-simples, 64 ossos): todos os clipes u_*/m_* servem. Malha e texturas são próprias.
# A frente da MÁSCARA é decalcada da imagem do diretor (referencia/galo_do_treze.png): x = (px−387)·E, z = 1.72 + (375−py)·E. Frente = −Y, alto = +Z.
import bpy, os, math, sys
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
from scipy.spatial import Delaunay
from skimage import measure
RAIZ = os.getcwd(); DIR = os.path.join(RAIZ, 'material/producao/personagens/quazin'); TEX = DIR + '/texturas'; EXP = DIR + '/exports'
RIG = os.path.join(RAIZ, 'material/modelos/personagem-simples.glb')
E = .00135; X0, Y0, Z0 = 387, 375, 1.72
wx = lambda px: (px - X0) * E
wz = lambda py: Z0 + (Y0 - py) * E
ss = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(v, float) - a) / (b - a), 0, 1))
hexa = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
REF = Image.open(DIR + '/referencia/galo_do_treze.png').convert('RGB')

# ───────────────────────── malha: vértices, faces, UV (px do atlas), material, pesos
class Malha:
    def __init__(s, nome): s.nome, s.v, s.f, s.uv, s.w, s.liso = nome, [], [], [], [], []
    def junta(s, v, f, uv, w, liso=True):      # uv: por face, lista de (u, v) em px; w: função(co) → {osso: peso}
        b = len(s.v); s.v += [tuple(map(float, p)) for p in v]; s.w += [w(p) for p in v]
        s.f += [tuple(b + i for i in q) for q in f]; s.uv += uv; s.liso += [liso] * len(f)
    def objeto(s, arm, mat, tam):
        me = bpy.data.meshes.new(s.nome); me.from_pydata(s.v, [], s.f); ul = me.uv_layers.new(name='UVMap')
        for p, uv, l in zip(me.polygons, s.uv, s.liso):
            p.use_smooth = l
            for li, (a, b) in zip(p.loop_indices, uv): ul.data[li].uv = (a / tam[0], 1 - b / tam[1])
        me.materials.append(mat); me.validate(); me.update()
        ob = bpy.data.objects.new(s.nome, me); bpy.context.collection.objects.link(ob)
        gs = {}
        for i, w in enumerate(s.w):
            t = sum(w.values()) or 1
            for k, x in w.items():
                if x > 1e-3: gs.setdefault(k, ob.vertex_groups.new(name=k) if k not in gs else gs[k]).add([i], x / t, 'REPLACE')
        if arm: ob.parent = arm; ob.modifiers.new('Armature', 'ARMATURE').object = arm
        return ob
    def bvh(s): return BVHTree.FromPolygons([Vector(p) for p in s.v], s.f)

def raio(o, d, blobs, k=14):                    # distância de saída do raio na união suave de elipsoides
    r = []
    for c, a in blobs:
        a = np.array(a); p = (np.array(o) - np.array(c)) / a; q = np.array(d) / a
        A, B, C = q @ q, 2 * p @ q, p @ p - 1; D = B * B - 4 * A * C
        if D > 0:
            t = (-B + math.sqrt(D)) / (2 * A)
            if t > 0: r.append(t)
    if not r: return .01
    m = max(r); return m * sum((x / m) ** k for x in r) ** (1 / k)
esp = lambda bl: bl + [((-c[0], c[1], c[2]), a) for c, a in bl if abs(c[0]) > 1e-6]

def loft(M, aneis, painel, w, fecha0=False, fecha1=False, liso=True):   # anéis: (R, N, 3); painel: (x, y, larg, alt) no atlas; coluna N repete a 0 no UV
    R, N = len(aneis), len(aneis[0]); X, Y, L, A = painel; v = [p for r in aneis for p in r]; f, uv = [], []
    comp = [0]
    for i in range(1, R): comp.append(comp[-1] + np.linalg.norm(np.mean(aneis[i], 0) - np.mean(aneis[i - 1], 0)) + 1e-4)
    P = lambda i, j: (X + .5 + (L - 1) * j / N, Y + .5 + (A - 1) * comp[i] / comp[-1])
    for i in range(R - 1):
        for j in range(N): f.append((i * N + j, i * N + (j + 1) % N, (i + 1) * N + (j + 1) % N, (i + 1) * N + j)); uv.append([P(i, j), P(i, j + 1), P(i + 1, j + 1), P(i + 1, j)])
    for fz, i in ((fecha0, 0), (fecha1, R - 1)):
        if not fz: continue
        c = len(v); v.append(np.mean(aneis[i], 0))
        for j in range(N):
            a, b = i * N + j, i * N + (j + 1) % N; f.append((c, b, a) if i == 0 else (c, a, b))
            uv.append([P(i, j + .5), P(i, j + 1), P(i, j)] if i == 0 else [P(i, j + .5), P(i, j), P(i, j + 1)])
    M.junta(v, f, uv, w, liso)

def orientar(M):                                # normais pra fora (o contorno por casca depende disso)
    import bmesh
    me = bpy.data.meshes.new('t'); me.from_pydata(M.v, [], M.f); bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table()
    antes = [f.normal.copy() for f in bm.faces]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.faces.ensure_lookup_table()
    for i, f in enumerate(bm.faces):
        if f.normal.dot(antes[i]) < 0: M.f[i] = M.f[i][::-1]; M.uv[i] = M.uv[i][::-1]
    bm.free()

# ── almofada: silhueta 2D (máscara em px da referência) inflada: frente yf(x,z) e costas yb(x,z)
def contorno(mask, tol=1.3):
    c = max(measure.find_contours(np.pad(mask, 2).astype(float), .5), key=len) - 2
    p = measure.approximate_polygon(c, tol)[:-1]; return p[:, ::-1]               # (px, py)
def almofada(M, mask, passo, yf, yb, meio, pf, pb, w, tol=1.3, liso=True):    # pf/pb = função (px,py) → px do atlas (frente/costas)
    cp = contorno(mask, tol); ys, xs = np.nonzero(ndi.binary_erosion(mask, iterations=max(2, int(passo * .45)))); x0, y0 = cp.min(0)
    di = [(a + (passo / 2 if k % 2 else 0), b) for k, b in enumerate(np.arange(y0 + passo / 2, cp[:, 1].max(), passo * .87)) for a in np.arange(x0, cp[:, 0].max(), passo)]
    er = ndi.binary_erosion(mask, iterations=max(2, int(passo * .45))); H, W = mask.shape
    di = [p for p in di if 0 <= int(p[1]) < H and 0 <= int(p[0]) < W and er[int(p[1]), int(p[0])]]
    pts = np.array(list(map(tuple, cp)) + di); nc = len(cp); tr = []
    for t in Delaunay(pts).simplices:
        g = pts[t].mean(0)
        if mask[min(H - 1, int(round(g[1]))), min(W - 1, int(round(g[0])))]: tr.append(t)
    v, f, uv = [], [], []
    for i, (a, b) in enumerate(pts): v.append((wx(a), meio(a, b) if i < nc else yf(a, b), wz(b)))
    k = {}
    for i in range(nc, len(pts)): k[i] = len(v); v.append((wx(pts[i][0]), yb(*pts[i]), wz(pts[i][1])))
    for t in tr:
        a, b, c = pts[t]; t = list(t)
        if (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) > 0: t = t[::-1]
        f.append(tuple(t)); uv.append([pf(*pts[i]) for i in t])
        q = t[::-1]; f.append(tuple(k.get(i, i) for i in q)); uv.append([pb(*pts[i]) for i in q])
    M.junta(v, f, uv, w, liso)

# ── mapa de posição do atlas: texel → posição 3D e normal
def mapas(M, tam):
    W, H = tam; pos = np.full((H, W, 3), np.nan); nor = np.zeros((H, W, 3))
    for fc, uv in zip(M.f, M.uv):
        for t in ([(0, 1, 2)] if len(fc) == 3 else [(0, 1, 2), (0, 2, 3)]):
            q = np.array([uv[i] for i in t], float); p = np.array([M.v[fc[i]] for i in t]); n = np.cross(p[1] - p[0], p[2] - p[0]); n /= np.linalg.norm(n) + 1e-12
            x0, y0 = np.floor(q.min(0) - 1).astype(int); x1, y1 = np.ceil(q.max(0) + 1).astype(int)
            X, Y = np.meshgrid(np.arange(max(0, x0), min(W, x1)), np.arange(max(0, y0), min(H, y1)))
            d = (q[1, 0] - q[0, 0]) * (q[2, 1] - q[0, 1]) - (q[2, 0] - q[0, 0]) * (q[1, 1] - q[0, 1])
            if abs(d) < 1e-6 or X.size == 0: continue
            a = ((q[1, 0] - X - .5) * (q[2, 1] - Y - .5) - (q[2, 0] - X - .5) * (q[1, 1] - Y - .5)) / d
            b = ((q[2, 0] - X - .5) * (q[0, 1] - Y - .5) - (q[0, 0] - X - .5) * (q[2, 1] - Y - .5)) / d; c = 1 - a - b
            m = (a >= -.02) & (b >= -.02) & (c >= -.02); pp = a[..., None] * p[0] + b[..., None] * p[1] + c[..., None] * p[2]
            pos[Y[m], X[m]] = pp[m]; nor[Y[m], X[m]] = n
    return pos, nor
def espalhar(img, ok, n=6):                     # sangria das ilhas: evita costura
    v = ok.copy()
    for _ in range(n):
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            m = np.roll(v, (dy, dx), (0, 1)) & ~v; img[m] = np.roll(img, (dy, dx), (0, 1))[m]; v |= m
    return img

# ── nanquim: traço de espessura variável (fino–grosso–fino), como na referência
def bez(p, n=24):
    p = np.array(p, float)
    if len(p) == 2: return np.linspace(p[0], p[1], n)
    q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); o = []
    for i in range(1, len(q) - 2):
        for t in np.linspace(0, 1, n, endpoint=False):
            a, b, c, d = q[i - 1:i + 3]; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(o + [p[-1]])
def traco(d, pts, w, cor=(8, 8, 8), pontas=(0, 0)):
    c = bez(pts); n = len(c)
    for i, (x, y) in enumerate(c):
        t = i / (n - 1); r = w / 2 * max(.12, pontas[0] * (1 - t) + pontas[1] * t + math.sin(math.pi * t) ** .7 * (1 - max(pontas) * .5)); d.ellipse((x - r, y - r, x + r, y + r), fill=cor)

def material(nome, caminho):
    m = bpy.data.materials.new(nome); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 1
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(caminho); t.interpolation = 'Closest'; nt.links.new(t.outputs[0], b.inputs[0]); m.use_backface_culling = True; return m
def salvar(img, nome): p = f'{TEX}/{nome}.png'; Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(p); return p

exec(open(os.path.join(RAIZ, 'tools/blender/quazin_corpo.py')).read())
exec(open(os.path.join(RAIZ, 'tools/blender/quazin_mascara.py')).read())
exec(open(os.path.join(RAIZ, 'tools/blender/quazin_rosto.py')).read())

exec(open(os.path.join(RAIZ, 'tools/blender/quazin_poses.py')).read())

def contornar(ob, esp_, arm):                   # casca preta de contorno (faces viradas): o nanquim da silhueta, em qualquer ângulo
    me = ob.data.copy(); c = bpy.data.objects.new('contorno_' + ob.name, me); bpy.context.collection.objects.link(c)
    ac = {}
    for v in ob.data.vertices: ac.setdefault(tuple(round(x, 4) for x in v.co), []).append(v)
    for vs in ac.values():
        n = sum((v.normal for v in vs), Vector()); n = n.normalized() if n.length > 1e-6 else vs[0].normal
        for v in vs: me.vertices[v.index].co = v.co + n * esp_
    me.flip_normals(); me.materials.clear(); me.materials.append(PRETO)
    for g in ob.vertex_groups: c.vertex_groups.new(name=g.name)
    if arm: c.parent = arm; c.modifiers.new('Armature', 'ARMATURE').object = arm
    return c

def montar(pecas, saida, contorno_=.0045, rig=True):
    global PRETO
    bpy.ops.wm.read_factory_settings(use_empty=True); arm = None
    if rig:
        bpy.ops.import_scene.gltf(filepath=RIG)
        for o in list(bpy.data.objects):
            if o.type == 'MESH': bpy.data.objects.remove(o)
        arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]; inv = arm.matrix_world.inverted()
        for a in list(bpy.data.actions): bpy.data.actions.remove(a)
        arm.animation_data_clear()
    PRETO = bpy.data.materials.new('contorno_brilho'); PRETO.diffuse_color = (0, 0, 0, 1); PRETO.use_nodes = True; PRETO.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (.004, .004, .004, 1); PRETO.use_backface_culling = True
    tri = 0
    for M, cam, tam, ct in pecas:
        ob = M.objeto(arm, material(M.nome, cam), tam); 
        if arm: ob.matrix_parent_inverse = arm.matrix_world.inverted()
        ob.data.calc_loop_triangles(); tri += len(ob.data.loop_triangles)
        if ct:
            c = contornar(ob, ct, arm)
            if arm: c.matrix_parent_inverse = arm.matrix_world.inverted()
    if rig and 'poses' in globals(): poses(arm)
    bpy.ops.wm.save_as_mainfile(filepath=f'{DIR}/{saida}.blend')
    bpy.ops.export_scene.gltf(filepath=f'{EXP}/{saida}.glb', export_format='GLB', export_animations=True, export_animation_mode='ACTIONS', export_image_format='AUTO')
    print('OK', saida, tri, 'tri', os.path.getsize(f'{EXP}/{saida}.glb') // 1024, 'KB')

if __name__ == '__main__':
    corpo = pecas_corpo(); mascara = pecas_mascara(); rosto = pecas_rosto()
    montar(corpo + rosto, 'quazin_sem_cabeca'); montar(corpo + mascara, 'quazin_com_cabeca'); montar(mascara, 'galo_mascara', rig=False)
