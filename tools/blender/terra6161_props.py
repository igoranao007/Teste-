"""TERRA 6161: objetos do Poly Haven (CC0, escaneados de verdade) → cara de PS1: uma malha, poucos triângulos, textura de 128.
uso: bpy-python -I tools/blender/terra6161_props.py <pasta bruta> <saida> id:tris[:lado da textura] …"""
import bpy, sys, os, glob, math
A = sys.argv[1:]; BR, OUT = A[0], A[1]
for it in A[2:]:
    p = it.split(':'); i, n, lado = p[0], int(p[1]), int(p[2]) if len(p) > 2 else 128
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=glob.glob(f'{BR}/{i}/*.gltf')[0])
    M = [o for o in bpy.data.objects if o.type == 'MESH']; bpy.ops.object.select_all(action='DESELECT')
    for o in M: o.select_set(True)
    bpy.context.view_layer.objects.active = M[0]; bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
    if len(M) > 1: bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); o.data.calc_loop_triangles(); t = len(o.data.loop_triangles)
    if t > n: m = o.modifiers.new('d', 'DECIMATE'); m.ratio = n / t; bpy.ops.object.modifier_apply(modifier='d')
    for a in list(o.data.color_attributes): o.data.color_attributes.remove(a)
    for mt in o.data.materials:
        nt = mt.node_tree; b = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED'); L = b.inputs['Base Color'].links; im = None
        if L:
            q = [L[0].from_node]
            while q:
                x = q.pop(0)
                if x.type == 'TEX_IMAGE': im = x.image; break
                q += [l.from_node for s in x.inputs for l in s.links]
        for x in list(nt.nodes):
            if x != b and x.type != 'OUTPUT_MATERIAL': nt.nodes.remove(x)
        if im: im.scale(lado, lado); im.pack(); x = nt.nodes.new('ShaderNodeTexImage'); x.image = im; nt.links.new(x.outputs[0], b.inputs['Base Color'])
        b.inputs['Metallic'].default_value = 0; mt.name = f'{i}_{mt.name}'[:40]
    o.name = i; o.data.calc_loop_triangles(); d = o.dimensions
    bpy.ops.export_scene.gltf(filepath=f'{OUT}/{i}.glb', export_format='GLB', export_image_format='JPEG', export_jpeg_quality=85, export_animations=False)
    print('OK', i, len(o.data.loop_triangles), 'tris', [round(v, 2) for v in d], os.path.getsize(f'{OUT}/{i}.glb') // 1024, 'KB', flush=True)
