# QUAZIN v2 — MESMA BASE do Gusta/Adryan/Nicolas (Simple PSX Character, JashiPSX): malha, UV, esqueleto e dobras originais; aqui ela é
# "inflada" (músculo de espuma), vestida por posição 3D e recebe a cabeça do galo, o escudo e os pés da v1 (quazin.py).
#   python tools/blender/quazin_jashi.py [contorno]     → exports_v2/*.glb (FORA do git: licença da base não deixa redistribuir)
import sys, os
_n = __name__; __name__ = 'quazin_lib'; exec(open('tools/blender/quazin.py').read()); __name__ = _n
import bmesh
EX2 = DIR + '/exports_v2'; os.makedirs(EX2, exist_ok=True); N = 512; CT = .0040 if 'contorno' in sys.argv else 0
it = lambda t, v: float(np.interp(v, [a for a, _ in t], [b for _, b in t]))
EIXO = lambda x: (it([(.12, .040), (.23, .040), (.43, .036), (.56, .022), (.80, -.012), (.95, -.030)], x), it([(.12, 1.608), (.23, 1.602), (.43, 1.572), (.56, 1.558), (.80, 1.535), (.95, 1.515)], x))
# escala do raio do braço por x: ombro, manga, bíceps, antebraço, pulso, mão
R_BR = [(.115, 1.05), (.235, 1.30), (.335, 1.62), (.425, 1.52), (.4415, 1.52), (.452, 1.36), (.495, 1.50), (.555, 1.80), (.64, 1.80), (.72, 1.50), (.80, 1.22), (.90, 1.16), (1.03, 1.10)]
LARG_ = [(.955, 1.05), (1.15, 1.06), (1.32, 1.18), (1.50, 1.20), (1.62, 1.12), (1.70, 1.0)]; FRE_ = [(.955, .90), (1.15, .88), (1.32, 1.08), (1.44, 1.32), (1.52, 1.36), (1.62, 1.12), (1.70, 1.0)]; COS_ = [(.955, 1.0), (1.30, 1.08), (1.50, 1.08), (1.70, 1.0)]
def cortar(bm, eixo, vals):
    for v in vals:
        for s in ((1, -1) if eixo == 0 else (1,)):
            no = Vector((1, 0, 0)) if eixo == 0 else Vector((0, 0, 1)); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=no * v * s, plane_no=no, dist=1e-4)
def base():
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=RIG)
    for o in list(bpy.data.objects):
        if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
    A = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); A.animation_data_clear(); [bpy.data.actions.remove(a) for a in list(bpy.data.actions)]
    O = {n: bpy.data.objects[n] for n in ('body', 'arms', 'head')}
    bpy.context.view_layer.update()
    for n, o in O.items():
        o.data.transform(o.matrix_world); o.matrix_parent_inverse = A.matrix_world.inverted(); o.matrix_basis.identity()          # vértices em metros do mundo
        bm = bmesh.new(); bm.from_mesh(o.data); uvl = bm.loops.layers.uv.active
        if n == 'arms':
            cortar(bm, 0, (.335, .64, .72))
            for v in bm.verts:
                x, y, z = v.co; ax = abs(x); cy, cz = EIXO(ax); k = it(R_BR, ax); v.co = (x, cy + (y - cy) * k, cz + (z - cz) * k)
        if n == 'body':
            bmesh.ops.delete(bm, geom=[f for f in bm.faces if max(v.co.z for v in f.verts) < .118], context='FACES'); cortar(bm, 2, (1.44, .30, .23))
            for v in bm.verts:
                x, y, z = v.co
                if z > .95:
                    r = math.hypot(x, y - .02); k = float(ss(.09, .15, r)) if z > 1.62 else 1; sy = it(FRE_ if y < 0 else COS_, z); v.co = (x * (1 + (it(LARG_, z) - 1) * k), y * (1 + (sy - 1) * k), z)
                    if 1.40 < z < 1.56 and y < -.06 and abs(x) < .02: v.co.y += .012                       # vão entre os peitorais
                elif z > .50: c = .150 if x > 0 else -.150; k = it([(.50, 1.10), (.75, 1.12), (.95, 1.04)], z); v.co = (c + (x - c) * k if abs(x) > .02 else x, .004 + (y - .004) * k, z)
                else: c = .160 if x > 0 else -.160; k = it([(.117, .96), (.23, 1.10), (.30, 1.34), (.418, 1.20), (.47, 1.18), (.50, 1.15)], z); v.co = (c + (x - c) * k, .014 + (y - .014) * k, z)
        if n == 'head':
            gl = [i for i, m in enumerate(o.data.materials) if m and 'glass' in m.name]; U = lambda f: (sum(l[uvl].uv.x for l in f.loops) / len(f.loops), 1 - sum(l[uvl].uv.y for l in f.loops) / len(f.loops))
            bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index in gl or (.42 < U(f)[0] < .80 and U(f)[1] > .90)], context='FACES')     # tira os óculos (como em montar_jashi.py)
            for v in bm.verts:
                x, y, z = v.co
                if abs(x) > .0935 and .015 < y < .06 and z > 1.885: v.co = (math.copysign(.0935, x), y, z - .014); continue      # ponta da orelha
                if y < -.115 and 1.82 < z < 1.86: v.co.y = -.115 + (y + .115) * .72                            # nariz menos pontudo
                if z > 1.935 or (y > .03 and z > 1.86): v.co = Vector((0, .0, 1.90)) + (v.co - Vector((0, .0, 1.90))) * 1.06      # cabelo mais cheio
        bm.to_mesh(o.data); bm.free(); o.data.update()
    return A, O
