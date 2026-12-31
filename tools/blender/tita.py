# TITÃ VERDE (31/12, teste do diretor): um titã nosso. Pernas, mãos e animações: George, do Animated Mech Pack do Quaternius (CC0).
# O resto é modelado aqui: cabeça de caracal, refletor de estádio no ombro, núcleo em losango, coroa de antena nas costas.
#   python tools/blender/tita.py <pasta com src/ do pacote>     → material/producao/personagens/tita/exports/tita.glb (+ tita_clipes.glb)
import bpy, bmesh, sys, os, math, random, numpy as np
from mathutils import Vector as V3, Matrix, Euler
from mathutils.bvhtree import BVHTree
from PIL import Image, ImageDraw, ImageFont
SRC = sys.argv[-1]; RZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); PA = RZ + '/material/producao/personagens/tita'; TX = PA + '/tex'; os.makedirs(TX, exist_ok=True); os.makedirs(PA + '/exports', exist_ok=True)
G = SRC + '/src/Animated Mech Pack - March 2021/'; rnd = random.Random(7); rad = math.radians
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=G + 'FBX/George.fbx')
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); ge = next(o for o in bpy.data.objects if o.type == 'MESH')
if '--clipes' in sys.argv or not os.path.exists(PA + '/exports/tita_clipes.glb'):
    for a in list(bpy.data.actions):
        if a.name.count('|') > 1: bpy.data.actions.remove(a)
    bpy.ops.export_scene.gltf(filepath=PA + '/exports/tita_clipes.glb', export_animations=True)
