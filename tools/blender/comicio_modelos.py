# COMÍCIO — monta só o POVO (gente aleatória) da multidão; os personagens são os modelos originais do Green Path no Blender (base: personagem-simples, o mesmo corpo/esqueleto do Igor).
#   python tools/blender/comicio_modelos.py            (com o módulo bpy)  ou  blender -b -P tools/blender/comicio_modelos.py
# Cada boneco = 1 malha com pele + 1 textura 256×512 (metade de cima: o corpo pintado por POSIÇÃO 3D; metade de baixo: paleta dos acessórios).
# Saída: material/producao/comicio/<nome>.glb + comicio_elenco.blend. Frente do boneco = −Y, alto = +Z.
import bpy, bmesh, os, math, sys
import numpy as np
from mathutils import Vector, Matrix
from PIL import Image, ImageDraw, ImageFont
RAIZ = os.getcwd(); SAI = os.path.join(RAIZ, 'material/producao/comicio'); os.makedirs(SAI, exist_ok=True)
BASE = os.path.join(RAIZ, 'material/modelos/personagem-simples.glb')
T = 256
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)

def importar():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=BASE)
    for o in list(bpy.data.objects):
        if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
    arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
    ms = {o.name: o for o in bpy.data.objects if o.type == 'MESH'}
    h = ms['head']; bm = bmesh.new(); bm.from_mesh(h.data)                      # tira os óculos (material 'glass')
    gl = [i for i, m in enumerate(h.data.materials) if m and 'glass' in m.name]
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index in gl], context='FACES'); bm.to_mesh(h.data); bm.free()
    return arm, ms

# ── mapa de posição: pra cada texel, onde ele fica no corpo (x, y, z), a normal e a peça
def mapas(ms):
    pos = np.full((T, T, 3), np.nan); nor = np.zeros((T, T, 3)); peca = np.full((T, T), -1)
    for pi, nome in enumerate(('body', 'arms', 'head')):
        o = ms[nome]; me = o.data; me.calc_loop_triangles(); uv = me.uv_layers.active.data; M = o.matrix_world; N3 = M.to_3x3().inverted().transposed()
        for tr in me.loop_triangles:
            q = np.array([[uv[l].uv[0] * T, (1 - uv[l].uv[1]) * T] for l in tr.loops]); p = np.array([list(M @ me.vertices[v].co) for v in tr.vertices]); n = np.array((N3 @ tr.normal).normalized())
            x0, y0 = np.floor(q.min(0) - 1).astype(int); x1, y1 = np.ceil(q.max(0) + 1).astype(int)
            X, Y = np.meshgrid(np.arange(max(0, x0), min(T, x1)), np.arange(max(0, y0), min(T, y1)))
            d = (q[1, 0] - q[0, 0]) * (q[2, 1] - q[0, 1]) - (q[2, 0] - q[0, 0]) * (q[1, 1] - q[0, 1])
            if abs(d) < 1e-6 or X.size == 0: continue
            a = ((q[1, 0] - X - .5) * (q[2, 1] - Y - .5) - (q[2, 0] - X - .5) * (q[1, 1] - Y - .5)) / d
            b = ((q[2, 0] - X - .5) * (q[0, 1] - Y - .5) - (q[0, 0] - X - .5) * (q[2, 1] - Y - .5)) / d; c = 1 - a - b
            dentro = (a >= -.04) & (b >= -.04) & (c >= -.04); livre = dentro & (np.isnan(pos[Y, X, 0]) | ((a >= 0) & (b >= 0) & (c >= 0)))
            pp = a[..., None] * p[0] + b[..., None] * p[1] + c[..., None] * p[2]
            pos[Y[livre], X[livre]] = pp[livre]; nor[Y[livre], X[livre]] = n; peca[Y[livre], X[livre]] = pi
    return pos, nor, peca

