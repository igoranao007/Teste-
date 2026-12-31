# MONSTROS do vídeo "Titã x cidade" (teste, 31/12). Converte os modelos livres pro nosso GLB: material simples (cor + textura), só as animações usadas.
#   python tools/blender/monstros.py <pasta com os downloads do OpenGameArt>
# Fontes (material/CREDITOS.md): Quaternius (CC0), drummyfish/Cethiel (CC0), gorila e tricerátopo (CC0), aranha (CC-BY 3.0)
import bpy, sys, os, glob, math
from mathutils import Vector as V3
SRC = sys.argv[-1]; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../material/producao/personagens/monstros/exports/'); os.makedirs(OUT, exist_ok=True)
CUTE = glob.glob(SRC + '/u_cute*/*/Blends')[0]; TEX = glob.glob(SRC + '/u_cute*/*/Textures')[0]; QUA = glob.glob(SRC + '/u_Animated_Monster*/*/Blend')[0]
def abre(f): bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.wm.open_mainfile(filepath=f, use_scripts=False)
def mat(nome, img=None, cor=(1, 1, 1, 1), tam=128):
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = cor
    if img:
        i = bpy.data.images.load(img) if isinstance(img, str) else img
        if max(i.size) > tam: k = tam / max(i.size); i.scale(max(1, int(i.size[0] * k)), max(1, int(i.size[1] * k)))
        t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = i; m.node_tree.links.new(t.outputs[0], b.inputs['Base Color'])
    return m
def limpa(fica):
    for o in list(bpy.data.objects):
        if o not in fica: bpy.data.objects.remove(o, do_unlink=True)
