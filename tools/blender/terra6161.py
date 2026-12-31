"""TERRA 6161: cenários em primeira pessoa com luz ASSADA (Cycles → lightmap), do jeito dos jogos de 2000.
uso: bpy-python -I tools/blender/terra6161.py <cena|todas> [tamanho do lightmap] [amostras]   → material/producao/cenario/terra6161/<cena>.glb + <cena>_luz.png
Coordenadas escritas no jeito do three (x, y pra cima, z pra trás da câmera); B() converte pro Blender."""
import bpy, sys, os, math, bmesh
from mathutils import Matrix, Vector
R = '/home/user/Teste-/material/producao/cenario/terra6161/'; ARG = sys.argv[1:]; LM = int(ARG[1]) if len(ARG) > 1 else 1024; AM = int(ARG[2]) if len(ARG) > 2 else 48
B = lambda p: Vector((p[0], -p[2], p[1])); OBJ = []; MATS = {}
def mat(n, tex=None, cor=(1, 1, 1), emite=0):
    if n in MATS: return MATS[n]
    m = bpy.data.materials.new(n); m.use_nodes = True; m.use_backface_culling = False; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 1; b.inputs['Specular IOR Level'].default_value = 0
    if tex:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(R + 'tex/' + tex, check_existing=True); t.extension = 'REPEAT'
        if tuple(cor) != (1, 1, 1): x = nt.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; x.inputs[7].default_value = (*cor, 1); nt.links.new(t.outputs[0], x.inputs[6]); nt.links.new(x.outputs[2], b.inputs['Base Color'])
        else: nt.links.new(t.outputs[0], b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value = (*cor, 1)
    if emite: b.inputs['Emission Color'].default_value = (*cor, 1); b.inputs['Emission Strength'].default_value = emite
    m['cor'] = list(cor); m['tex'] = tex or ''; MATS[n] = m; return m
def malha(nome, V, F, UV, m, junta=True):
    me = bpy.data.meshes.new(nome); me.from_pydata([B(v) for v in V], [], F); me.uv_layers.new(name='UVMap'); u = me.uv_layers[0].data; k = 0
    for f in UV:
        for c in f: u[k].uv = c; k += 1
    me.materials.append(m); o = bpy.data.objects.new(nome, me); bpy.context.collection.objects.link(o)
    if junta: OBJ.append(o)
    return o
def face(nome, a, b, c, d, m, esc=1., uv=None, junta=True, corta=2.):  # a,b,c,d em volta; esc = metros por ladrilho; uv = usa 0..1
    A, Bb, D = Vector(a), Vector(b), Vector(d); L, H = (Bb - A).length, (D - A).length
    if uv: return malha(nome, [a, b, c, d], [(0, 1, 2, 3)], [uv if uv is not True else [(0, 0), (1, 0), (1, 1), (0, 1)]], m, junta)
    nx, ny = max(1, round(L / corta)), max(1, round(H / corta)); V = []; F = []; U = []; C = Vector(c)
    for j in range(ny + 1):
        for i in range(nx + 1): s, t = i / nx, j / ny; V.append(tuple(A * (1 - s) * (1 - t) + Bb * s * (1 - t) + C * s * t + D * (1 - s) * t))
    for j in range(ny):
        for i in range(nx): k = j * (nx + 1) + i; F.append((k, k + 1, k + nx + 2, k + nx + 1)); U.append([(L * i / nx / esc, H * j / ny / esc), (L * (i + 1) / nx / esc, H * j / ny / esc), (L * (i + 1) / nx / esc, H * (j + 1) / ny / esc), (L * i / nx / esc, H * (j + 1) / ny / esc)])
    return malha(nome, V, F, U, m, junta)
def px(x, z0, z1, y0, y1, m, esc=1., n='par', **k): return face(n, (x, y0, z0), (x, y0, z1), (x, y1, z1), (x, y1, z0), m, esc, **k)   # parede em x fixo
def pz(z, x0, x1, y0, y1, m, esc=1., n='par', **k): return face(n, (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), m, esc, **k)   # parede em z fixo
def py(y, x0, x1, z0, z1, m, esc=1., n='chao', **k): return face(n, (x0, y, z1), (x1, y, z1), (x1, y, z0), (x0, y, z0), m, esc, **k)  # chão ou teto
def cx(x0, x1, y0, y1, z0, z1, m, esc=1.):
    px(x0, z0, z1, y0, y1, m, esc, corta=9); px(x1, z0, z1, y0, y1, m, esc, corta=9); pz(z0, x0, x1, y0, y1, m, esc, corta=9); pz(z1, x0, x1, y0, y1, m, esc, corta=9); py(y0, x0, x1, z0, z1, m, esc, corta=9); py(y1, x0, x1, z0, z1, m, esc, corta=9)
PROP = {}
def prop(i, x, y, z, ry=0, esc=1., tomba=0):
    if i not in PROP:
        antes = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=R + f'props/{i}.glb'); o = next(o for o in bpy.data.objects if o not in antes and o.type == 'MESH'); o.data.transform(o.matrix_world); o.parent = None; o.matrix_world = Matrix(); PROP[i] = o.data; bpy.data.objects.remove(o)
        for s in PROP[i].materials: s.use_backface_culling = False
    o = bpy.data.objects.new(i, PROP[i].copy()); bpy.context.collection.objects.link(o); o.data.transform(Matrix.Translation(B((x, y, z))) @ Matrix.Rotation(math.radians(ry), 4, 'Z') @ Matrix.Rotation(math.radians(tomba), 4, 'X') @ Matrix.Scale(esc, 4)); OBJ.append(o); return o
