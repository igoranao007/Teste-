"""TERRA 6161: objetos "de foto" (Cycles, fundo transparente) pra colar em cima da cena: celular solar, coxinha, controle, mochila, pirulito, boneco do sinal.
uso: bpy-python -I tools/blender/terra6161_objetos.py [nomes]  → material/producao/cenario/terra6161/foto/<nome>.png"""
import bpy, sys, math
from mathutils import Vector
O = '/home/user/Teste-/material/producao/cenario/terra6161/foto/'; T = '/home/user/Teste-/material/producao/cenario/terra6161/tex/'
def m(n, c, r=.4, me=0, sss=0, em=0):
    k = bpy.data.materials.new(n); k.use_nodes = True; b = k.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = me
    if em: b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = em
    return k
def obj(o, mt, bev=0, seg=5, sub=0, liso=True):
    o.data.materials.append(mt)
    if bev: x = o.modifiers.new('b', 'BEVEL'); x.width = bev; x.segments = seg; x.limit_method = 'ANGLE'
    if sub: x = o.modifiers.new('s', 'SUBSURF'); x.levels = x.render_levels = sub
    if liso:
        for p in o.data.polygons: p.use_smooth = True
    return o
def forma(pts, y0, y1, mt, bev=0, seg=5):   # contorno (x,z) extrudado em y (frente = y menor)
    n = len(pts); me = bpy.data.meshes.new('f'); me.from_pydata([(x, y0, z) for x, z in pts] + [(x, y1, z) for x, z in pts], [], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]); me.validate(); o = bpy.data.objects.new('f', me); bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(); bpy.ops.object.mode_set(mode='OBJECT'); o.select_set(False)
    return obj(o, mt, bev, seg)
def sup(a, b, n, e=2.6, cx=0, cz=0): return [(cx + a * math.copysign(abs(math.cos(t)) ** (2 / e), math.cos(t)), cz + b * math.copysign(abs(math.sin(t)) ** (2 / e), math.sin(t))) for t in (2 * math.pi * i / n for i in range(n))]
def cx(l, p, mt, bev=.02, rot=(0, 0, 0)): bpy.ops.mesh.primitive_cube_add(size=1, location=p, rotation=rot); o = bpy.context.object; o.scale = l; bpy.ops.object.transform_apply(location=False, rotation=False); return obj(o, mt, bev, 4)
def txt(s, x, z, h, mt, y): c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = h; c.align_x = c.align_y = 'CENTER'; c.materials.append(mt); o = bpy.data.objects.new('t', c); o.location = (x, y, z); o.rotation_euler = (math.pi / 2, 0, 0); bpy.context.collection.objects.link(o); return o
def celular():
    az, br, cz, sol, gr, esc = m('azul', (.02, .23, .42), .22, .55), m('branco', (.80, .86, .90), .16, .35), m('tela', (1, 1, 1), .6, em=1.0), m('sol', (.012, .014, .05), .08, .3), m('grade', (.5, .5, .55), .3, .8), m('escuro', (.01, .06, .10), .4)
    P = []                              # corpo: barrigudo em cima, afina na cintura
    for i in range(72): t = 2 * math.pi * i / 72; x, z = sup(1, 1, 72, 3.4)[i]; w = .92 + .10 * math.sin((z + .25) * 1.9) - .07 * max(0, -z); P.append((x * w, z * 1.72))
    forma(P, -.10, .34, az, .20, 9)
    forma(sup(.80, .74, 64, 2.7, 0, .52), -.20, -.02, br, .07, 6); forma(sup(.70, .64, 64, 2.9, 0, .52), -.225, -.1, az, .03, 4); forma(sup(.60, .37, 48, 7, 0, .45), -.245, -.1, m('moldura', (.6, .7, .76), .2, .5), .02, 3); forma(sup(.565, .335, 48, 8, 0, .45), -.255, -.1, cz, 0)
    forma(sup(.42, .115, 48, 6, 0, 1.40), -.17, -.02, m('m2', (.55, .6, .65), .25, .8), .03, 4); forma(sup(.385, .085, 48, 7, 0, 1.40), -.18, -.05, sol, .0)      # plaquinha solar em cima da tela
    for i in range(1, 6): cx((.008, .01, .165), (-.385 + i * .128, -.183, 1.40), gr, 0)
    cx((.76, .01, .007), (0, -.183, 1.40), gr, 0)
    for i in range(5): cx((.035, .02, .012), ((i - 2) * .075, -.227, .975 + .012 * (2 - abs(i - 2))), esc, .004)
    txt('SOLARIS', 0, .885, .105, br, -.232)
    for s in (-1, 1): forma(sup(.19, .085, 32, 3, s * .60, -.36 + 0), -.17, 0, br, .03, 4)
    forma(sup(.24, .075, 32, 2.4, 0, -.33), -.19, 0, br, .03, 4)
    for j in range(4):
        for i in (-1, 0, 1): forma(sup(.215, .075, 32, 3, i * (.51 - .015 * j), -.60 - j * .235 - .045 * abs(i) * -1), -.165, 0, br, .035, 4)
    tx = m('letra', (.05, .12, .2), .5)
    for k, c in enumerate('123456789*0#'): i, j = k % 3 - 1, k // 3; txt(c, i * (.51 - .015 * j), -.60 - j * .235 + .045 * abs(i), .105, tx, -.202 - .0)
    txt('(', -.60, -.36, .12, m('verde', (.02, .45, .1), .5), -.205).rotation_euler = (math.pi / 2, .9, 0); txt('(', .60, -.36, .12, m('verm', (.6, .03, .03), .5), -.205).rotation_euler = (math.pi / 2, 2.3, 0)
    return 4.0, (0, 0, 0), (560, 760)