def mapas_b(O):
    M = {}
    for i, n in enumerate(('body', 'arms', 'head')):
        o = O[n]; m = Malha(n); m.v = [tuple(v.co) for v in o.data.vertices]; ul = o.data.uv_layers.active.data
        o.data.calc_loop_triangles(); m.f = [tuple(t.vertices) for t in o.data.loop_triangles]; m.uv = [[(ul[l].uv[0] * N, (1 - ul[l].uv[1]) * N) for l in t.loops] for t in o.data.loop_triangles]; M[n] = m
    return M

ESPT = 1.35
def risco(im, sel, a, b, linhas, cor=(14, 14, 16), forca=1.):      # traço de nanquim no espaço (a, b), medido em metros
    for pts, w in linhas:
        w = max(w * ESPT, .0085); c = bez(pts, 8); d = np.full(a.shape, 9.); esp_ = np.zeros(a.shape); n = len(c) - 1
        for i in range(n):
            p, q = c[i], c[i + 1]; dx, dy = q - p; t = np.clip(((a - p[0]) * dx + (b - p[1]) * dy) / (dx * dx + dy * dy + 1e-12), 0, 1); e = np.hypot(a - p[0] - t * dx, b - p[1] - t * dy); m = e < d; d[m] = e[m]; esp_[m] = (w / 2 * max(.6, math.sin(math.pi * (i + .5) / n)))
        k = (np.clip((esp_ - d) / .0014 + .5, 0, 1) * sel * forca)[..., None]; im[:] = im * (1 - k) + np.array(cor, float) * k

