"""PEDRO (base: modelo do Kirby enviado pelo diretor, 23/12): 75.776 → 1.184 triângulos (desfaz 3 níveis de alisamento, mesma forma/UV/esqueleto) + clipes próprios.
uso: python pedro.py <KirbyForSketchfab.blend> <textura 256 .png> <saida.glb>"""
import bpy, sys, math, json
from mathutils import Matrix, Vector
BL, TX, OUT = sys.argv[1:4]; FPS = 30
bpy.ops.wm.open_mainfile(filepath=BL, use_scripts=False)
o, A = bpy.data.objects['Kirby.002'], bpy.data.objects['KirbyArmature']
for x in list(bpy.data.objects):
    if x not in (o, A): bpy.data.objects.remove(x)
bpy.context.scene.render.fps = FPS
for b in A.pose.bones: b.matrix_basis = Matrix(); b.rotation_mode = 'QUATERNION'
arm = next(m for m in o.modifiers if m.type == 'ARMATURE'); arm.show_viewport = False
# UV do original: o UNSUBDIV embaralha as coordenadas; guarda, por vértice, a face e a UV de cada canto
from mathutils.kdtree import KDTree
VO = [v.co.copy() for v in o.data.vertices]; kd = KDTree(len(VO)); [kd.insert(c, i) for i, c in enumerate(VO)]; kd.balance(); CANTO = {}
for p in o.data.polygons:
    for li in p.loop_indices: CANTO.setdefault(o.data.loops[li].vertex_index, []).append((p.center.copy(), o.data.uv_layers[0].data[li].uv.copy()))
m = o.modifiers.new('u', 'DECIMATE'); m.decimate_type = 'UNSUBDIV'; m.iterations = 6
bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.modifier_move_to_index(modifier='u', index=0); bpy.ops.object.modifier_apply(modifier='u'); arm.show_viewport = True
erro = 0
for p in o.data.polygons:                                  # cada canto da face grande = o canto da facezinha original que aponta pro centro dela
    for li in p.loop_indices:
        co = o.data.vertices[o.data.loops[li].vertex_index].co; _, i, d = kd.find(co); erro = max(erro, d); dr = (p.center - co).normalized()
        o.data.uv_layers[0].data[li].uv = max(CANTO[i], key=lambda f: (f[0] - co).normalized().dot(dr))[1]
print('erro de posição', erro); o.name = 'pedro'; o.data.name = 'pedro'
mt = bpy.data.materials.new('pedro_pele'); mt.use_nodes = True; n = mt.node_tree.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(TX); n.interpolation = 'Closest'
mt.node_tree.links.new(n.outputs[0], mt.node_tree.nodes['Principled BSDF'].inputs['Base Color']); o.data.materials.clear(); o.data.materials.append(mt)
for p in o.data.polygons: p.material_index = 0; p.use_smooth = True
print('tri', sum(len(p.vertices) - 2 for p in o.data.polygons), 'uv', [u.name for u in o.data.uv_layers])
PB = A.pose.bones; S, C, PI = math.sin, math.cos, math.pi
def rot(b, *eixos):                                        # giros em eixos do MUNDO (frente = −Y, esquerda dele = +X), em graus, relativos ao pai
    R = PB[b].bone.matrix_local.to_3x3(); q = Matrix.Identity(3)
    for ax, g in eixos: q = Matrix.Rotation(math.radians(g), 3, ax) @ q
    PB[b].rotation_quaternion = (R.inverted() @ q @ R).to_quaternion()
def bracos(cimaE, frenteE, cimaD=None, frenteD=None):      # cima: + sobe, − desce · frente: + leva pra frente
    cimaD = cimaE if cimaD is None else cimaD; frenteD = frenteE if frenteD is None else frenteD
    rot('arm.l', ('Y', -cimaE), ('Z', -frenteE)); rot('arm.r', ('Y', cimaD), ('Z', frenteD))
