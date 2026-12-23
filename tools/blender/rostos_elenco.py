# ROSTO COM OSSOS pro elenco (23/12, diretor: "dá pra colocar com quase todos"): mandíbula, olhos e pálpebras.
# PRINCÍPIO: parado, o rosto é IGUAL ao aprovado. O olho que mexe é uma cópia do próprio olho pintado, 2,6 mm atrás de um recorte; a pálpebra é
# cópia da pele do lugar com a cor da pele; a boca é uma fenda na linha dos lábios. Sem dentes. Nenhum arquivo antigo é tocado.
# Fora: Igor (já tem), Dom (diretor não quer), Phantom e Quazin de galo (máscara). Luan usa máscara de gás: só olhos.
#   python tools/blender/rostos_elenco.py gusta     → <base>_rosto_v1.glb SEM clipes (o elenco4.js pega os clipes do arquivo original: clipsDe)
# Medidas (metros, vista de frente; x<0 = direita do personagem) tiradas do mapa ortográfico da textura de cada um.
import bpy, bmesh, math, os, sys, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
J = 'material/producao/modelos-pagos/simple_character_psx/'; ENT = 'material/producao/personagens/entrada/'
PX = .00026042
def T(zt, i, l):                                                          # pontos lidos no painel i do mapa → (x, z)
    ox, oy = 336.6 + 672 * (i % 3), 912 * (i // 3); return [((x - ox) * PX, zt - .05 - (y - oy) * PX) for x, y in l]
# olho: x0, x1, topo, base (px do mapa) · boca: ponta esquerda, ponta direita
EL = {
    'gusta': (J + 'gusta_anim_v2.glb', 'head', 2.052, 0, dict(R=(112, 256, 434, 474), L=(415, 580, 436, 478)), ((205, 760), (430, 758))),
    'adryan': (J + 'vegetti_vasco_final_anim_v2.glb', 'head', 2.024, 1, dict(R=(805, 932, 292, 342), L=(1086, 1200, 294, 344)), ((900, 670), (1120, 670))),
    'nicolas': (J + 'nicolas_anim_v2.glb', 'head', 2.070, 2, dict(R=(1442, 1592, 468, 518), L=(1788, 1920, 464, 514)), ((1622, 838), (1828, 824))),
    'frentista': (J + 'frentista_anim_v2.glb', 'head', 2.024, 3, dict(R=(128, 242, 1198, 1252), L=(432, 548, 1198, 1252)), ((200, 1584), (474, 1584))),
    'luan': (J + 'luan_anim_v2.glb', 'head', 2.052, 4, dict(R=(785, 940, 1304, 1350), L=(1040, 1200, 1304, 1350)), None),
    'entrada': (ENT + 'entrada_militar_anim_v3.glb', 'cabeca', 2.040, 5, dict(R=(1468, 1600, 1250, 1294), L=(1772, 1932, 1254, 1306)), ((1556, 1590), (1806, 1590))),
}
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (x - a) / (b - a))))

def abanar(bm):
    def meio(f): return any((l.vert.co - l.link_loop_prev.vert.co).normalized().dot((l.link_loop_next.vert.co - l.vert.co).normalized()) > .9999 for l in f.loops)
    bmesh.ops.poke(bm, faces=[f for f in bm.faces if len(f.verts) > 4 or meio(f)])
geo = lambda fs: fs + list({e for f in fs for e in f.edges}) + list({v for f in fs for v in f.verts})
def recorte(bm, poli, yfr):                                               # corta as arestas do polígono convexo (x, z) e devolve as faces de dentro
    x0, z0 = np.min(poli, 0); x1, z1 = np.max(poli, 0); prox = list(poli[1:]) + [poli[0]]; sg = np.sign(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poli, prox)))
    def perto(f): xs = [v.co.x for v in f.verts]; zs = [v.co.z for v in f.verts]; return f.calc_center_median().y < yfr and f.normal.y < 0 and max(xs) > x0 and min(xs) < x1 and max(zs) > z0 and min(zs) < z1
    for a, b in zip(poli, prox): bmesh.ops.bisect_plane(bm, geom=geo([f for f in bm.faces if perto(f)]), plane_co=(a[0], 0, a[1]), plane_no=Vector((b[1] - a[1], 0, -(b[0] - a[0]))).normalized(), dist=1e-6)
    return [f for f in bm.faces if perto(f) and all(((b[0] - a[0]) * (f.calc_center_median().z - a[1]) - (b[1] - a[1]) * (f.calc_center_median().x - a[0])) * sg > -1e-7 for a, b in zip(poli, prox))]