def luz(x, y, z, sx, sz, w, cor=(1, 1, 1), tipo='AREA', baixo=True):
    d = bpy.data.lights.new('l', tipo); d.energy = w; d.color = cor
    if tipo == 'AREA': d.shape = 'RECTANGLE'; d.size = sx; d.size_y = sz
    else: d.shadow_soft_size = sx
    o = bpy.data.objects.new('l', d); o.location = B((x, y, z)); bpy.context.collection.objects.link(o); return o
def limpa(): bpy.ops.wm.read_factory_settings(use_empty=True); OBJ.clear(); MATS.clear(); PROP.clear()
def placa(nome, arq): return mat(nome, arq)   # placas desenhadas em tex/ (tools/terra6161_placas.py)

def hospital():
    par, vd, ps, tt, md = mat('parede', 'painted_plaster_wall.jpg', (.86, .95, .72)), mat('parede_baixa', 'painted_plaster_wall.jpg', (.16, .50, .36)), mat('piso', 'old_linoleum_flooring_01.jpg', (.95, .95, .62)), mat('teto', 'OfficeCeiling001.jpg', (.75, .8, .55)), mat('madeira', 'rough_pine_door.jpg', (.95, .55, .28))
    pb, lz, dr, vdr, met = mat('piso_borda', 'old_linoleum_flooring_01.jpg', (.10, .30, .26)), mat('luminaria', None, (.95, 1, .9), 1.0), mat('porta', 'Door001.jpg', (.75, .8, .62)), mat('vidro', None, (.05, .09, .07)), mat('metal', 'metal_plate.jpg', (.6, .7, .7))
    def lado(x, z0, z1, vaos):       # parede do corredor com vãos de porta [(z0,z1)]
        cur = z1; s = 1 if x > 0 else -1
        for a, b in sorted(vaos, reverse=True) + [(None, None)]:
            fim = b if b is not None else z0
            if cur - fim > .05: px(x, fim, cur, 0, 1.0, vd, 1.6); px(x, fim, cur, 1.0, 2.7, par, 1.6); cx(x - s * .07, x - s * .001, .90, 1.02, fim, cur, md, .8)
            if a is not None: px(x, a, b, 2.15, 2.7, par, 1.6); cur = a
    Q = (-6.0, -1.2)
    lado(1.6, -26, 24, [(-3.5, -2.3), (-13.5, -12.3), (4.2, 5.4), (12, 13.2)]); lado(-1.6, -26, 24, [(-8.5, -7.3), (3.6, 4.8), (9.0, 10.2)])
    for x0, x1, m in ((-1.6, -.8, pb), (-.8, .8, ps), (.8, 1.6, pb)): py(0, x0, x1, -26, 24, m, 1.4)
    py(2.7, -1.6, 1.6, -26, 24, tt, 1.8); pz(-26, -1.6, 1.6, 0, 1.0, vd, 1.6); pz(-26, -1.6, 1.6, 1, 2.7, par, 1.6); pz(24, -1.6, 1.6, 0, 2.7, par, 1.6)
    pz(-25.97, -.9, .9, 0, 2.1, dr, uv=[(0, 0), (2, 0), (2, 1), (0, 1)])
    for i, z in enumerate((-24, -19, -14, -9, -4, 1, 6, 11, 16, 21)):
        cx(-.55, .55, 2.66, 2.72, z - .32, z + .32, lz)
        if i not in (0, 3, 8): luz(0, 2.6, z, 1.1, .6, 34 if i != 2 else 46, (.72, 1, .62))
    # portas fechadas nos vãos (as que não são usadas) e as duas que abrem ficam como peças soltas
    for x, a, b in ((1.6, -13.5, -12.3), (1.6, 12, 13.2), (1.6, 4.2, 5.4), (-1.6, -8.5, -7.3), (-1.6, 3.6, 4.8)): px(x + (.06 if x > 0 else -.06), a, b, 0, 2.15, dr, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
    # quarto 6161 (paciente): x 1.6..6, z -6..-1.2
    py(0, 1.6, 6, *Q, ps, 1.4); py(2.7, 1.6, 6, *Q, tt, 1.8)
    for f in (pz(Q[0], 1.6, 6, 0, 1, vd, 1.6), pz(Q[0], 1.6, 6, 1, 2.7, par, 1.6), pz(Q[1], 1.6, 6, 0, 1, vd, 1.6), pz(Q[1], 1.6, 6, 1, 2.7, par, 1.6), px(6, *Q, 0, 1, vd, 1.6), px(6, *Q, 1, 2.7, par, 1.6)): pass
    px(1.62, -6, -3.5, 0, 2.7, par, 1.6); px(1.62, -2.3, -1.2, 0, 2.7, par, 1.6); px(1.62, -3.5, -2.3, 2.15, 2.7, par, 1.6)
    cx(3.4, 4.5, 2.66, 2.72, -3.9, -3.3, lz); luz(4, 2.6, -3.6, 1.1, .6, 26, (.8, 1, .68))
    prop('old_bed_frame', 5.0, 0, -4.6, 0, 1); lencol = mat('lencol', 'white_plaster_02.jpg', (.75, .85, .72)); cx(4.55, 5.45, .50, .66, -5.55, -3.65, lencol)
    prop('painted_wooden_nightstand', 3.9, 0, -5.4, 0); prop('potted_plant_01', 2.2, 0, -5.4, 30, .8); prop('wall_clock', 3.2, 1.9, -5.96, 0); prop('wheelchair_01', 2.6, 0, -1.9, 160)
    # sala escura (2ª porta): x -6.4..-1.6, z 6.5..12
    pe = mat('parede_escura', 'worn_plaster_wall.jpg', (.55, .62, .35)); 
    py(0, -6.4, -1.6, 6.5, 12, pb, 1.4); py(2.7, -6.4, -1.6, 6.5, 12, tt, 1.8); pz(6.5, -6.4, -1.62, 0, 2.7, pe, 1.8); pz(12, -6.4, -1.62, 0, 2.7, pe, 1.8); px(-6.4, 6.5, 12, 0, 2.7, pe, 1.8); px(-1.63, 6.5, 9.0, 0, 2.7, pe, 1.8); px(-1.63, 10.2, 12, 0, 2.7, pe, 1.8); px(-1.63, 9.0, 10.2, 2.15, 2.7, pe, 1.8)
    prop('old_bed_frame', -5.3, 0, 9.3, 90, 1); cx(-6.2, -4.35, .50, .64, 8.85, 9.75, lencol); prop('metal_trash_can', -5.6, 0, 11.5, 0, .8); prop('television_02', -2.5, .75, 11.5, 200, 1.2); cx(-3.1, -1.9, 0, .75, 11.1, 11.9, md, 1.2); prop('cardboard_box_01', -5.9, 0, 7.0, 20, 1.3); prop('cardboard_box_01', -5.3, 0, 6.9, 65, 1.1)
    luz(-5.4, 2.4, 9.2, .5, .5, 7, (.75, 1, .35)); luz(-2.3, 1.1, 11.3, .3, .3, 1.5, (.5, .8, 1), 'POINT')
    prop('wheelchair_01', 1.0, 0, -10.6, 205); prop('trashbag', -1.2, 0, -15.5, 0, 1.2); prop('potted_plant_01', 1.2, 0, 16.5, 0, .9); prop('plastic_monobloc_chair_01', -1.2, 0, 14.6, 80); prop('security_camera_01', 1.45, 2.35, 7.6, 90); prop('metal_trash_can', 1.15, 0, 9.9, 90, .7)
    for nome, x, z, w, h, y in (('p_6161', 1.55, -1.85, .42, .42, 1.5), ('p_silencio', 1.55, 2.6, .7, 1.0, 1.3), ('p_sorria', -1.55, -4.6, .7, 1.0, 1.3), ('p_silencio2', -1.55, 12.2, .7, 1.0, 1.3), ('p_sorria2', 1.55, -17.5, .7, 1.0, 1.3)):
        m = mat(nome, nome.rstrip('2') + '.png'); s = 1 if x > 0 else -1; a, b = (z + w / 2, z - w / 2) if s < 0 else (z - w / 2, z + w / 2); face(nome, (x, y, a), (x, y, b), (x, y + h, b), (x, y + h, a), m, uv=True)
    for z, n in ((-6.5, 'p_ala'), (8.0, 'p_ala')): face(n, (-.75, 2.28, z), (.75, 2.28, z), (.75, 2.6, z), (-.75, 2.6, z), mat(n, n + '.png'), uv=True)
    face('p_saida', (.75, 2.28, 13.9), (-.75, 2.28, 13.9), (-.75, 2.6, 13.9), (.75, 2.6, 13.9), mat('p_ala2', 'p_ala.png'), uv=True)

def estacao():
    pi, pa, te, co, lz, pr = mat('piso', 'concrete_floor_worn_001.jpg', (.8, .8, .82)), mat('azulejo', 'long_white_tiles.jpg', (.9, .86, .72)), mat('teto', 'concrete_wall_008.jpg', (.75, .75, .72)), mat('coluna', 'square_tiled_wall.jpg', (.85, .75, .55)), mat('luminaria', None, (1, 1, .96), 1.), mat('preto', None, (.02, .02, .02))
    py(0, -6, 6, -44, 3, pi, 3); py(3.5, -6, 6, -44, 3, te, 3); px(-6, -44, -14.2, 0, 3.5, pa, 1.5); px(-6, -12.4, 3, 0, 3.5, pa, 1.5); px(-6, -14.2, -12.4, 2.3, 3.5, pa, 1.5); px(6, -44, 3, 0, 3.5, pa, 1.5); pz(3, -6, 6, 0, 3.5, pa, 1.5); pz(-44, -6, 6, 0, 3.5, pr)
    # escada que sobe pro escuro no fundo
    for i in range(8): cx(-3, 3, i * .22, i * .22 + .22, -39.4 - i * .5, -38.9 - i * .5, te, 2)
    for z in range(-38, 2, 6):
        for x in (-3, 3): cx(x - .32, x + .32, 0, 3.5, z - .32, z + .32, co, 1.2)
        cx(-1.1, 1.1, 3.36, 3.46, z + 2.8, z + 3.2, lz); luz(0, 3.3, z + 3, 2.2, .4, 85, (1, .97, .86))
        if z % 12 == 4 or z % 12 == 10: cx(-5.2, -4.2, 3.36, 3.46, z + 2.8, z + 3.2, lz); luz(-4.7, 3.3, z + 3, 1, .4, 25, (1, .97, .86))
    # beco: vão preto da saída à esquerda
    px(-6.5, -14.2, -12.4, 0, 2.3, pr); pz(-14.2, -6.5, -6, 0, 2.3, pr); pz(-12.4, -6.5, -6, 0, 2.3, pr)
    face('p_beco', (-5.95, 2.4, -12.3), (-5.95, 2.4, -14.3), (-5.95, 2.95, -14.3), (-5.95, 2.95, -12.3), mat('p_beco', 'p_beco.png'), uv=True)
    m = mat('metal', 'metal_plate.jpg', (.35, .45, .6)); cx(3.9, 6, 0, 1.05, -10.6, -7.4, m, 1); cx(3.9, 6, 2.2, 2.7, -10.6, -7.4, m, 1); cx(5.8, 6, 1.05, 2.2, -10.6, -7.4, pr)
    for nome, x, z, w, h, y in (('p_mapa', 5.95, -3.6, 2.2, 1.5, 1.0), ('p_voto', -5.95, -5.5, 1.1, 1.6, .9), ('p_central', 5.95, -14.5, 1.1, 1.6, .9), ('p_voto2', -5.95, -19, 1.1, 1.6, .9), ('p_sorria', 5.95, -20.5, 1.1, 1.6, .9), ('p_bilhete', 3.86, -9.0, 2.6, .42, 2.24)):
        s = 1 if x > 0 else -1; a, b = (z + w / 2, z - w / 2) if s < 0 else (z - w / 2, z + w / 2); face(nome, (x, y, a), (x, y, b), (x, y + h, b), (x, y + h, a), mat(nome, nome.rstrip('2') + '.png'), uv=True)
    prop('korean_public_payphone_01', -5.8, 1.0, -9, 90); prop('korean_public_payphone_01', -5.8, 1.0, -10, 90); prop('WetFloorSign_01', 1.4, 0, -7.5, 30, 1.1); prop('metal_trash_can', 5.2, 0, -12.6, 90, .9); prop('metal_trash_can', -3, 0, -9.2, 0, .8); prop('trashbag', -5.3, 0, -16.6, 0, 1.4); prop('potted_plant_01', 5.3, 0, -1.4, 0, 1)
    for z in (-1.2, -2.2, -16.4, -17.4): prop('plastic_monobloc_chair_01', -5.3, 0, z, 90)
    prop('wall_clock', 0, 2.75, -20.2, 0, 2.2); prop('security_camera_01', 5.7, 3.0, -6, 90, 1.3); prop('television_02', 5.0, 1.05, -9.6, -90, 1)

def beco():
    tj, tj2, ch, rb, md, pr = mat('tijolo', 'brick_wall_001.jpg', (.75, .68, .6)), mat('reboco', 'worn_plaster_wall.jpg', (.6, .58, .5)), mat('asfalto', 'asphalt_02.jpg', (.75, .75, .75)), mat('metal', 'metal_plate.jpg', (.35, .4, .35)), mat('porta', 'Door002.jpg', (.6, .55, .5)), mat('preto', None, (.004, .004, .005))
    py(0, -2.6, 2.6, -30, 3, ch, 2.2); px(-2.6, -30, 3, 0, 7, tj, 2.2); px(2.6, -30, -12, 0, 7, tj, 2.2); px(2.6, -12, 3, 0, 7, tj2, 2.4); pz(-30, -2.6, -.65, 0, 7, tj, 2.2); pz(-30, .65, 2.6, 0, 7, tj, 2.2); pz(-30, -.65, .65, 2.2, 7, tj, 2.2); pz(3, -2.6, 2.6, 0, 7, pr); pz(-30.6, -.65, .65, 0, 2.2, pr)
    lm = mat('lampada', None, (1, .85, .35), 1.); lv = mat('lampada_v', None, (1, .22, .08), 1.); cx(-2.55, -2.3, 3.0, 3.18, -8.2, -7.8, lm); cx(2.3, 2.55, 3.0, 3.18, -22.2, -21.8, lv)
    luz(-2.1, 2.95, -8, .3, .3, 95, (.95, .85, .28), 'POINT'); luz(2.1, 2.95, -22, .3, .3, 90, (1, .28, .10), 'POINT'); luz(0, 6, -1, 3, 3, 5, (.4, .5, .8))
    for z in (-3.2, -13): prop('trashbag', 2.0, 0, z, z * 20, 1.5); prop('trashbag', 1.5, 0, z - .7, z * 50, 1.2)
    prop('metal_trash_can', -1.9, 0, -4.6, 90, 1); prop('exterior_aircon_unit', 2.35, 3.2, -9, -90, 1); prop('exterior_aircon_unit', -2.35, 4.0, -17, 90, 1); prop('utility_box_01', -2.25, 0, -11.5, 90, 1.2); prop('cardboard_box_01', 2.1, 0, -16, 10, 1.5); prop('cardboard_box_01', 2.0, .5, -16.1, 50, 1.2); prop('wheelchair_01', -1.7, 0, -24.5, 60)
    for x, a in ((-2.5, .06), (2.5, .05)): cx(x - a, x + a, 0, 7, -14.1, -13.98, rb, 1)
    face('p_pixo', (-2.57, .8, -13.0), (-2.57, .8, -15.8), (-2.57, 2.5, -15.8), (-2.57, 2.5, -13.0), mat('p_pixo', 'p_pixo.png'), uv=True); face('p_pixo2', (2.57, 1.0, -20.4), (2.57, 1.0, -17.6), (2.57, 2.7, -17.6), (2.57, 2.7, -20.4), mat('p_pixo2', 'p_pixo2.png'), uv=True)

def buraco():
    pa, pi, te, pt = mat('parede', 'yellow_plaster.jpg', (1, .8, .55)), mat('piso', 'wood_floor_worn.jpg', (1, .75, .5)), mat('teto', 'ceiling_interior.jpg', (.9, .8, .6)), mat('porta', 'Door002.jpg', (.8, .55, .35)); cz, r, n = -4.2, 1.55, 20; X, Z0, Z1 = 3.8, -8, 1.5
    # piso com furo redondo de verdade: anel entre o círculo e o retângulo + poço
    C = [(r * math.cos(2 * math.pi * i / n), 0, cz + r * math.sin(2 * math.pi * i / n)) for i in range(n)]; E = []
    for i in range(n):
        a = 2 * math.pi * i / n; dx, dz = math.cos(a), math.sin(a); k = min((X / abs(dx)) if abs(dx) > 1e-6 else 1e9, ((Z1 - cz) if dz > 0 else (cz - Z0)) / abs(dz) if abs(dz) > 1e-6 else 1e9); E.append((dx * k, 0, cz + dz * k))
    V = C + E; F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]; malha('chao', V, F, [[(V[j][0] / 2, V[j][2] / 2) for j in f] for f in F], pi)
    for sx, sz in ((1, 1), (-1, 1), (1, -1), (-1, -1)):   # cantos que o anel não cobre
        q = (sx * X, 0, Z1 if sz > 0 else Z0); viz = sorted(E, key=lambda e: (Vector(e) - Vector(q)).length); a = next(e for e in viz if abs(abs(e[0]) - X) < 1e-4); b = next(e for e in viz if abs(e[2] - q[2]) < 1e-4); malha('chao', [q, a, b], [(0, 1, 2)], [[(p[0] / 2, p[2] / 2) for p in (q, a, b)]], pi)
    po = mat('poco', 'worn_plaster_wall.jpg', (.35, .25, .18))
    for i in range(n): a, b = C[i], C[(i + 1) % n]; malha('poco', [a, b, (b[0], -5, b[2]), (a[0], -5, a[2])], [(0, 1, 2, 3)], [[(i / 2, 0), ((i + 1) / 2, 0), ((i + 1) / 2, 2), (i / 2, 2)]], po)
    py(2.8, -X, X, Z0, Z1, te, 2.4); px(-X, Z0, Z1, 0, 2.8, pa, 2); px(X, Z0, Z1, 0, 2.8, pa, 2); pz(Z0, -X, X, 0, 2.8, pa, 2); pz(Z1, -X, -.6, 0, 2.8, pa, 2); pz(Z1, .6, X, 0, 2.8, pa, 2); pz(Z1, -.6, .6, 2.15, 2.8, pa, 2)
    px(X - .03, -3.4, -2.4, 0, 2.1, pt, uv=True); prop('hanging_industrial_lamp', 0, 2.8, cz, 0, 1.0); prop('television_02', -3.1, .62, -7.2, 30, 1.5); prop('painted_wooden_nightstand', -3.1, 0, -7.2, 30); prop('sofa_02', -2.9, 0, -1.6, 90); prop('WetFloorSign_01', 1.9, 0, -2.4, -20, 1.2); prop('wall_clock', 1.5, 1.8, Z0 + .04, 0, 1.4)
    face('p_silencio', (-1.6, .95, Z0 + .03), (-.8, .95, Z0 + .03), (-.8, 2.05, Z0 + .03), (-1.6, 2.05, Z0 + .03), mat('p_silencio', 'p_silencio.png'), uv=True); luz(0, 1.75, cz, .25, .25, 110, (1, .62, .22), 'POINT')