def relevo():      # a textura original vira "sombra" (dobras, costuras): cada material dividido pelo próprio tom médio
    im = np.array(Image.open(os.path.join(RAIZ, 'material/modelos/personagem-simples.png')).convert('RGB')).astype(float) / 255
    r, g, b = im[..., 0], im[..., 1], im[..., 2]; lum = .3 * r + .59 * g + .11 * b
    pele = (r > g * 1.1) & (g > b) & (r > .42); jeans = b > r + .05; escuro = (lum < .28) & ~jeans; claro = ~(pele | jeans | escuro)
    s = np.ones((T, T))
    for m in (pele, jeans, escuro, claro): s[m] = lum[m] / max(.05, np.median(lum[m]))
    yy, xx = np.mgrid[0:T, 0:T]; estampa = claro & (yy < 103) & (((xx > 120) & (xx < 166) & (yy > 12) & (yy < 66)) | ((xx > 60) & (xx < 78) & (yy > 24) & (yy < 42)))
    s[estampa] = 1; s[claro] = 1 + (s[claro] - 1) * 1.7
    return np.clip(s, .45, 1.3), im, pele, escuro

# ── pintura: roupa = dict(pele, cabelo, camisa, calca, sapato, manga 'curta'|'longa'|'sem', bermuda, luva, extra=f(x,y,z,n,peca,cor))
def pintar(R, MP, REL):
    pos, nor, peca = MP; s, im, pele, escuro = REL
    x, y, z = pos[..., 0], pos[..., 1], pos[..., 2]; ax = np.abs(x); ok = peca >= 0
    cor = np.zeros((T, T, 3)); cor[:] = hexa(R['pele'])
    body, arms, head = peca == 0, peca == 1, peca == 2
    cor[body & (z > 1.085)] = hexa(R['camisa']); cor[body & (z <= 1.085)] = hexa(R['calca'])
    if R.get('bermuda'): cor[body & (z <= .55)] = hexa(R['pele']); cor[body & (z <= .24)] = hexa(R.get('meia', '#d8d4cc'))
    cor[body & (z > 1.70) & (np.hypot(x, y) < .085)] = hexa(R['pele'])
    cor[body & (z < .115)] = hexa(R['sapato'])
    man = {'sem': .2, 'curta': .47, 'longa': .79}[R.get('manga', 'curta')]
    cor[arms & (ax < man)] = hexa(R['camisa'])
    if R.get('luva'): cor[arms & (ax >= .79)] = hexa(R['luva'])
    cab = head & escuro; cor[cab] = hexa(R['cabelo'])
    # rosto: usa o desenho do rosto original (olhos, boca, nariz) tingido pelo tom de pele
    ro = head & ~escuro; base = np.array([.80, .60, .47]); cor[ro] = np.clip(im[ro] / base, .12, 1.35) * hexa(R['pele'])
    sombra = s.copy(); sombra[ro] = 1
    if R.get('barba'):
        b_ = ro & (z < 1.80) & (z > 1.69) & (y < .02) & ~((z > 1.762) & (z < 1.785) & (ax < .028)); cor[b_] = cor[b_] * .35 + hexa(R['barba']) * .65
    if R.get('extra'): R['extra'](x, y, z, nor, peca, cor, ok, sombra)
    ao = np.clip(.80 + .2 * np.clip((z - .1) / 1.2, 0, 1), 0, 1); ao[arms] = np.clip(1.02 - .1 * nor[..., 1][arms] * 0, 0, 1)
    out = cor * (sombra * np.where(np.isnan(ao), 1, ao))[..., None]
    out = np.clip(out, 0, 255)
    # borda: espalha a cor pra fora das ilhas (senão aparece costura)
    v = ok.copy()
    for _ in range(4):
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            m = np.roll(v, (dy, dx), (0, 1)) & ~v; out[m] = np.roll(out, (dy, dx), (0, 1))[m]; v |= m
    folha = np.zeros((2 * T, T, 3), np.uint8); folha[:T] = np.round(out / 255 * 31) / 31 * 255
    return folha

