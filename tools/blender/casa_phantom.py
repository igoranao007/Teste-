"""A SALA DE ESTAR da cabana do Phantom (EP2, Parte 2 v3): paredes de tora, telhado com tesouras, lareira de pedra, sofá, TV de tubo, cozinha,
boneco de treino, lustre de roda. Tudo modelado aqui (nada de pacote de fora). Coordenadas em metros no sistema da CENA (x, y pra cima, z):
x −6,2..−2,5 · z −3,8..2,0; encosta no escritório (casaphantom3.js) pelo arco em x = −2,5. Sombra de contato (AO) assada na cor do vértice.
uso: python tools/blender/casa_phantom.py <saida.glb>"""
import bpy, bmesh, sys, math, random
import numpy as np
from mathutils import Vector, Matrix, Euler
from mathutils.bvhtree import BVHTree
OUT = sys.argv[-1]; random.seed(7); R = random.random; PI = math.pi
bpy.ops.wm.read_factory_settings(use_empty=True)
B3 = lambda p: Vector((p[0], -p[2], p[1]))                       # cena → Blender
C3 = Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))
# ───────── texturas (pixel duro, 32–64 px)
def img(nome, w, h, f):
    a = np.zeros((h, w, 4), np.float32); a[..., 3] = 1; f(a, np.random.RandomState(len(nome) * 7 + 1)); a = np.round(np.clip(a, 0, 1) * 31) / 31; a[..., 3] = 1
    i = bpy.data.images.new(nome, w, h); i.colorspace_settings.name = 'sRGB'; i.pixels[:] = a[::-1].ravel(); i.pack(); return i
hx = lambda s: np.array([int(s[k:k + 2], 16) / 255 for k in (1, 3, 5)], np.float32)
def ruido(a, r, n, cores, wmax=6, hmax=1):
    H, W = a.shape[:2]
    for _ in range(n):
        x, y, w, h = r.randint(W), r.randint(H), 1 + r.randint(wmax), 1 + r.randint(hmax); a[y:y + h, x:x + w, :3] = hx(cores[r.randint(len(cores))])
def tabua(c0, c1, c2, n=4, W=64, H=64):
    def f(a, r):
        a[..., :3] = hx(c0); q = H // n
        for j in range(n):
            a[j * q:(j + 1) * q, :, :3] *= .88 + .24 * r.rand(); 
        ruido(a, r, 150, [c1, c0, c1], 14)
        for j in range(n): a[j * q, :, :3] = hx(c2); a[j * q:(j + 1) * q, r.randint(W), :3] = hx(c2)
    return f
def tora(a, r):
    a[..., :3] = hx('#7a4e2a'); ruido(a, r, 170, ['#5e3a1e', '#8c5c34', '#6a4424'], 18)
    for _ in range(5): x, y = r.randint(60), r.randint(28); a[y:y + 3, x:x + 4, :3] = hx('#3e2412')
def pedra(a, r):
    a[..., :3] = hx('#7c766c'); ruido(a, r, 260, ['#6a645c', '#8e887c', '#5a564e', '#98907e'], 3, 2)
def couro(a, r):
    a[..., :3] = hx('#6e3420'); ruido(a, r, 120, ['#5a2818', '#80402a', '#8c4a30'], 3, 2)
def manta(a, r):
    a[..., :3] = hx('#8a1c18'); 
    for k in (2, 3, 12, 13): a[k::16, :, :3] = hx('#1c1414'); a[:, k::16, :3] *= .55
    a[7::16, :, :3] = hx('#d0b878'); a[:, 7::16, :3] = hx('#d0b878')
def tranca(a, r):
    H, W = a.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]; d = np.hypot(xx - W / 2 + .5, yy - H / 2 + .5); cs = ['#6a2a1c', '#a88a54', '#38424e', '#8a4a28', '#c8b080', '#4a2418']
    for i in range(H):
        for j in range(W): a[i, j, :3] = hx(cs[int(d[i, j] / 5.4) % 6]) * (1 if (i + j) % 3 else .82)
def metal(a, r): a[..., :3] = hx('#8a8c90'); ruido(a, r, 60, ['#7a7c80', '#9a9ca2'], 10)
def pizza(a, r):
    a[..., :3] = hx('#d8c8a0'); a[3:29, 3:29, :3] = hx('#c03020'); a[6:26, 6:26, :3] = hx('#e8d8b0'); yy, xx = np.mgrid[0:32, 0:32]; a[np.hypot(xx - 15.5, yy - 15.5) < 8, :3] = hx('#d08030')
    for x, y in ((12, 13), (18, 12), (15, 18), (19, 19), (11, 18)): a[y:y + 2, x:x + 2, :3] = hx('#8a1a10')
def alvo(a, r):
    yy, xx = np.mgrid[0:32, 0:32]; d = np.hypot(xx - 15.5, yy - 15.5); a[..., :3] = hx('#c8b48a')
    for q, c in ((14, '#e8e0d0'), (11, '#b01c14'), (8, '#e8e0d0'), (5, '#b01c14'), (2, '#e8e0d0')): a[d < q, :3] = hx(c)
def noite(a, r):
    for i in range(64): a[i, :, :3] = hx('#0b1424') * (1 - i / 64) + hx('#1d2c40') * (i / 64)
    for x in range(-2, 64, 7):
        h = 18 + r.randint(18)
        for i in range(h): a[63 - i, max(0, x + int(5 * i / h)):max(0, x + 11 - int(5 * i / h)), :3] = hx('#050a10')