def casa():
    pa, gr, te, co, ce, br, pt, sf = mat('parede', 'beige_wall_001.jpg', (.95, .92, .85)), mat('grama', 'leafy_grass.jpg', (.9, 1.1, .7)), mat('teto', 'ceiling_interior.jpg', (.95, .95, .92)), mat('cortina', 'fabric_pattern_05.jpg', (.75, .7, .35)), mat('cerca', 'raw_plank_wall.jpg', (.65, .5, .4)), mat('branco', None, (1, 1, .97), 1.), mat('porta', 'rough_pine_door.jpg', (.8, .6, .45)), None
    py(0, -4, 4, -9, 2.5, gr, 1.6); py(2.7, -4, 4, -9, 2.5, te, 2.4); px(-4, -9, 2.5, 0, 2.7, pa, 2.4); px(4, -9, 2.5, 0, 2.7, pa, 2.4); pz(2.5, -4, 4, 0, 2.7, pa, 2.4)
    pz(-9, -4, .5, 0, 2.7, pa, 2.4); pz(-9, 1.7, 4, 0, 2.7, pa, 2.4); pz(-9, .5, 1.7, 2.2, 2.7, pa, 2.4)          # vão da porta em x .5..1.7
    pz(-8.97, -2.9, -1.5, .9, 2.1, br); 
    for x in (-3.25, -1.45): 
        for i in range(4): cx(x + i * .12, x + i * .12 + .07, .3, 2.45, -8.92 + (i % 2) * .05, -8.84 + (i % 2) * .05, co, 1)
    for x in (.42, 1.70): cx(x, x + .08, 0, 2.25, -9.02, -8.93, pt, 1)
    cx(.42, 1.78, 2.2, 2.28, -9.02, -8.93, pt, 1)
    for i in range(13): cx(-4 + i * .62 - .001, -4 + i * .62 + .5, 0, .8 + .06 * (i % 3), -7.0 - .02, -7.0 + .02, ce, 1.2) if i < 6 or i > 9 else None
    prop('sofa_02', -2.6, 0, -4.4, 60); prop('potted_plant_01', 3.3, 0, -8.2, 0, 1.0); prop('television_02', 3.2, 0, -3.4, -70, 1.6); prop('wall_clock', 3.0, 1.7, -8.95, 0, 1.3); prop('street_lamp_01', -3.2, -.9, -8.2, 90, .85); prop('plastic_monobloc_chair_01', 2.6, 0, -6.0, -40, 1)
    face('p_familia', (-3.95, 1.2, -5.0), (-3.95, 1.2, -6.2), (-3.95, 2.1, -6.2), (-3.95, 2.1, -5.0), mat('p_familia', 'p_familia.png'), uv=True)
    luz(-2.2, 1.6, -8.7, 1.4, 1.2, 60, (1, 1, .95)).rotation_euler = (math.radians(90), 0, 0); luz(0, 2.6, -3, 3, 3, 30, (.95, 1, .9)); l = luz(1.1, 1.2, -9.4, 1.2, 2.2, 260, (1, 1, .92)); l.rotation_euler = (math.radians(-90), 0, math.radians(180))

