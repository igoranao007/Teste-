# ZANGÃO v3 (30/11, diretor: "refaz o esqueleto do Zangão"): o rig dele só tinha hand + f_middle.01 (mão de luva sem dedos) — não dava pra
# segurar lata/colher direito. Aqui o ESQUELETO das mãos é refeito no padrão dos outros (Rigify/Jashi): palm, f_index/f_middle/f_ring/
# f_pinky .01–.03 e thumb .01–.03 nas DUAS mãos, dentro do volume da luva; a LUVA passa a seguir os dedos (pesos por proximidade só nos
# vértices da luva, a geometria não muda). As 49 ações ficam intactas (os ossos novos não têm chave = seguem a mão).
# uso: blender -b material/producao/personagens/zangao/zangao_militar_anim_v2.blend -P tools/blender/zangao_dedos.py -- <saida_v3.blend> <saida_v3.glb>
import bpy, sys, mathutils
a = sys.argv[sys.argv.index('--') + 1:]
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); luva = bpy.data.objects.get('luvas')
V = mathutils.Vector
bpy.context.view_layer.objects.active = arm; arm.select_set(True)
bpy.ops.object.mode_set(mode='EDIT'); eb = arm.data.edit_bones; M = arm.matrix_world; Mi = M.inverted()
novos = {}
for s, sx in (('L', 1), ('R', -1)):
    h = eb['hand.' + s]; mid = eb['f_middle.01.' + s]
    ph, pt = M @ h.head, M @ h.tail; L = (pt - ph).length; dirx = (pt - ph).normalized()
    up = V((0, 0, 1)); frente = V((0, -1, 0))                                  # T-pose: dedos ao longo de ±x, palma pra baixo, frente = −y
    def osso(nome, cab, cauda, pai, roll_ref=None):
        b = eb.get(nome) or eb.new(nome); b.head = Mi @ cab; b.tail = Mi @ cauda; b.parent = pai; b.use_connect = False; b.roll = h.roll; novos[nome] = b; return b
    base = ph + dirx * (L * .55)                                                # junta dos dedos ~55% do osso da mão
    seg = L * .3
    for nome, off in (('f_index', -.055), ('f_middle', -.018), ('f_ring', .018), ('f_pinky', .052)):
        p0 = base + V((0, off, 0)) + (V((0, 0, .0)) if nome != 'f_pinky' else V((0, 0, -.006)))
        pai = h
        for k in (1, 2, 3):
            p1 = p0 + dirx * seg * (1 if k == 1 else .8 if k == 2 else .6)
            n = f'{nome}.0{k}.{s}'
            if nome == 'f_middle' and k == 1: b = mid; b.head = Mi @ p0; b.tail = Mi @ p1; b.parent = h; novos[n] = b
            else: b = osso(n, p0, p1, pai)
            pai = b; p0 = p1
    p0 = ph + dirx * (L * .3) + V((0, -.07, -.015)); pai = h                      # polegar: na frente, embaixo
    for k in (1, 2, 3):
        p1 = p0 + (dirx * .6 + frente * .5).normalized() * seg * (.9 if k == 1 else .7)
        b = osso(f'thumb.0{k}.{s}', p0, p1, pai); pai = b; p0 = p1
    pm = osso('palm.01.' + s, ph + dirx * L * .1, ph + dirx * L * .5, h)
bpy.ops.object.mode_set(mode='OBJECT')
# pesos da LUVA: cada vértice da luva vai pro osso mais próximo entre a mão e os dedos (mistura suave com a mão perto do pulso)
if luva:
    for nome in [n for n in novos] : luva.vertex_groups.get(nome) or luva.vertex_groups.new(name=nome)
    for s in ('L', 'R'):
        gH = luva.vertex_groups.get('hand.' + s); dedos = [n for n in novos if n.endswith('.' + s) and not n.startswith('palm')]
        ossos = {n: (M @ arm.data.bones[n].head_local, M @ arm.data.bones[n].tail_local) for n in dedos}
        ph = M @ arm.data.bones['hand.' + s].head_local; pt = M @ arm.data.bones['hand.' + s].tail_local
        for v in luva.data.vertices:
            w = next((g.weight for g in v.groups if g.group == gH.index), 0)
            if w < .3: continue
            p = luva.matrix_world @ v.co; u = (p - ph).dot((pt - ph).normalized()) / (pt - ph).length
            if u < .5: continue                                                     # perto do pulso fica na mão
            def dist(n): a0, a1 = ossos[n]; d = a1 - a0; k = max(0, min(1, (p - a0).dot(d) / d.length_squared)); return (a0 + d * k - p).length
            n = min(ossos, key=dist); f = min(1, (u - .5) / .3)
            luva.vertex_groups[n].add([v.index], w * f, 'REPLACE'); gH.add([v.index], w * (1 - f), 'REPLACE')
bpy.ops.wm.save_as_mainfile(filepath=a[0])
for o in bpy.data.objects: o.select_set(o.type in ('MESH', 'ARMATURE'))
bpy.ops.export_scene.gltf(filepath=a[1], export_format='GLB', export_animations=True, export_animation_mode='ACTIONS', export_vertex_color='ACTIVE', export_image_format='AUTO')
print('ZANGAO DEDOS OK', len(novos), 'ossos', a[1])
