"""Navios low-poly de 1904 em Blender → material/3d/{encouracado,torpedeiro}.glb
  blender -b --factory-startup -P tools/navios.py
Encouraçado pré-dreadnought no estilo do Mikasa (1902): casco com proa de esporão, 2 chaminés,
torres de 2 canhões na proa e na popa, 2 mastros com cesto de gávea e casamatas no costado.
Torpedeiro: casco baixo e fino, 2 chaminés finas, 1 mastro. Os materiais têm nome
(casco, conves, super, chamine, topo, canhao, mastro) para o index.html pintar cada marinha."""
import bpy, bmesh, math, os
from mathutils import Vector

DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(DIR, 'material', '3d')


def limpa():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def mat(nome, cor, rough=.6, metal=0.):
    m = bpy.data.materials.get(nome) or bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    return m


def obj(nome, me, m):
    o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); o.data.materials.append(m); return o


def caixa(nome, c, d, m, rot=0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector((v.co.x * d[0], v.co.y * d[1], v.co.z * d[2]))
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=__import__('mathutils').Matrix.Rotation(rot, 3, 'Z'))
    for v in bm.verts: v.co += Vector(c)
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); return obj(nome, me, m)


def cilindro(nome, c, r, h, m, eixo='Z', seg=14, rx=None):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=h)
    if rx: 
        for v in bm.verts: v.co.x *= rx
    import mathutils
    if eixo == 'X': bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=mathutils.Matrix.Rotation(math.pi / 2, 3, 'Y'))
    if eixo == 'Y': bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=mathutils.Matrix.Rotation(math.pi / 2, 3, 'X'))
    for v in bm.verts: v.co += Vector(c)
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); return obj(nome, me, m)


def casco(nome, L, B, alto, fundo, m_casco, m_conves, ponta=.18):
    """casco por seções: meia-boca w(x), proa afinada com esporão, popa arredondada"""
    n = 28; xs = [-L / 2 + L * i / n for i in range(n + 1)]
    def w(x):
        u = (x + L / 2) / L
        if u > 1 - ponta * 1.6: return B / 2 * max(.02, ((1 - u) / (ponta * 1.6)) ** .75)
        if u < .12: return B / 2 * (.55 + .45 * math.sin(u / .12 * math.pi / 2))
        return B / 2
    bm = bmesh.new(); secs = []
    for x in xs:
        hw = w(x); zt = alto + (.06 if x > L * .3 else 0)
        sec = [bm.verts.new((x, -hw, zt)), bm.verts.new((x, -hw * .8, fundo)), bm.verts.new((x, hw * .8, fundo)), bm.verts.new((x, hw, zt))]
        secs.append(sec)
    for a, b in zip(secs, secs[1:]):
        for i in range(3): bm.faces.new((a[i], b[i], b[i + 1], a[i + 1]))
    bm.faces.new(list(reversed(secs[0]))); bm.faces.new(secs[-1])
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); o = obj(nome, me, m_casco)
    # convés: tampa por cima
    bm = bmesh.new(); top = [bm.verts.new((x, -w(x) * .98, alto + (.06 if x > L * .3 else 0) + .002)) for x in xs] + [bm.verts.new((x, w(x) * .98, alto + (.06 if x > L * .3 else 0) + .002)) for x in reversed(xs)]
    bm.faces.new(top); me = bpy.data.meshes.new(nome + '_conves'); bm.to_mesh(me); obj(nome + '_conves', me, m_conves)
    return o


def exporta(nome):
    for o in bpy.context.scene.objects: o.select_set(o.type == 'MESH')
    bpy.context.view_layer.objects.active = [o for o in bpy.context.scene.objects if o.type == 'MESH'][0]
    bpy.ops.object.join()
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, nome + '.glb'), export_format='GLB', export_apply=True)


def materiais():
    return dict(casco=mat('casco', (.12, .13, .14)), conves=mat('conves', (.55, .42, .28), .8), super=mat('super', (.42, .45, .47)),
                chamine=mat('chamine', (.36, .38, .4)), topo=mat('topo', (.05, .05, .05)), canhao=mat('canhao', (.2, .21, .22), .4, .5),
                mastro=mat('mastro', (.3, .24, .18), .8))


# ---------------- encouraçado ----------------
limpa(); M = materiais()
casco('casco', 4.0, .72, .34, -.12, M['casco'], M['conves'])
caixa('super_meio', (.05, 0, .47), (1.5, .5, .26), M['super'])
caixa('ponte', (.82, 0, .7), (.34, .44, .22), M['super'])
caixa('ponte_teto', (.82, 0, .83), (.42, .52, .04), M['super'])
caixa('super_re', (-.85, 0, .62), (.3, .34, .16), M['super'])
for x in (.38, -.2):   # 2 chaminés ovais (Mikasa)
    cilindro('chamine', (x, 0, 1.0), .1, .66, M['chamine'], rx=1.35)
    cilindro('topo', (x, 0, 1.36), .102, .08, M['topo'], rx=1.35)
for x, s in ((1.32, 1), (-1.38, -1)):   # torres com 2 canhões
    cilindro('barbeta', (x, 0, .42), .2, .14, M['super'], seg=18)
    caixa('torre', (x, 0, .55), (.36, .3, .14), M['super'])
    for y in (-.065, .065): cilindro('canhao', (x + s * .4, y, .56), .026, .55, M['canhao'], eixo='X', seg=8)
for x in (.9, -.95):   # mastros com cesto de gávea
    cilindro('mastro', (x, 0, 1.25), .028, 1.55, M['mastro'], seg=8)
    cilindro('cesto', (x, 0, 1.25), .085, .1, M['super'], seg=12)
for x in (-.55, -.2, .15, .5):   # casamatas (canhões de 6 pol.) nos dois costados
    for s in (-1, 1):
        caixa('casamata', (x, s * .33, .27), (.16, .06, .1), M['super'])
        cilindro('canhao6', (x + .04, s * .42, .27), .016, .2, M['canhao'], eixo='Y', seg=6)
caixa('bote', (-.45, .18, .64), (.28, .1, .06), M['conves']); caixa('bote2', (-.45, -.18, .64), (.28, .1, .06), M['conves'])
exporta('encouracado')

# ---------------- torpedeiro ----------------
limpa(); M = materiais()
casco('casco', 2.4, .3, .16, -.08, M['casco'], M['conves'], ponta=.25)
caixa('ponte', (.55, 0, .25), (.2, .18, .14), M['super'])
for x in (.12, -.22):
    cilindro('chamine', (x, 0, .38), .045, .44, M['chamine'], seg=10)
    cilindro('topo', (x, 0, .61), .047, .05, M['topo'], seg=10)
cilindro('mastro', (.4, 0, .6), .015, .8, M['mastro'], seg=6)
for x in (-.55, -.85): cilindro('tubo', (x, 0, .22), .03, .3, M['canhao'], eixo='Y', seg=8)   # tubos de torpedo
cilindro('canhao', (.82, 0, .25), .015, .2, M['canhao'], eixo='X', seg=6)
exporta('torpedeiro')
print('ok')