def sai(nome, clipes=None):
    if clipes is not None:
        for a in list(bpy.data.actions):
            if not any(a.name.endswith(c) for c in clipes): bpy.data.actions.remove(a)
    for o in bpy.data.objects: o.hide_set(False); o.hide_viewport = False; o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=OUT + nome + '.glb', export_format='GLB', use_selection=False, export_animations=clipes is not None, export_animation_mode='ACTIONS', export_apply=clipes is None, export_image_format='AUTO', export_force_sampling=True, export_yup=True, export_vertex_color='ACTIVE', export_all_vertex_colors=False)
    print('MON', nome, os.path.getsize(OUT + nome + '.glb') // 1024, 'KB', [a.name for a in bpy.data.actions])
# ── a turma do Quaternius
SO = os.environ.get('SO')
for f in ['Chicken', 'Yeti', 'Cthulhu', 'Crab', 'Demon', 'Cyclops', 'Mushroom', 'Cactus', 'Penguin']:
    abre(CUTE + '/' + f + '.blend'); ms = [o for o in bpy.data.objects if o.type == 'MESH']; limpa(ms + [o for o in bpy.data.objects if o.type == 'ARMATURE'])
    m = mat(f, TEX + '/' + f + '_Texture.png')
    for o in ms: o.data.materials.clear(); o.data.materials.append(m)
    sai(f.lower(), ['Idle', 'Walk', 'Death', 'HitRecieve', 'Bite_Front', 'Flying', 'Jump'])
for f in ['Dragon', 'Slime']:
    abre(QUA + '/' + f + '.blend'); limpa([o for o in bpy.data.objects if o.type in ('MESH', 'ARMATURE')])
    for o in [o for o in bpy.data.objects if o.type == 'MESH']:
        for s in o.material_slots:
            b = next((n for n in s.material.node_tree.nodes if n.type in ('BSDF_PRINCIPLED', 'BSDF_DIFFUSE', 'EMISSION')), None) if s.material and s.material.use_nodes else None
            c = tuple((b.inputs.get('Base Color') or b.inputs[0]).default_value) if b else tuple(s.material.diffuse_color) if s.material else (.5, .5, .5, 1); print('  cor', f, o.name, s.material and s.material.name, [round(x, 2) for x in c]); c = {'Main': (.42, .05, .04, 1), 'Wings': (.62, .16, .05, 1), 'Belly': (.75, .5, .18, 1), 'Claws': (.7, .62, .45, 1), 'Eyes': (1, .85, .1, 1)}.get(s.material.name, c) if f == 'Dragon' else c; s.material = mat((s.material.name if s.material else 'x') + '_m', None, c)
    sai('voador' if f == 'Dragon' else 'slime', ['Flying', 'Death', 'Attack', 'Idle', 'Walk', 'Hit'])
# ── dragão grande
abre(SRC + '/u_dragon_oga/dragon-2_79b.blend'); d = bpy.data.objects['dragon']; limpa([d, bpy.data.objects['Armature']])
for m in [m for m in d.modifiers if m.type != 'ARMATURE']: d.modifiers.remove(m)
d.data.materials.clear(); d.data.materials.append(mat('dragao', SRC + '/u_dragon_oga/dragon.png', tam=256)); sai('dragao', ['Attack', 'Die', 'Idle', 'Walk'])
# ── tricerátopo (tem osso, não tem animação: anda no motor)
T = glob.glob(SRC + '/u_low*/*/')[0]; abre(glob.glob(T + '*.blend')[0]); limpa([bpy.data.objects['triceratops'], bpy.data.objects['triceratops_skeleton']]); o = bpy.data.objects['triceratops']; bpy.data.objects['triceratops_skeleton'].animation_data_clear()
for b in bpy.data.objects['triceratops_skeleton'].pose.bones: b.matrix_basis.identity()
for i, s in enumerate(o.material_slots): s.material = mat('tri%d' % i, T + 'textures/triceratops_brown_' + ('head' if 'head' in s.material.name else 'body') + '.png')
sai('triceratopo', [])
# ── aranha: corpo + 8 pernas soltas (cada perna gira na raiz, no motor)
abre(SRC + '/spider-textured.blend'); ms = [o for o in bpy.data.objects if o.type == 'MESH']; limpa(ms); im = {i.name: i for i in bpy.data.images}; mc = mat('corpo', next(i for n, i in im.items() if n.startswith('Spider-body-tex1'))); mp = mat('perna', next(i for n, i in im.items() if n.startswith('Spider-leg')))
corpo = bpy.data.objects['Mesh']; uvd = bpy.data.objects['Mesh.004'].data
for o in ms:
    o.data.materials.clear(); o.data.materials.append(mc if o == corpo else mp); o.data.transform(o.matrix_world); o.matrix_world.identity()
    if o != corpo:
        if not o.data.uv_layers: u = o.data.uv_layers.new(); s = uvd.uv_layers[0]; [setattr(u.data[i], 'uv', s.data[i].uv) for i in range(min(len(u.data), len(s.data)))]
        r = min((v.co for v in o.data.vertices), key=lambda c: abs(c.x)).copy(); o.data.transform(__import__('mathutils').Matrix.Translation(-r)); o.location = r
corpo.name = 'corpo'
for i, o in enumerate([o for o in ms if o != corpo]): o.name = 'perna%d' % i
sai('aranha', None)
# ── gorila: sem osso e sem textura → esqueleto e pintura nossos
abre(SRC + '/u_gorilla_male/gorilla_male.blend'); g = bpy.data.objects['Crocodile']; limpa([g]); bpy.context.view_layer.objects.active = g; g.select_set(True); bpy.ops.object.mode_set(mode='OBJECT')
for m in list(g.modifiers):
    if m.type == 'MIRROR': bpy.ops.object.modifier_apply(modifier=m.name)
    else: g.modifiers.remove(m)
import random, bmesh
random.seed(4); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.004); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.mesh.subdivide(number_cuts=1, smoothness=.35); bpy.ops.object.mode_set(mode='OBJECT'); g.data.transform(g.matrix_world); g.matrix_world.identity(); me = g.data
B = {'quadril': ((0, .55, 1.75), (0, .1, 2.1), .55), 'tronco': ((0, -.1, 2.2), (0, -1.0, 2.45), .60), 'cabeca': ((0, -1.25, 2.75), (0, -1.75, 3.0), .42)}
for k, x in (('L', 1), ('R', -1)): B['braco.' + k] = ((.62 * x, -1.0, 2.25), (.68 * x, -1.05, 1.25), .20); B['ante.' + k] = ((.68 * x, -1.05, 1.25), (.66 * x, -1.25, .10), .16); B['coxa.' + k] = ((.45 * x, .60, 1.55), (.5 * x, .45, .85), .26); B['canela.' + k] = ((.5 * x, .45, .85), (.5 * x, .75, .1), .17)
PAI = {'tronco': 'quadril', 'cabeca': 'tronco', **{a + '.' + k: b + ('.' + k if b[0] in 'bc' else '') for k in 'LR' for a, b in (('braco', 'tronco'), ('ante', 'braco'), ('coxa', 'quadril'), ('canela', 'coxa'))}}
ad = bpy.data.armatures.new('gor'); ar = bpy.data.objects.new('gor', ad); bpy.context.collection.objects.link(ar); bpy.context.view_layer.objects.active = ar; bpy.ops.object.mode_set(mode='EDIT')
for n, (a, b, _) in B.items(): e = ad.edit_bones.new(n); e.head = a; e.tail = b
for n, q in PAI.items(): ad.edit_bones[n].parent = ad.edit_bones[q]
bpy.ops.object.mode_set(mode='OBJECT')
def dist(p, a, b): a, b = V3(a), V3(b); d = b - a; t = max(0, min(1, (p - a).dot(d) / d.length_squared)); return (p - a - d * t).length
vg = {n: g.vertex_groups.new(name=n) for n in B}; [me.color_attributes.remove(q) for q in list(me.color_attributes)]; at = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
for v in me.vertices:
    p = v.co; w = []
    for n, (a, b, r) in B.items():
        if n[-2:] == '.L' and p.x < -.02 or n[-2:] == '.R' and p.x > .02: continue
        w.append((max(0, dist(p, a, b) - r) + .02, n))
    w.sort(); w = w[:2]; q = [(1 / d ** 3, n) for d, n in w]; t = sum(k for k, _ in q)
    for k, n in q: vg[n].add([v.index], k / t, 'REPLACE')
    z = p.z; costas = (z > 1.2) * max(0, min(1, (v.normal.z - .1) * 1.6)) * max(0, min(1, (p.y + 1.0) * 1.2)); c = V3((.10, .085, .08)).lerp(V3((.42, .42, .44)), costas); cara = p.y < -1.62 and z < 3.12 or p.y < -1.0 and z < .42 or (p.y < -.95 and abs(p.x) < .42 and 1.6 < z < 2.5); c = V3((.17, .125, .105)) if cara else c; c = c * (.62 + .76 * random.random()) * (.55 + .45 * min(1, z / 1.4)); at.data[v.index].color = (*[max(0, x) for x in c], 1)