def tv(a, r): a[..., :3] = hx('#8ab0d8'); ruido(a, r, 260, ['#5a80b0', '#c8dcf0', '#3a5a8a', '#e8f4ff'], 4)
def bilhete(a, r):
    a[..., :3] = hx('#e8dcb0')
    for i in range(3, 14, 3): a[i, 2:2 + 6 + r.randint(6), :3] = hx('#3a3428')
MA = {}; UV = lambda bm: bm.loops.layers.uv.get('uv') or bm.loops.layers.uv.new('uv')
def mat(n, cor='#ffffff', im=None, dens=1.0):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*[float(v) for v in hx(cor)], 1); b.inputs['Roughness'].default_value = 1
    if im:
        t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = im; t.interpolation = 'Closest'; m.node_tree.links.new(t.outputs[0], b.inputs['Base Color'])
    MA[n] = (m, dens, bmesh.new()); MA[n][2].loops.layers.uv.new('uv'); return n
mat('piso', im=img('piso', 64, 64, tabua('#5e3a1e', '#4a2c16', '#24130a')), dens=1.0); mat('forro', im=img('forro', 64, 64, tabua('#4a3018', '#3a2412', '#1c1008', 5)), dens=.8)
mat('tora', im=img('tora', 64, 32, tora), dens=1.0); mat('viga', im=img('viga', 64, 64, tabua('#4e2e16', '#3a200e', '#341c0c', 1)), dens=1.2); mat('movel', im=img('movel', 64, 64, tabua('#8a5a30', '#76481f', '#4e2e14', 3)), dens=1.4)
mat('pedra', im=img('pedra', 32, 32, pedra), dens=2.2); mat('argamassa', '#3c3832'); mat('couro', im=img('couro', 32, 32, couro), dens=2.0); mat('manta', im=img('manta', 32, 32, manta), dens=2.4)
mat('tapete', im=img('tapete', 64, 64, tranca), dens=0); mat('metal', im=img('metal', 32, 32, metal), dens=2); mat('ferro', '#26262a'); mat('geladeira', '#a8201a'); mat('fuligem', '#0c0908'); mat('branco', '#d8d2c4'); mat('preto', '#141416')
mat('pizza', im=img('pizza', 32, 32, pizza), dens=0); mat('alvo', im=img('alvo', 32, 32, alvo), dens=0); mat('noite_brilho', im=img('noite', 64, 64, noite), dens=0); mat('tela_brilho', im=img('tv', 32, 32, tv), dens=0)
mat('lampada_brilho', '#ffdca0'); mat('brasa_brilho', '#ff6a20'); mat('estopa', '#a08c60'); mat('vermelho', '#a81c18'); mat('verde', '#3c6a3a'); mat('azul', '#2c4a7a'); mat('amarelo', '#c89a30'); mat('crina', '#c878b0'); mat('cavalo', '#d8d4dc'); mat('bilhete', im=img('bilhete', 16, 16, bilhete), dens=0)
# ───────── peças
def poe(m, bm, M=None, chato=True):
    """joga a peça no balde do material; UV por projeção na caixa (metros × densidade), menos quando dens = 0 (UV já veio pronta)"""
    ma, dens, D = MA[m]; ul = UV(bm); bm.normal_update()
    if dens:
        for f in bm.faces:
            n = f.normal; k = max(range(3), key=lambda i: abs(n[i]))
            for l in f.loops:
                c = l.vert.co; u = {0: (c[1], c[2]), 1: (c[0], c[2]), 2: (c[0], c[1])}[k]; l[ul].uv = (u[0] * dens + bm_off[0], u[1] * dens + bm_off[1])
    if M is not None: bm.transform(M)
    me = bpy.data.meshes.new('x'); bm.to_mesh(me); bm.free(); D.from_mesh(me); bpy.data.meshes.remove(me)
bm_off = [0, 0]
def TM(p, r=(0, 0, 0)):          # posição e giro na cena (ordem XYZ do three) aplicados a uma peça construída em eixos da CENA
    return Matrix.Translation(B3(p)) @ (C3 @ Euler(r, 'XYZ').to_matrix() @ C3.transposed()).to_4x4()
def giro(r): return Euler(r, 'XYZ').to_matrix()
def caixa(m, t, p, r=(0, 0, 0), bis=0, seg=(1, 1, 1), M=None, solta=True):
    """t = tamanho (x, y, z) da cena"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); 
    for e, ax in ((seg[0], 0), (seg[1], 2), (seg[2], 1)):
        for k in range(1, e):
            c = -.5 + k / e; n = Vector((0, 0, 0)); n[ax] = 1; co = Vector((0, 0, 0)); co[ax] = c
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co, plane_no=n)
    for v in bm.verts: v.co = Vector((v.co.x * t[0], v.co.y * t[2], v.co.z * t[1]))
    if bis: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > .5], offset=bis, segments=1, affect='EDGES')
    if solta: bm_off[0], bm_off[1] = R(), R()
    poe(m, bm, (M or Matrix()) @ TM(p, r)); bm_off[0] = bm_off[1] = 0
def torno(m, perfil, p, r=(0, 0, 0), n=10, M=None):
    """perfil [(raio, y)…] girado em volta de y"""
    bm = bmesh.new(); an = []
    for ra, y in perfil: an.append([bm.verts.new((ra * math.cos(2 * PI * i / n), ra * math.sin(2 * PI * i / n), y)) for i in range(n)])
    for a, b in zip(an, an[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    if perfil[0][0] > 1e-4: bm.faces.new(an[0][::-1])
    if perfil[-1][0] > 1e-4: bm.faces.new(an[-1])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); poe(m, bm, (M or Matrix()) @ TM(p, r))
def almofada(m, t, p, r=(0, 0, 0), M=None, incha=.22, afunda=0):
    """caixa macia: bordas redondas e miolo estufado; afunda = marca de quem senta"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=3, use_grid_fill=True)
    for v in bm.verts:
        c = v.co * 2; q = Vector((c.x * math.sqrt(1 - c.y ** 2 * incha - c.z ** 2 * incha), c.y * math.sqrt(1 - c.x ** 2 * incha - c.z ** 2 * incha), c.z * math.sqrt(1 - c.x ** 2 * incha * 1.6 - c.y ** 2 * incha * 1.6)))
        z = q.z - (afunda * math.exp(-(c.x ** 2 + c.y ** 2) * 2.2) if c.z > .4 else 0); v.co = Vector((q.x * t[0] / 2, q.y * t[2] / 2, z * t[1] / 2))
    poe(m, bm, (M or Matrix()) @ TM(p, r))