def fora():
    gr, as_, pr, ce = mat('grama', 'leafy_grass.jpg', (.7, .85, .6)), mat('asfalto', 'asphalt_02.jpg', (.7, .7, .7)), mat('preto', None, (.0, .0, .0)), mat('cerca', 'raw_plank_wall.jpg', (.6, .5, .4)); lp = mat('lampada', None, (1, 1, .95), 1.)
    py(0, -26, 26, -46, 6, gr, 1.6, corta=4); py(.012, -1.4, 1.4, -46, 6, as_, 2.2)
    prop('street_lamp_01', 1.9, 0, -6.5, 180, 1.25); luz(1.25, 4.3, -6.5, .25, .25, 900, (1, 1, .9), 'POINT')
    for z in (-20, -34): prop('street_lamp_01', 1.9, 0, z, 180, 1.25)
    for i in range(26): cx(-6 + i * .48, -6 + i * .48 + .4, 0, 1.0 + .08 * (i % 3), -17.0, -16.96, ce, 1.2) if not (9 < i < 16) else None
    cx(-2.72, -2.60, 0, 2.6, -8.6, -8.48, ce); cx(-4.72, -4.60, 0, 2.6, -8.6, -8.48, ce); face('p_6161g', (-5.0, 1.15, -8.4), (-2.3, 1.15, -8.4), (-2.3, 2.75, -8.4), (-5.0, 2.75, -8.4), mat('p_terra', 'p_terra.png'), uv=True)
    prop('sofa_02', 4.2, 0, -10.2, -60); prop('television_02', 3.0, 0, -11.2, 20, 1.5); prop('wheelchair_01', -5.5, 0, -12.5, 40); prop('korean_public_payphone_01', 5.4, .9, -7.6, 200, 1)
    luz(-3.6, 3.6, -6.4, .4, .4, 60, (1, 1, .9), 'POINT')

