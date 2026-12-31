"""TERRA 6161: a criatura de dentro da boneca. Caveira de lobo pré-histórico (Canis dirus, escaneamento do Smithsonian) endireitada e espelhada;
mandíbula e dentes de outro canídeo (Mesocyon), também escaneado. Sai uma sequência de imagens: cav_N (boca de 0 a 1) e mord_N (a boca chegando) e dentro_N (a câmera dentro da boca vendo os dentes fecharem).
uso: python -I tools/blender/terra6161_criatura.py <lobo.glb> <plano.npy> <pasta> <cav|mord|dentro|teste|peca> [i,i,…] [px]"""
import bpy, bmesh, sys, math, numpy as np
from mathutils import Vector, Matrix, Euler, noise
a = sys.argv[1:]; glb, pl, D, modo = a[:4]; quais = a[4] if len(a) > 4 else ''; PX = int(a[5]) if len(a) > 5 else 560
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=glb); o = [x for x in bpy.data.objects if x.type == 'MESH'][0]; sc = bpy.context.scene
A, B, d = np.load(pl); n = Vector((math.cos(A) * math.cos(B), math.sin(A) * math.cos(B), math.sin(B))); f = Vector((-math.sin(A), math.cos(A), 0)); f = (f if f.x > 0 else -f); f = (f - n * f.dot(n)).normalized(); u = f.cross(n); 
if u.z < 0: n2, u = -n, -u
else: n2 = n
s = 1 if n2 == n else -1; M = Matrix((n2, -f, u)).to_4x4()          # x = lado, -y = focinho, z = cima
me = o.data; me.transform(o.matrix_world); o.matrix_world = Matrix(); me.transform(M); me.transform(Matrix.Translation((-d * s, 0, 0)))
co = np.array([v.co for v in me.vertices]); mn, mx = co.min(0), co.max(0); cy, cz = (mn[1] + mx[1]) / 2, mn[2]; K = 10 / (mx[1] - mn[1]); me.transform(Matrix.Scale(K, 4) @ Matrix.Translation((0, -cy, -cz)))   # 10 de comprimento, y de -5 (focinho) a 5
bm = bmesh.new(); bm.from_mesh(me); bom = 1 * s     # lado com o osso da bochecha inteiro
bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(-bom, 0, 0), clear_outer=True); bm.to_mesh(me); bm.free()
q = o.copy(); q.data = me.copy(); sc.collection.objects.link(q); q.data.transform(Matrix.Scale(-1, 4, (1, 0, 0))); q.data.flip_normals()
co = np.array([v.co for v in me.vertices]); print('caveira', co.min(0).round(2), co.max(0).round(2))
def mat(nome, cor, rough=.7, emit=None):
    m = bpy.data.materials.new(nome); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*cor, 1); p.inputs['Roughness'].default_value = rough
    if emit: p.inputs['Emission Color'].default_value = (*emit[0], 1); p.inputs['Emission Strength'].default_value = emit[1]
    return m
def osso(m, claro=(.70, .66, .50), escuro=(.022, .010, .008), img=None):   # osso claro por cima, sujeira preta nas frestas
    t = m.node_tree; N, l = t.nodes, t.links; p = N['Principled BSDF']; ao = N.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = .55; ao.samples = 6; nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 8
    r = N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .40; r.color_ramp.elements[0].color = (*escuro, 1); r.color_ramp.elements[1].position = 1.0; r.color_ramp.elements[1].color = (*claro, 1); e = r.color_ramp.elements.new(.70); e.color = (claro[0] * .42, claro[1] * .34, claro[2] * .27, 1)
    x = N.new('ShaderNodeMath'); x.operation = 'MULTIPLY_ADD'; l.new(ao.outputs['AO'], x.inputs[0]); x.inputs[1].default_value = 1.0; y = N.new('ShaderNodeMath'); y.operation = 'MULTIPLY_ADD'; l.new(nz.outputs[0], y.inputs[0]); y.inputs[1].default_value = .9; y.inputs[2].default_value = -.54; l.new(y.outputs[0], x.inputs[2])
    if img: bw = N.new('ShaderNodeRGBToBW'); l.new(img.outputs[0], bw.inputs[0]); z = N.new('ShaderNodeMath'); z.operation = 'MULTIPLY_ADD'; l.new(bw.outputs[0], z.inputs[0]); z.inputs[1].default_value = 2.2; z.inputs[2].default_value = -.22; w = N.new('ShaderNodeMath'); l.new(x.outputs[0], w.inputs[0]); l.new(z.outputs[0], w.inputs[1]); l.new(w.outputs[0], r.inputs[0])
    else: l.new(x.outputs[0], r.inputs[0])
    l.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .62; return m