def placa(m, w, h, p, r=(0, 0, 0), M=None, seg=1):
    """retângulo em pé virado pra +z da cena, UV 0–1"""
    bm = bmesh.new(); ul = UV(bm); g = [[bm.verts.new(((i / seg - .5) * w, 0, (j / seg - .5) * h)) for i in range(seg + 1)] for j in range(seg + 1)]
    for j in range(seg):
        for i in range(seg):
            f = bm.faces.new((g[j][i], g[j][i + 1], g[j + 1][i + 1], g[j + 1][i])); 
            for l, (a, b) in zip(f.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))): l[ul].uv = (a / seg, b / seg)
    poe(m, bm, (M or Matrix()) @ TM(p, r))
def tubo(m, pts, raio, n=6, M=None):
    bm = bmesh.new(); an = []; P = [Vector(B3(p)) for p in pts]
    for i, p in enumerate(P):
        d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); a = d.orthogonal().normalized() if i == 0 else (an[-1][1] - d * an[-1][1].dot(d)).normalized(); b = d.cross(a); an.append(([bm.verts.new(p + (a * math.cos(2 * PI * k / n) + b * math.sin(2 * PI * k / n)) * raio) for k in range(n)], a))
    for (a, _), (b, _) in zip(an, an[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(an[0][0][::-1]); bm.faces.new(an[-1][0]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); poe(m, bm, M)
def toras(a, b, y0, y1, dentro, furos=(), topo=None, d=.25):
    """parede de toras deitadas entre os pontos a e b (x, z); dentro = pra que lado a barriga aparece; furos [(u0, u1, y0, y1)] em metros a partir de a; topo(u) = altura do telhado"""
    A, Bz = Vector((a[0], a[1])), Vector((b[0], b[1])); Lz = (Bz - A).length; u_ = (Bz - A) / Lz; n = math.ceil((y1 - y0) / d); ang = math.atan2(-u_[1], u_[0])
    for j in range(n):
        y = y0 + (j + .5) * d; tr = [(0., Lz)]
        if topo: 
            us = [k * .02 for k in range(int(Lz / .02) + 1) if topo(k * .02) > y + d * .3]
            if not us: break
            tr = [(us[0], us[-1])]
        for f0, f1, fy0, fy1 in furos:
            if y + d * .45 > fy0 and y - d * .45 < fy1: tr = [x for s, e in tr for x in ((s, min(e, f0)), (max(s, f1), e)) if x[1] - x[0] > .06]
        for s, e in tr:
            k = max(2, int((e - s) / .45)); ra = d * .54; bm = bmesh.new(); an = []; ul = UV(bm); N = 5; ov = R()
            for i in range(k + 1):
                c = A + u_ * (s + (e - s) * i / k); w = 1 + .05 * math.sin(i * 1.7 + j * 2.3); an.append([bm.verts.new(B3((c[0] + dentro[0] * ra * w * math.sin(q) * .62, y + ra * w * math.cos(q), c[1] + dentro[1] * ra * w * math.sin(q) * .62))) for q in [PI * h / N for h in range(N + 1)]])
            for i in range(k):
                for h in range(N):
                    f = bm.faces.new((an[i][h], an[i + 1][h], an[i + 1][h + 1], an[i][h + 1])); u0, u1 = (s + (e - s) * i / k) * .9 + ov, (s + (e - s) * (i + 1) / k) * .9 + ov
                    for l, uv in zip(f.loops, ((u0, h / N), (u1, h / N), (u1, (h + 1) / N), (u0, (h + 1) / N))): l[ul].uv = uv
            c0 = sum((v.co for v in bm.verts), Vector()) / len(bm.verts); bm.normal_update(); alvo_ = B3((dentro[0], 0, dentro[1])); md = sum((f.normal.dot(alvo_) for f in bm.faces))
            if md < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
            MA['tora'] = (MA['tora'][0], 0, MA['tora'][2]); poe('tora', bm)
X0, X1, Z0, Z1, YP, ZC = -6.2, -2.5, -3.8, 2.0, 2.72, -.9; tel = lambda z: YP + (2.9 - abs(z - ZC)) * .535
# ═══ casca ═══
caixa('piso', (X1 - X0, .02, Z1 - Z0), ((X0 + X1) / 2, -.012, (Z0 + Z1) / 2), seg=(8, 1, 12), solta=False)
toras((X0 + .11, Z0), (X0 + .11, Z1), 0, 4.4, (1, 0), topo=lambda u: tel(Z0 + u)); toras((X0, Z0), (X1, Z0), 0, YP + .1, (0, 1), furos=[(1.15, 2.35, 1.05, 2.05)])
toras((X0, Z1), (X1, Z1), 0, YP + .1, (0, -1), furos=[(.58, 1.62, 1.0, 2.12), (2.40, 3.40, 0, 2.2)])
toras((X1, Z0), (X1, -2.02), 0, YP, (-1, 0)); toras((X1, -2.02), (X1, -1.06), 0, YP, (-1, 0)); toras((X1, 1.06), (X1, Z1), 0, YP, (-1, 0)); toras((X1, Z0), (X1, Z1), 2.42, 4.4, (-1, 0), topo=lambda u: tel(Z0 + u))
for q in (-1, 1):            # telhado por dentro
    zm = ZC + q * 1.45; caixa('forro', (X1 - X0 + .1, .05, 3.42), ((X0 + X1) / 2, tel(zm) + .03, zm), r=(q * math.atan(.535), 0, 0), seg=(7, 1, 6))
for x in (-5.55, -4.35, -3.15):   # tesouras: linha, pernas, pendural, mãos-francesas
    caixa('viga', (.17, .20, 5.8), (x, YP + .02, ZC), bis=.02, seg=(1, 1, 10)); caixa('viga', (.14, 1.42, .14), (x, YP + .80, ZC), bis=.015, seg=(1, 3, 1))
    for q in (-1, 1): caixa('viga', (.15, .17, 3.22), (x, tel(ZC + q * 1.42) - .10, ZC + q * 1.42), r=(q * math.atan(.535), 0, 0), bis=.015, seg=(1, 1, 6)); caixa('viga', (.10, .10, .95), (x, YP + .55, ZC + q * .42), r=(-q * .85, 0, 0), bis=.01)
caixa('viga', (3.7, .18, .16), ((X0 + X1) / 2, tel(ZC) - .10, ZC), bis=.02, seg=(6, 1, 1))
for q in (-1, 1): caixa('viga', (.24, 2.36, .20), (X1, 1.18, q * 1.06), bis=.025, seg=(1, 6, 1)); caixa('viga', (.12, .12, .72), (X1, 2.12, q * .78), r=(q * .80, 0, 0), bis=.012)
caixa('viga', (.26, .24, 2.6), (X1, 2.46, 0), bis=.025, seg=(1, 1, 7))
# janela da cozinha e da frente, porta da frente por dentro
def janela(x, y, w, h, z, s):
    placa('noite_brilho', w + .1, h + .1, (x, y, z - s * .16), r=(0, 0 if s > 0 else PI, 0))
    for a, b, px, py in ((w + .18, .09, 0, h / 2), (w + .18, .09, 0, -h / 2), (.09, h, -w / 2, 0), (.09, h, w / 2, 0), (.04, h, 0, 0), (w, .04, 0, 0)): caixa('viga', (a, b, .10), (x + px, y + py, z), bis=.01)
    caixa('viga', (w + .30, .05, .20), (x, y - h / 2 - .06, z + s * .05), bis=.01)
    for q in (-1, 1):
        for k in range(5): torno('vermelho', [(.028, 0), (.036, h * .5), (.030, h + .14)], (x + q * (w / 2 - .02 + k * .042), y - h / 2 + .0, z + s * (.11 + .015 * (k % 2))), n=5)
    tubo('ferro', [(x - w / 2 - .25, y + h / 2 + .15, z + s * .12), (x + w / 2 + .25, y + h / 2 + .15, z + s * .12)], .012)
janela(-4.45, 1.55, 1.2, 1.0, Z0 + .05, 1); janela(-5.1, 1.56, 1.04, 1.08, Z1 - .05, -1)
for i in range(5): caixa('movel', (.165, 2.06, .05), (-3.64 + i * .170, 1.05, Z1 - .03), bis=.008, seg=(1, 4, 1))
for y in (.45, 1.65): caixa('movel', (.84, .13, .03), (-3.30, y, Z1 - .075), bis=.008)
for q in (-1, 1): caixa('viga', (.12, 2.20, .12), (-3.30 + q * .50, 1.10, Z1 - .04), bis=.012)
caixa('viga', (1.14, .12, .12), (-3.30, 2.20, Z1 - .04), bis=.012); torno('amarelo', [(.012, 0), (.012, .04), (.032, .05), (.034, .075), (.02, .095)], (-2.98, 1.05, Z1 - .06), r=(-PI / 2, 0, 0), n=8)
for i in range(3): caixa('ferro', (.10, .02, .02), (-3.05, 1.35 + i * .16, Z1 - .075))                                                          # três trincos: ele tá escondido
# três máscaras iguais no cabideiro ao lado da porta
caixa('movel', (.78, .09, .03), (-4.18, 1.72, Z1 - .12), bis=.008)
for i in range(3):
    x = -4.42 + i * .24; tubo('ferro', [(x, 1.72, Z1 - .13), (x, 1.70, Z1 - .20), (x, 1.74, Z1 - .21)], .007, 5); torno('vermelho', [(.0, .13), (.055, .115), (.078, .05), (.074, -.03), (.05, -.12), (.03, -.135)], (x, 1.58, Z1 - .19), n=8)
    for q in (-1, 1): torno('preto', [(0, .004), (.026, 0), (.026, -.006)], (x + q * .030, 1.60, Z1 - .262 + .004), r=(-PI / 2, 0, q * .5), n=6)
# ═══ lareira ═══
FX, FZ = X0 + .16, ZC
def pedras(x, y0, y1, w0, w1, prof, furo=None):
    y = y0; j = 0
    while y < y1 - .02:
        h = min(.15 + .07 * R(), y1 - y); k = (y - y0) / (y1 - y0); w = w0 + (w1 - w0) * k; z = -w / 2 - (.12 if j % 2 else 0)
        while z < w / 2 - .02:
            l = .20 + .20 * R(); a, b = max(z, -w / 2), min(z + l, w / 2); z += l
            if b - a < .05: continue
            if furo and y < furo[1]:
                if a < furo[0] / 2 and b > -furo[0] / 2:
                    if a < -furo[0] / 2: b = -furo[0] / 2
                    elif b > furo[0] / 2: a = furo[0] / 2
                    else: continue
                    if b - a < .05: continue
            caixa('pedra', (prof + .07 * R(), h - .012, b - a - .012), (x, y + h / 2, FZ + (a + b) / 2), bis=.022)
        y += h; j += 1
pedras(FX + .16, 0, 1.22, 1.75, 1.75, .50, (.86, .78)); caixa('argamassa', (.30, 1.20, .44), (FX + .10, .60, FZ - .64)); caixa('argamassa', (.30, 1.20, .44), (FX + .10, .60, FZ + .64)); caixa('argamassa', (.30, .44, .9), (FX + .10, 1.00, FZ)); caixa('fuligem', (.05, .80, .90), (FX - .06, .40, FZ))
caixa('pedra', (.48, .20, 1.05), (FX + .19, .86, FZ), bis=.03, seg=(1, 1, 3)); caixa('pedra', (.95, .09, 2.0), (FX + .36, .045, FZ), bis=.02, seg=(3, 1, 5)); caixa('movel', (.62, .10, 2.05), (FX + .20, 1.28, FZ), bis=.02, seg=(2, 1, 6))
pedras(FX + .08, 1.34, 4.1, 1.35, .82, .34); caixa('argamassa', (.24, 2.8, .80), (FX + .06, 2.72, FZ))
for i, (dz, y, rr) in enumerate(((-.16, .17, .10), (.14, .16, -.14), (0, .27, .05))): torno('viga', [(.058, -.30), (.064, 0), (.055, .30)], (FX + .20 + .03 * i, y, FZ + dz * .5), r=(PI / 2, rr, 0), n=7); torno('brasa_brilho', [(.040, -.02), (.046, 0), (.040, .02)], (FX + .22 + .03 * i, y - .03, FZ + dz), r=(PI / 2, rr, 0), n=6)
for i in range(9): caixa('brasa_brilho', (.05, .03, .06), (FX + .12 + .24 * R(), .105, FZ - .28 + .56 * R()), r=(R(), R() * 3, R()))
for q in (-1, 1): tubo('ferro', [(FX + .42, .09, FZ + q * .26), (FX + .42, .34, FZ + q * .26), (FX + .44, .38, FZ + q * .26)], .014, 6); tubo('ferro', [(FX + .42, .14, FZ + q * .26), (FX + .06, .14, FZ + q * .26)], .012, 5)
for i in range(7): torno('viga', [(.05, -.20), (.055, 0), (.05, .20)], (FX + .30, .14 + .10 * (i // 3) + (.05 if i > 5 else 0), FZ + 1.10 + .11 * (i % 3) + .05 * (i // 3 % 2)), r=(0, 0, PI / 2), n=7)       # lenha
# em cima da lareira: troféu, porta-retratos, cacto, relógio
torno('amarelo', [(.07, 0), (.07, .03), (.02, .05), (.018, .10), (.06, .16), (.075, .24), (.07, .25)], (FX + .22, 1.33, FZ - .75), n=9); caixa('viga', (.03, .24, .19), (FX + .16, 1.46, FZ - .42), r=(0, 0, .18)); caixa('bilhete', (.012, .19, .14), (FX + .18, 1.46, FZ - .42), r=(0, 0, .18))
torno('pedra', [(.05, 0), (.065, .10), (.06, .10)], (FX + .22, 1.33, FZ + .52), n=8); torno('verde', [(.035, 0), (.05, .08), (.045, .17), (.0, .21)], (FX + .22, 1.43, FZ + .52), n=7); caixa('vermelho', (.09, .11, .15), (FX + .22, 1.385, FZ + .80), bis=.02); torno('branco', [(.042, 0), (.042, .006)], (FX + .268, 1.39, FZ + .80), r=(0, 0, -PI / 2), n=9)
# o unicórnio empalhado (de mentira, de pelúcia) na chaminé
def uni():
    M = TM((FX + .27, 2.12, FZ)); torno('movel', [(.0, 0), (.24, 0), (.26, .02), (.24, .045), (0, .045)], (0, 0, 0), r=(0, 0, -PI / 2), n=9, M=M)
    def elo(m, pts, n=8):          # pts: (x, y, z, raio_y, raio_z, inclina)
        bm = bmesh.new(); an = []
        for x, y, z, ry, rz, inc in pts: an.append([bm.verts.new(B3((x - ry * math.sin(2 * PI * i / n) * math.sin(inc), y + ry * math.sin(2 * PI * i / n) * math.cos(inc), z + rz * math.cos(2 * PI * i / n)))) for i in range(n)])
        for a, b in zip(an, an[1:]):
            for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
        bm.faces.new(an[0]); bm.faces.new(an[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); poe(m, bm, M)
    elo('cavalo', [(.03, -.05, 0, .17, .11, .1), (.14, .02, 0, .145, .095, .5), (.24, .13, 0, .125, .085, .9), (.29, .22, 0, .11, .08, .75)]); elo('cavalo', [(.22, .27, 0, .10, .078, .1), (.32, .24, 0, .105, .082, -.25), (.43, .16, 0, .08, .062, -.45), (.53, .09, 0, .062, .052, -.5), (.57, .06, 0, .045, .042, -.5)])
    tubo('amarelo', [(.33, .33, 0), (.37, .45, 0)], .022, 6, M); tubo('amarelo', [(.37, .45, 0), (.41, .58, 0)], .012, 6, M)
    for q in (-1, 1): caixa('cavalo', (.03, .11, .05), (.24, .39, q * .055), r=(q * .25, 0, .3), bis=.012, M=M); torno('preto', [(0, .012), (.014, .008), (.016, 0)], (.36, .25, q * .078), r=(q * PI / 2, 0, 0), n=6, M=M); torno('preto', [(0, .008), (.008, 0)], (.55, .08, q * .036), r=(q * PI / 2, 0, 0), n=5, M=M)
    for i in range(7): almofada('crina', (.09, .13, .05), (.20 - .03 * i, .34 - .055 * i, .055 * (-1) ** i), r=(0, 0, .5 + .1 * i), M=M)
uni()
# ═══ estar ═══
bm = bmesh.new(); ul = UV(bm); c0 = bm.verts.new(B3((-4.75, .016, ZC))); N = 24; ring = [[bm.verts.new(B3((-4.75 + 1.15 * k * math.cos(2 * PI * i / N), .016 - .006 * k, ZC + 1.45 * k * math.sin(2 * PI * i / N)))) for i in range(N)] for k in (.5, 1)]
uvq = lambda v: (.5 + (v.co.x + 4.75) / 2.3, .5 + (-v.co.y - ZC) / 2.9)
for i in range(N):
    for vs in ((c0, ring[0][(i + 1) % N], ring[0][i]), (ring[0][i], ring[0][(i + 1) % N], ring[1][(i + 1) % N], ring[1][i])):
        f = bm.faces.new(vs)
        for l in f.loops: l[ul].uv = uvq(l.vert)
bm.normal_update()
for f in bm.faces:
    if f.normal.z < 0: f.normal_flip()
poe('tapete', bm)
def sofa(M, w=2.15):         # frente = +z
    caixa('viga', (w - .1, .12, .74), (0, .16, 0), bis=.015, M=M); caixa('couro', (w, .18, .80), (0, .29, 0), bis=.04, M=M, seg=(4, 1, 1)); caixa('couro', (w, .62, .20), (0, .58, -.36), r=(-.14, 0, 0), bis=.07, M=M, seg=(4, 2, 1)); n = 3 if w > 1.5 else 1
    for i in range(n): a = (w - .44) / n; x = -(w - .44) / 2 + a * (i + .5); almofada('couro', (a - .01, .20, .62), (x, .45, .06), M=M, afunda=.35 if i == n - 1 else .1); almofada('couro', (a - .02, .46, .22), (x, .74, -.22), r=(-.20, 0, .03 * (-1) ** i), M=M)
    for q in (-1, 1): torno('couro', [(.0, -.40), (.10, -.39), (.125, -.34), (.125, .34), (.10, .40), (0, .41)], (q * (w / 2 - .06), .60, .0), r=(PI / 2, 0, 0), n=9, M=M); caixa('couro', (.20, .42, .76), (q * (w / 2 - .06), .38, 0), bis=.03, M=M)
    for q in (-1, 1):
        for z in (-.28, .28): torno('viga', [(.025, 0), (.035, .10)], (q * (w / 2 - .14), 0, z), n=6, M=M)
MS = TM((-3.62, 0, ZC), (0, -PI / 2, 0)); sofa(MS)
for k in range(3): caixa('manta', (.72 - .02 * k, .022, .30), (-.62, (.955, .80, .60)[k], (-.40, -.50, -.545)[k]), r=((-.05, 1.1, 1.45)[k], .05, 0), M=MS, seg=(3, 1, 2), solta=False)
almofada('manta', (.40, .36, .14), (.60, .72, -.06), r=(-.35, .2, .3), M=MS); almofada('amarelo', (.36, .34, .14), (.30, .70, -.04), r=(-.4, -.1, -.2), M=MS); sofa(TM((-5.05, 0, .92), (0, 2.65, 0)), .98)
# mesa de centro: tábua grossa em cima de caixotes; pizza, latas, quadrinhos, pistola de brinquedo não
caixa('movel', (.62, .07, 1.25), (-4.72, .42, ZC), bis=.015, seg=(2, 1, 4))
for q in (-1, 1): caixa('viga', (.46, .36, .34), (-4.72, .20, ZC + q * .38), bis=.012)
placa('pizza', .38, .38, (-4.70, .495, ZC - .26), r=(-PI / 2, 0, .25)); caixa('estopa', (.39, .035, .39), (-4.70, .474, ZC - .26), r=(0, .25, 0)); caixa('estopa', (.39, .39, .02), (-4.94, .62, ZC - .21), r=(0, .25 + PI / 2, 0)); caixa('estopa', (.38, .04, .38), (-4.72, .02 + .0, ZC + 1.02), r=(0, .5, 0)); caixa('estopa', (.38, .04, .38), (-4.72, .062, ZC + 1.02), r=(0, .8, 0))
for x, z, c, dt in ((-4.58, .10, 'vermelho', 0), (-4.86, .22, 'azul', 0), (-4.62, .30, 'vermelho', 0), (-4.60, .52, 'verde', 1), (-4.35, .95, 'vermelho', 1)): torno(c, [(.028, 0), (.033, .008), (.033, .108), (.026, .120)], (x, (.456 if z < .55 else .0) + (.033 if dt else 0), ZC + z), r=((PI / 2, .7, 0) if dt else (0, 0, 0)), n=8)
for i in range(4): caixa(('vermelho', 'azul', 'branco', 'amarelo')[i], (.18, .008, .27), (-4.84, .46 + .009 * i, ZC + .44), r=(0, .3 * i - .4, 0))
# TV de tubo num caixote, virada pro sofá; videogame e controle no tapete
MT_ = TM((-5.62, 0, -2.42), (0, .95, 0)); caixa('viga', (.74, .46, .50), (0, .23, 0), bis=.015, M=MT_)
for y in (.13, .30): caixa('movel', (.66, .12, .02), (0, y, .255), bis=.008, M=MT_)
caixa('preto', (.70, .56, .36), (0, .76, .06), bis=.03, M=MT_); caixa('preto', (.52, .42, .22), (0, .76, -.20), bis=.05, M=MT_); placa('tela_brilho', .52, .40, (-.05, .77, .243), M=MT_, seg=2)
for y in (.90, .82): torno('metal', [(.020, 0), (.018, .02)], (.285, y, .24), r=(PI / 2, 0, 0), n=7, M=MT_)
for q in (-1, 1): tubo('metal', [(0, 1.04, 0), (q * .22, 1.42, -.05)], .005, 4, MT_)
caixa('branco', (.30, .06, .24), (.02, .03, .52), r=(0, .2, 0), bis=.01, M=MT_); caixa('preto', (.15, .03, .09), (.10, .02, .95), r=(0, -.4, 0), bis=.01, M=MT_); tubo('preto', [(.02, .02, .62), (.16, .012, .72), (.0, .012, .82), (.10, .015, .92)], .005, 4, MT_)
# ═══ cozinha ═══ (parede do fundo)
caixa('movel', (1.95, .84, .56), (-5.12, .42, Z0 + .40), bis=.01, seg=(4, 2, 1)); caixa('viga', (2.05, .05, .64), (-5.12, .865, Z0 + .42), bis=.01, seg=(5, 1, 1))
for i in range(4): caixa('viga', (.42, .60, .02), (-5.84 + i * .48, .40, Z0 + .685), bis=.008); torno('metal', [(.012, 0), (.018, .02)], (-5.69 + i * .48, .62, Z0 + .69), r=(PI / 2, 0, 0), n=6)
caixa('metal', (.52, .02, .40), (-4.45, .895, Z0 + .42), bis=.008); caixa('ferro', (.42, .012, .30), (-4.45, .904, Z0 + .43)); tubo('metal', [(-4.45, .89, Z0 + .22), (-4.45, 1.14, Z0 + .22), (-4.45, 1.18, Z0 + .28), (-4.45, 1.12, Z0 + .36)], .013, 6)
for i in range(4): torno('branco', [(.05, 0), (.095, .012), (.09, .016)], (-4.98 + .004 * i, .892 + i * .016, Z0 + .42), n=9)
caixa('branco', (.58, .86, .60), (-3.78, .43, Z0 + .42), bis=.012); caixa('preto', (.44, .34, .02), (-3.78, .40, Z0 + .725), bis=.01); tubo('metal', [(-3.98, .64, Z0 + .75), (-3.58, .64, Z0 + .75)], .010, 5)
for x in (-.13, .13):
    for z in (-.12, .14): torno('ferro', [(.085, 0), (.085, .015), (.05, .02)], (-3.78 + x, .86, Z0 + .42 + z), n=8)
torno('ferro', [(.10, 0), (.13, .02), (.135, .12), (.125, .125)], (-3.91, .885, Z0 + .56), n=9); tubo('ferro', [(-3.91, .97, Z0 + .69), (-3.88, .99, Z0 + .92)], .012, 5)
caixa('geladeira', (.66, 1.62, .62), (-3.02, .83, Z0 + .43), bis=.05, seg=(1, 3, 1)); caixa('fuligem', (.64, .012, .02), (-3.02, 1.18, Z0 + .745)); [caixa('metal', (.03, .22, .04), (-3.27, y, Z0 + .765), bis=.008) for y in (1.36, .92)]
for x, y, r_ in ((-2.96, 1.42, .1), (-3.08, 1.02, -.12), (-2.88, .95, .2), (-2.84, 1.30, -.1)): placa('bilhete', .12, .14, (x, y, Z0 + .748), r=(0, 0, r_)); torno('amarelo', [(.012, 0), (.01, .01)], (x, y + .055, Z0 + .748), r=(PI / 2, 0, 0), n=5)
caixa('movel', (1.0, .035, .24), (-5.62, 1.72, Z0 + .22), bis=.008); caixa('movel', (.62, .035, .24), (-3.40, 2.02, Z0 + .22), bis=.008)
for i, (c, h) in enumerate((('branco', .16), ('amarelo', .20), ('vermelho', .13), ('verde', .19), ('branco', .12), ('azul', .16))): torno(c, [(.045, 0), (.052, .02), (.052, h * .8), (.036, h * .9), (.036, h)], (-6.02 + i * .15, 1.738, Z0 + .22), n=8)
for i, (c, h) in enumerate((('verde', .26), ('viga', .28), ('verde', .24))): torno(c, [(.036, 0), (.038, h * .6), (.014, h * .75), (.014, h)], (-3.60 + i * .13, 2.038, Z0 + .22), n=7)
for i in range(4): tubo('ferro', [(-5.0 + i * .13, 1.50, Z0 + .16), (-5.0 + i * .13, 1.30, Z0 + .165)], .008, 5) if i < 0 else None
# mesinha redonda e dois bancos no canto da cozinha
torno('movel', [(.42, 0), (.44, .02), (.42, .045)], (-3.30, .72, -2.25), n=12); torno('viga', [(.20, 0), (.05, .06), (.045, .66), (.12, .72)], (-3.30, 0, -2.25), n=8); torno('branco', [(.05, 0), (.10, .03), (.13, .075), (.12, .075)], (-3.22, .765, -2.20), n=9)
for x, z in ((-3.95, -2.10), (-3.30, -1.62 - .12)):
    torno('couro', [(.17, 0), (.18, .03), (.16, .06)], (x, .46, z), n=10)
    for k in range(3): a = k * 2.09; tubo('viga', [(x + .17 * math.cos(a), 0, z + .17 * math.sin(a)), (x + .08 * math.cos(a), .47, z + .08 * math.sin(a))], .018, 5)
# ═══ boneco de treino ═══ perto da janela da frente, com alvo, cortes e uma lâmina de treino fincada
BX, BZ = -5.55, 1.42 - .10; BX = -5.72
torno('viga', [(.30, 0), (.30, .06), (.07, .10), (.065, 1.0)], (BX, 0, BZ), n=9); torno('estopa', [(.10, .0), (.19, .06), (.21, .30), (.23, .52), (.16, .66), (.07, .72)], (BX, .86, BZ), n=10); torno('estopa', [(.05, 0), (.10, .05), (.12, .13), (.10, .22), (.0, .26)], (BX, 1.57, BZ), n=9)
tubo('viga', [(BX - .52, 1.42, BZ), (BX + .52, 1.42, BZ)], .035, 7); placa('alvo', .30, .30, (BX + .165, 1.24, BZ - .165), r=(-.05, 3 * PI / 4, 0))
for i, (y, r_) in enumerate(((1.02, .5), (1.12, -.3), (1.36, .35), (.96, -.6))): caixa('fuligem', (.20, .012, .012), (BX + .150, y, BZ - .160), r=(0, PI / 4, r_))
tubo('movel', [(BX + .06, 1.70, BZ - .05), (BX + .42, 2.02, BZ - .30)], .014, 6); caixa('viga', (.07, .012, .07), (BX + .30, 1.915, BZ - .215), r=(.5, .6, .7))
# ═══ lustre: roda de carroça com lampiões, pendurada na tesoura do meio ═══
LY = 2.30; LX, LZ = -4.35, ZC + .55
an = [(LX + .48 * math.cos(2 * PI * i / 14), LY, LZ + .48 * math.sin(2 * PI * i / 14)) for i in range(15)]; tubo('viga', an, .035, 6)
for i in range(3): a = i * PI / 3; tubo('viga', [(LX + .46 * math.cos(a), LY, LZ + .46 * math.sin(a)), (LX - .46 * math.cos(a), LY, LZ - .46 * math.sin(a))], .022, 5)
for i in range(3): a = i * 2 * PI / 3 + .3; tubo('ferro', [(LX + .46 * math.cos(a), LY, LZ + .46 * math.sin(a)), (LX, LY + .36, LZ)], .007, 4)
tubo('ferro', [(LX, LY + .34, LZ), (LX, YP + .02, LZ)], .010, 5)
for i in range(6): a = i * PI / 3 + PI / 6; x, z = LX + .48 * math.cos(a), LZ + .48 * math.sin(a); torno('ferro', [(.035, 0), (.045, .02), (.02, .03)], (x, LY + .03, z), n=7); torno('lampada_brilho', [(.018, 0), (.030, .035), (.022, .08), (0, .10)], (x, LY + .06, z), n=7)
# ═══ caixotes de quadrinhos ao lado do arco e saco de lona
for i, (x, y, z, r_) in enumerate(((-2.92, 0, 1.50, .1), (-2.95, .32, 1.52, -.15), (-2.88, 0, -1.40, .05))):
    M = TM((x, y, z), (0, r_, 0)); caixa('movel', (.44, .30, .34), (0, .15, 0), bis=.01, M=M); caixa('fuligem', (.38, .01, .28), (0, .296, 0), M=M)
    for k in range(9): caixa(('vermelho', 'azul', 'branco', 'amarelo', 'verde')[(k * 3 + i) % 5], (.030, .27, .24), (-.17 + k * .042, .20, 0), r=(0, 0, .06 * math.sin(k * 2 + i)), M=M)
# ═══ junta por material e assa a sombra de contato ═══
obs = []
for n, (m, d, bm) in MA.items():
    if not bm.faces: continue
    bmesh.ops.triangulate(bm, faces=bm.faces); me = bpy.data.meshes.new(n); bm.to_mesh(me); me.materials.append(m); o = bpy.data.objects.new(n, me); bpy.context.scene.collection.objects.link(o); obs.append(o)
vs, fs = [], []
for o in obs:
    b = len(vs); vs += [v.co.copy() for v in o.data.vertices]; fs += [[b + i for i in p.vertices] for p in o.data.polygons]
T = BVHTree.FromPolygons(vs, fs); dirs = []
for i in range(28): z = (i + .5) / 28; a = i * 2.39996; r = math.sqrt(1 - z * z); dirs.append(Vector((r * math.cos(a), r * math.sin(a), z)))
for o in obs:
    me = o.data; ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); bri = 'brilho' in o.name; ch = {}
    for p in me.polygons:
        n = p.normal; q = Vector((0, 0, 1)).rotation_difference(n); cen = p.center
        for li in p.loop_indices:
            v = me.vertices[me.loops[li].vertex_index].co; key = (round(v.x, 2), round(v.y, 2), round(v.z, 2), round(n.x, 1), round(n.y, 1), round(n.z, 1))
            if bri: k = 1
            elif key in ch: k = ch[key]
            else:
                org = v + (cen - v) * .06 + n * .012; s = w = 0
                for d in dirs:
                    dd = q @ d; h = T.ray_cast(org, dd, .8); w += d.z; s += d.z * (1 if h[0] is None else min(1, h[3] / .8) ** .8)
                k = ch[key] = .30 + .70 * (s / w) ** .9
            ca.data[li].color = (k, k * .985 + .0, k * .96, 1)
tris = sum(len(o.data.polygons) for o in obs); print('tris', tris, {o.name: len(o.data.polygons) for o in obs})
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', export_yup=True, export_vertex_color='ACTIVE', export_all_vertex_colors=True, export_animations=False, export_image_format='AUTO')