def assa(cena):
    sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.35, .45, .5, 1); w.node_tree.nodes['Background'].inputs[1].default_value = {'fora': .02, 'beco': .02, 'casa': .25}.get(cena, .05)
    bpy.ops.object.select_all(action='DESELECT')
    for o in OBJ: o.select_set(True)
    bpy.context.view_layer.objects.active = OBJ[0]; bpy.ops.object.join(); o = bpy.context.view_layer.objects.active; o.name = cena; me = o.data
    # cada parede assa do lado que enxerga mais luz
    from mathutils.bvhtree import BVHTree; bv = BVHTree.FromPolygons([v.co[:] for v in me.vertices], [tuple(q.vertices) for q in me.polygons]); LZ = [(l.location.copy(), l.data.energy) for l in bpy.data.objects if l.type == 'LIGHT']; bm = bmesh.new(); bm.from_mesh(me); vira = []
    for f in bm.faces:
        if me.materials[f.material_index].name.split('.')[0] not in MATS: continue
        c, n, e = f.calc_center_median(), f.normal, [0, 0]
        for k, sg in enumerate((1, -1)):
            for q, w in LZ:
                for u in (0, .35, -.35):
                    a = c + n * sg * .012 + (f.verts[0].co - c) * abs(u) * (1 if u > 0 else -1) * .8; d = q - a; D = d.length
                    if d.dot(n) * sg > 0 and (bv.ray_cast(a, d / D, D - .08)[0] is None): e[k] += w * d.dot(n) * sg / D ** 3
        if e[1] > e[0]: vira.append(f)
    bmesh.ops.reverse_faces(bm, faces=vira); bm.to_mesh(me); bm.free(); print(cena, 'viradas', len(vira), flush=True)
    while len(me.uv_layers) > 1: me.uv_layers.remove(me.uv_layers[-1])
    me.uv_layers[0].name = 'UVMap'; l = me.uv_layers.new(name='LUZ'); me.uv_layers.active = l
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.0, scale_to_bounds=False); bpy.ops.uv.pack_islands(margin=2.5 / LM, margin_method='FRACTION'); bpy.ops.object.mode_set(mode='OBJECT')
    im = bpy.data.images.new('luz', LM, LM, float_buffer=True)
    for m in me.materials: n = m.node_tree.nodes.new('ShaderNodeTexImage'); n.image = im; n.name = 'ASSA'; m.node_tree.nodes.active = n; u = m.node_tree.nodes.new('ShaderNodeUVMap'); u.uv_map = 'LUZ'; m.node_tree.links.new(u.outputs[0], n.inputs[0])
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = AM; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 4; sc.render.bake.use_pass_direct = True; sc.render.bake.use_pass_indirect = True; sc.render.bake.use_pass_color = False; sc.render.bake.margin = 3
    bpy.ops.object.bake(type='DIFFUSE'); import numpy as np
    a = np.array(im.pixels[:], dtype=np.float32).reshape(LM, LM, 4)[..., :3]
    b = a.copy()
    for dx, dy, p in ((1, 0, .5), (-1, 0, .5), (0, 1, .5), (0, -1, .5)): b += p * np.roll(a, (dx, dy), (0, 1))     # tira o chuvisco do pouco ensaio
    b /= 3; b = np.clip(b / 4, 0, 1) ** (1 / 2.2)                                                               # guardado: (luz/4)^(1/2,2)
    from PIL import Image as I; I.fromarray((b[::-1] * 255 + .5).astype(np.uint8)).save(R + f'{cena}_luz.png')
    for m in me.materials:
        nt = m.node_tree
        for x in [x for x in nt.nodes if x.name == 'ASSA' or x.type == 'UVMAP']: nt.nodes.remove(x)
        p = nt.nodes['Principled BSDF'] if 'Principled BSDF' in nt.nodes else next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED'); mx = [x for x in nt.nodes if x.type == 'MIX']     # a cor multiplicada vai no nome extra (baseColorFactor)
        if mx: t = next(x for x in nt.nodes if x.type == 'TEX_IMAGE'); nt.nodes.remove(mx[0]); nt.links.new(t.outputs[0], p.inputs['Base Color'])
    me.uv_layers.active_index = 0; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=R + f'{cena}.glb', export_format='GLB', use_selection=True, export_extras=True, export_image_format='JPEG', export_jpeg_quality=88, export_animations=False, export_normals=False)
    me.calc_loop_triangles(); print('CENA', cena, len(me.loop_triangles), 'tris', round(float(a.mean()), 3), os.path.getsize(R + f'{cena}.glb') // 1024, 'KB', flush=True)
T = dict(hospital=hospital, estacao=estacao, beco=beco, buraco=buraco, casa=casa, fora=fora)
for c in (T if ARG[0] == 'todas' else ARG[0].split(',')): limpa(); T[c](); assa(c)
