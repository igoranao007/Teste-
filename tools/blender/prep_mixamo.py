"""Importa um FBX com esqueleto Mixamo ("mixamorig:Hips"...) e tira o prefixo dos ossos (e dos grupos de vértices), pra que
tools/blender/animar_bvh.py reconheça os nomes. Uso: blender -b --python prep_mixamo.py -- entrada.fbx saida.blend"""
import bpy, sys
a = sys.argv[sys.argv.index('--') + 1:]; ENT, OUT = a[0], a[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
import os
# ESCALA (V5, soldados yugg0): alguns FBX vêm 2–3× maiores que gente de verdade; a escala entra NA IMPORTAÇÃO (o retarget e a
# velocidade medida já saem em metros)
bpy.ops.import_scene.fbx(filepath=ENT, automatic_bone_orientation=False, global_scale=float(os.environ.get('ESCALA', '1')))
# TEXDIR: o FBX aponta pra texturas num caminho do PC do autor (C:/Users/...): religa pelo nome do arquivo e embute
if os.environ.get('TEXDIR'):
    for im in bpy.data.images:
        alt = os.path.join(os.environ['TEXDIR'], os.path.basename(im.filepath.replace('\\', '/')))
        if os.path.exists(alt): im.filepath = alt; im.reload(); im.pack()
for o in bpy.data.objects:
    if o.type == 'ARMATURE':
        for b in o.data.bones: b.name = b.name.split(':')[-1]
    if o.type == 'MESH':
        for vg in o.vertex_groups: vg.name = vg.name.split(':')[-1]
for ac in list(bpy.data.actions): bpy.data.actions.remove(ac)
# textura: o pacote Elbolilloduro traz o PNG com o MESMO nome do FBX numa pasta Textures/ (o FBX não aponta pra ele)
import os
TEX = os.environ.get('TEXTURA', '')
if TEX and os.path.exists(TEX):
    img = bpy.data.images.load(TEX); img.pack()
    for o in bpy.data.objects:
        if o.type != 'MESH': continue
        m = bpy.data.materials.new('pele_roupa'); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes.get('Principled BSDF')
        ti = nt.nodes.new('ShaderNodeTexImage'); ti.image = img; ti.interpolation = 'Closest'; nt.links.new(ti.outputs['Color'], bs.inputs['Base Color'])
        o.data.materials.clear(); o.data.materials.append(m)
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print('PREP ok', [o.name for o in bpy.data.objects])
