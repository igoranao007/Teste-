# QUAZIN — TESTE (não oficial): mandíbula, olhos e pálpebras com osso, só no modelo SEM a cabeça do galo (a máscara fica rígida: decisão do diretor).
# Lê exports_v2/*.blend e grava exports_v2/teste_fala/*.glb + olhos.json. Os modelos v2 aprovados/enviados não mudam.
# Ossos novos (filhos da cabeça, spine.005): jaw · eye.L/R (íris desliza) · lid.L/R (pálpebra: escala Y local 0 = aberta, 1 = fechada)
import bpy, bmesh, math, os, sys, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from PIL import Image, ImageDraw
D = 'material/producao/personagens/quazin/'; EX = D + 'exports_v2/'; SAI = EX + 'teste_fala/'; os.makedirs(SAI, exist_ok=True)
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (x - a) / (b - a))))

def material(nome, cam):
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.abspath(cam)); t.interpolation = 'Closest'
    m.node_tree.links.new(t.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 1; return m

def ossos(A, L):                                                          # L: nome → (cabeça, cauda, vetor do Z local)
    bpy.context.view_layer.objects.active = A; A.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); Mi = A.matrix_world.inverted(); R = Mi.to_3x3()
    for n, (h, t, z) in L.items(): b = A.data.edit_bones.new(n); b.head = Mi @ Vector(h); b.tail = Mi @ Vector(t); b.parent = A.data.edit_bones['spine.005']; b.use_connect = False; b.align_roll(R @ Vector(z))
    bpy.ops.object.mode_set(mode='OBJECT')

def malha(A, nome, V, F, UV, W, mat):                                     # W: peso por vértice {osso: w}
    me = bpy.data.meshes.new(nome); me.from_pydata([tuple(v) for v in V], [], F); u = me.uv_layers.new().data
    for p in me.polygons:
        for l, i in zip(p.loop_indices, p.vertices): u[l].uv = UV[i]
    me.materials.append(mat); o = bpy.data.objects.new(nome, me); bpy.context.collection.objects.link(o); me.update()
    if sum(p.normal.y * p.area for p in me.polygons) > 0: me.flip_normals()
    for i, w in enumerate(W):
        for b, k in w.items(): (o.vertex_groups.get(b) or o.vertex_groups.new(name=b)).add([i], k, 'REPLACE')
    o.parent = A; o.matrix_parent_inverse = A.matrix_world.inverted(); o.modifiers.new('arm', 'ARMATURE').object = A; return o

def arvore(o, faces=None):
    bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world); t = BVHTree.FromBMesh(bm); bm.free(); return t
def yh(t, x, z): h = t.ray_cast(Vector((x, -1, z)), Vector((0, 1, 0)))[0]; return h.y if h else None

def abanar(bm):                                                           # face que ganhou vértice no meio da aresta vira leque a partir do centro (triangular direto deixa fresta)
    def meio(f): return any((l.vert.co - l.link_loop_prev.vert.co).normalized().dot((l.link_loop_next.vert.co - l.vert.co).normalized()) > .9999 for l in f.loops)
    bmesh.ops.poke(bm, faces=[f for f in bm.faces if len(f.verts) > 4 or (len(f.verts) == 4 and meio(f))])

def furar(o, poli, yfr):                                                  # recorta o polígono convexo (x, z) na frente da malha
    bm = bmesh.new(); bm.from_mesh(o.data); M = o.matrix_world; bm.transform(M); c = np.mean(poli, 0); n = len(poli); x0, z0 = np.min(poli, 0); x1, z1 = np.max(poli, 0)
    def perto(f): xs = [v.co.x for v in f.verts]; zs = [v.co.z for v in f.verts]; return f.calc_center_median().y < yfr and f.normal.y < 0 and max(xs) > x0 and min(xs) < x1 and max(zs) > z0 and min(zs) < z1
    for i in range(n):
        a, b = poli[i], poli[(i + 1) % n]; no = Vector((b[1] - a[1], 0, -(b[0] - a[0]))).normalized(); fs = [f for f in bm.faces if perto(f)]; g = fs + list({e for f in fs for e in f.edges}) + list({v for f in fs for v in f.verts})
        bmesh.ops.bisect_plane(bm, geom=g, plane_co=(a[0], 0, a[1]), plane_no=no, dist=1e-6)
    def dentro(p): return all(((b[0] - a[0]) * (p.z - a[1]) - (b[1] - a[1]) * (p.x - a[0])) * sg > -1e-7 for a, b in zip(poli, list(poli[1:]) + [poli[0]]))
    sg = np.sign(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poli, list(poli[1:]) + [poli[0]])))
    fora = [f for f in bm.faces if perto(f) and dentro(f.calc_center_median())]; bmesh.ops.delete(bm, geom=fora, context='FACES'); abanar(bm); bm.transform(M.inverted()); bm.to_mesh(o.data); bm.free(); o.data.update(); return len(fora)

