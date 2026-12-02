"""Igreja de pedra (OGA "Medieval Church", Daniel74/hreikin, CC0): o .blend antigo aponta as texturas pra uma pasta que não veio
(//../../Texture). Religa cada material à imagem da pasta EXPORT (que veio no zip) e exporta GLB com as texturas embutidas.
uso: blender -b --disable-autoexec <Church1Upload.blend> --python tools/blender/igreja_texturas.py -- <pasta EXPORT> <saida.glb>"""
import bpy, sys, os
exp, out = sys.argv[sys.argv.index('--') + 1:][:2]
ARQ = {'Black': 'Black.jpg', 'ChurchDoor1': 'ChurchDoor1.jpg', 'DoorType1_2': 'DoorType1_2.jpg', 'GreyBrick2': 'GreyBricks2.jpg', 'LogEdgeWeathered': 'TreeLogEdgeWeathered.jpg',
       'Marble': 'marble.jpg', 'Metal': 'Metal.jpg', 'RoofTiles3': 'RoofTiles3.jpg', 'RustedMetal': 'Rusted Metal.jpg', 'Stone': 'Stone.jpg', 'Wood': 'Wood.jpg', 'WroughtIron': 'WroughtIron.jpg'}
for m in bpy.data.materials:
    if m.name not in ARQ: continue
    nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial'); b = nt.nodes.new('ShaderNodeBsdfPrincipled'); t = nt.nodes.new('ShaderNodeTexImage')
    t.image = bpy.data.images.load(os.path.join(exp, ARQ[m.name]), check_existing=True)
    nt.links.new(t.outputs['Color'], b.inputs['Base Color']); nt.links.new(b.outputs['BSDF'], o.inputs['Surface'])
    b.inputs['Roughness'].default_value = 1.0
    print('ok', m.name, ARQ[m.name])
for ob in bpy.data.objects:
    if ob.type == 'MESH' and len(ob.data.uv_layers) > 1: print('UVs', ob.name, [u.name for u in ob.data.uv_layers], ob.data.uv_layers.active.name)
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', export_image_format='JPEG', export_apply=True)
print('GLB', out)
