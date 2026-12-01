# PHANTOM v5 (01/12, diretor: "os dedos estão deformados"): os pesos do v4 (por região, rampa curta na junta) RASGAVAM a luva quando os
# dedos dobravam (teste no Blender: entrega/ep1/auditoria71v6/). Aqui os pesos da mão são refeitos por DIFUSÃO DE CALOR (Bone Heat,
# o "With Automatic Weights" do Blender: a influência de cada osso se espalha pela malha conectada, sem degraus):
#   1) uma CÓPIA da malha, sem grupos, é ligada à armadura com ARMATURE_AUTO, só com os ossos da mão deformando (os outros desligados);
#   2) em cada vértice que já era da mão, o peso total da mão (W0 = mão + dedos + polegar do v4) é redistribuído pela proporção do calor
#      entre hand / dedos.01 / dedos.02 / polegar.01 / polegar.02 — a mistura com o antebraço continua igual;
#   (o calor do POLEGAR só vale nos vértices do polegar e o dos DEDOS só nos dedos — sem isso o polegar 'roubava' o indicador)
#   3) a cópia é apagada. Geometria e as 129 ações não mudam.
# Pesquisa: Blender Manual — Skinning > "With Automatic Weights" (Bone Heat); API: bpy.ops.object.parent_set(type='ARMATURE_AUTO').
# uso: blender -b <phantom_classica_anim_v4.blend> -P tools/blender/phantom_dedos_pesos.py -- <saida_v5.blend>
import bpy, sys
OUT = sys.argv[sys.argv.index('--') + 1]
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); me = bpy.data.objects['phantom']
MAO = lambda s: ['hand.' + s, 'dedos.01.' + s, 'dedos.02.' + s, 'polegar.01.' + s, 'polegar.02.' + s]
todos = MAO('L') + MAO('R')
if arm.animation_data: arm.animation_data.action = None
arm.data.pose_position = 'REST'
deform0 = {b.name: b.use_deform for b in arm.data.bones}
for b in arm.data.bones: b.use_deform = b.name in todos
cp = me.copy(); cp.data = me.data.copy(); cp.name = 'calor_tmp'; bpy.context.scene.collection.objects.link(cp)
cp.vertex_groups.clear(); cp.modifiers.clear(); cp.parent = None; cp.matrix_world = me.matrix_world.copy()
bpy.ops.object.select_all(action='DESELECT'); cp.select_set(True); arm.select_set(True); bpy.context.view_layer.objects.active = arm
bpy.ops.object.parent_set(type='ARMATURE_AUTO')
for b in arm.data.bones: b.use_deform = deform0[b.name]
gi = {g.name: g.index for g in me.vertex_groups}; gc = {g.index: g.name for g in cp.vertex_groups}
n = {'L': 0, 'R': 0}; vazios = 0
for v, vc in zip(me.data.vertices, cp.data.vertices):
    for s in ('L', 'R'):
        W0 = sum(g.weight for g in v.groups if g.group in [gi[x] for x in MAO(s) if x in gi])
        if W0 <= 1e-4: continue
        eh_pol = any(g.group in (gi.get('polegar.01.' + s), gi.get('polegar.02.' + s)) and g.weight > 1e-3 for g in v.groups)   # a região do polegar (medida no v4)
        perm = ['hand.' + s] + (['polegar.01.' + s, 'polegar.02.' + s] if eh_pol else ['dedos.01.' + s, 'dedos.02.' + s])   # o calor do polegar não invade o indicador
        calor = {gc[g.group]: g.weight for g in vc.groups if gc.get(g.group) in perm}
        tot = sum(calor.values())
        if tot <= 1e-6: vazios += 1; continue                                  # sem calor (vértice isolado): fica como estava
        for x in MAO(s):
            w = W0 * calor.get(x, 0) / tot
            if w > 1e-4: me.vertex_groups[x].add([v.index], w, 'REPLACE')
            else: me.vertex_groups[x].remove([v.index])
        n[s] += 1
bpy.data.objects.remove(cp, do_unlink=True)
arm.data.pose_position = 'POSE'
print('PESOS_CALOR', n, 'sem calor:', vazios)
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('SALVO', OUT)
