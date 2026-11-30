# LUVAS NOVAS (30/11, diretor: "as mãos do Entrada e do Zangão nem dá pra ver, parece um cotoco"): as luvas desses dois modelos eram
# primitivas DE FÁBRICA — Entrada: 46 triângulos por mão (dedos em lasca); Zangão: 13 triângulos por mão (bolota sem polegar).
# Aqui a luva antiga sai e entra uma luva MODELADA sobre os ossos que o rig já tem (nada do esqueleto muda, as 49 ações ficam intactas):
#   ENTRADA  → palma + 4 dedos com 3 falanges + polegar + punho; oliva, palma de couro (como diz a ficha: "luvas oliva com palma de couro").
#   ZANGÃO   → MITENE com polegar (a mão do boneco de referência é assim), maior e com punho escuro pra separar da manga; oliva (ficha militar).
# Cada anel de vértices segue o osso dele (dobras com peso dividido nas juntas) → a mão fecha, segura e aponta.
# uso: blender -b <anim.blend> -P tools/blender/luvas_novas.py -- <entrada|zangao> <saida.blend> <saida.glb>
import bpy, sys, math, mathutils
V = mathutils.Vector
a = sys.argv[sys.argv.index('--') + 1:]; QUEM, OUT_BLEND, OUT_GLB = a
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); M = arm.matrix_world
B = lambda n: arm.data.bones[n]
H = lambda n: M @ B(n).head_local
T = lambda n: M @ B(n).tail_local
velhas = {'entrada': ['luva'], 'zangao': ['luvas']}[QUEM]   # (no motor a 'luva' do Entrada aparece como luva_1/luva_2: o glTF separa por material)
for n in velhas:                                                    # a luva antiga sai SÓ deste arquivo novo (a versão anterior continua no arquivo dela)
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)

def material(nome, rgb):
    m = bpy.data.materials.new(nome); m.use_nodes = True
    bsdf = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); bsdf.inputs['Base Color'].default_value = (*[c / 255 for c in rgb], 1)
    bsdf.inputs['Roughness'].default_value = .9; return m

if QUEM == 'entrada': MATS = [material('luva_oliva', (92, 100, 60)), material('luva_couro', (104, 82, 58)), material('luva_punho', (70, 76, 44))]
else:                 MATS = [material('mitene_oliva', (98, 108, 62)), material('mitene_couro', (98, 108, 62)), material('mitene_punho', (58, 44, 32))]

verts, faces, fmat, pesos = [], [], [], []                         # pesos[i] = {osso: peso}

def anel(c, d, lat, ra, rb, w, lados=6):
    d = d.normalized(); u = (lat - d * lat.dot(d)).normalized(); v = d.cross(u).normalized(); ini = len(verts)
    for k in range(lados):
        ang = 2 * math.pi * (k + .5) / lados; verts.append(c + u * (ra * math.cos(ang)) + v * (rb * math.sin(ang))); pesos.append(dict(w))
    return list(range(ini, ini + lados))

def liga(r0, r1, m=0):
    n = len(r0)
    for k in range(n): faces.append((r0[k], r0[(k + 1) % n], r1[(k + 1) % n], r1[k])); fmat.append(m)

def tampa(r, c, w, m=0):
    i = len(verts); verts.append(c); pesos.append(dict(w))
    for k in range(len(r)): faces.append((r[k], r[(k + 1) % len(r)], i)); fmat.append(m)

def tampa_plana(r, m=0): faces.append(tuple(reversed(r))); fmat.append(m)

def mistura(*pares):
    w = {}
    for o, p in pares: w[o] = w.get(o, 0) + p
    return w