def olho(A, o, L, poli, ci, ri, mat, uv, yfr, B, info, fundo=(.007, .0045, .002), kp=1.25):                   # devolve ossos em B; peças criadas depois
    t = arvore(o); poli = [tuple(p) for p in poli]; c = np.mean(poli, 0); e = .004; d = lambda x, z: yh(t, x, z)
    tx = Vector((2 * e, d(ci[0] + e, ci[1]) - d(ci[0] - e, ci[1]), 0)).normalized(); tz = Vector((0, d(ci[0], ci[1] + e) - d(ci[0], ci[1] - e), 2 * e)).normalized(); no = tx.cross(tz)      # aponta pra fora (−y)
    P0 = Vector((ci[0], d(*ci), ci[1])); topo = max(p[1] for p in poli) + .0015; Pt = P0 + tz * ((topo - ci[1]) / tz.z)
    B['eye.' + L] = (P0, P0 + tz * .02, no); B['lid.' + L] = (Pt, Pt + tz * .02, no); nf = furar(o, poli, yfr); print('olho', L, 'faces fora', nf, 'normal', [round(q, 2) for q in no])
    esc = lambda k: [(c[0] + (p[0] - c[0]) * k, c[1] + (p[1] - c[1]) * k) for p in poli]
    # tudo nos planos tangentes ao olho, atrás da pele: esclera −7 mm, íris −4,5 mm, pálpebra −2 mm
    pl = lambda x, z, r: P0 + tx * ((x - ci[0]) / tx.x) + tz * ((z - ci[1]) / tz.z) - no * r
    def leque(pts, r, uvs, osso, nome): V = [pl(*np.mean(pts, 0), r)] + [pl(*p, r) for p in pts]; n = len(pts); return malha(A, nome + '_' + L, V, [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], uvs, [{osso: 1.}] * len(V), mat)
    n = len(poli); leque(esc(1.45 if kp > 1.2 else 1.25), fundo[0], [uv['esc']] * (n + 1), 'spine.005', 'esclera')
    m = 12; pi = [(ci[0] + math.cos(2 * math.pi * i / m) * ri, ci[1] + math.sin(2 * math.pi * i / m) * ri) for i in range(m)]; u0, v0, r0 = uv['iris']
    leque(pi, fundo[1], [(u0, v0)] + [(u0 + math.cos(2 * math.pi * i / m) * r0, v0 + math.sin(2 * math.pi * i / m) * r0) for i in range(m)], 'eye.' + L, 'iris')
    ux, uy0, uy1 = uv['lid']; pp = [(x, min(z, topo)) for x, z in esc(kp)]; za, zb = min(p[1] for p in pp), topo; vv = lambda z: uy0 + (uy1 - uy0) * (z - za) / (zb - za)
    leque(pp, fundo[2], [(ux, vv(np.mean([p[1] for p in pp])))] + [(ux, vv(z)) for _, z in pp], 'lid.' + L, 'palpebra')
    info[L] = dict(raio=ri)

def folha(nome, pele, iris, branco, risco):                  # 64×64: esclera · íris · pálpebra (cílio embaixo) · boca
    I = Image.new('RGB', (64, 64), branco); d = ImageDraw.Draw(I); d.rectangle((16, 0, 47, 31), fill=iris[0]); d.ellipse((17, 1, 46, 30), fill=iris[0]); d.ellipse((24, 8, 39, 23), fill=iris[1]); d.ellipse((23, 6, 29, 12), fill=(206, 200, 196))
    d.rectangle((48, 0, 63, 31), fill=pele); d.rectangle((48, 24, 63, 31), fill=risco); d.rectangle((0, 32, 31, 63), fill=(46, 20, 20)); d.rectangle((0, 48, 31, 63), fill=(92, 42, 40))
    I.save(SAI + nome); return SAI + nome
UV = dict(esc=(8 / 64, 1 - 8 / 64), iris=(32 / 64, 1 - 16 / 64, 14.5 / 64), lid=(56 / 64, 1 - 31 / 64, 1 - 1 / 64))

def pesos(o, fn):                                                         # fn(p) → peso da mandíbula; o resto divide o que sobra
    g = o.vertex_groups.get('jaw') or o.vertex_groups.new(name='jaw'); M = o.matrix_world; n = 0; nomes = {q.index: q.name for q in o.vertex_groups}
    for v in o.data.vertices:
        w = fn(M @ v.co, v.index)
        if w <= 0: continue
        for i, k in [(q.group, q.weight) for q in v.groups if nomes[q.group] != 'jaw']: o.vertex_groups[i].add([v.index], k * (1 - w), 'REPLACE')
        g.add([v.index], w, 'REPLACE'); n += 1
    return n

def sair(nome, info):
    for o in bpy.data.objects:
        if o.type == 'MESH': o.data.calc_loop_triangles()
    print('OK', nome, sum(len(o.data.loop_triangles) for o in bpy.data.objects if o.type == 'MESH'), 'tri')
    bpy.ops.wm.save_as_mainfile(filepath=SAI + nome + '.blend'); bpy.ops.export_scene.gltf(filepath=SAI + nome + '.glb', export_format='GLB', export_animations=True, export_animation_mode='ACTIONS')

