"""Recorta um pedaço de um GLB (mantém só os vértices dentro de uma caixa) e recentra na base — ex.: a 'service_pistol' do Poly Haven
vem com 2 pistolas (uma desmontada) e 2 pentes numa malha só. uso:
  CAIXA="xmin,xmax,ymin,ymax,zmin,zmax" (coords do Blender, Z pra cima) blender -b --python tools/blender/recortar_prop.py -- entrada.glb saida.glb"""
import bpy, bmesh, sys, os
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; ENT, OUT = a
x0, x1, y0, y1, z0, z1 = map(float, os.environ['CAIXA'].split(','))
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=ENT)
for o in [o for o in bpy.context.scene.objects if o.type == 'MESH']:
    bm = bmesh.new(); bm.from_mesh(o.data); mw = o.matrix_world
    fora = [v for v in bm.verts if not (x0 <= (mw @ v.co).x <= x1 and y0 <= (mw @ v.co).y <= y1 and z0 <= (mw @ v.co).z <= z1)]
    bmesh.ops.delete(bm, geom=fora, context='VERTS'); bm.to_mesh(o.data); bm.free()
    vs = [mw @ v.co for v in o.data.vertices]; mn = Vector((min(v.x for v in vs), min(v.y for v in vs), min(v.z for v in vs))); mx = Vector((max(v.x for v in vs), max(v.y for v in vs), max(v.z for v in vs)))
    print('RECORTE', o.name, len(o.data.vertices), 'verts', [round(c, 3) for c in mn], [round(c, 3) for c in mx])
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB')