def pintar_base(O, rosto):
    M = mapas_b(O); im = np.zeros((N, N, 3)); ok = np.zeros((N, N), bool); P_ = {}
    for n, m in M.items(): p, no = mapas(m, (N, N)); s = ~np.isnan(p[..., 0]) & ~ok; ok |= s; P_[n] = (np.nan_to_num(p), no, s)
    src = np.array(Image.open(os.path.join(RAIZ, 'material/modelos/personagem-simples.png')).convert('RGB').resize((N, N), Image.NEAREST)).astype(float) / 255; r, g, b = src[..., 0], src[..., 1], src[..., 2]; lum = .3 * r + .59 * g + .11 * b
    pele = (r > g * 1.1) & (g > b) & (r > .42); jeans = b > r + .05; esc_ = (lum < .28) & ~jeans; claro = ~(pele | jeans | esc_); D = np.ones((N, N))                      # dobras originais
    for m in (pele, jeans, esc_, claro): D[m] = lum[m] / np.median(lum[m])
    PB, PT_ = np.array([232, 232, 236.]), np.array([30, 30, 33.])
    # ── camisa e calção
    p, no, s = P_['body']; x, y, z = p[..., 0], p[..., 1], p[..., 2]; ax = np.abs(x); fr = y < .0; cam = s & (z > .952)
    zi = np.clip(((z - .94) / .02).astype(int), 0, 45); lim = np.full((2, 46), .226)
    for k in range(46):
        for l in (0, 1):
            m = cam & (zi == k) & ((x > 0) == bool(l))
            if m.any(): lim[l, k] = ax[m].max() * .90
    lb = cam & (ax > np.minimum(lim[(x > 0).astype(int), zi], .226)) & (z < 1.50); pr = (ax < .070) | (ax > .145) & ~lb      # faixa branca do lado: 90% da largura do tronco naquela altura
    im[cam] = np.where(pr[..., None], PT_, PB)[cam]
    est = cam & (((x > .02) & (z > 1.42) & fr) | (~fr & (z > 1.20))); D[est | cam & lb] = 1                                                   # apaga a estampa original
    vz = np.where(y < .02, 1.722 - .160 * (1 - np.clip(ax / .200, 0, 1)) ** .92, 1.700); d_ = z - vz; larg = np.where(y < .02, .034, .022)
    im[cam & (d_ > -.008)] = (10, 10, 12); im[cam & (d_ > 0)] = PB; im[cam & (d_ > larg)] = (10, 10, 12); forro = cam & (d_ > larg + .007); im[forro] = (24, 24, 27)                      # segunda pele preta
    rr = np.hypot(x, y - .025); im[s & (z > 1.66) & (rr < .112)] = (24, 24, 27)
    f_ = cam & fr & (d_ < -.008); xx_ = ax
    # luz pintada: volume dos peitorais, abdômen e cintura (a sombra é da textura, como no PS1)
    vol = np.ones((N, N)); pe = np.hypot((ax - .105) / .115, (z - 1.475) / .085); vol += .10 * np.clip(1 - pe, 0, 1) - .30 * np.exp(-((z - (1.385 + 1.6 * (ax - .10) ** 2)) / .014) ** 2) * (ax < .225) * (ax > .012); vol -= .22 * np.exp(-(ax / .007) ** 2) * (z > 1.06) * (z < 1.56)
    for zc in (1.305, 1.225, 1.145): vol -= .20 * np.exp(-((z - zc - .010 * np.cos(ax * 40)) / .008) ** 2) * (ax < .095) * (ax > .01)
    vol -= .20 * np.exp(-((ax - .105 + .02 * (z < 1.12)) / .008) ** 2) * (z > 1.08) * (z < 1.35); vol -= .20 * ss(.17, .26, ax) + .12 * ss(1.10, .96, z); im[f_] = (im * vol[..., None])[f_]
    risco(im, f_, xx_, z, [([(.014, 1.412), (.060, 1.388), (.120, 1.390), (.180, 1.416), (.218, 1.462)], .0085), ([(.012, 1.300), (.045, 1.292), (.078, 1.304)], .005), ([(.012, 1.220), (.045, 1.212), (.076, 1.224)], .005), ([(.10, 1.33), (.110, 1.25), (.098, 1.15)], .005), ([(.21, 1.38), (.18, 1.35), (.155, 1.35)], .006), ([(.215, 1.31), (.185, 1.29), (.165, 1.295)], .005), ([(.205, 1.18), (.175, 1.12), (.185, 1.04)], .005)])
    ct_ = cam & ~fr & (d_ < -.008); risco(im, ct_, xx_, z, [([(.0, 1.62), (.002, 1.40), (.0, 1.05)], .006), ([(.03, 1.36), (.08, 1.32), (.15, 1.35)], .006), ([(.02, 1.18), (.045, 1.10), (.035, 1.02)], .006)])
    cal = s & (z <= .952) & (z > .505); im[cal] = PT_; lado = cal & (no[..., 0] * np.sign(x) > .70); im[lado & (np.abs(y + .006) < .026)] = (8, 8, 9); im[lado & (np.abs(y + .006) < .020)] = PB; im[cal & (z < .535)] = PB; im[cal & (z < .514)] = PT_
    # ── pernas brancas com músculo e penugem embaixo
    pn = s & (z <= .505); im[pn] = PB; lx = ax - .160; risco(im, pn & (no[..., 1] < 0), lx, z, [([(-.045, .455), (-.015, .428), (.020, .428), (.048, .452)], .006), ([(.030, .385), (.044, .32), (.026, .24)], .007), ([(-.034, .385), (-.046, .32), (-.026, .25)], .007), ([(.004, .40), (.008, .32), (.0, .23)], .004)])
    risco(im, pn & (no[..., 1] >= 0), lx, z, [([(-.04, .455), (0, .470), (.04, .455)], .007), ([(0, .42), (.004, .34), (0, .27)], .007), ([(-.045, .30), (-.02, .262), (0, .275), (.02, .262), (.045, .30)], .006)])
    ga = np.arctan2(y - .014, lx) * 9 / (2 * math.pi); dente = .150 + .030 * np.abs((ga % 1) * 2 - 1); im[pn & (z < dente + .008)] = (12, 12, 12); im[pn & (z < dente)] = (240, 172, 24)
    # ── braços
    p, no, s = P_['arms']; x, y, z = p[..., 0], p[..., 1], p[..., 2]; ax = np.abs(x); xs_ = np.linspace(.1, 1.05, 60); cy = np.interp(ax, xs_, [EIXO(v)[0] for v in xs_]); cz = np.interp(ax, xs_, [EIXO(v)[1] for v in xs_])
    gr = np.degrees(np.arctan2(-(z - cz), -(y - cy))) % 360; g2_ = (gr + 180) % 360 - 180; im[s] = PB; man = s & (ax < .437); im[man] = PT_                                                  # 0 = frente, 90 = baixo, 180 = trás, 270 = cima
    im[man & (ax > .396)] = (8, 8, 9); im[man & (ax > .402)] = PB; im[man & (ax > .431)] = (8, 8, 9); lc_ = .215 + .125 * ss(-55, 25, g2_) ; cv_ = man & (ax < .396) & (g2_ > -55) & (g2_ < 100); im[cv_ & (ax < lc_ + .007)] = (8, 8, 9); im[cv_ & (ax < lc_)] = PB      # faixa branca da cava, como na arte
    K = .0017; g2 = (gr + 180) % 360 - 180                                                                                               # graus → metros na circunferência
    G = lambda L: [([(v, a * K) for v, a in pts], w) for pts, w in L]
    risco(im, man, ax, g2 * K, G([([(.20, -66), (.27, -58), (.345, -62), (.385, -78)], .016)]), (104, 104, 110)); risco(im, man, ax, g2 * K, G([([(.21, -46), (.28, -38), (.35, -46)], .008)]), (66, 66, 72))
    pe_ = s & (ax >= .437); vb = 1 + .06 * np.cos(np.radians(g2 + 60)) - .20 * np.exp(-((ax - .497) / .012) ** 2) - .16 * ss(.70, .80, ax) - .20 * np.clip(np.cos(np.radians(gr - 100)), 0, 1); im[pe_ & (ax < .80)] = (im * vb[..., None])[pe_ & (ax < .80)]
    risco(im, pe_, ax, g2 * K, G([([(.445, 55), (.475, 42), (.505, 10)], .008), ([(.505, -62), (.56, -40), (.63, -22), (.70, -14)], .010), ([(.53, 22), (.59, 34), (.655, 28)], .008), ([(.56, -92), (.62, -98), (.70, -94)], .007), ([(.45, 105), (.485, 112), (.53, 100)], .007)]))
    g3 = gr - 180; risco(im, pe_, ax, g3 * K, G([([(.445, 5), (.49, -4), (.53, 2)], .008), ([(.52, 50), (.58, 42), (.67, 46)], .008), ([(.56, -34), (.62, -28), (.70, -34)], .007)]))
    mao = s & (ax >= .80); im[mao & (ax < .806)] = (60, 60, 66); D[mao] = np.clip(1 + (ndi.gaussian_filter(D, .8)[mao] - 1) * 1.1, .62, 1.06); D[pe_ & ~mao] = 1 + (np.clip(D[pe_ & ~mao], .8, 1.1) - 1) * .45; D[s & (ax > .74) & (ax < .82)] = 1                         # (some o relógio da base)
    # ── cabeça: rosto pintado do Quazin nas medidas da base + cabelo da base em preto
    p, no, s = P_['head']; x, y, z = p[..., 0], p[..., 1], p[..., 2]; F, KF = rosto; zl = np.interp(z, [1.68, 1.761, 1.8125, 1.843, 1.885, 1.913, 1.96], [1.68, 1.738, 1.784, 1.813, 1.8482, 1.870, 1.915]); xl = x / 1.17
    sx, sy = (xl * 1.06 + .10) * KF, (1.99 - ((zl - 1.74) * 1.06 + 1.752)) * KF; H2, W_ = F.shape[:2]; F = ndi.gaussian_filter(F, (3.5, 3.5, 0)); f3 = np.stack([ndi.map_coordinates(F[..., c], [np.clip(sy, 0, H2 - 1), np.clip(sx, 0, W_ - 1)], order=1) for c in range(3)], -1)
    pl = np.array([204, 156, 130.]); q = (ss(-.030, -.062, y) * ss(1.735, 1.765, z))[..., None]; cab = s & ((lum < .30) | (z > 1.955)) & ~((y < -.05) & (z < 1.905)); ppl = s & ~cab
    im[ppl] = (f3 * q + pl * (1 - q))[ppl]; ruido = np.clip(D, .82, 1.12); nk = s & (z < 1.765) & (y > -.09); im[nk] *= .80
    or_ = ppl & (ax > .080) & (y > -.01) & (y < .06) & (z > 1.83); im[or_] = np.array([206, 146, 122.]); gh = np.clip(lum / max(np.median(lum[cab]), .02), .5, 2.4); im[cab] = (np.array([21, 19, 21.]) * gh[..., None])[cab]
    fd = cab & (ax > .066) & (z < 1.925) & (y < .075) & (y > -.09); kf = (ss(1.925, 1.875, z) * .78)[..., None]; im[fd] = (im * (1 - kf) + np.array([168, 126, 106.]) * kf)[fd]                 # degradê do lado
    D[s] = 1; D[ppl & (y > -.05)] = 1 + (ruido[ppl & (y > -.05)] - 1) * .30
    im = im * np.clip(1 + (D - 1) * .75, .55, 1.22)[..., None]; im = np.round(np.clip(im, 0, 255) / 255 * 31) / 31 * 255
    return salvar(espalhar(im, ok, 5), 'base_v2'), M