def ruido(o, forca, esc): t = bpy.data.textures.new('r', 'CLOUDS'); t.noise_scale = esc; d = o.modifiers.new('d', 'DISPLACE'); d.texture = t; d.strength = forca; d.mid_level = .5
def coxinha():
    b = m('casca', (.55, .20, .03), .75); n = b.node_tree; x = n.nodes.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = 14; x.inputs['Detail'].default_value = 8; r = n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[0].color = (.22, .055, .006, 1); r.color_ramp.elements[1].position = .7; r.color_ramp.elements[1].color = (.85, .42, .08, 1); n.links.new(x.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], n.nodes['Principled BSDF'].inputs['Base Color'])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=96); o = bpy.context.object
    for v in o.data.vertices: h = max(0, v.co.z); v.co.x *= (1 - .55 * h ** 1.4); v.co.y *= (1 - .55 * h ** 1.4); v.co.z = v.co.z * (1.75 if v.co.z > 0 else .82)
    obj(o, b); ruido(o, .10, .06); ruido(o, .08, .3); o.rotation_euler = (.12, .16, 0); return 3.4, (0, 0, .42), (300, 300)
def controle():
    cx((.9, .3, 3.2), (0, 0, 0), m('p', (.03, .03, .035), .45), .12); c = [m('b', (.35, .35, .38), .5), m('v', (.7, .03, .03), .4), m('z', (.05, .2, .6), .4)]
    for j in range(8):
        for i in (-1, 0, 1): cx((.17, .1, .13), (i * .26, -.16, 1.0 - j * .28), c[1] if j == 0 and i == -1 else c[2] if j == 7 else c[0], .03)
    for o in list(bpy.context.scene.objects): 
        if o.type == 'MESH': o.location = Vector(o.location) 
    return 3.9, (0, 0, 0), (300, 300), .5
def mochila():
    la, ma, me = m('lona', (.72, .16, .03), .9), m('couro', (.22, .06, .02), .6), m('fiv', (.8, .7, .4), .25, 1)
    for k in (la,): n = k.node_tree; x = n.nodes.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = 5; x.inputs['Detail'].default_value = 9; b = n.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .5; n.links.new(x.outputs[0], b.inputs['Height']); n.links.new(b.outputs[0], n.nodes['Principled BSDF'].inputs['Normal'])
    ruido(cx((1.7, .9, 1.9), (0, 0, 0), la, .28), .06, .5); ruido(cx((1.15, .5, .85), (0, -.6, -.42), la, .16), .05, .4); cx((1.2, .54, .3), (0, -.62, .02), ma, .1)
    for s in (-1, 1): ruido(cx((.42, .7, 1.0), (s * 1.0, -.05, -.35), la, .14), .05, .4); cx((.44, .72, .2), (s * 1.0, -.05, .1), ma, .07); cx((.14, .06, 1.35), (s * .42, -.52, .55), ma, .02); cx((.2, .08, .16), (s * .42, -.57, .35), me, .03); cx((.12, .05, .5), (s * .3, -.89, -.1), ma, .02)
    ruido(cx((1.75, 1.05, .55), (0, -.03, 1.0), ma, .2), .06, .5); bpy.ops.mesh.primitive_torus_add(location=(0, 0, 1.35), rotation=(math.pi / 2, 0, 0), major_radius=.25, minor_radius=.05); obj(bpy.context.object, ma); return 3.5, (0, 0, .2), (300, 300), .45