mo = me.materials[0]; img = next(x for x in mo.node_tree.nodes if x.type == 'TEX_IMAGE'); pb = mo.node_tree.nodes.get('Principled BSDF') or next(x for x in mo.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); pb.name = 'Principled BSDF'; [mo.node_tree.links.remove(k) for k in list(mo.node_tree.links) if k.to_node == pb and k.to_socket.name in ('Metallic', 'Roughness', 'Base Color')]; pb.inputs['Metallic'].default_value = 0; osso(mo, img=img); q.data.materials[0] = mo
import os
def scan(nome):        # escaneamento do Smithsonian → malha única, no material dele com a sujeira por cima
    antes = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{os.path.dirname(os.path.abspath(glb))}/{nome}.glb'); x = [z for z in bpy.data.objects if z not in antes and z.type == 'MESH'][0]; x.data.transform(x.matrix_world); x.matrix_world = Matrix(); x.parent = None
    m = x.data.materials[0]; t = m.node_tree; im = next((k for k in t.nodes if k.type == 'TEX_IMAGE'), None); p = next(k for k in t.nodes if k.type == 'BSDF_PRINCIPLED'); p.name = 'Principled BSDF'; [t.links.remove(k) for k in list(t.links) if k.to_node == p and k.to_socket.name in ('Metallic', 'Roughness', 'Base Color')]; p.inputs['Metallic'].default_value = 0; osso(m, img=im); return x
def copia(x, M, pai=None):
    y = bpy.data.objects.new('c', x.data.copy()); y.data.transform(M); sc.collection.objects.link(y)
    if M.determinant() < 0: y.data.flip_normals()
    if pai: y.parent = pai
    return y