for s in ('L', 'R'):
    hand, fore = 'hand.' + s, 'forearm.' + s
    wrist = H(hand); dmao = (H('f_middle.01.' + s) - wrist).normalized()
    lat = (H('f_index.01.' + s) - H('f_pinky.01.' + s)); span = lat.length; lat = lat.normalized()
    if QUEM == 'entrada':
        r = span / 3 * .5                                                     # raio do dedo: metade do vão entre os dedos
        # PUNHO (sobe por cima da manga) e PALMA (do pulso até os nós dos dedos)
        p0 = anel(wrist - dmao * span * .55, dmao, lat, span * .62, span * .45, mistura((fore, .5), (hand, .5)), 8)
        p1 = anel(wrist - dmao * span * .05, dmao, lat, span * .6, span * .42, mistura((hand, .7), (fore, .3)), 8)
        tampa_plana(p0, 2); liga(p0, p1, 2)
        nos = (H('f_index.01.' + s) + H('f_middle.01.' + s) + H('f_ring.01.' + s) + H('f_pinky.01.' + s)) / 4
        p2 = anel(wrist + dmao * span * .1, dmao, lat, span * .55, span * .3, {hand: 1}, 8)
        p3 = anel(nos - dmao * r * .3, dmao, lat, span * .5 + r, r * 1.25, {hand: 1}, 8)
        liga(p1, p2, 0); liga(p2, p3, 0); tampa_plana(p3, 0)
        # DEDOS: anel em cada junta, peso dividido com o osso anterior (dobra macia)
        for f, esc in (('f_index', 1), ('f_middle', 1.05), ('f_ring', 1), ('f_pinky', .85), ('thumb', 1.15)):
            ch = [f'{f}.0{k}.{s}' for k in (1, 2, 3)]
            # os ossos de dedo do Entrada têm a CAUDA longe da ponta (até 35 cm): a cadeia real está nas CABEÇAS; a ponta = última falange repetida
            ponta = H(ch[2]) + (H(ch[2]) - H(ch[1])) * (.45 if f == 'thumb' else .95)
            pts = [H(ch[0]) - (H(ch[0]) - (wrist if f == 'thumb' else nos)).normalized() * r * (1.5 if f == 'thumb' else .6), H(ch[0]), H(ch[1]), H(ch[2]), ponta]
            ws = [{hand: 1}, mistura((hand, .5), (ch[0], .5)), mistura((ch[0], .5), (ch[1], .5)), mistura((ch[1], .5), (ch[2], .5)), {ch[2]: 1}]
            rr = [r * esc * x for x in (1.1, 1.0, .95, .88, .78)]
            an = []
            for i, p in enumerate(pts):
                d = (pts[min(i + 1, 4)] - pts[max(i - 1, 0)])
                an.append(anel(p, d, lat, rr[i], rr[i] * .82, ws[i], 6))
            for i in range(4): liga(an[i], an[i + 1], 0)
            tampa(an[-1], ponta + (ponta - H(ch[2])).normalized() * rr[-1] * .7, {ch[2]: 1}, 0); tampa_plana(an[0], 0)
    else:
        # ZANGÃO: MITENE (palma + dedos juntos numa peça, curva com o dedo médio) + POLEGAR + PUNHO escuro
        tip = T('f_middle.03.' + s); comp = (tip - wrist).length; lw = max(span * .5 + comp * .12, comp * .32); th = lw * .72
        p0 = anel(wrist - dmao * comp * .25, dmao, lat, lw * 1.15, th * 1.2, mistura((fore, .5), (hand, .5)), 8)
        p1 = anel(wrist + dmao * comp * .02, dmao, lat, lw * 1.12, th * 1.15, mistura((hand, .8), (fore, .2)), 8)
        tampa_plana(p0, 2); liga(p0, p1, 2)
        base = [H('f_middle.01.' + s), H('f_middle.02.' + s), H('f_middle.03.' + s), tip]
        q = anel(wrist + dmao * comp * .06, dmao, lat, lw, th, {hand: 1}, 8); liga(p1, q, 0); tampa_plana(q, 0)
        cadeia = [(wrist + dmao * comp * .06, {hand: 1}, 1.0), ((wrist + base[0]) / 2, {hand: 1}, 1.05),
                  (base[0], mistura((hand, .5), ('f_middle.01.' + s, .5)), 1.05), (base[1], mistura(('f_middle.01.' + s, .5), ('f_middle.02.' + s, .5)), .95),
                  (base[2], mistura(('f_middle.02.' + s, .5), ('f_middle.03.' + s, .5)), .82), (tip, {'f_middle.03.' + s: 1}, .6)]
        an = []
        for i, (p, w, k) in enumerate(cadeia):
            d = cadeia[min(i + 1, len(cadeia) - 1)][0] - cadeia[max(i - 1, 0)][0]
            an.append(anel(p, d, lat, lw * k, th * k, w, 8))
        for i in range(len(an) - 1): liga(an[i], an[i + 1], 0)
        tampa(an[-1], tip + (tip - base[2]).normalized() * lw * .35, {'f_middle.03.' + s: 1}, 0)
        ch = [f'thumb.0{k}.{s}' for k in (1, 2, 3)]
        pts = [H(ch[0]) - (H(ch[0]) - wrist).normalized() * lw * .3, H(ch[0]), H(ch[1]), H(ch[2]), T(ch[2])]
        ws = [{hand: 1}, mistura((hand, .5), (ch[0], .5)), mistura((ch[0], .5), (ch[1], .5)), mistura((ch[1], .5), (ch[2], .5)), {ch[2]: 1}]
        rt = lw * .38; ant = []
        for i, p in enumerate(pts):
            d = pts[min(i + 1, 4)] - pts[max(i - 1, 0)]
            ant.append(anel(p, d, lat, rt * (1.1, 1.0, .95, .88, .75)[i], rt * .85 * (1.1, 1.0, .95, .88, .75)[i], ws[i], 6))
        for i in range(4): liga(ant[i], ant[i + 1], 0)
        tampa(ant[-1], T(ch[2]) + (T(ch[2]) - H(ch[2])).normalized() * rt * .6, {ch[2]: 1}, 0); tampa_plana(ant[0], 0)