def pes(e, d, abreE=0, abreD=0, pE=0, pD=0): rot('hip.l', ('X', -e), ('Y', -abreE)); rot('hip.r', ('X', -d), ('Y', abreD)); rot('foot.l', ('X', -pE)); rot('foot.r', ('X', -pD))
def corpo(x=0, y=0, z=0, esq=1.): rot('spine', ('X', x), ('Y', y), ('Z', z)); PB['spine'].scale = (1 / math.sqrt(esq), esq, 1 / math.sqrt(esq))   # osso aponta pra cima: escala Y = altura
def firmes(x=0, y=0, z=0): rot('hip.l', ('Z', -z), ('Y', -y), ('X', -x)); rot('hip.r', ('Z', -z), ('Y', -y), ('X', -x))   # desfaz o giro do corpo: pé parado no chão
def suave(a, b, t): k = min(1, max(0, (t - a) / (b - a))); return k * k * (3 - 2 * k)
def anda(f, A, solo, alto, dedo, giro, z):                  # passo: A = meio passo · solo = fração do ciclo com o pé no chão · alto = quanto levanta · z = quique do corpo. Pé calculado no MUNDO: no chão ele fica plano e anda reto pra trás (sem deslizar)
    corpo(*giro); Rs = Matrix.Rotation(math.radians(giro[2]), 3, 'Z') @ Matrix.Rotation(math.radians(giro[1]), 3, 'Y') @ Matrix.Rotation(math.radians(giro[0]), 3, 'X'); PB['spine'].scale = (1, 1, 1); firmes(*giro); ys = []
    for L, ff in (('l', f), ('r', f + .5)):
        ff %= 1; ar = ff >= solo; k = (ff - solo) / (1 - solo) if ar else ff / solo; y = A * (C(k * PI) if ar else 2 * k - 1); h = alto * S(k * PI) if ar else 0; h2 = S(k * 2 * PI) if ar else 0
        Rb = PB['hip.' + L].bone.matrix_local.to_3x3(); PB['hip.' + L].location = Rb.inverted() @ Rs.inverted() @ Vector((0, y, h - z)); rot('foot.' + L, ('X', dedo * h2)); ys.append(y / A)
    ALT['z'] = z; return ys
def idle(f): s = S(2 * PI * f); corpo(0, 0, 0, 1 + .022 * s); bracos(-32 + 4 * s, 12); pes(0, 0)
def walk(f): e, d = anda(f, .40, .55, .20, 16, (3, 5 * S(2 * PI * (f - .02)), 6 * C(2 * PI * f)), .03 * (1 - C(4 * PI * f))); bracos(-28, 24 * e, -28, 24 * d)
def run(f): e, d = anda(f, .52, .38, .36, 26, (12, 4 * S(2 * PI * f), 8 * C(2 * PI * f)), .06 * (1 - C(4 * PI * (f - .19)))); bracos(6, 42 * e, 6, 42 * d)
LIVRE = {'walk': 2 * .40 / .55, 'run': 2 * .52 / .38}        # metros (do modelo) por ciclo, exatos
def talk(f): t = f * 2 * PI; corpo(3 * S(2 * t), 3 * S(t), 5 * S(t + .6), 1 + .02 * S(3 * t)); bracos(-8 + 20 * S(2 * t), 30 + 12 * S(t), -20 + 16 * S(2 * t + 1.9), 26 + 12 * C(t)); firmes(3 * S(2 * t), 3 * S(t), 5 * S(t + .6))
def wave(f): t = f * 2 * PI; corpo(0, -5 + 2 * S(2 * t), 0, 1 + .015 * S(2 * t)); bracos(52 + 24 * S(3 * t), 14, -32, 12); firmes(0, -5 + 2 * S(2 * t))
def sit(f): s = S(2 * PI * f); corpo(-7, 0, 0, 1 + .018 * s); bracos(-38 + 2 * s, 22); pes(62, 62, 12, 12)
ALT = {}
def pulo(f):
    ag, no = suave(0, .16, f) * (1 - suave(.16, .24, f)), suave(.18, .30, f) * (1 - suave(.72, .82, f)); at = suave(.78, .84, f) * (1 - suave(.86, 1, f))
    corpo(0, 0, 0, 1 - .22 * ag + .10 * no - .20 * at); bracos(-32 + 85 * no, 12); pes(18 * no, -14 * no, 6 * no, 6 * no); k = min(1, max(0, (f - .20) / .60)); ALT['z'] = 1.5 * 4 * k * (1 - k)