def pirulito():
    k = m('bala', (1, 1, 1), .15); n = k.node_tree; g = n.nodes.new('ShaderNodeTexCoord'); w = n.nodes.new('ShaderNodeTexWave'); w.wave_type = 'RINGS'; w.rings_direction = 'Y'; w.inputs['Scale'].default_value = 1.1; w.inputs['Distortion'].default_value = 2.5; r = n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'
    e = r.color_ramp.elements; e[0].color = (.9, .05, .1, 1); e[1].position = .3; e[1].color = (.95, .9, .2, 1); 
    for p, c in ((.55, (.05, .5, .9, 1)), (.8, (.95, .95, .95, 1))): e.new(p).color = c
    n.links.new(g.outputs['Object'], w.inputs[0]); n.links.new(w.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], n.nodes['Principled BSDF'].inputs['Base Color'])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, location=(0, 0, .9)); o = bpy.context.object; o.scale = (.8, .3, .8); obj(o, k); bpy.ops.mesh.primitive_cylinder_add(radius=.05, depth=2.2, location=(0, 0, -.9)); obj(bpy.context.object, m('pau', (.9, .9, .85), .7)); return 4.0, (0, 0, -.1), (200, 300)
def coracao():
    k = m('carne', (.62, .015, .05), .18); n = k.node_tree; x = n.nodes.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = 3.2; x.inputs['Detail'].default_value = 7; x.inputs['Distortion'].default_value = 1.6; r = n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .38; r.color_ramp.elements[0].color = (.16, .0, .02, 1); r.color_ramp.elements[1].position = .62; r.color_ramp.elements[1].color = (.85, .05, .12, 1); n.links.new(x.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], n.nodes['Principled BSDF'].inputs['Base Color'])
    b = bpy.data.metaballs.new('mb'); b.resolution = b.render_resolution = .06; o = bpy.data.objects.new('mb', b); bpy.context.collection.objects.link(o); b.materials.append(k)
    for p, r in (((0, 0, 0), 1.25), ((.25, 0, -.55), 1.0), ((.42, 0, -1.0), .72), ((-.5, .05, .15), 1.0), ((.5, 0, .2), 1.0), ((-.62, 0, .72), .7), ((.62, 0, .75), .62)): e = b.elements.new(); e.co = p; e.radius = r
    def tubo(pts, r, mt):
        c = bpy.data.curves.new('t', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 6; s = c.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1)
        for q, p in zip(s.bezier_points, pts): q.co = p; q.handle_left_type = q.handle_right_type = 'AUTO'
        c.materials.append(mt); u = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(u)
    tubo([(-.05, -.1, .5), (-.1, -.1, 1.25), (.35, .05, 1.6), (.8, .1, 1.2)], .23, k); tubo([(-.1, 0, 1.4), (-.2, 0, 1.95)], .11, k); tubo([(.2, 0, 1.5), (.25, 0, 2.0)], .10, k); tubo([(.5, 0, 1.45), (.65, 0, 1.9)], .09, k); tubo([(-.6, 0, .6), (-.7, 0, 1.6)], .17, m('veia', (.25, .02, .16), .2)); tubo([(.2, -.45, .7), (.5, -.3, 1.0), (1.05, 0, 1.0)], .17, m('veia2', (.55, .03, .16), .2))
    az = m('az', (.35, .0, .03), .2); tubo([(-.1, -.62, .5), (.1, -.72, .0), (.3, -.62, -.6), (.45, -.4, -1.1)], .035, az); tubo([(.1, -.72, 0), (.5, -.55, -.25), (.8, -.3, -.4)], .025, az); return 4.2, (0, 0, .3), (300, 360)
F = dict(coracao=coracao, celular=celular, coxinha=coxinha, controle=controle, mochila=mochila, pirulito=pirulito)
for nome in sys.argv[1:] or F:
    bpy.ops.wm.read_factory_settings(use_empty=True); r = F[nome](); H, c, (W, A) = r[:3]; gira = r[3] if len(r) > 3 else 0; sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.75, .85, 1, 1); bg.inputs[1].default_value = .55
    for p, e, s, cor in (((-3, -4, 5), 420, 2.5, (1, 1, 1)), ((4, -3, 1), 120, 3, (.8, .9, 1)), ((0, 3, 4), 200, 3, (1, .95, .9))):
        d = bpy.data.lights.new('l', 'AREA'); d.energy = e; d.size = s; d.color = cor; o = bpy.data.objects.new('l', d); o.location = p; o.rotation_euler = (-Vector(p)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o)
    cd = bpy.data.cameras.new('c'); cd.type = 'ORTHO'; cd.ortho_scale = H * max(1, W / A); co = bpy.data.objects.new('c', cd); D = 12; co.location = (c[0] - D * math.sin(gira), c[1] - D * math.cos(gira), c[2] + D * .2 * bool(gira)); co.rotation_euler = (Vector(c) - co.location).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(co); sc.camera = co
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 64; sc.cycles.use_denoising = False; sc.render.film_transparent = True; sc.render.resolution_x, sc.render.resolution_y = W, A; sc.render.resolution_percentage = 100; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.filepath = O + nome + '.png'; bpy.ops.render.render(write_still=True); print(nome, 'ok', flush=True)