def pes_e_mechas(bv, O):
    X = Malha('extras'); W2 = (128, 128)
    for s, L in ((1, 'L'), (-1, 'R')):
        c = [np.array([[s * .158 + math.cos(ang(j, 6)) * r, .016 + math.sin(ang(j, 6)) * r, z] for j in range(6)]) for z, r in ((.20, .036), (.10, .038), (.035, .054))]; loft(X, c, (0, 0, 60, 60), w_perna(L))
        wf = lambda p, L=L: (lambda t: {'foot.' + L: 1 - t, 'toe.' + L: t})(float(ss(-.07, -.13, p[1])))
        for dx, ln in ((-.32, .185), (.06, .215), (.44, .185)):
            d = np.array([s * math.sin(dx), -math.cos(dx), 0]); o = np.array([s * .158, .012, .040]); tubo(X, [o, o + d * ln * .6 + (0, 0, .002), o + d * ln + (0, 0, -.014)], [.042, .038, .024], (64, 0, 40, 60), wf, N=5, achata=.85)
            tubo(X, [o + d * ln * .93 + (0, 0, -.010), o + d * (ln + .055) + (0, 0, -.027)], [.018, .002], (108, 0, 18, 30), wf, N=4, fecha=False)
        o = np.array([s * .158, .03, .038]); tubo(X, [o, o + (0, .085, -.018)], [.034, .006], (64, 0, 40, 60), wf, N=5)
    t = np.zeros((128, 128, 3)); t[:] = (238, 172, 22); [t.__setitem__((slice(r, r + 2), slice(0, 104)), (188, 104, 12)) for r in range(5, 60, 9)]; t[:34, 106:] = (44, 37, 32)
    rng = np.random.default_rng(4); h = 18 + 16 * rng.random((1, 128)) + 8 * rng.random((60, 128)); t[64:124] = np.stack([h * 1.02, h * .93, h], -1); cam = salvar(t, 'extras_v2'); H = Malha('cabelo_v2')
    def mecha(p0, d1, comp, larg, curva):
        p0, d1, curva = np.array(p0, float), np.array(d1, float), np.array(curva, float); d1 /= np.linalg.norm(d1); ei = [p0 + d1 * comp * t_ + curva * comp * t_ * t_ for t_ in (0, .55, 1.)]; n = p0 - np.array([0, .01, 1.88]); n /= np.linalg.norm(n); an = []
        for i, p in enumerate(ei): d = ei[min(i + 1, 2)] - ei[max(i - 1, 0)]; d /= np.linalg.norm(d); s_ = np.cross(d, n); s_ /= np.linalg.norm(s_) + 1e-9; q = np.cross(s_, d); q = q if q @ n > 0 else -q; L_ = larg * (1, .8, .05)[i]; an.append(np.array([p + s_ * L_, p + q * L_ * .55, p - s_ * L_, p - q * L_ * .25]))
        loft(H, an, (int(rng.integers(0, 90)), 64, 34, 58), lambda p: {'spine.005': 1.})
    def sup(g, z): a = math.radians(g); d = Vector((math.sin(a), -math.cos(a), 0)); h_ = bv.ray_cast(Vector((0, .01, z)) + d * .6, -d)[0]; return np.array(h_), np.array(d)
    for g, z, dx, c in ((-52, 1.965, -.10, .062), (-34, 1.972, -.30, .066), (-17, 1.976, -.38, .060), (0, 1.978, -.30, .052), (15, 1.976, .34, .060), (31, 1.972, .40, .066), (50, 1.965, .20, .060)): p, d = sup(g, z); mecha(p - d * .010, d * .34 + (dx, 0, -1), c, .019, -d * .20 + (dx * .3, 0, 0))   # franja
    for g in (124, 141, 158, 175, 192, 209, 226, 240): p, d = sup(g, 1.845); mecha(p - d * .012, d * .02 + (0, 0, -1), .150 - .0010 * abs(g - 180), .021, d * .10)          # nuca comprida
    for g, z in ((150, 2.02), (210, 2.02), (-25, 2.035), (28, 2.035)): p, d = sup(g, z); mecha(p - d * .010, d * .9 + (.2 * d[0], 0, -.15), .050, .017, (0, 0, -.7))      # topo desarrumado
    orientar(X); orientar(H); return X, H, cam, W2

