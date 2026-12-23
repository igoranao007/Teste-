# render rápido (Cycles CPU): python quazin_ver.py saida.png arquivo.blend:angulo[:zoom[:altura]] ...  — uma imagem por vista, lado a lado
import bpy, sys, math, os
from mathutils import Vector
from PIL import Image
sai, vs = sys.argv[1], sys.argv[2:]; ims = []
for i, v in enumerate(vs):
    p = v.split(':'); bpy.ops.wm.open_mainfile(filepath=p[0]); a = math.radians(float(p[1])); zoom = float(p[2]) if len(p) > 2 else 2.25; h = float(p[3]) if len(p) > 3 else 1.06; ac = p[4] if len(p) > 4 else None
    sc = bpy.context.scene; arm = next((o for o in bpy.data.objects if o.type == 'ARMATURE'), None)
    if ac and arm: arm.animation_data_create(); arm.animation_data.action = bpy.data.actions[ac]; arm.animation_data.action_slot = arm.animation_data.action.slots[0]; sc.frame_set(int(p[5]) if len(p) > 5 else 1)
    for m in bpy.data.materials:                      # o Cycles não faz descarte de face: a casca de contorno só aparece pelo lado de dentro
        if m.name.startswith('contorno'):
            nt = m.node_tree; o_ = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); g = nt.nodes.new('ShaderNodeNewGeometry'); mx = nt.nodes.new('ShaderNodeMixShader'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (0, 0, 0, 1)
            nt.links.new(g.outputs['Backfacing'], mx.inputs[0]); nt.links.new(em.outputs[0], mx.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o_.inputs[0])
    for o_ in bpy.data.objects:
        if o_.name.startswith('contorno'): o_.visible_shadow = o_.visible_diffuse = o_.visible_glossy = False
    cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); cam.data.type = 'ORTHO'; cam.data.ortho_scale = zoom; d = Vector((math.sin(a), -math.cos(a), .04)); cam.location = Vector((0, 0, h)) + d * 5; cam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); sc.camera = cam
    w = bpy.data.worlds.new('w'); w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.42, .44, .48, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .9; sc.world = w
    l = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); l.data.energy = 2.2; l.rotation_euler = (math.radians(48), 0, a + math.radians(-28)); sc.collection.objects.link(l)
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 6; sc.cycles.max_bounces = 2; sc.cycles.transparent_max_bounces = 16; sc.cycles.use_denoising = False; sc.render.resolution_x, sc.render.resolution_y = 620, 800; sc.view_settings.view_transform = 'Standard'; f = f'{sai}.{i}.png'; sc.render.filepath = f; bpy.ops.render.render(write_still=True); ims.append(Image.open(f).convert('RGB'))
    os.remove(f)
o = Image.new('RGB', (620 * len(ims), 800)); [o.paste(m, (620 * i, 0)) for i, m in enumerate(ims)]; o.save(sai)