def voar(f): s = S(2 * PI * f); corpo(-4, 3 * S(2 * PI * f), 0, 1.0); PB['spine'].scale = (1.10, 1.08, 1.10); bracos(18 + 42 * S(4 * PI * f), 0); pes(10 * s, -10 * s, 8, 8); ALT['z'] = .9 + .16 * s
def susto(f): k = suave(0, .12, f) * (1 - suave(.7, 1, f)); corpo(-12 * k, 2 * S(f * 60) * k, 0, 1 + .13 * k); bracos(-32 + 88 * k, 12 + 10 * k); firmes(-12 * k, 2 * S(f * 60) * k); ALT['z'] = .28 * max(0, S(min(1, f / .3) * PI))
def olhar(f): g = suave(.08, .2, f) * (1 - suave(.42, .54, f)) - suave(.5, .62, f) * (1 - suave(.86, .97, f)); corpo(0, 0, 32 * g, 1 + .015 * S(4 * PI * f)); bracos(-32, 12); firmes(0, 0, 32 * g)
CL = dict(idle=(idle, 2.2), walk=(walk, .72), run=(run, .46), talk=(talk, 2.4), wave=(wave, 1.8), sit=(sit, 2.4), p_pulo=(pulo, 1.2), p_voar=(voar, 1.2), p_susto=(susto, 1.4), p_olhar=(olhar, 3.2))
def sola(ant):                                            # avanço do chão neste quadro: quanto andou o ponto que ESTAVA encostado (a sola rola do calcanhar pra ponta)
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); c = [(o.matrix_world @ v.co).copy() for v in e.data.vertices]; r = 0
    if ant: zm = min(k.z for k in ant); L = [i for i, k in enumerate(ant) if k.z < zm + .012]; r = sum(c[i].y - ant[i].y for i in L) / len(L)
    return c, r
def baixo(): bpy.context.view_layer.update(); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); return min((o.matrix_world @ v.co).z for v in e.data.vertices)
for b in PB: b.matrix_basis = Matrix()
CHAO = baixo(); Rs = PB['spine'].bone.matrix_local.to_3x3().inverted(); A.animation_data_create(); qa = {}
for nome, (fn, dur) in CL.items():
    ac = bpy.data.actions.new(nome); A.animation_data.action = ac; N = round(dur * FPS); xs = []; ant = None
    for i in range(N + 1):
        for b in PB: b.matrix_basis = Matrix()
        ALT['z'] = 0; fn(i / N); PB['spine'].location = Rs @ Vector((0, 0, ALT['z'] if nome in LIVRE else CHAO - baixo() + ALT['z']))      # pé sempre encostado no chão (menos no ar)
        bpy.context.view_layer.update(); ant, av = sola(ant); xs.append((round(baixo() - CHAO, 4), av))
        for b in PB:
            for c in ('location', 'rotation_quaternion', 'scale'): b.keyframe_insert(c, frame=i)
    qa[nome] = dict(chao=[min(x[0] for x in xs), max(x[0] for x in xs)], deslize_max=round(max(abs(x[1] - LIVRE.get(nome, 0) / N) for x in xs[1:]), 4), passada=round(LIVRE.get(nome, 0) / 2.044, 3))
    t = A.animation_data.nla_tracks.new(); t.name = nome; t.strips.new(nome, 0, ac); t.mute = True; A.animation_data.action = None
for b in PB: b.matrix_basis = Matrix()
H = max((o.matrix_world @ v.co).z for v in o.data.vertices) - CHAO; print('altura', round(H, 3)); [print(k, v) for k, v in qa.items()]
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', export_animation_mode='NLA_TRACKS', export_yup=True, export_materials='EXPORT', export_force_sampling=True, export_optimize_animation_size=False)
