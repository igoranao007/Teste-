# KATANA AMARELA (cena 68): parte da "Low Poly Katana" de archiso64 (itch.io, Free License for Derivative Projects — crédito em CREDITOS.md).
# Modificações: pose desembainhada aplicada, BAINHA removida, LÂMINA amarela (aço amarelo) e fio claro; empunhadura escurecida. Exporta GLB.
# uso: blender -b -P tools/blender/katana_amarela.py -- <entrada.glb> <saida.glb>
import bpy, sys, bmesh
a = sys.argv[sys.argv.index('--') + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=a[0])
arm = next((o for o in bpy.data.objects if o.type == 'ARMATURE'), None); me = next(o for o in bpy.data.objects if o.type == 'MESH')
print('grupos:', [g.name for g in me.vertex_groups])
if arm and arm.animation_data:
    act = bpy.data.actions.get('Unsheathed') or next((x for x in bpy.data.actions if 'Unsheath' in x.name), None)
    if act: arm.animation_data.action = act; bpy.context.scene.frame_set(int(act.frame_range[0]))
# aplica o modificador de armadura (congela a pose) e tira a armadura
bpy.context.view_layer.objects.active = me
for m in list(me.modifiers):
    if m.type == 'ARMATURE': bpy.ops.object.modifier_apply(modifier=m.name)
if arm: bpy.data.objects.remove(arm, do_unlink=True)
for o in list(bpy.data.objects):
    if o.type != 'MESH': bpy.data.objects.remove(o, do_unlink=True)
me.parent = None
# remove a bainha (vértices do grupo 'sheath')
gi = next((g.index for g in me.vertex_groups if 'sheath' in g.name.lower()), None)
bm = bmesh.new(); bm.from_mesh(me.data); dl = bm.verts.layers.deform.verify()
if gi is not None:
    rm = [v for v in bm.verts if gi in v[dl] and v[dl][gi] > .5]; print('bainha: vértices', len(rm)); bmesh.ops.delete(bm, geom=rm, context='VERTS')
bm.to_mesh(me.data); bm.free()
# materiais: lâmina amarela (faces acima da guarda) · empunhadura escura
import mathutils
me.data.update(); zs = [ (me.matrix_world @ v.co) for v in me.data.vertices ]
eixo = max(range(3), key=lambda i: max(p[i] for p in zs) - min(p[i] for p in zs)); lo = min(p[eixo] for p in zs); hi = max(p[eixo] for p in zs)
print('eixo', eixo, lo, hi)
def mat(nome, cor, em=0.0):
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Metallic'].default_value = .6; b.inputs['Roughness'].default_value = .35; return m
LAM, CABO = mat('lamina_amarela', (1.0, .78, .05)), mat('empunhadura', (.06, .05, .04))
me.data.materials.clear(); me.data.materials.append(LAM); me.data.materials.append(CABO)
corte = .175                                                                          # medido: cabo 0–0,16 m, tsuba 0,16–0,18 m, lâmina 0,18–1,20 m
for f in me.data.polygons:
    c = me.matrix_world @ f.center; f.material_index = 1 if c[eixo] < corte else 0
# origem na TSUBA (a guarda): na cena a guarda encosta do lado de FORA da porta e só a lâmina atravessa
for v in me.data.vertices: v.co = me.matrix_world.inverted() @ ((me.matrix_world @ v.co) - mathutils.Vector((0, 0, .17)))
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=a[1], export_format='GLB', export_animations=False, export_skins=False)
print('ok', a[1])