# ── texturas pintadas (128 px, paleta curta)
def tx_chapa(nome, base, gasto, sujo, sem, paineis=True):
    r = np.random.default_rng(sem); n = 128; a = np.ones((n, n, 3)) * np.array(base, float); a *= (1 + .10 * (r.random((n // 4, n // 4)).repeat(4, 0).repeat(4, 1) - .5))[..., None]; a *= (1 + .08 * (r.random((n, n)) - .5))[..., None]
    i = Image.fromarray(np.clip(a, 0, 255).astype('uint8')); d = ImageDraw.Draw(i); q = lambda c, k: tuple(int(min(255, v * k)) for v in c)
    if paineis:
        for x in (0, 43, 86): d.line((x, 0, x, n), fill=q(base, .45)); d.line((x + 1, 0, x + 1, n), fill=q(base, 1.28))
        for y in (0, 38, 80): d.line((0, y, n, y), fill=q(base, .45)); d.line((0, y + 1, n, y + 1), fill=q(base, 1.28))
        for x in (4, 38, 48, 81, 91, 123):
            for y in (5, 33, 43, 75, 85, 122): d.rectangle((x, y, x + 1, y + 1), fill=q(base, .5)); d.point((x, y), fill=q(base, 1.5))
        for k in range(4): x, y = (6 + 43 * (k % 3), 46 + 40 * (k // 3)); d.rectangle((x + 8, y + 6, x + 26, y + 18), fill=q(base, .55)); [d.line((x + 9, y + 8 + j * 3, x + 25, y + 8 + j * 3), fill=q(base, .30)) for j in range(4)]
    for _ in range(46): x, y = r.integers(0, n, 2); w, h = r.integers(1, 6), r.integers(1, 4); d.rectangle((x, y, x + w, y + h), fill=tuple(gasto)); d.line((x, y + h + 1, x + w, y + h + 1), fill=q(base, .5))
    for _ in range(30): x, y, h = r.integers(0, n), r.integers(0, n), r.integers(6, 34); d.line((x, y, x, y + h), fill=q(sujo, .8 + .4 * r.random()))
    i.save(f'{TX}/{nome}.png')
tx_chapa('verde', (66, 98, 58), (138, 148, 130), (40, 52, 32), 3); tx_chapa('aco', (74, 82, 78), (134, 142, 136), (54, 44, 32), 5); tx_chapa('preto', (40, 45, 43), (74, 82, 78), (26, 28, 26), 9, False)
i = Image.open(TX + '/preto.png'); d = ImageDraw.Draw(i); [(d.line((0, y, 128, y), fill=(16, 18, 17)), d.line((0, y + 1, 128, y + 1), fill=(17, 20, 19)), d.line((0, y + 3, 128, y + 3), fill=(66, 74, 70))) for y in range(0, 128, 8)]; i.save(TX + '/preto.png')
Image.new('RGB', (16, 16), (182, 196, 172)).save(TX + '/osso.png')
i = Image.new('RGB', (128, 64), (66, 98, 58)); d = ImageDraw.Draw(i); f = ImageFont.load_default(40); d.rectangle((0, 0, 127, 63), outline=(30, 52, 26), width=3); d.text((8, 6), 'TGP', font=f, fill=(206, 226, 190)); d.rectangle((94, 10, 118, 53), fill=(206, 226, 190)); [d.polygon([(94, 10 + k * 15), (118, 10 + k * 15 + 8), (118, 10 + k * 15 + 15), (94, 10 + k * 15 + 7)], fill=(30, 52, 26)) for k in range(3)]
[d.rectangle((x, y, x + 3, y + 2), fill=(90, 96, 88)) for x, y in [(rnd.randrange(124), rnd.randrange(60)) for _ in range(26)]]; i.save(TX + '/placa.png')
g = np.asarray(Image.open(G + 'Textures/George_Texture.png').convert('RGB').resize((256, 256), Image.BOX)).astype(float) / 255   # textura do George repintada: laranja vira aço escuro, verde fica militar, risco branco vira verde claro
mx, mn = g.max(2), g.min(2); sat = (mx - mn) / (mx + 1e-6); lum = g.mean(2); lar = (g[..., 0] > g[..., 1] * 1.25) & (sat > .35); ver = (g[..., 1] > g[..., 0] * 1.05) & (sat > .12); o = np.stack([lum * .62, lum * .70, lum * .64], 2); o[ver] = np.stack([lum * .56, lum * .82, lum * .48], 2)[ver]; o[lar] = np.stack([lum * .46, lum * .52, lum * .46], 2)[lar]; Image.fromarray((np.clip(o, 0, 1) * 255).astype('uint8')).save(TX + '/george.png')
# ── ossos: ombro pra fora e braço 1,28× (sem mexer na direção de nenhum osso, pra animação do pacote continuar valendo)
ES, DX = 1.28, V3((.72, -.02, .10)); Hc = V3((0, -.36, 5.22)); KH = 1.16; bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); eb = arm.data.edit_bones; OMB = {}
for s, k in (('L', 1), ('R', -1)):
    o = eb['UpperArm.' + s].head.copy(); n = o + V3((DX.x * k, DX.y, DX.z)); OMB[s] = (o, n); L = [b for b in eb if b.name.endswith('.' + s) or b.name.endswith('.' + s + '_end')]; L = [b for b in L if any(b.name.startswith(q) for q in ('UpperArm', 'LowerArm', 'Palm', 'Pinky', 'Ring', 'Index', 'Thumb'))]
    for b in L: b.use_connect = False
    P = {b.name: (n + (b.head - o) * ES, n + (b.tail - o) * ES) for b in L}
    for b in L: b.head, b.tail = P[b.name]
def novo(n, p, pai, t=(0, 0, .4)): b = eb.new(n); b.head = V3(p); b.tail = V3(p) + V3(t); b.parent = eb[pai]; return b
dh = Hc - eb['Head'].head; eb['Head'].use_connect = False; eb['Head'].translate(dh)
novo('Queixo', Hc + V3((0, .02, .04)), 'Head'); novo('Halo', (0, 1.12, 4.55), 'Chest')
for s, k in (('L', 1), ('R', -1)): novo('Orelha.' + s, Hc + V3((.27 * k, .14, .52)) * KH, 'Head'); novo('Torre.' + s, (1.02 * k, .55, 5.02), 'Chest')
for s, k in (('L', 1), ('R', -1)): novo('Casulo.' + s, (.62 * k, 1.02, 4.62), 'Chest')
for n, p in (('PetalaU', (0, -1.02, 5.04)), ('PetalaD', (0, -1.02, 3.56))): novo(n, p, 'Chest', (0, 0, .2))
novo('PetalaL', (.54, -1.02, 4.30), 'Chest', (0, 0, .2)); novo('PetalaR', (-.54, -1.02, 4.30), 'Chest', (0, 0, .2))
_a, _h = eb['LowerArm.L'].head.copy(), eb['PalmR.L'].head.copy(); PUN = _a + (_h - _a) * .62 + V3((0, -.62, .02))
for i in range(7): novo('Leque%d' % i, PUN, 'LowerArm.L', (0, 0, .3))
_a, _h = eb['LowerArm.R'].head.copy(), eb['PalmR.R'].head.copy(); LAM = _a + (_h - _a) * .80 + V3((0, 0, .34)); novo('Lamina', LAM, 'LowerArm.R', (0, 0, .3))
bpy.ops.object.mode_set(mode='OBJECT')
# ── peças
MS, PC = [], []                                                            # PC: (verts, faces, material, pesos por vértice, uvs ou None, destaque por face)
def peca(bm, mat, osso, m=None, uv=None):
    if m: bm.transform(m)
    bm.verts.ensure_lookup_table(); bm.faces.ensure_lookup_table(); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); PC.append([[v.co.copy() for v in bm.verts], [[v.index for v in f.verts] for f in bm.faces], mat, [osso if isinstance(osso, dict) else {osso: 1}] * len(bm.verts), None, [f.tag for f in bm.faces], uv]); bm.free(); return PC[-1]
def T(p=(0, 0, 0), r=(0, 0, 0)): return Matrix.Translation(V3(p)) @ Euler([rad(a) for a in r]).to_matrix().to_4x4()
def bisel(bm, b):
    if b: antes = set(bm.faces); r = bmesh.ops.bevel(bm, geom=list(bm.edges), offset=b, segments=1, affect='EDGES', profile=.5); [setattr(f, 'tag', True) for f in r['faces']]
def cx(osso, mat, p, d, r=(0, 0, 0), b=.05, topo=(1, 1), tm=None, desl=(0, 0)):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts:
        kx, ky = topo if v.co.z > 0 else (1, 1); ox, oy = desl if v.co.z > 0 else (0, 0); v.co = V3((v.co.x * d[0] * kx + ox, v.co.y * d[1] * ky + oy, v.co.z * d[2]))
    bisel(bm, b); return peca(bm, mat, osso, (tm or Matrix()) @ T(p, r))
def cil(osso, mat, a, b, r0, r1=None, n=8, tm=None, tampa=True, giro=0):
    a, b = V3(a), V3(b); d = b - a; bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=tampa, segments=n, radius1=r0, radius2=r0 if r1 is None else r1, depth=d.length); q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); return peca(bm, mat, osso, (tm or Matrix()) @ Matrix.Translation((a + b) / 2) @ q @ Matrix.Rotation(giro, 4, 'Z'))
def loft(osso, mat, R, b=0, tampa=True, tm=None):
    bm = bmesh.new(); L = [[bm.verts.new(p) for p in r] for r in R]; n = len(R[0])
    for a, c in zip(L, L[1:]): [bm.faces.new((a[i], a[(i + 1) % n], c[(i + 1) % n], c[i])) for i in range(n)]
    if tampa: bm.faces.new(L[0][::-1]); bm.faces.new(L[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bisel(bm, b); return peca(bm, mat, osso, tm)
def prisma(osso, mat, pts, y0, y1, b=0, esc=1, tm=None):                    # polígono (x, z) puxado de y0 a y1 (esc = tamanho da face da frente, y1)
    cx_, cz_ = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts); return loft(osso, mat, [[(x, y0, z) for x, z in pts], [(cx_ + (x - cx_) * esc, y1, cz_ + (z - cz_) * esc) for x, z in pts]], b, tm=tm)
def tubo(ossoA, ossoB, mat, pts, r, n=5):                                   # mangueira: começa num osso e termina noutro
    P = [V3(p) for p in pts]; C = []
    for k in range(13): t = k / 12 * (len(P) - 1); i = min(int(t), len(P) - 2); u = t - i; p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]; C.append(.5 * ((2 * p1) + (p2 - p0) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (3 * p1 - p0 - 3 * p2 + p3) * u ** 3))
    R = []; W = []
    for k, c in enumerate(C):
        d = (C[min(k + 1, 12)] - C[max(k - 1, 0)]).normalized(); a = d.cross(V3((0, 0, 1)) if abs(d.z) < .9 else V3((1, 0, 0))).normalized(); e = d.cross(a); R.append([c + (a * math.cos(q) + e * math.sin(q)) * r for q in [6.2832 * j / n for j in range(n)]]); W += [{ossoA: 1 - k / 12, ossoB: k / 12} if ossoA != ossoB else {ossoA: 1}] * n
    p = loft(ossoA, mat, R); p[3] = W; return p
def dois(f):
    for s, k in (('L', 1), ('R', -1)):
        n = len(PC); f(s, V3((1, 1, 1)))
        if k < 0:
            for p in PC[n:]: p[0] = [V3((-v.x, v.y, v.z)) for v in p[0]]; p[1] = [q[::-1] for q in p[1]]
C, H, B = 'Chest', 'Head', 'Body'; hx = lambda hw, hd, z, y=0, c=.30: [(hw - hw * c, y - hd, z), (hw, y - hd + hd * c * 1.4, z), (hw, y + hd - hd * c, z), (hw - hw * c, y + hd, z), (-hw + hw * c, y + hd, z), (-hw, y + hd - hd * c, z), (-hw, y - hd + hd * c * 1.4, z), (-hw + hw * c, y - hd, z)]
# tronco: cintura fina de mola e pistão, peito em V largo
loft('Torso', 'preto', [hx(.46, .40, z, .06) for z in (2.55, 2.72, 2.72, 2.92, 2.92, 3.12)] if 0 else [hx(.50, .42, 2.50, .04), hx(.44, .38, 2.95, .06), hx(.52, .42, 3.40, .08)])
for z, w in ((2.66, .60), (2.90, .56), (3.14, .62)): loft('Torso', 'aco', [hx(w, .48, z - .07, .05), hx(w + .03, .50, z, .05), hx(w, .48, z + .07, .05)])
loft(C, 'aco', [hx(.66, .52, 3.28, .10), hx(.98, .68, 3.72, .08), hx(1.34, .80, 4.42, .10), hx(1.38, .78, 4.80, .14), hx(1.02, .60, 5.10, .20)], .05)
def pel(s, _):
    prisma(C, 'verde', [(.30, 4.92), (1.20, 4.98), (1.34, 4.50), (1.08, 4.02), (.52, 3.80), (.40, 4.10), (.58, 4.36)], -.52, -.92, .05, .92)       # peitoral
    prisma(C, 'verde', [(.42, 3.66), (.98, 3.94), (.88, 3.56), (.56, 3.30), (.26, 3.30)], -.44, -.72, .04, .9)                                    # costela
    for k in range(3): cx(C, 'brilho_linha', (.92 - .02 * k, -.915, 4.20 + .11 * k), (.42 + .05 * k, .05, .045), (0, 14, 0), 0)                      # guelras acesas
    cx(C, 'aco', (1.12, .02, 5.02), (.70, 1.05, .20), (0, 12, 0), .06); cx(C, 'verde', (.70, .10, 5.20), (.34, .95, .34), (0, -22, 0), .06)          # gola
    tubo('Torso', C, 'preto', [(.42, -.34, 2.62), (.72, -.62, 2.95), (.74, -.60, 3.40)], .065); tubo('Torso', C, 'preto', [(.52, .42, 2.62), (.84, .52, 3.0), (.80, .50, 3.5)], .08)
    cil(C, 'aco', (.86, .40, 3.55), (.58, .30, 3.0), .10, .10, 6)
dois(pel); p = cx(C, 'placa', (.80, -.935, 4.70), (.48, .02, .22), b=0); p[4] = 'placa'
los = lambda w, h: [(0, 4.30 + h), (w, 4.30), (0, 4.30 - h), (-w, 4.30)]
prisma(C, 'aco', los(.54, .74), -.60, -1.00, .03, .92); prisma(C, 'preto', los(.42, .60), -.98, -1.03, 0, .96); prisma(C, 'brilho_nucleo', los(.33, .48), -1.0, -1.10, 0, .62)
for a in (1, -1): cx(C, 'aco', (0, -1.09, 4.30), (.06, .07, .94), (0, 0, 0) if a > 0 else (0, 90, 0), .0) if a > 0 else cx(C, 'aco', (0, -1.09, 4.30), (.66, .07, .06), b=0)
cx(C, 'brilho_linha', (0, -.665, 3.42), (.09, .10, .42), b=0)
# costas: motor, quatro escapes, coroa de antena (gira)
cx(C, 'verde', (0, .98, 4.30), (1.30, .50, 1.15), b=.08, topo=(.8, .8)); cx(C, 'preto', (0, 1.24, 4.26), (.80, .10, .70), b=.03)
def esc(s, _):
    for x, h in ((.52, .82), (.82, .60)): cil(C, 'aco', (x, 1.02, 4.62), (x + .06, 1.18, 5.0 + h), .13, .15, 8); cil(C, 'preto', (x + .06, 1.18, 5.0 + h), (x + .065, 1.19, 5.03 + h), .11, .11, 8)
dois(esc); yH = 1.42; cil(C, 'aco', (0, 1.15, 4.55), (0, yH + .06, 4.55), .20, .20, 8); hz = V3((0, yH, 4.55))
for k in range(8): a = k * math.pi / 4; cil('Halo', 'aco', hz, hz + V3((math.cos(a), 0, math.sin(a))) * 1.92, .035, .035, 4)
for k in range(16):
    a0, a1 = [(k + q) * math.pi / 8 for q in (.06, .94)]; ar = lambda r0, r1, y0, y1: [[V3((math.cos(a) * r, y, math.sin(a) * r)) + hz for r, y in ((r0, y0), (r1, y0), (r1, y1), (r0, y1))] for a in (a0, (a0 + a1) / 2, a1)]
    loft('Halo', 'aco', ar(1.86, 2.10, -.09, .09)); loft('Halo', 'brilho_halo', ar(1.93, 2.02, -.115, .115)) if k % 4 != 3 else None
    a = k * math.pi / 8; L = .95 if k % 4 == 0 else .50 if k % 2 == 0 else .24; cil('Halo', 'aco', hz + V3((math.cos(a), 0, math.sin(a))) * 2.05, hz + V3((math.cos(a), 0, math.sin(a))) * (2.10 + L), .065, .02, 4)
    if k % 4 == 0: cx('Halo', 'brilho_halo', hz + V3((math.cos(a), 0, math.sin(a))) * (2.12 + L), (.09, .09, .09), (0, 45, 0), 0)
# pescoço e cabeça de caracal
cil('Neck', 'preto', (0, .02, 4.90), Hc + V3((0, .06, .10)), .30, .24, 8); [tubo(C, H, 'preto', [(.30 * k, -.32, 4.95), (.36 * k, -.52, 5.12), (.24 * k, -.34, 5.34)], .045, 4) for k in (1, -1)]
q = lambda x, y, z: tuple(Hc + V3((x, y, z)))
def an(hw, z0, z1, y, c=.10, cb=.10): return [q(hw - c, y, z1), q(hw, y, z1 - c), q(hw, y, z0 + cb), q(hw - cb, y, z0), q(-hw + cb, y, z0), q(-hw, y, z0 + cb), q(-hw, y, z1 - c), q(-hw + c, y, z1)]
loft(H, 'verde', [an(.30, .10, .56, .42), an(.41, .06, .68, .20), an(.43, .06, .66, -.10), an(.36, .10, .54, -.36)], .03)                             # crânio
loft(H, 'verde', [an(.25, .12, .47, -.34, .10, .04), an(.20, .14, .34, -.62, .08, .03), an(.15, .15, .29, -.74, .06, .02)], .02)                       # focinho
prisma(H, 'preto', [(Hc.x - .10, Hc.z + .31), (Hc.x + .10, Hc.z + .31), (Hc.x + .05, Hc.z + .20), (Hc.x - .05, Hc.z + .20)], Hc.y - .70, Hc.y - .79)    # nariz
loft('Queixo', 'aco', [[q(-.27, -.12, -.02), q(.27, -.12, -.02), q(.29, -.12, .10), q(-.29, -.12, .10)], [q(-.20, -.42, -.05), q(.20, -.42, -.05), q(.21, -.42, .09), q(-.21, -.42, .09)], [q(-.11, -.66, .0), q(.11, -.66, .0), q(.13, -.66, .10), q(-.13, -.66, .10)]], .02)
loft(H, 'brilho_boca', [[q(-.24, -.10, .10), q(.24, -.10, .10), q(.24, -.10, .15), q(-.24, -.10, .15)], [q(-.11, -.60, .105), q(.11, -.60, .105), q(.11, -.60, .15), q(-.11, -.60, .15)]])
def cab(s, _):
    prisma(H, 'brilho_olho', [(.10, Hc.z + .39), (.335, Hc.z + .50), (.35, Hc.z + .44), (.24, Hc.z + .36)], Hc.y - .34, Hc.y - .405)
    prisma(H, 'aco', [(.06, Hc.z + .45), (.36, Hc.z + .60), (.42, Hc.z + .52), (.32, Hc.z + .475), (.09, Hc.z + .375)], Hc.y - .28, Hc.y - .47, .012)    # sobrancelha
    cx(H, 'preto', q(.165, -.50, .315), (.05, .34, .05), (18, 0, 12), 0)                                                                        # risco da lágrima do caracal
    prisma(H, 'aco', [(.30, Hc.z + .30), (.50, Hc.z + .34), (.60, Hc.z + .10), (.44, Hc.z - .04), (.30, Hc.z + .06)], Hc.y + .12, Hc.y - .26, .02, .86)    # bochecha
    for k in range(2): cx(H, 'brilho_linha', q(.45, -.265, .10 + .09 * k), (.14, .02, .03), (0, 18, 0), 0)
    for k in range(4): cil(H, 'osso', q(.175 - .03 * k, -.36 - .10 * k, .15), q(.175 - .03 * k, -.37 - .10 * k, .03 if k != 3 else -.03), .030, .004, 4)
    for k in range(3): cil('Queixo', 'osso', q(.165 - .03 * k, -.40 - .09 * k, .08), q(.165 - .03 * k, -.40 - .09 * k, .16), .024, .004, 4)
    e = 'Orelha.' + s; o = Hc + V3((.27, .14, .52)); tm = T(o, (6, 16, -14))
    prisma(e, 'verde', [(-.17, 0), (.19, 0), (.17, .34), (.05, .86), (-.02, .86), (-.15, .34)], .09, -.06, .02, .92, tm); prisma(e, 'preto', [(-.10, .06), (.12, .06), (.11, .32), (.03, .70), (.0, .70), (-.09, .32)], -.05, -.075, 0, 1, tm); prisma(e, 'brilho_linha', [(-.03, .12), (.05, .12), (.03, .56), (.0, .56)], -.07, -.09, 0, 1, tm)
    cil(e, 'preto', (.015, .01, .82), (.05, .06, 1.34), .035, .008, 4, tm); cil(e, 'preto', (.015, .01, .82), (-.04, .05, 1.18), .025, .008, 4, tm); cx(e, 'brilho_linha', (.05, .06, 1.36), (.05, .05, .05), b=0, tm=tm)
dois(cab)
for p in PC:
    if any(k in ('Head', 'Queixo', 'Orelha.L', 'Orelha.R') for k in p[3][0]): p[0] = [Hc + (v - Hc) * KH for v in p[0]]
# ombro: ombreira grossa + torre de refletor de estádio
def omb(s, _):
    n = V3((abs(OMB['L'][1].x), OMB['L'][1].y, OMB['L'][1].z)); U = 'UpperArm.' + s
    cil(C, 'preto', (1.12, .12, n.z - .06), (n.x, n.y, n.z), .34, .30, 10); cil(U, 'aco', n + V3((-.10, -.42, 0)), n + V3((-.10, .42, 0)), .30, .30, 10); cil(U, 'brilho_linha', n + V3((-.10, -.44, 0)), n + V3((-.10, -.425, 0)), .15, .15, 8)
    pf = [(-.40, .16), (-.30, .52), (.10, .70), (.62, .50), (.82, .06), (.70, -.02), (.40, .24), (-.05, .36), (-.24, .10)]; loft(U, 'verde', [[(n.x + x * .94, n.y - .56, n.z + z * .9) for x, z in pf], [(n.x + x, n.y - .46, n.z + z) for x, z in pf], [(n.x + x, n.y + .46, n.z + z) for x, z in pf], [(n.x + x * .94, n.y + .56, n.z + z * .9) for x, z in pf]], .0)
    cx(U, 'aco', n + V3((.74, 0, .06)), (.10, .92, .30), (0, -28, 0), .03)
    cx(U, 'aco', n + V3((.86, 0, 0)), (.80, .54, .52), b=.08); cx(U, 'verde', n + V3((.92, -.02, .05)), (.56, .66, .50), b=.10, topo=(.8, .8)); cx(U, 'brilho_linha', n + V3((1.02, -.345, .05)), (.07, .05, .34), b=0)                               # braço grosso por cima do pistão
    t = 'Torre.' + s; o = V3((1.02, .55, 5.02)); tm = T(o, (0, 24, -16)); cil(t, 'aco', (0, 0, -.12), (0, 0, .62), .09, .07, 6, tm); cil(t, 'aco', (.30, .0, -.08), (.12, 0, .60), .05, .05, 5, tm); cil(t, 'aco', (-.30, 0, -.04), (-.12, 0, .60), .05, .05, 5, tm)
    for z in (.18, .40): cx(t, 'aco', (0, 0, z), (.44 - z * .4, .05, .05), b=0, tm=tm)
    pn = tm @ T((0, -.04, 1.16), (-8, 0, 0)); cx(t, 'preto', (0, .06, 0), (1.06, .16, 1.24), b=.03, tm=pn); [cx(t, 'aco', p, d, b=.015, tm=pn) for p, d in (((0, -.02, .64), (1.14, .30, .07)), ((0, -.02, -.64), (1.14, .30, .07)), ((.56, -.02, 0), (.07, .30, 1.34)), ((-.56, -.02, 0), (.07, .30, 1.34)))]
    cx(t, 'verde', (0, -.12, .74), (1.20, .42, .05), (14, 0, 0), .0, tm=pn); cil(t, 'aco', (.40, .06, .70), (.44, .10, 1.30), .022, .008, 4, pn); cx(t, 'aco', (0, .22, 0), (.50, .22, .70), b=.05, tm=pn)
    for k in range(6):
        x, z = (-.26 + .52 * (k % 2), .41 - .41 * (k // 2)); cil(t, 'aco', (x, -.02, z), (x, -.16, z), .15, .195, 8, pn, giro=.39); cil(t, 'brilho_l%d' % k, (x, -.155, z), (x, -.175, z), .165, .15, 8, pn, giro=.39)
        cx(t, 'aco', (x, -.185, z), (.30, .015, .018), b=0, tm=pn)
dois(omb)
# ── peças do George: quadril, pernas, braço, mão (as mãos com 28% a mais; pé maior)
UVG = {}; me = ge.data; gn = [g.name for g in ge.vertex_groups]; Mw = ge.matrix_world; dom = [gn[max(v.groups, key=lambda q: q.weight).group] for v in me.vertices]; W = [{gn[q.group]: q.weight for q in v.groups if q.weight > .01} for v in me.vertices]
for b in sorted(set(dom)):
    if b in ('Head', 'Neck', 'Chest', 'Shoulder.L', 'Shoulder.R') or b.startswith('FootBack') and 0: continue
    fs = [p for p in me.polygons if dom[p.vertices[0]] == b]; ids = sorted({i for p in fs for i in p.vertices}); mp = {i: k for k, i in enumerate(ids)}; vs = [Mw @ me.vertices[i].co for i in ids]; s = b[-1]
    if any(b.startswith(q) for q in ('UpperArm', 'LowerArm', 'Palm', 'Pinky', 'Ring', 'Index', 'Thumb')):
        o, n = OMB[s]; vs = [n + (v - o) * ES for v in vs]
        if b.startswith('UpperArm'): vs = [V3((v.x, n.y + (v.y - n.y) * 1.3, n.z + (v.z - n.z) * 1.3)) for v in vs]
    k = 1 if s == 'L' else -1; ex = lambda v, c, e: V3((c.x + (v.x - c.x) * e[0], c.y + (v.y - c.y) * e[1], c.z + (v.z - c.z) * e[2]))
    if b.startswith('UpperLeg'): vs = [ex(v, V3((.96 * k, 0, 0)), (1.22, 1, 1)) for v in vs]
    if b.startswith(('MidLeg', 'LowerLeg')): vs = [ex(v, V3((.96 * k, 0, 0)), (1.45, 1, 1)) for v in vs]
    if b.startswith('Foot'): vs = [ex(v, V3((.96 * k, -.80, 0)), (1.45, 1.30, 1.25)) for v in vs]
    PC.append([vs, [[mp[i] for i in p.vertices] for p in fs], 'george', [W[i] for i in ids], [[tuple(me.uv_layers[0].data[l].uv) for l in p.loop_indices] for p in fs], [False] * len(fs), None])
    print('caixa', b, [round(min(v[i] for v in vs), 2) for i in range(3)], [round(max(v[i] for v in vs), 2) for i in range(3)]) if not b.endswith('.R') else None
J = {b.name: arm.matrix_world @ b.head_local for b in arm.data.bones}
def mao(s, _):
    L = 'LowerArm.' + s; a, h = J['LowerArm.L'], J['PalmR.L']; d = h - a
    cx(L, 'verde', a + d * .56 + V3((0, .02, .36)), (d.x * .86, .62, .18), (0, 4, 0), .05, (.86, .7)); cx(L, 'aco', a + d * .50 + V3((0, -.42, .02)), (d.x * .70, .12, .44), b=.04); [cx(L, 'brilho_linha', a + d * (.30 + .17 * k) + V3((0, -.49, .02)), (.06, .03, .32), (0, 20, 0), 0) for k in range(4)]
    cil(L, 'preto', a + V3((0, -.36, 0)), a + V3((0, .36, 0)), .27, .27, 10); cil(L, 'aco', a + V3((0, -.40, 0)), a + V3((0, .40, 0)), .15, .15, 8)
    for f, g in (('Index', .30), ('Ring', .34), ('Pinky', .30), ('Thumb', .24)):                                                             # garra na ponta de cada dedo
        p, e = J[f + '2.L'], J[f + '2.L_end']; u = (e - p).normalized(); dn = V3((0, 0, -1)); q0 = e - u * .06; q1 = q0 + u * g * .7 + dn * .02; q2 = q1 + u * g * .7 + dn * g * .55; cil(f + '2.' + s, 'aco', q0 - u * .10, q0 + u * .04, .085, .085, 5); cil(f + '2.' + s, 'osso', q0, q1, .072, .050, 5); cil(f + '2.' + s, 'osso', q1 - u * .02, q2, .052, .004, 5)
dois(mao)
def perna(s, _):
    U, M_, L_, F = ['%s.%s' % (n, s) for n in ('UpperLeg', 'MidLeg', 'LowerLeg', 'Foot')]; a, b, c, d = J['UpperLeg.L'], J['MidLeg.L'], J['LowerLeg.L'], J['FootBack.L']
    cil(U, 'aco', a + V3((-.45, 0, .02)), a + V3((.50, 0, .02)), .34, .34, 10); cil(U, 'brilho_linha', a + V3((.50, 0, .02)), a + V3((.52, 0, .02)), .16, .16, 8); m = (a + b) / 2; di = (b - a).normalized(); up = V3((0, di.z, -di.y)); up = up if up.y < 0 else -up; an_ = math.degrees(math.atan2(-di.z, -di.y))
    cx(U, 'verde', m + up * .30 + V3((.02, 0, 0)), (.66, 1.22, .20), (an_, 0, 0), .06, (.8, .86)); cx(U, 'brilho_linha', m + up * .41, (.07, .70, .04), (an_, 0, 0), 0)
    cil(M_, 'aco', b + V3((-.42, 0, 0)), b + V3((.42, 0, 0)), .27, .27, 10); cx(M_, 'verde', b + V3((0, -.26, .06)), (.62, .18, .56), (-14, 0, 0), .05, (.7, 1))                                   # joelho
    m = c.lerp(d, .46); di = (d - c).normalized(); an_ = math.degrees(math.atan2(-di.z, -di.y)) ; no = V3((0, di.z, -di.y)); no = no if no.z > 0 else -no
    cil(L_, 'preto', c + V3((-.38, 0, 0)), c + V3((.38, 0, 0)), .22, .22, 10); cx(L_, 'verde', m + no * .20, (.58, 1.10, .20), (an_, 0, 0), .05, (.76, .9)); cx(L_, 'aco', m - no * .16, (.46, .90, .20), (an_, 0, 0), .04); [cx(L_, 'brilho_linha', m + no * .305 + di * (-.24 + .20 * k), (.40, .05, .03), (an_, 0, 0), 0) for k in range(3)]
    pv = [v for vs, _f, mt, w, *_ in PC if mt == 'george' and 'Foot.L' in w[0] for v in vs]
    for k in (-1, 1): tp = sorted([v for v in pv if (v.x - d.x) * k > .1], key=lambda v: v.y)[:4]; e = sum(tp, V3()) / len(tp); u = V3((e.x - d.x, e.y - d.y, 0)).normalized(); cil(F, 'osso', e - u * .10, e + u * .30 + V3((0, 0, -.06)), .11, .01, 5)
    cx(F, 'verde', d + V3((0, -.22, .30)), (.62, .70, .22), (12, 0, 0), .06, (.7, .7))
dois(perna)
def saia(s, _): cx('Torso', 'verde', (.50, -.02, 2.66), (.20, .86, .62), (0, -14, 0), .05); cx('Torso', 'aco', (.44, -.52, 2.42), (.30, .12, .52), (10, 0, 0), .03)
dois(saia); prisma('Torso', 'verde', [(-.30, 2.80), (.30, 2.80), (.24, 2.34), (0, 2.04), (-.24, 2.34)], -.48, -.74, .04, .9); prisma('Torso', 'brilho_linha', [(-.07, 2.54), (0, 2.66), (.07, 2.54), (0, 2.38)], -.73, -.765)
# ── ARMAS (31/12, "coloca todos aí"): pétalas do núcleo, casulo de míssil, leque do escudo, lâminas da garra (corrente, serra, raio e rugido são do motor: lib/tita_armas.js)
for n, q in (('PetalaU', [(0, .74), (.27, .37), (0, .14), (-.27, .37)]), ('PetalaD', [(0, -.74), (-.27, -.37), (0, -.14), (.27, -.37)]), ('PetalaL', [(.54, 0), (.27, .37), (.10, 0), (.27, -.37)]), ('PetalaR', [(-.54, 0), (-.27, -.37), (-.10, 0), (-.27, .37)])):
    prisma(n, 'verde', [(x, 4.30 + z) for x, z in q], -1.11, -1.19, .012, .9)
def casulo(s, _):
    b = 'Casulo.' + s; o = V3((.62, 1.02, 4.62)); cx(b, 'verde', o + V3((0, .02, .36)), (.60, .52, .84), b=.05); cx(b, 'aco', o + V3((0, -.02, -.12)), (.42, .30, .30), b=.03); [cx(b, 'aco', o + V3((q, -.02, -.95)), (.09, .12, 1.7), b=.02) for q in (-.14, .14)]; cx(b, 'preto', o + V3((0, -.02, -.95)), (.16, .08, 1.6), b=0); cx(b, 'preto', o + V3((0, .02, .785)), (.52, .44, .02), b=0)
    for i in range(3):
        for j in range(3): c = o + V3((-.165 + .165 * i, -.12 + .14 * j, .76)); cil(b, 'aco', c, c + V3((0, 0, .06)), .072, .072, 6); cil(b, 'brilho_linha', c + V3((0, 0, .045)), c + V3((0, 0, .065)), .045, .045, 6)
dois(casulo)
for i in range(7):                                                         # fechado = as sete placas empilhadas; o motor gira cada uma em volta do Y
    y = -.02 - .018 * abs(i - 3); w = .30; P_ = [(-.10, .12), (.10, .12), (.52, 1.0), (.44, 1.48), (0, 1.66), (-.44, 1.48), (-.52, 1.0)]; m = Matrix.Translation(PUN); prisma('Leque%d' % i, 'verde', P_, y + .045, y, .015, .96, m); prisma('Leque%d' % i, 'brilho_linha', [(-.17, 1.24), (.17, 1.24), (.12, 1.44), (0, 1.52), (-.12, 1.44)], y + .01, y - .012, 0, 1, m); prisma('Leque%d' % i, 'aco', [(-.03, .2), (.03, .2), (.05, 1.18), (-.05, 1.18)], y + .01, y - .02, 0, 1, m)
cil('LowerArm.L', 'aco', PUN + V3((0, .28, 0)), PUN + V3((0, -.12, 0)), .15, .13, 8); cil('LowerArm.L', 'brilho_linha', PUN + V3((0, -.12, 0)), PUN + V3((0, -.14, 0)), .08, .08, 8)
for k in (-1, 0, 1): # três lâminas que correm pra frente (braço direito aponta pra -X); no motor a escala X vai de 0 a 1
    m = Matrix.Translation(LAM + V3((0, .20 * k, 0))); loft('Lamina', 'osso', [[(.25, -.03, -.09), (.25, .03, -.09), (.25, .02, .09), (.25, -.02, .09)], [(-.9, -.025, -.10), (-.9, .025, -.10), (-.9, .015, .07), (-.9, -.015, .07)], [(-1.75, -.01, -.24), (-1.75, .01, -.24), (-1.75, .005, -.20), (-1.75, -.005, -.20)]], tm=m); loft('Lamina', 'brilho_garra', [[(.2, -.012, -.125), (.2, .012, -.125), (.2, .034, -.075), (.2, -.034, -.075)], [(-.9, -.012, -.135), (-.9, .012, -.135), (-.9, .03, -.085), (-.9, -.03, -.085)], [(-1.8, -.008, -.27), (-1.8, .008, -.27), (-1.8, .012, -.23), (-1.8, -.012, -.23)]], tm=m)
cx('LowerArm.R', 'aco', LAM + V3((.12, 0, 0)), (.42, .62, .24), b=.04)
# ── junta, uv em caixa, sombra de contato (raio) e brilho de quina na cor do vértice
VV, FF, FM, WW, FU, FD = [], [], [], [], [], []; mats = []
for vs, fs, mt, w, uv, dst, _ in PC:
    o = len(VV); VV += vs; WW += w; mt not in mats and mats.append(mt); of = (rnd.random(), rnd.random()); e = .5 if mt != 'preto' else .9
    for k, f in enumerate(fs):
        FF.append([o + i for i in f]); FM.append(mats.index(mt)); FD.append(dst[k])
        if isinstance(uv, list): FU.append(uv[k]); continue
        P = [vs[i] for i in f]; n = sum(((P[i] - P[0]).cross(P[(i + 1) % len(P)] - P[0]) for i in range(1, len(P))), V3()); a = max(range(3), key=lambda i: abs(n[i])); u, v = [i for i in range(3) if i != a]
        if uv == 'placa': c_ = sum(P, V3()) / len(P); FU.append([((q_ - c_).x / .48 + .5, (q_ - c_).z / .22 + .5) for q_ in P])
        else: FU.append([(p[u] * e + of[0], p[v] * e + of[1]) for p in P])
bv = BVHTree.FromPolygons(VV, FF); me = bpy.data.meshes.new('tita'); me.from_pydata(VV, [], FF); uvl = me.uv_layers.new(name='UVMap'); col = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); DIR = [V3((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))).normalized() for _ in range(18)]
for p in me.polygons:
    p.material_index = FM[p.index]; n = p.normal; c = p.center; nm = mats[FM[p.index]]
    for q_, l in zip(FU[p.index], p.loop_indices):
        uvl.data[l].uv = q_
        if nm.startswith('brilho'): col.data[l].color = (1, 1, 1, 1); continue
        v = VV[me.loops[l].vertex_index].lerp(c, .12) + n * .02; oc = sum((bv.ray_cast(v, d if d.dot(n) > 0 else -d, .9)[0] is not None) for d in DIR) / 18; k = (1 - .72 * oc) * (.80 if not FD[p.index] else 1.0); col.data[l].color = (k, k, k, 1)
COR = {'brilho_olho': (.80, 1, .60), 'brilho_nucleo': (.62, 1, .50), 'brilho_linha': (.20, .95, .28), 'brilho_boca': (.20, .85, .26), 'brilho_halo': (.22, .95, .32), 'brilho_garra': (.55, 1, .50)}
for n in mats:
    m = bpy.data.materials.new(n); m.use_nodes = True; bs = m.node_tree.nodes['Principled BSDF']; me.materials.append(m)
    if n.startswith('brilho'): c = COR.get(n, (.74, 1, .66)); bs.inputs['Base Color'].default_value = (*c, 1); continue
    t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(f'{TX}/{n}.png'); t.interpolation = 'Closest'; m.node_tree.links.new(t.outputs[0], bs.inputs['Base Color'])
ob = bpy.data.objects.new('tita', me); bpy.context.collection.objects.link(ob); bpy.data.objects.remove(ge)
for g_ in {k for w in WW for k in w}: ob.vertex_groups.new(name=g_)
for i, w in enumerate(WW): [ob.vertex_groups[k].add([i], v, 'REPLACE') for k, v in w.items()]
ob.parent = arm; md = ob.modifiers.new('Armature', 'ARMATURE'); md.object = arm
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
arm.animation_data_clear()
for b in arm.pose.bones: b.matrix_basis = Matrix()
bpy.ops.export_scene.gltf(filepath=PA + '/exports/tita.glb', export_animations=False, export_vertex_color='ACTIVE', export_all_vertex_colors=False)
print('TITA', sum(len(f) - 2 for f in FF), 'tris', len(mats), 'materiais', os.path.getsize(PA + '/exports/tita.glb'))