def rosto():
    bpy.ops.wm.open_mainfile(filepath=EX + 'quazin_sem_cabeca_v2.blend'); A = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); o = bpy.data.objects['head']; B, info = {}, {}
    Zf = lambda z: float(np.interp(z, [1.68, 1.738, 1.784, 1.813, 1.8482, 1.870, 1.915], [1.68, 1.761, 1.8125, 1.843, 1.885, 1.913, 1.96])); X = 1.17        # medidas da pintura → base
    # boca: fenda na linha dos lábios
    zb, xb = Zf(1.7838), .0245 * X; bm = bmesh.new(); bm.from_mesh(o.data); M = o.matrix_world; bm.transform(M)
    def cort(co, no, z0, z1, xm):
        fs = [f for f in bm.faces if (lambda c: c.y < -.05 and z0 < c.z < z1 and abs(c.x) < xm)(f.calc_center_median())]; bmesh.ops.bisect_plane(bm, geom=fs + list({e for f in fs for e in f.edges}) + list({v for f in fs for v in f.verts}), plane_co=co, plane_no=no, dist=1e-6)
    cort((0, 0, zb), (0, 0, 1), 1.74, 1.86, .09); cort((0, 0, zb - .014), (0, 0, 1), 1.74, 1.86, .09)
    for x in (-xb, -xb * .55, xb * .55, xb): cort((x, 0, 0), (1, 0, 0), 1.755, 1.845, .07)
    fenda = [e for e in bm.edges if all(abs(v.co.z - zb) < 1e-5 and abs(v.co.x) <= xb + 1e-5 and v.co.y < -.05 for v in e.verts)]; bmesh.ops.split_edges(bm, edges=fenda); print('fenda', len(fenda)); bm.verts.index_update()
    baixo = {v.index for v in bm.verts if abs(v.co.z - zb) < 1e-5 and v.co.y < -.05 and v.link_faces and all(f.calc_center_median().z < zb for f in v.link_faces)}
    abanar(bm); bm.verts.index_update()
    bm.transform(M.inverted()); bm.to_mesh(o.data); bm.free(); o.data.update(); t = arvore(o)
    def w(p, i):
        if p.z > zb + 1e-5 or p.y > -.02: return 0
        if abs(p.z - zb) < 1e-5: return max(0, 1 - (abs(p.x) / xb) ** 2.2) if i in baixo else 0
        return ss(-.02, -.075, p.y) * ss(1.728, 1.752, p.z) * (1 if p.z < zb - .010 else .9)
    B['jaw'] = ((0, -.005, 1.832), (0, -.10, 1.79), (0, 0, 1)); F = np.array(Image.open(D + 'texturas/base_v2.png').convert('RGB')); mat = material('quazin_fala', folha('fala_rosto.png', (178, 126, 106), ((50, 31, 25), (10, 8, 8)), (196, 184, 176), (28, 18, 16)))
    E_ = [(.0160, 1.8462), (.021, 1.8506), (.029, 1.8532), (.037, 1.8515), (.0432, 1.8472), (.037, 1.8436), (.028, 1.8424), (.020, 1.8436)]
    pend = []
    for s, L in ((1, 'L'), (-1, 'R')): pend.append((L, [(s * a * X, Zf(b)) for a, b in E_], (s * .0298 * X, Zf(1.8480))))
    # os ossos têm que existir antes das peças: calcula tudo e cria as malhas (os grupos de vértice só guardam o nome)
    for L, p, c in pend: olho(A, o, L, p, c, .0080, mat, UV, -.03, B, info)
    ossos(A, B); print('mandibula', pesos(o, w))
    xs = [-xb * .95, -xb * .5, 0, xb * .5, xb * .95]; ys = [yh(t, x, zb + .001) for x in xs]; J, C = {'jaw': 1.}, {'spine.005': 1.}; H = [(1 - (abs(x) / xb) ** 2.2) for x in xs]
    V = [(x, y + .010, zb + .010) for x, y in zip(xs, ys)] + [(x * .8, -.045, zb + .004) for x in xs] + [(x * .8, -.045, zb - .012) for x in xs] + [(x, y + .010, zb - .012) for x, y in zip(xs, ys)]; f = [(r * 5 + i, r * 5 + i + 1, r * 5 + i + 6, r * 5 + i + 5) for r in range(3) for i in range(4)]
    malha(A, 'boca_dentro', V, f, [(.2, .45)] * 10 + [(.2, .30)] * 5 + [(.2, .10)] * 5, [C] * 10 + [{'jaw': .5, 'spine.005': .5}] * 5 + [J] * 5, mat)
    # sem dentes (o diretor achou assustador): só o escuro da boca
    sair('quazin_fala', info)

rosto()