def arvore(o): bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world); t = BVHTree.FromBMesh(bm); bm.free(); return t
def yh(t, x, z): return t.ray_cast(Vector((x, -1, z)), Vector((0, 1, 0)))[0].y
def ler(o): bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world); bm.normal_update(); return bm
def gravar(bm, o): bm.transform(o.matrix_world.inverted()); bm.to_mesh(o.data); bm.free(); o.data.update()
def so_osso(o, w):                                                        # w(p) → {osso: peso}
    o.vertex_groups.clear(); M = o.matrix_world
    for v in o.data.vertices:
        for b, k in w(M @ v.co).items():
            if k > 0: (o.vertex_groups.get(b) or o.vertex_groups.new(name=b)).add([v.index], k, 'REPLACE')
def pixels(me, i): im = next(n.image for n in me.materials[i].node_tree.nodes if n.type == 'TEX_IMAGE' and n.image); return np.array(im.pixels[:]).reshape(im.size[1], im.size[0], 4)[..., :3]

def pele(o, box):                                                         # UV de um texel de pele e de um escuro (cílio) em volta do olho
    M = o.matrix_world; me = o.data; me.calc_loop_triangles(); uv = me.uv_layers[0].data; P = {}; x0, x1, z0, z1 = box; am = []
    V = [M @ v.co for v in me.vertices]; bv = BVHTree.FromPolygons(V, [tuple(t.vertices) for t in me.loop_triangles])
    from mathutils.geometry import barycentric_transform as bt
    for x in np.linspace(x0 - .004, x1 + .004, 24):
        for z in np.linspace(z0 - .008, z1 + .007, 24):
            p, _, i, _ = bv.ray_cast(Vector((x, -1, z)), Vector((0, 1, 0)))
            if p is None: continue
            t = me.loop_triangles[i]; P.get(t.material_index) is None and P.update({t.material_index: pixels(me, t.material_index)}); q = bt(p, *[V[k] for k in t.vertices], *[Vector((*uv[l].uv, 0)) for l in t.loops]); I = P[t.material_index]; h, w = I.shape[:2]; am.append((I[int(q.y % 1 * h) % h, int(q.x % 1 * w) % w], (int(q.x % 1 * w) + .5) / w, (int(q.y % 1 * h) + .5) / h))
    C = np.array([a[0] for a in am]); L = C.sum(1); alvo = np.median(C[(L > np.percentile(L, 30)) & (L < np.percentile(L, 62))], 0); return am[int(np.argmin(((C - alvo) ** 2).sum(1)))][1:], am[int(np.argsort(L)[len(L) // 40])][1:]

def copia(o, nome, poli, yfr, recuo):                                     # pedaço da própria pele, recuado; mesma textura, mesmas normais
    n = o.copy(); n.data = o.data.copy(); n.name = nome; bpy.context.collection.objects.link(n); bm = ler(n); d = set(recorte(bm, poli, yfr)); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f not in d], context='FACES'); abanar(bm); no = sum((f.normal * f.calc_area() for f in bm.faces), Vector()).normalized()
    for v in bm.verts: v.co -= no * recuo
    return n, bm

def fazer(nome):
    arq, cab, zt, pi, olhos, boca = EL[nome]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=arq); A = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    for o in list(bpy.data.objects):
        if o.animation_data: o.animation_data_clear()
        if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
    for a in list(bpy.data.actions): bpy.data.actions.remove(a)
    for b in A.pose.bones: b.matrix_basis.identity()
    bpy.context.view_layer.update(); o = bpy.data.objects[cab]; t = arvore(o); B = {}; pecas = []
    for L, (xa, xb, za, zb) in olhos.items():
        (x0, z1), (x1, z0) = T(zt, pi, [(xa, za), (xb, zb)]); cx, cz, rx, rz = (x0 + x1) / 2, (z0 + z1) / 2, (x1 - x0) / 2, (z1 - z0) / 2
        forma = lambda k, s=0: [(cx + rx * k * a + s * a, cz + rz * k * b + s * b) for a, b in ((-1, -.05), (-.6, .75), (0, 1), (.6, .75), (1, -.05), (.6, -.75), (0, -1), (-.6, -.75))]
        e = .006; d = lambda x, z: yh(t, x, z); tx = Vector((2 * e, d(cx + e, cz) - d(cx - e, cz), 0)).normalized(); tz = Vector((0, d(cx, cz + e) - d(cx, cz - e), 2 * e)).normalized(); P0 = Vector((cx, d(cx, cz), cz)); topo = cz + rz + .0012; Pt = P0 + tz * ((topo - cz) / tz.z)
        B['eye.' + L] = (P0, P0 + tz * .02, tx.cross(tz)); B['lid.' + L] = (Pt, Pt + tz * .02, tx.cross(tz)); claro, escuro = pele(o, (x0, x1, z0, z1))
        n, bm = copia(o, 'olho_' + L, forma(1, .006), -.03, .0026); gravar(bm, n); pecas.append((n, 'eye.' + L))
        n, bm = copia(o, 'palpebra_' + L, [(x, min(z, topo)) for x, z in forma(1, .0022)], -.03, .0012); uvl = bm.loops.layers.uv.active; zc = cz - rz * .55
        bmesh.ops.bisect_plane(bm, geom=geo(list(bm.faces)), plane_co=(0, 0, zc), plane_no=(0, 0, 1), dist=1e-6); abanar(bm)
        for f in bm.faces:
            for l in f.loops: l[uvl].uv = escuro if f.calc_center_median().z < zc else claro
        gravar(bm, n); pecas.append((n, 'lid.' + L)); furo = forma(1); bm = ler(o); fs = recorte(bm, furo, -.03); print(nome, L, 'furo', len(fs), 'n', [round(q, 2) for q in tx.cross(tz)]); bmesh.ops.delete(bm, geom=fs, context='FACES'); abanar(bm); gravar(bm, o)
    baixo = set()
    if boca:
        (xa, za), (xb, zb) = T(zt, pi, boca); mx, mz, hw = (xa + xb) / 2, (za + zb) / 2, (xb - xa) / 2; inc = (zb - za) / (xb - xa); zl = lambda x: mz + (x - mx) * inc; no = Vector((-inc, 0, 1)).normalized(); bm = ler(o)
        def cort(co, n_, mg):
            fs = [f for f in bm.faces if (lambda c: c.y < -.045 and f.normal.y < .2 and abs(c.x - mx) < hw + mg and abs(c.z - mz) < .035)(f.calc_center_median())]; bmesh.ops.bisect_plane(bm, geom=geo(fs), plane_co=co, plane_no=n_, dist=1e-6)
        cort((mx, 0, mz), no, .03); cort((mx, 0, mz - .012), no, .03)
        for k in (-1, -.55, .55, 1): cort((mx + hw * k, 0, 0), (1, 0, 0), .02)
        na = lambda v: abs(v.co.z - zl(v.co.x)) < 2e-5 and abs(v.co.x - mx) <= hw + 1e-5 and v.co.y < -.045; ed = [e for e in bm.edges if all(na(v) for v in e.verts)]; bmesh.ops.split_edges(bm, edges=ed); abanar(bm); bm.verts.index_update()
        baixo = {v.index for v in bm.verts if na(v) and v.link_faces and all(f.calc_center_median().z < zl(f.calc_center_median().x) for f in v.link_faces)}; print(nome, 'fenda', len(ed), 'baixo', len(baixo)); gravar(bm, o); t = arvore(o); M = o.matrix_world
        frente = [(M @ v.co) for v in o.data.vertices if (M @ v.co).y < -.070 and abs((M @ v.co).x) < .02]; queixo = min(p.z for p in frente); print(nome, 'boca z %.4f queixo z %.4f' % (mz, queixo))
        def w(p, i):
            zz = zl(p.x)
            if p.z > zz + 2e-5 or p.y > -.02: return 0
            if abs(p.z - zz) < 2e-5: return max(0, 1 - (abs(p.x - mx) / hw) ** 2.2) if i in baixo else 0
            return ss(-.02, -.075, p.y) * ss(queixo - .032, queixo - .008, p.z) * min(1, .55 + (zz - p.z) / .02 if abs(p.x - mx) > hw else 1)
        nomes = {g.index: g.name for g in o.vertex_groups}; gj = o.vertex_groups.new(name='jaw')
        for v in o.data.vertices:
            k = w(M @ v.co, v.index)
            if k <= 0: continue
            for gi, q in [(g.group, g.weight) for g in v.groups if g.group in nomes]: o.vertex_groups[gi].add([v.index], q * (1 - k), 'REPLACE')
            gj.add([v.index], k, 'REPLACE')
        B['jaw'] = ((0, -.005, mz + .020), (0, -.10, mz - .022), (0, 0, 1))
        # escuro de dentro da boca
        m = bpy.data.materials.new('boca_dentro'); m.use_nodes = True; bs = m.node_tree.nodes['Principled BSDF']; bs.inputs['Base Color'].default_value = (.075, .024, .022, 1); bs.inputs['Roughness'].default_value = 1
        xs = [mx + hw * k for k in (-.95, -.5, 0, .5, .95)]; ys = [yh(t, x, zl(x) + .001) for x in xs]
        V = [(x, y + .006, zl(x) + .008) for x, y in zip(xs, ys)] + [(x, max(y + .02, -.05), zl(x) + .004) for x, y in zip(xs, ys)] + [(x, max(y + .02, -.05), zl(x) - .010) for x, y in zip(xs, ys)] + [(x, y + .006, zl(x) - .010) for x, y in zip(xs, ys)]
        me = bpy.data.meshes.new('boca_dentro'); me.from_pydata(V, [], [(r * 5 + i, r * 5 + i + 1, r * 5 + i + 6, r * 5 + i + 5) for r in range(3) for i in range(4)]); me.materials.append(m); me.update()
        if sum(p.normal.y * p.area for p in me.polygons) > 0: me.flip_normals()
        n = bpy.data.objects.new('boca_dentro', me); bpy.context.collection.objects.link(n); n.parent = A; n.matrix_parent_inverse = A.matrix_world.inverted(); n.modifiers.new('arm', 'ARMATURE').object = A; bpy.context.view_layer.update()
        so_osso(n, lambda p: {'jaw': 1.} if p.z < zl(p.x) - .005 else {'spine.005': 1.})
    bpy.context.view_layer.objects.active = A; A.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); Mi = A.matrix_world.inverted(); R = Mi.to_3x3()
    for n, (h, c, z) in B.items(): b = A.data.edit_bones.new(n); b.head = Mi @ Vector(h); b.tail = Mi @ Vector(c); b.parent = A.data.edit_bones['spine.005']; b.use_connect = False; b.align_roll(R @ Vector(z))
    bpy.ops.object.mode_set(mode='OBJECT')
    for n, b in pecas: so_osso(n, lambda p, b=b: {b: 1.})
    base = arq.replace('_anim_v2.glb', '').replace('_anim_v3.glb', ''); sai = base + '_rosto_v1.glb'; bpy.ops.export_scene.gltf(filepath=sai, export_format='GLB', export_animations=False); print('OK', nome, sai, os.path.getsize(sai) // 1024, 'KB')
fazer(sys.argv[-1])