if modo == 'peca': [bpy.data.objects.remove(z) for z in list(bpy.data.objects)]
H = Vector((0, 2.55, 1.35)); mand = bpy.data.objects.new('mand', None); mand.location = H; sc.collection.objects.link(mand)
PR = mat('preto', (.004, .002, .002), .9); OL = mat('olho', (.75, .78, .76), .18, ((.80, .90, .84), .30)); OLHOS = []; rg = np.random.default_rng(5)
def bola(r, m): e = bpy.data.meshes.new('o'); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=r); bm.to_mesh(e); bm.free(); [setattr(z, 'use_smooth', True) for z in e.polygons]; e.materials.append(m); x = bpy.data.objects.new('o', e); sc.collection.objects.link(x); return x
if modo != 'peca':
    mj = scan('mandib'); c = np.array([v.co for v in mj.data.vertices]); a0, a1 = c.min(0), c.max(0); K2 = 8.6 / (a1[0] - a0[0]); print('mandíbula', a0.round(2), a1.round(2))
    T = Matrix.Scale(K2, 4) @ Matrix.Translation((-a1[0], -(a0[1] + a1[1]) / 2, -a0[2] - .42 * (a1[2] - a0[2])))       # dobradiça na origem, frente em -x
    for l in (-1, 1): copia(mj, Matrix.Translation((l * 2.05, .1, -.1)) @ Matrix.Rotation(-l * math.radians(13.3), 4, 'Z') @ Matrix.Rotation(math.radians(90), 4, 'Z') @ Matrix.Diagonal((1, l, 1, 1)) @ T, mand)
    # o canino do próprio escaneamento vira os dentes de cima
    ca = mj.copy(); ca.data = mj.data.copy(); sc.collection.objects.link(ca); bm = bmesh.new(); bm.from_mesh(ca.data); L_, A_ = a1[0] - a0[0], a1[2] - a0[2]; bmesh.ops.delete(bm, geom=[v for v in bm.verts if not (v.co.x < a0[0] + .135 * L_ and v.co.z > a0[2] + .30 * A_)], context='VERTS'); bm.to_mesh(ca.data); bm.free(); c = np.array([v.co for v in ca.data.vertices]); b0, b1 = c.min(0), c.max(0); print('canino', b0.round(2), b1.round(2), len(c))
    D0 = Matrix.Scale(1 / (b1[2] - b0[2]), 4) @ Matrix.Translation((-(b0[0] + b1[0]) / 2, -(b0[1] + b1[1]) / 2, -b0[2]))
    for l in (-1, 1):
        for i in range(10):
            v = i / 9; y = -4.95 + 6.0 * v + .55 * max(0, .18 - v); x = .16 + 1.52 * v ** .42; h = 2.5 if i == 2 else rg.uniform(.85, 1.5); copia(ca, Matrix.Translation((l * x, y, .66)) @ Matrix.Rotation(l * rg.uniform(-.16, .10), 4, 'Y') @ Matrix.Rotation(rg.uniform(-.2, .2), 4, 'X') @ Matrix.Rotation(math.radians(90) + l * .3, 4, 'Z') @ Matrix.Diagonal((.72, .72 * l, -1, 1)) @ Matrix.Scale(h, 4) @ D0)
        OLHOS.append((bola(.47, OL), l)); f = bola(.76, PR); f.location = (l * 1.33, .55, 2.5)
    for z in (mj, ca): z.hide_render = True
    f = bola(1, PR); f.scale = (1.5, 2.6, .55); f.location = (0, 1.9, .55); GOELA = f; f = bola(1, PR); f.scale = (1.35, 3.6, .22); f.location = (0, -3.2, -1.25); f.parent = mand; CHAO = f
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.055, .06, .05, 1)
def luz(p, e, cor, tam): x = bpy.data.objects.new('l', bpy.data.lights.new('l', 'AREA')); x.data.energy = e; x.data.color = cor; x.data.size = tam; x.location = p; x.rotation_euler = (-Vector(p)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(x)
luz((-5, -15, 5), 2100, (1, .97, .88), 2.2); luz((7, -11, -6), 520, (.92, 1, .86), 2); luz((3, 6, 11), 900, (.8, .9, 1), 3)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 14; sc.cycles.use_denoising = False; sc.render.threads_mode = 'FIXED'; sc.render.threads = 2; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'
cam = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(cam); sc.camera = cam; cam.rotation_euler = (math.pi / 2, 0, 0); cam.data.clip_start = .02
tudo = bpy.data.objects.new('tudo', None); sc.collection.objects.link(tudo)
for x in list(sc.objects):
    if x.type == 'MESH' and x.parent is None or x is mand: x.parent = tudo
def pose(ab, pitch, yaw=0, roll=0, loc=(0, 0, 0)):
    mand.rotation_euler = (math.radians(4 + 58 * ab), 0, 0)
    for x, l in OLHOS: x.location = (l * 1.42, -.22, 2.66)
    tudo.rotation_euler = Euler((math.radians(pitch), math.radians(roll), math.radians(yaw)), 'XYZ'); tudo.location = loc
def tira(nome, w=None, h=None): sc.render.resolution_x = w or PX; sc.render.resolution_y = h or PX; sc.render.filepath = f'{D}/{nome}.png'; bpy.ops.render.render(write_still=True)
if modo == 'teste': cam.location = (0, -24, 0); cam.data.lens = 62; [(pose(ab, p, yw), tira(f't{k}')) for k, (ab, p, yw) in enumerate(((.05, 24, 0), (.5, 12, 0), (1, -4, 0), (.75, 4, 32))) if not quais or str(k) in quais.split(',')]
if modo == 'cav':
    cam.location = (0, -24, -1.2); cam.data.lens = 56
    for i in (map(int, quais.split(',')) if quais else range(10)): ab = i / 9; pose(ab, 24 - 28 * ab, 0, 0, (0, 0, .5 * ab)); tira(f'cav_{i}', PX, int(PX * 1.25))
if modo == 'mord':          # a boca vem e abre até encostar na câmera
    cam.location = (0, -24, 0); cam.data.lens = 30; luz((1.5, -26, 5), 1500, (1, .95, .82), 3)
    for i in (map(int, quais.split(',')) if quais else range(12)): z = i / 11 * .78; pose(.10 + .90 * min(1, z * 1.45), 14 - 20 * z, 0, 7 * math.sin(z * 4), (0, -7 - 13.6 * z ** 1.4, -.5 + 1.5 * z)); tira(f'mord_{i:02d}', PX, int(PX * 16 / 9))
if modo == 'dentro':        # já dentro da boca, olhando pra fora: os dentes fecham sobre a luz
    cam.data.lens = 21; cam.location = (0, -.7, -.25); cam.rotation_euler = (math.radians(90), 0, math.pi); GOELA.hide_render = CHAO.hide_render = True; luz((2, -13, 3), 2600, (1, .9, .7), 2); luz((0, -.2, .2), 14, (1, .45, .35), .6)
    for i in (map(int, quais.split(',')) if quais else range(9)): v = i / 8; pose(.62 * (1 - v ** 1.6), 0, 0, 0); tira(f'dentro_{i}', PX, int(PX * 16 / 9))
if modo == 'peca':          # peças soltas, luz igual: a[4] = nome,eixo,giro
    nome, eixo, giro = quais.split(','); x = scan(nome); x.parent = tudo; tudo.rotation_euler = (0, 0, 0); c = np.array([v.co for v in x.data.vertices]); a0, a1 = c.min(0), c.max(0); R = max(a1 - a0); x.data.transform(Matrix.Scale(10 / R, 4) @ Matrix.Translation(-Vector((a0 + a1) / 2))); E = {'x': (0, 0, -90), '-x': (0, 0, 90), 'y': (0, 0, 180), '-y': (0, 0, 0), 'z': (90, 0, 0), '-z': (-90, 0, 0)}[eixo]; x.data.transform(Matrix.Rotation(math.radians(float(giro)), 4, 'Y') @ Euler([math.radians(v) for v in E]).to_matrix().to_4x4()); cam.location = (0, -40, 0); cam.data.type = 'ORTHO'; cam.data.ortho_scale = 10.4; tira('peca_' + nome)