# ── paleta dos acessórios: 8 faixas de cor (16 px) na metade de baixo + um quadro de arte 128×128 (x 128–256, y 256–384)
class Acess:
    def __init__(s, arm, folha): s.arm, s.folha, s.cores, s.objs = arm, folha, {}, []
    def uv(s, cor):
        if cor not in s.cores:
            i = len(s.cores); s.cores[cor] = i; X, Y = (i % 4) * 32, T + (i // 4) * 32; c = hexa(cor); r = np.random.default_rng(i)
            s.folha[Y:Y + 32, X:X + 32] = np.clip(c * (.9 + .2 * r.random((32, 32, 1))), 0, 255)
        i = s.cores[cor]; return ((i % 4) * 32 + 2, T + (i // 4) * 32 + 2, 28)
    def malha(s, verts, faces, cor, osso, uvs=None, liso=False, pesos=None):
        me = bpy.data.meshes.new('ac'); me.from_pydata([tuple(v) for v in verts], [], faces); me.update(); ob = bpy.data.objects.new('ac', me); bpy.context.collection.objects.link(ob)
        ul = me.uv_layers.new(name='UVMap'); X, Y, L = s.uv(cor) if cor else (0, 0, 0)
        for p in me.polygons:
            p.use_smooth = liso
            for k, l in enumerate(p.loop_indices):
                if uvs is not None: u, v = uvs[me.loops[l].vertex_index]; ul.data[l].uv = ((128 + u * 127.5) / T, 1 - (T + (1 - v) * 127.5) / (2 * T))
                else: ul.data[l].uv = ((X + L * ((k * .37) % 1)) / T, 1 - (Y + L * ((k * .61) % 1)) / (2 * T))
        if pesos:
            for nome, f in pesos.items():
                g = ob.vertex_groups.new(name=nome)
                for v in me.vertices: g.add([v.index], max(0., min(1., f(v.co))), 'REPLACE')
        else: ob.vertex_groups.new(name=osso).add(range(len(me.vertices)), 1., 'REPLACE')
        s.objs.append(ob); return ob
    def caixa(s, c, t, cor, osso, rot=None):
        v = [Vector((sx * t[0] / 2, sy * t[1] / 2, sz * t[2] / 2)) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        if rot: R = Matrix.Rotation(rot[0], 3, 'X') @ Matrix.Rotation(rot[1], 3, 'Y') @ Matrix.Rotation(rot[2], 3, 'Z'); v = [R @ q for q in v]
        return s.malha([q + Vector(c) for q in v], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], cor, osso)
    # superfície de revolução em volta do eixo z: perfil [(raio, z)], abertura na frente em graus, elipse
    def torno(s, c, perfil, cor, osso, seg=12, abre=0, ell=(1, 1), arte=False, pesos=None, dobras=0, tampa=False):
        vs, uv, fs = [], [], []; n = seg + 1 if abre else seg; a0 = -math.pi / 2 + math.radians(abre) / 2; tot = 2 * math.pi - math.radians(abre)
        for j, (r, z) in enumerate(perfil):
            for i in range(n):
                a = a0 + tot * i / seg; rr = r * (1 + dobras * (j / max(1, len(perfil) - 1)) * (1 if i % 2 else -1))
                vs.append(Vector((c[0] + math.cos(a) * rr * ell[0], c[1] + math.sin(a) * rr * ell[1], c[2] + z))); uv.append((i / seg, 1 - j / (len(perfil) - 1)))
        for j in range(len(perfil) - 1):
            for i in range(seg):
                a, b = j * n + i, j * n + (i + 1) % n; fs.append((a, a + n, b + n, b))
        return s.malha(vs, fs, None if arte else cor, osso, uv if arte else None, liso=True, pesos=pesos)

def exportar(nome, cfg):
    arm, ms = importar(); MP = mapas(ms); REL = relevo(); folha = pintar(cfg, MP, REL); A = Acess(arm, folha)
    for o in ms.values():
        for l in o.data.uv_layers.active.data: l.uv = (l.uv[0], .5 + l.uv[1] / 2)
    if cfg.get('forma'):
        for o in ms.values():
            Mi = o.matrix_world.inverted()
            for v in o.data.vertices: v.co = Mi @ Vector(cfg['forma'](*(o.matrix_world @ v.co), o.name))
    if cfg.get('pecas'): cfg['pecas'](A)
    img = Image.fromarray(folha); cam = os.path.join(SAI, 'tex_' + nome + '.png'); img.save(cam)
    mat = bpy.data.materials.new(nome); mat.use_nodes = True; mat.use_backface_culling = False; nt = mat.node_tree; b = nt.nodes['Principled BSDF']; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(cam); t.interpolation = 'Closest'
    nt.links.new(t.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 1
    for o in A.objs:                                                          # acessórios: mesmo espaço/pai do corpo
        o.parent = arm; o.matrix_world = Matrix.Identity(4); m = o.modifiers.new('Armature', 'ARMATURE'); m.object = arm
    todos = list(ms.values()) + A.objs
    for o in todos: o.data.materials.clear(); o.data.materials.append(mat); [setattr(p, 'material_index', 0) for p in o.data.polygons]
    bpy.ops.object.select_all(action='DESELECT')
    for o in todos: o.select_set(True)
    bpy.context.view_layer.objects.active = ms['body']; bpy.ops.object.join(); ms['body'].name = nome
    ms['body'].select_set(True); arm.select_set(True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(SAI, nome + '.glb'), use_selection=True, export_animations=False, export_yup=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(SAI, nome + '.blend'), compress=True)
    print('OK', nome, len(ms['body'].data.polygons), 'faces')

# ───────────────────────── ELENCO ─────────────────────────
C = 'spine.005'; PEITO = 'spine.003'
def listras(cores, h):
    def f(x, y, z, n, p, cor, ok, s):
        m = ((p == 0) & (z > 1.085)) | ((p == 1) & (np.abs(x) < .47)); q = np.where(p == 1, np.abs(x), z); k = (np.floor(np.nan_to_num(q) / h) % len(cores)).astype(int)
        for i, c in enumerate(cores): cor[m & (k == i)] = hexa(c)
    return f
def terno(gravata, camisa='#e8e6e0'):
    def f(x, y, z, n, p, cor, ok, s):
        fr = (p == 0) & (y < 0) & (z > 1.12); lap = np.abs(x) < np.clip((z - 1.22) * .22, 0, .1); cor[fr & lap] = hexa(camisa)
        cor[fr & (np.abs(x) < .02 + .016 * np.clip((1.6 - z) / .3, 0, 1)) & (z > 1.24) & (z < 1.68)] = hexa(gravata)
        bor = fr & (np.abs(np.abs(x) - np.clip((z - 1.22) * .22, 0, .1)) < .008) & (z > 1.24); cor[bor] *= .4
        cor[(p == 1) & (np.abs(x) > .76) & (np.abs(x) < .8)] = hexa(camisa)
    return f
def cabelo_liso(cor, comp=.0, larg=.128):          # casca de cabelo por cima da cabeça
    def f(A):
        A.torno((0, .012, 1.93), [(.0, .148), (.07, .135), (.112, .095), (larg, .03), (larg + .002, -.05 - comp * .4), (larg - .008 + comp * .1, -.11 - comp)], cor, C, seg=11, abre=125, ell=(1, 1.12), dobras=.04)
    return f
def bone(cor, aba, tras=False):
    def f(A):
        A.torno((0, 0, 1.955), [(.0, .115), (.07, .10), (.118, .055), (.127, 0), (.125, -.02)], cor, C, seg=10, ell=(1, 1.15)); s = 1 if tras else -1
        A.malha([(-.09, s * .11, 1.955), (.09, s * .11, 1.955), (.075, s * .23, 1.935), (0, s * .255, 1.935), (-.075, s * .23, 1.935)], [(0, 1, 2, 3, 4)], aba, C)
    return f
def palha(A): A.torno((0, 0, 1.96), [(.0, .115), (.1, .11), (.122, .0), (.26, -.025)], '#d8bd78', C, seg=12, ell=(1, 1.08)); A.torno((0, 0, 1.96), [(.121, .035), (.127, .0)], '#6a2a22', C, seg=12, ell=(1, 1.08))
def gorro(cor, faixa): 
    def f(A): A.torno((0, .005, 1.945), [(.0, .15), (.06, .135), (.112, .08), (.128, .02)], cor, C, seg=10, ell=(1, 1.13)); A.torno((0, .005, 1.945), [(.133, .03), (.135, -.012)], faixa, C, seg=10, ell=(1, 1.13)); A.torno((0, .005, 2.1), [(.0, .035), (.03, .015), (.03, -.01), (0, -.02)], faixa, C, seg=6)
    return f
def saia(cor, z0=1.12, z1=.62): 
    def f(A): A.torno((0, -.01, 0), [(.245, z0), (.262, (z0 + z1) / 2), (.31, z1)], cor, 'spine', seg=12, ell=(1.0, .84), dobras=.04,
        pesos={'spine': lambda c: 1 if c.z > .95 else .5, 'thigh.L': lambda c: 0 if c.z > .95 else (.5 if c.x > .02 else .1), 'thigh.R': lambda c: 0 if c.z > .95 else (.5 if c.x < -.02 else .1)})
    return f
def oculos(cor): 
    def f(A):
        for sx in (-1, 1): A.caixa((sx * .042, -.138, 1.868), (.058, .012, .036), cor, C); A.caixa((sx * .1, -.06, 1.872), (.008, .15, .01), cor, C)
        A.caixa((0, -.14, 1.872), (.03, .01, .008), cor, C)
    return f
def crespo(cor, r=.19):
    def f(A):
        A.torno((0, .03, 1.95), [(.0, r * .95), (r * .55, r * .82), (r * .92, r * .42), (r, 0), (r * .9, -r * .42), (r * .6, -r * .62)], cor, C, seg=11, abre=95, dobras=.07)
    return f
def soma(*fs):
    def f(A): [g(A) for g in fs]
    return f
PELES = ['#c99a76', '#a8744f', '#7a4c33', '#e0b596', '#5c3826', '#d6a583']
gordo = lambda k: (lambda x, y, z, n: (x * (1 + k * math.exp(-((z - 1.22) / .3) ** 2)) if n == 'body' else x, y - (k * .45 * math.exp(-((z - 1.25) / .2) ** 2) * (1 if y < 0 else -.3)) if n == 'body' else y, z))
ELENCO = {
  'povo01': dict(pele=PELES[0], cabelo='#3a261a', camisa='#d8d2c2', calca='#3a4a6c', sapato='#2a2320', pecas=bone('#a83232', '#7a2020')),
  'povo02': dict(pele=PELES[2], cabelo='#120e0c', camisa='#e0b23a', calca='#2c2c30', sapato='#e6e4de', pecas=crespo('#17110e')),
  'povo03': dict(pele=PELES[3], cabelo='#5a3a20', camisa='#7a3f63', calca='#7a3f63', sapato='#3a2a22', manga='curta', pecas=soma(cabelo_liso('#5a3a20', .17), saia('#7a3f63'))),
  'povo04': dict(pele=PELES[1], cabelo='#1c1614', camisa='#c8c8c4', calca='#54452f', sapato='#2a1c14', extra=listras(['#c8c8c4', '#2f4f7a'], .07), pecas=palha, barba='#1c1614'),
  'povo05': dict(pele=PELES[4], cabelo='#0f0c0b', camisa='#2f6a4a', calca='#22262e', sapato='#d4d0c8', manga='sem', bermuda=1),
  'povo06': dict(pele=PELES[5], cabelo='#8a8780', camisa='#8a7a5c', calca='#4a4238', sapato='#1c1816', manga='longa', barba='#a8a49c', pecas=oculos('#141414'), forma=gordo(.3)),
  'povo07': dict(pele=PELES[1], cabelo='#241812', camisa='#efe9dc', calca='#a03838', sapato='#241812', pecas=soma(cabelo_liso('#241812', .24, .132), saia('#a03838', 1.1, .5))),
  'povo08': dict(pele=PELES[0], cabelo='#a8763a', camisa='#3a3a40', calca='#6a6a66', sapato='#101012', manga='longa', pecas=gorro('#38424f', '#c8c4b8')),
  'povo09': dict(pele=PELES[2], cabelo='#15100e', camisa='#d0d4da', calca='#1f2733', sapato='#121212', manga='longa', extra=terno('#8a2a2a'), pecas=oculos('#1a1a1a')),
  'povo10': dict(pele=PELES[3], cabelo='#b8963e', camisa='#4a86a8', calca='#d6cfbe', sapato='#5a3a24', bermuda=1, extra=listras(['#4a86a8', '#4a86a8', '#f0ece0'], .06), pecas=bone('#e8e4d8', '#4a86a8', True)),
}
if __name__ == '__main__':
    q = [a for a in sys.argv[1:] if a in ELENCO] or list(ELENCO)
    for nome in q: exportar(nome, ELENCO[nome])