def rosto_folha():                               # reaproveita a pintura do rosto da v1 (sem foto)
    src = open('tools/blender/quazin_rosto.py').read(); ini = src.index('    # ───── pintura do rosto numa folha'); fim = src.index("    I.crop((int(.02 * K)")
    loc = 'def _f():\n    I = None\n' + src[ini:fim] + '    return F, K\n'; ns = dict(globals()); ns['np'] = np; exec(loc, ns); return ns['_f']()

if __name__ == '__main__':
    A, O = base(); cam, M = pintar_base(O, rosto_folha()); B = Malha('b'); [(lambda b: (B.v.extend(M[n].v), B.f.extend(tuple(b + i for i in f) for f in M[n].f)))(len(B.v)) for n in ('body',)]; TORSO_BVH = B.bvh(); BVC = M['head'].bvh()
    _p = escudo_malhas(); esc_m, esc_t, _ = _p; masc = pecas_mascara()[0]; ext, cab_, camx, tx = pes_e_mechas(BVC, O)
    globals()['PRETO'] = None; mb = material('quazin_base', cam)
    PRETO = bpy.data.materials.new('contorno_brilho'); PRETO.use_nodes = True; PRETO.node_tree.nodes['Principled BSDF'].inputs[0].default_value = (.004, .004, .004, 1); PRETO.use_backface_culling = True
    for n, o in O.items():
        o.data.materials.clear(); o.data.materials.append(mb); [setattr(p, 'material_index', 0) for p in o.data.polygons]
    def add(m, c, t, ct=0):
        ob = m.objeto(A, material(m.nome, c), t); ob.matrix_parent_inverse = A.matrix_world.inverted()
        if ct: k = contornar(ob, ct, A); k.matrix_parent_inverse = A.matrix_world.inverted()
        return ob
    fixos = [add(esc_m, TEX + '/escudo.png', esc_t), add(ext, camx, tx, CT)]
    if CT: [setattr(contornar(O[n], CT, A), 'matrix_parent_inverse', O[n].matrix_parent_inverse.copy()) for n in ('body', 'arms')]
    ORDEM = ['f_index', 'f_middle', 'f_ring', 'f_pinky']; poses(A)
    h = add(cab_, camx, tx)
    def sair(nome):
        t = 0
        for o in bpy.data.objects:
            if o.type == 'MESH' and not o.name.startswith('contorno'): o.data.calc_loop_triangles(); t += len(o.data.loop_triangles)
        bpy.ops.wm.save_as_mainfile(filepath=f'{EX2}/{nome}.blend'); bpy.ops.export_scene.gltf(filepath=f'{EX2}/{nome}.glb', export_format='GLB', export_animations=True, export_animation_mode='ACTIONS'); print('OK', nome, t, 'tri', os.path.getsize(f'{EX2}/{nome}.glb') // 1024, 'KB')
    sair('quazin_sem_cabeca_v2'); bpy.data.objects.remove(h); bpy.data.objects.remove(O['head']); add(masc[0], masc[1], masc[2], CT); sair('quazin_com_cabeca_v2')
