# QUAZIN — cabeça dele (versão sem a máscara). Rosto PINTADO à mão, estilizado (nenhuma foto entra na textura): sobrancelha grossa,
# olho escuro amendoado, bigode ralo, pinta na têmpora, cabelo preto volumoso com franja, degradê no lado e nuca comprida.
TR = (512, 512); P_CAB, P_PES, P_CBL, P_ORE = (0, 0, 512, 300), (0, 304, 256, 40), (0, 348, 512, 164), (260, 304, 60, 40)
PELE, PELE_S, PELE_R = (222, 178, 152), (178, 128, 104), (214, 140, 124)
def w_cab(p): t = float(ss(1.735, 1.775, p[2])); return {'spine.004': 1 - t, 'spine.005': t}
NH = 30; CY = .000
def angs_cab():                                 # colunas mais juntas no rosto
    f = np.linspace(-1, 1, 15); f = np.sign(f) * np.abs(f) ** 1.15 * 80; b = np.linspace(80, 280, 17)[1:-1]; return np.radians(np.concatenate([f, b]))     # 0 = frente, + = lado +X
def pecas_rosto():
    M = Malha('quazin_rosto'); A = angs_cab(); N = len(A)
    zs = [1.734, 1.742, 1.753, 1.766, 1.777, 1.7845, 1.792, 1.802, 1.812, 1.822, 1.834, 1.846, 1.856, 1.867, 1.880, 1.898, 1.920, 1.942, 1.957]
    hw = np.interp(zs, [1.734, 1.753, 1.777, 1.80, 1.83, 1.86, 1.90, 1.93, 1.957], [.026, .043, .0555, .0635, .0700, .0735, .0740, .066, .036])
    df = np.interp(zs, [1.734, 1.742, 1.753, 1.777, 1.81, 1.85, 1.88, 1.91, 1.94, 1.957], [.066, .085, .091, .090, .090, .087, .090, .085, .062, .032]); db = np.interp(zs, [1.734, 1.77, 1.80, 1.84, 1.90, 1.94, 1.957], [.020, .045, .072, .090, .096, .078, .045])
    g = lambda v, c, s_: math.exp(-((v - c) / s_) ** 2)
    def ponto(a, h, f, b, z):
        s_, c = math.sin(a), math.cos(a); e = 2.18; x = math.copysign(abs(s_) ** (2 / e), s_) * h; y = CY - math.copysign(abs(c) ** (2 / e), c) * (f if c > 0 else b)
        if c > 0:
            ax_ = abs(x); nz = np.interp(z, [1.803, 1.809, 1.816, 1.828, 1.850, 1.868], [.0, .017, .0235, .018, .0085, .002])
            y -= nz * g(x, 0, .0115 if z > 1.822 else .0150)                                # nariz reto
            y += .0085 * g(ax_, .031, .014) * g(z, 1.8485, .0105)                            # órbitas
            y -= .0040 * g(z, 1.8700, .0075) * g(ax_, .026, .024)                            # arcada
            y -= .0055 * g(x, 0, .020) * (g(z, 1.7915, .0045) + .95 * g(z, 1.779, .0050)) - .003 * g(x, 0, .022) * g(z, 1.7845, .0025)      # lábios
            y -= .0050 * g(x, 0, .018) * g(z, 1.750, .010); y -= .0035 * g(ax_, .046, .014) * g(z, 1.822, .014)              # queixo, maçã
        return [x, y, z]
    an = [np.array([ponto(a, h, f, b, z) for a in A]) for z, h, f, b in zip(zs, hw, df, db)][::-1]
    esc = lambda r: (np.array(r) - (0, 0, 1.74)) * 1.06 + (0, -.004, 1.752)                    # leve aumento: não some em cima do corpão
    an = [esc(r) for r in an]
    # painel: a frente (±80°) ocupa 62% da largura
    grau = np.degrees(A); U = np.interp(np.append(grau, 280), [-80, 80, 280], [0, .62, 1])
    X, Y, L, H_ = P_CAB; zt, zb = an[0][0][2], an[-1][0][2]; P = lambda i, j: (X + .5 + (L - 1) * U[j], Y + .5 + (H_ - 1) * (zt - an[i][0][2]) / (zt - zb))
    v = [p for r in an for p in r]; f, uv = [], []
    for i in range(len(an) - 1):
        for j in range(N): f.append((i * N + j, i * N + (j + 1) % N, (i + 1) * N + (j + 1) % N, (i + 1) * N + j)); uv.append([P(i, j), P(i, j + 1), P(i + 1, j + 1), P(i + 1, j)])
    for i in (0, len(an) - 1):
        c = len(v); v.append(np.mean(an[i], 0))
        for j in range(N): f.append((c, i * N + j, i * N + (j + 1) % N)); uv.append([P(i, j), P(i, j), P(i, j + 1)])
    M.junta(v, f, uv, w_cab); crn = M.bvh()
    pes = [np.array([[math.cos(ang(j, 12)) * r * 1.0, cy + math.sin(ang(j, 12)) * r, z] for j in range(12)]) for r, cy, z in ((.054, .018, 1.80), (.053, .018, 1.775), (.056, .020, 1.755), (.064, .021, 1.735))]
    loft(M, pes, P_PES, w_cab)
    # orelhas
    for s in (1, -1):
        h = crn.ray_cast(Vector((s, .012, 1.848)), Vector((-s, 0, 0)))[0]; bx = abs(h.x); co = [(-.006, 1.874), (.006, 1.880), (.018, 1.874), (.022, 1.858), (.016, 1.840), (.006, 1.824), (-.003, 1.823), (-.006, 1.840)]
        co = [(y + .008, (z - 1.74) * 1.02 + 1.756) for y, z in co]; base = [(s * (bx - .004), y, z) for y, z in co]; bor = [(s * (bx + .010 + .007 * float(ss(.0, .028, y))), y + .003, z) for y, z in co]; cen = [(s * (bx + .004), np.mean([p[0] for p in co]), np.mean([p[1] for p in co]))]
        n = len(co); v = base + bor + cen; fs, uvs = [], []; oy = [p[0] for p in co]; oz = [p[1] for p in co]; ou = lambda i: (P_ORE[0] + 4 + 50 * (v[i][1] - min(oy)) / (max(oy) - min(oy) + .003), P_ORE[1] + 3 + 34 * (max(oz) - v[i][2]) / (max(oz) - min(oz)))
        for j in range(n): q = (j, (j + 1) % n, n + (j + 1) % n, n + j); fs.append(q); uvs.append([(P_ORE[0] + 2, P_ORE[1] + 2)] * 4); t = (n + j, n + (j + 1) % n, 2 * n); fs.append(t); uvs.append([ou(i) for i in t])
        M.junta(v, fs, uvs, w_cab)
    # ── cabelo: capacete com volume + mechas
    C = Malha('quazin_cabelo'); rng = np.random.default_rng(13); NC = 26; topo_z = esc([[0, 0, 1.957]])[0][2]
    def pele_em(a, z):                           # ponto da pele na direção a (0 = frente), altura z
        d = Vector((math.sin(a), -math.cos(a), 0)); h = crn.ray_cast(Vector((0, .005, z)) + d * .6, -d)[0]; return np.array(h) if h else np.array([d.x * .02, .005 + d.y * .02, z])
    def linha(a):                                # borda de baixo do cabelo por ângulo (graus a partir da frente)
        g_ = abs((math.degrees(a) + 180) % 360 - 180); return float(np.interp(g_, [0, 25, 50, 66, 80, 100, 112, 125, 145, 180], [1.916, 1.913, 1.903, 1.895, 1.893, 1.888, 1.868, 1.815, 1.770, 1.756]))
    def vol(a, t): g_ = abs((math.degrees(a) + 180) % 360 - 180); return np.interp(t, [0, .35, .75, 1], [.030, .024, .013, .005]) * np.interp(g_, [0, 60, 90, 130, 180], [1.05, 1.0, .85, 1.0, 1.1])
    an = []; AC = [2 * math.pi * j / NC for j in range(NC)]
    for k, t in enumerate([0, .12, .28, .46, .64, .82, 1.]):
        r = []
        for j, a in enumerate(AC):
            if k < 4:                                                       # coroa: cúpula fofa
                f_ = math.radians((8, 30, 52, 72)[k]); rr_ = 1 + .05 * rng.uniform(-1, 1); r.append(np.array([math.sin(a) * math.sin(f_) * .103 * rr_, .010 - math.cos(a) * math.sin(f_) * (.112 if math.cos(a) > 0 else .118) * rr_, 1.905 + math.cos(f_) * .115 * rr_])); continue
            zl = linha(a) + (.007 if j % 2 else -.007) * (t == 1); tz = topo_z - .006; z = tz - (tz - zl) * t ** 1.25
            p = pele_em(a, min(z, topo_z - .010)); d = np.array([math.sin(a), -math.cos(a), 0]); q = vol(a, t) * (1 + .22 * rng.uniform(-1, 1) * (0 < t < 1)); up_ = .034 * (1 - t) ** 1.4 + .004 * rng.uniform(-1, 1) * (0 < t < 1); r.append(p + d * q * (.55 + .45 * min(1, t * 3)) + (0, 0, up_))
        an.append(np.array(r))
    dent = np.array([p * (.90, .90, 1) + (0, 0, .010) for p in an[-1]]); loft(C, an + [dent], P_CBL, w_cab, fecha0=True)
    cb = C.bvh()
    def mecha(p0, d1, comp, larg, curva, esp_=.45):   # mecha facetada: base larga → ponta
        p0 = np.array(p0, float); d1 = np.array(d1, float); d1 /= np.linalg.norm(d1); curva = np.array(curva, float); ei = [p0 + d1 * comp * t + curva * comp * t * t for t in (0, .35, .7, 1.)]
        cent = np.array([0, .005, 1.86]); n = p0 - cent; n /= np.linalg.norm(n); u0 = rng.integers(0, 440); an_ = []
        for i, p in enumerate(ei):
            d = ei[min(i + 1, 3)] - ei[max(i - 1, 0)]; d /= np.linalg.norm(d); s_ = np.cross(d, n); s_ /= np.linalg.norm(s_) + 1e-9; q = np.cross(s_, d); L_ = larg * (1, .95, .62, .06)[i]
            an_.append(np.array([p + s_ * L_, p + q * L_ * esp_ * 1.2, p - s_ * L_, p - q * L_ * esp_]))
        loft(C, an_, (int(u0), P_CBL[1], 60, P_CBL[3]), w_cab, fecha1=False)
    sup = lambda a, z, r=.0: (lambda d: (lambda h: np.array(h) + np.array(d) * r if h else pele_em(a, z))(cb.ray_cast(Vector((0, .005, z)) + d * .6, -d)[0]))(Vector((math.sin(a), -math.cos(a), 0)))
    for g_, z, dx, c_, l_ in ((-58, 1.945, -.35, .050, .017), (-44, 1.950, -.30, .056, .018), (-30, 1.954, -.25, .062, .018), (-17, 1.956, -.32, .060, .019), (-4, 1.957, -.38, .062, .018), (9, 1.957, .30, .058, .017), (22, 1.955, .34, .062, .019), (35, 1.952, .38, .060, .018), (49, 1.947, .36, .054, .017), (62, 1.942, .25, .048, .016), (-10, 1.975, .5, .058, .017), (15, 1.977, .6, .060, .017), (-36, 1.972, -.5, .060, .017), (40, 1.972, .5, .058, .016)):      # franja
        a = math.radians(g_); d = np.array([math.sin(a), -math.cos(a), 0]); mecha(sup(a, z + .010, .001), d * .42 + (dx * .55, 0, -1), 1.22 * c_ * rng.uniform(.82, 1.22), l_ * rng.uniform(.85, 1.15), -d * .18 + (dx * .42, 0, 0))
    for g_ in range(75, 290, 15):                                                             # lados e coroa
        a = math.radians(g_ + rng.uniform(-5, 5)); d = np.array([math.sin(a), -math.cos(a), 0]); tr_ = 125 < g_ < 235; mecha(sup(a, 1.955 + rng.uniform(-.01, .015), -.006), d * .35 + (0, 0, -1), .072 if tr_ else .050, .018, -d * .14)
    for g_ in range(122, 242, 12):                                                            # nuca comprida (mullet)
        a = math.radians(g_); d = np.array([math.sin(a), -math.cos(a), 0]); mecha(sup(a, 1.862, -.010), -d * .16 + (0, 0, -1), .100 + .022 * math.cos(math.radians((g_ - 180) * 1.6)), .020, d * .13)
    for k in range(20):                                                                       # topo desarrumado
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(.008, .058); r *= 1.25; h = cb.ray_cast(Vector((math.sin(a) * r, .008 - math.cos(a) * r, 2.3)), Vector((0, 0, -1)))[0]
        if h: d = np.array([math.sin(a), -math.cos(a), 0]); mecha(np.array(h) + (0, 0, -.004), d * .9 + (rng.uniform(-.4, .4), rng.uniform(-.4, .4), rng.uniform(.15, .40)), rng.uniform(.040, .058), .015, (0, 0, -.55))
    orientar(M); orientar(C)
    # ───── pintura do rosto numa folha (x, z) de frente
    K = 4200; W_, H2 = int(.20 * K), int(.26 * K); zc = lambda x, z: ((x * 1.06 + .10) * K, (1.99 - ((z - 1.74) * 1.06 + 1.752)) * K)
    I = Image.new('RGB', (W_, H2), PELE)
    def camada(fn, blur, alfa=1.):
        nonlocal I
        m = Image.new('L', I.size, 0); cor = fn(ImageDraw.Draw(m)); m = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda q: int(q * alfa)); I = Image.composite(Image.new('RGB', I.size, cor), I, m)
    el = lambda d, x, z, rx, rz_: d.ellipse((*zc(x - rx, z + rz_), *zc(x + rx, z - rz_)), fill=255); pg = lambda d, P_: d.polygon([zc(*p) for p in P_], fill=255)
    par = lambda fn: [fn(s) for s in (1, -1)]
    camada(lambda d: (par(lambda s: el(d, s * .044, 1.822, .017, .012)), (222, 146, 126))[1], 34, .55)                         # corado
    camada(lambda d: (par(lambda s: el(d, s * .030, 1.8500, .019, .0125)), (166, 112, 92))[1], 20, .75)                       # sombra das órbitas
    camada(lambda d: (par(lambda s: pg(d, [(s * .0075, 1.864), (s * .013, 1.852), (s * .0165, 1.815), (s * .0095, 1.822)])), (180, 126, 102))[1], 14, .75)      # lados do nariz
    camada(lambda d: (pg(d, [(-.004, 1.862), (.004, 1.862), (.0055, 1.818), (-.0055, 1.818)]), (240, 202, 178))[1], 10, .8); camada(lambda d: (el(d, 0, 1.8165, .0075, .0045), (238, 192, 170))[1], 9, .7)
    camada(lambda d: (el(d, 0, 1.8050, .0170, .0030), (142, 90, 74))[1], 8, .75); camada(lambda d: (par(lambda s: el(d, s * .0072, 1.8068, .0034, .0018)), (70, 38, 34))[1], 3, .95)
    camada(lambda d: (par(lambda s: d.line([zc(s * .0150, 1.816), zc(s * .0172, 1.811), zc(s * .0150, 1.8065)], fill=255, width=6)), (150, 96, 78))[1], 4, .8)
    camada(lambda d: (par(lambda s: pg(d, [(s * .052, 1.80), (s * .064, 1.83), (s * .080, 1.80), (s * .060, 1.745), (s * .035, 1.735)])), (176, 126, 104))[1], 26, .55)       # mandíbula
    camada(lambda d: (el(d, 0, 1.7705, .016, .0035), (172, 116, 96))[1], 9, .6)
    # boca
    camada(lambda d: (pg(d, [(-.0245, 1.7845), (-.012, 1.7905), (-.004, 1.7935), (0, 1.7920), (.004, 1.7935), (.012, 1.7905), (.0245, 1.7845), (0, 1.7835)]), (178, 98, 94))[1], 4)
    camada(lambda d: (pg(d, [(-.0235, 1.7842), (0, 1.7835), (.0235, 1.7842), (.014, 1.7765), (.005, 1.7740), (-.005, 1.7740), (-.014, 1.7765)]), (204, 122, 114))[1], 4); camada(lambda d: (el(d, 0, 1.7790, .009, .0018), (230, 160, 150))[1], 5, .7)
    camada(lambda d: (d.line([zc(*p) for p in ((-.0255, 1.7838), (-.012, 1.7848), (0, 1.7838), (.012, 1.7848), (.0255, 1.7838))], fill=255, width=7), (92, 40, 40))[1], 2)
    # bigode ralo: fiozinhos, mais cheio nos cantos
    r2 = np.random.default_rng(5); m = Image.new('L', I.size, 0); d = ImageDraw.Draw(m)
    for _ in range(300):
        s = r2.choice((-1, 1)); t = r2.beta(2.0, 1.5); x = s * (.003 + .024 * t); z = 1.7962 - .0058 * t ** 1.8 + r2.normal(0, .0014); d.line([zc(x, z), zc(x + s * .0022, z - .0028)], fill=int(95 + 110 * t), width=3)
    I = Image.composite(Image.new('RGB', I.size, (58, 36, 30)), I, m.filter(ImageFilter.GaussianBlur(1.5)).point(lambda q: int(q * .58)))
    # olhos amendoados
    def olho(s):
        nonlocal I
        d = ImageDraw.Draw(I); P_ = [(.0155, 1.8462), (.021, 1.8512), (.029, 1.8540), (.037, 1.8522), (.0440, 1.8472), (.037, 1.8432), (.028, 1.8418), (.020, 1.8432)]; d.polygon([zc(s * a, b) for a, b in P_], fill=(232, 224, 218))
        d.ellipse((*zc(s * .0298 - .0061, 1.8482 + .0061), *zc(s * .0298 + .0061, 1.8482 - .0061)), fill=(46, 28, 22)); d.ellipse((*zc(s * .0298 - .0030, 1.8482 + .0030), *zc(s * .0298 + .0030, 1.8482 - .0030)), fill=(8, 6, 6)); d.ellipse((*zc(s * .0298 - .0030, 1.8512), *zc(s * .0298 - .0008, 1.8490)), fill=(240, 240, 240))
        d.line([zc(s * a, b) for a, b in P_[:5]], fill=(26, 16, 15), width=13, joint='curve'); d.line([zc(s * a, b) for a, b in [P_[4], P_[5], P_[6], P_[7], P_[0]]], fill=(124, 78, 66), width=5)
        d.line([zc(s * a, b) for a, b in ((.0165, 1.8530), (.028, 1.8578), (.041, 1.8548), (.046, 1.8500))], fill=(146, 96, 80), width=5)
    olho(1); olho(-1); camada(lambda d: (par(lambda s: d.line([zc(s * .018, 1.8385), zc(s * .030, 1.8355), zc(s * .042, 1.8390)], fill=255, width=7)), (168, 114, 98))[1], 6, .7)
    # sobrancelhas grossas, pouco arqueadas
    m = Image.new('L', I.size, 0); d = ImageDraw.Draw(m)
    for s in (1, -1): d.polygon([zc(s * a, b) for a, b in ((.0095, 1.8640), (.0110, 1.8715), (.026, 1.8762), (.038, 1.8752), (.0500, 1.8640), (.037, 1.8690), (.024, 1.8672))], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(3)); d = ImageDraw.Draw(m)
    for _ in range(170): s = r2.choice((-1, 1)); t = r2.uniform(0, 1); x = .0100 + .038 * t; z = np.interp(x, [.0095, .026, .038, .050], [1.867, 1.8715, 1.8715, 1.8645]) + r2.normal(0, .0009); d.line([zc(s * x, z), zc(s * (x + .003), z + .0018 * (1 - 1.8 * t))], fill=255, width=4)
    I = Image.composite(Image.new('RGB', I.size, (30, 21, 19)), I, m)
    d = ImageDraw.Draw(I); d.ellipse((*zc(.0535, 1.8625), *zc(.0563, 1.8597)), fill=(118, 74, 60)); I = I.filter(ImageFilter.GaussianBlur(2.2)); F = np.array(I).astype(float)
    I.crop((int(.02 * K), 0, int(.18 * K), H2)).resize((336, 546), Image.LANCZOS).save(DIR + '/inspecao/rosto_pintado.png')
    # ── atlas do rosto
    pos, nor = mapas(M, TR); ok = ~np.isnan(pos[..., 0]); x, y, z = np.nan_to_num(pos[..., 0]), np.nan_to_num(pos[..., 1]), np.nan_to_num(pos[..., 2]); yy, xx = np.mgrid[0:TR[1], 0:TR[0]]
    T = np.zeros((TR[1], TR[0], 3)); T[:] = PELE; cab = ok & (yy < 301)
    fx = ndi.map_coordinates; sx, sy = (x + .10) * K, (1.99 - z) * K; fro = np.stack([fx(F[..., c], [np.clip(sy, 0, H2 - 1), np.clip(sx, 0, W_ - 1)], order=1) for c in range(3)], -1)
    q = ss(.030, -.020, y)[..., None]; lado = np.array(PELE, float) * .93; T[cab] = (fro * q + lado * (1 - q))[cab]
    # costeleta em degradê (taper fade): some descendo na frente da orelha; por trás da orelha até a nuca, cheio
    gr = np.abs(np.degrees(np.arctan2(x, -(y - .0)))); zl = np.interp(gr, [0, 50, 66, 80, 100, 112, 125, 180], [2.2, 2.2, 1.900, 1.898, 1.890, 1.87, 1.80, 1.755]); base_f = np.interp(gr, [58, 68, 82, 100, 115, 130, 180], [1.905, 1.872, 1.858, 1.862, 1.845, 1.78, 1.745]); fade = np.clip((z - base_f) / np.maximum(.012, zl - base_f), 0, 1) ** 1.3 * (gr > 56)
    ru = np.random.default_rng(3).random(T.shape[:2]); fade = np.clip(fade * (.82 + .36 * ru), 0, 1)[..., None]; T = np.where(cab[..., None], T * (1 - fade) + np.array([24, 20, 22.]) * fade, T)
    pz = ok & (yy >= 304) & (yy < 344) & (xx < 256); T[pz] = np.array(PELE_S, float) * 1.04; T[pz] *= (.86 + .14 * ss(1.80, 1.74, z[pz]))[:, None]
    o_ = (yy >= 304) & (yy < 344) & (xx >= 260) & (xx < 320); T[o_] = (212, 156, 134); rr = np.hypot((xx - 286) / 17, (yy - 318) / 14); T[o_ & (rr < 1) & (rr > .72)] = (178, 118, 100); T[o_ & (np.hypot((xx - 281) / 9, (yy - 323) / 7) < 1)] = (150, 94, 78)
    # cabelo: fios
    h = P_CBL; rc = np.random.default_rng(8); fio = ndi.gaussian_filter(rc.random((h[3], 512)), (22, .8), mode='wrap'); fio = (fio - fio.min()) / (fio.max() - fio.min()); vv = np.linspace(0, 1, h[3])[:, None]
    lumc = 12 + 40 * fio ** 1.7 + 46 * np.exp(-((vv - .34) / .13) ** 2) * fio ** 2.2; T[h[1]:h[1] + h[3], :] = np.stack([lumc * .98, lumc * .94, lumc * 1.02], -1)
    ok[h[1]:] = True; cam = salvar(espalhar(T, ok, 4), 'rosto')
    return [(M, cam, TR, 0), (C, cam, TR, 0)]