me = bpy.data.meshes.new('luva_nova'); me.from_pydata([v for v in verts], [], faces); me.update()
for m in MATS: me.materials.append(m)
# palma de couro: faces viradas pra baixo (a palma no T-pose) com material 1
me.calc_normals_split() if hasattr(me, 'calc_normals_split') else None
for p, m in zip(me.polygons, fmat): p.material_index = m
if QUEM == 'entrada':
    for p in me.polygons:
        if p.material_index == 0 and p.normal.z < -.6: p.material_index = 1
ob = bpy.data.objects.new({'entrada': 'luva', 'zangao': 'luvas'}[QUEM], me); bpy.context.scene.collection.objects.link(ob)
ob.parent = arm; ob.matrix_parent_inverse = arm.matrix_world.inverted()
for i, w in enumerate(pesos):
    for osso, p in w.items():
        g = ob.vertex_groups.get(osso) or ob.vertex_groups.new(name=osso); g.add([i], p, 'REPLACE')
mod = ob.modifiers.new('Armature', 'ARMATURE'); mod.object = arm
# normais pra fora (os anéis foram montados com orientação consistente; recalcula por garantia)
bpy.context.view_layer.objects.active = ob
for o in bpy.data.objects: o.select_set(o == ob)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
print('LUVAS', QUEM, len(verts), 'vértices', len(faces), 'faces')
bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
for o in bpy.data.objects: o.select_set(o.type in ('MESH', 'ARMATURE'))
bpy.ops.export_scene.gltf(filepath=OUT_GLB, export_format='GLB', export_animations=True, export_animation_mode='ACTIONS', export_vertex_color='ACTIVE', export_image_format='AUTO')
print('LUVAS NOVAS OK', QUEM, OUT_GLB)