me.color_attributes.active_color = at; m = mat('gorila'); nt = m.node_tree; a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; nt.links.new(a.outputs[0], next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color']); me.materials.clear(); me.materials.append(m)
mo = g.modifiers.new('a', 'ARMATURE'); mo.object = ar; g.parent = ar
frente = min((v.co for v in me.vertices if abs(v.co.x) < .3 and 2.95 < v.co.z < 3.15), key=lambda c: c.y); print('  olho', frente)
bm = bmesh.new()
for x in (.115, -.115): bmesh.ops.create_cube(bm, size=1, matrix=__import__('mathutils').Matrix.Translation((x, frente.y + .03, frente.z)) @ __import__('mathutils').Matrix.Diagonal((.085, .06, .05, 1)))
em = bpy.data.meshes.new('olho'); bm.to_mesh(em); eo = bpy.data.objects.new('olho', em); bpy.context.collection.objects.link(eo); em.materials.append(mat('brilho_olho', None, (1, .25, .05, 1))); eo.vertex_groups.new(name='cabeca').add(range(len(em.vertices)), 1, 'REPLACE'); mo = eo.modifiers.new('a', 'ARMATURE'); mo.object = ar; eo.parent = ar
while len(me.uv_layers): me.uv_layers.remove(me.uv_layers[0])
sai('gorila', [])
