# CABEÇA v2 do GAUL (24/12): o diretor passou adiante que "não parece". Causa: a v1 deformava a cabeça pequena da base (rosto fino, quase careca, nariz em bico).
# Aqui a cabeça é MODELADA do zero: rosto largo com papada, nariz de bolota, orelha de abano e cabelo ondulado com volume em arco em volta da testa.
# Rosto pintado à mão, olhando fotos só como referência (nenhuma foto na textura). Usado pelo gaul.py.
TC = 512; PC = (0, 0, 400, 330); PH = (0, 336, 400, 170); PO = (410, 0, 96, 130)            # atlas: cabeça, cabelo, orelha
OLHO = dict(x=.0365, z=1.9010, rx=.0148, rz=.0054); BOCA = dict(z=1.8130, hw=.0265)
SK, SK_S, SK_L, CAB_, GRI_ = (np.array(c, float) for c in ((214, 156, 126), (158, 100, 78), (238, 190, 160), (40, 34, 33), (112, 106, 104)))
#        z      meia-largura  frente(y)  costas(y)  expoente
ANEIS = [(1.660, .064, -.044, .082, 2.0), (1.715, .067, -.050, .080, 2.0), (1.744, .074, -.068, .080, 2.1), (1.757, .066, -.090, .082, 2.3), (1.772, .0735, -.099, .086, 2.5), (1.792, .0850, -.1000, .092, 2.6), (1.813, .0925, -.1000, .098, 2.6),
         (1.836, .0965, -.1000, .104, 2.5), (1.8485, .0985, -.1000, .107, 2.5), (1.862, .1000, -.0995, .110, 2.5), (1.882, .1000, -.0985, .114, 2.5), (1.901, .0985, -.0960, .117, 2.5), (1.921, .0980, -.1010, .119, 2.4), (1.952, .0985, -.1000, .120, 2.3), (1.985, .0945, -.0930, .116, 2.15), (2.012, .0800, -.0760, .100, 2.05), (2.031, .0580, -.0500, .076, 2.0), (2.043, .0320, -.0220, .050, 2.0)]
FX = [0, .105, .215, .36, .56, .76, .91, 1.0]                            # colunas da frente (fração da meia-largura)
TR = [28, 58, 90]                                                        # colunas de trás (graus depois da lateral)
g2 = lambda a, b, s, t: math.exp(-(a / s) ** 2 - (b / t) ** 2)
def ponto(z, col):                                                       # col 0…len(FX)+len(TR)-1, metade x>0
    w, yf, yb, e = (float(np.interp(z, [a[0] for a in ANEIS], [a[k] for a in ANEIS])) for k in (1, 2, 3, 4)); yc = .012
    if col < len(FX): f = FX[col]; x = w * f; y = yc + (yf - yc) * (max(0, 1 - f ** e)) ** (1 / e)
    else: a = math.radians(TR[col - len(FX)]); x = w * math.cos(a); y = yc + (yb - yc) * math.sin(a)
    if y < 0 and z > 1.75:
        nz = lambda t: it([(1.836, 0), (1.8485, .020), (1.862, .029), (1.882, .0190), (1.901, .0110), (1.921, .002)], t); nw = it([(1.836, .020), (1.8485, .0245), (1.862, .0205), (1.882, .0140), (1.921, .011)], z)
        y -= nz(z) * math.exp(-(x / nw) ** 2 * .75) * (1.836 < z < 1.921)
        y += .0065 * g2(x - .036, z - 1.900, .016, .011); y -= .0040 * g2(x - .038, z - 1.921, .026, .010)           # órbita funda, sobrancelha saltada
        y -= .0060 * g2(x - .055, z - 1.852, .022, .020); y -= .0050 * g2(x, z - 1.813, .022, .010); y += .0025 * g2(x, z - 1.795, .020, .006); y -= .0050 * g2(x, z - 1.776, .022, .012)     # maçã, boca, vinco, queixo
        if z < 1.80: x *= 1 + .05 * g2(x - .075, z - 1.785, .03, .015)
    return np.array([x, y, z])
def grade(zs): n = len(FX) + len(TR); return [[ponto(z, j) for j in range(n)] + [ponto(z, j) * (-1, 1, 1) for j in range(n - 2, 0, -1)] for z in zs]
def ucol(aneis):                                                         # u por comprimento de arco, frente com o dobro de espaço
    r = aneis[7]; n = len(r); c = [0]; i0 = len(FX) + len(TR) - 1                                                                   # costura atrás
    for k in range(n): a, b = r[(i0 + k) % n], r[(i0 + k + 1) % n]; c.append(c[-1] + np.linalg.norm(a - b) * (1.0 if (a[1] + b[1]) / 2 < .0 else .45))
    return i0, np.array(c) / c[-1]
def casca(M, aneis, painel, w, usar=None, tampa=None):
    n = len(aneis[0]); i0, U = ucol(aneis if len(aneis) > 7 else [aneis[0]] * 8); X, Y, L, A = painel; zz = np.array([np.mean([p[2] for p in r]) for r in aneis]); cz = [0]
    for i in range(1, len(aneis)): cz.append(cz[-1] + np.linalg.norm(aneis[i][len(FX) - 1] - aneis[i - 1][len(FX) - 1]))
    V = 1 - np.array(cz) / (cz[-1] + (.03 if tampa is not None else 0)); v = [p for r in aneis for p in r]; f, uv = [], []; P = lambda i, k: (X + 1.5 + (L - 3) * U[k], Y + 1.5 + (A - 3) * V[i])
    for i in range(len(aneis) - 1):
        for k in range(n):
            a, b = (i0 + k) % n, (i0 + k + 1) % n; q = [i * n + a, i * n + b, (i + 1) * n + b, (i + 1) * n + a]
            if usar and not any(usar(j) for j in q): continue
            g = [P(i, k), P(i, k + 1), P(i + 1, k + 1), P(i + 1, k)]; g_ = 1 if k >= n / 2 else 0; f.append(tuple(q[g_:] + q[:g_])); uv.append(g[g_:] + g[:g_])          # diagonal espelhada nos dois lados
    if tampa is not None:
        c = len(v); v.append(tampa); i = len(aneis) - 1
        for k in range(n): a, b = (i0 + k) % n, (i0 + k + 1) % n; f.append((i * n + a, i * n + b, c)); uv.append([P(i, k), P(i, k + 1), (X + 1.5 + (L - 3) * (U[k] + U[k + 1]) / 2, Y + 1.5)])
    M.junta(v, f, uv, w)
# ── cabelo: linha (y a partir do qual tem cabelo) em função da altura — entradas fundas; nuca e costeleta
def linha(x, z): ax = np.abs(x); t = ss(1.995, 2.030, z); return (-.034 - .007 * ss(1.925, 1.985, z) + .012 * ss(1.90, 1.88, z)) * (1 - t) + (-.040 - .006 * ss(.022, .050, ax)) * t
def base_cab(x, y): return np.where(np.asarray(y) > .046, 1.826 - .010 * ss(.06, .11, np.asarray(y)), np.where(np.asarray(y) > .034, 1.850, 1.884))                             # embaixo: costeleta na frente da orelha, nuca atrás
def cabeca():
    M = Malha('head'); wt = lambda p: (lambda k: {'spine.005': k, 'spine.004': 1 - k})(float(ss(1.695, 1.755, p[2]))); casca(M, grade([a[0] for a in ANEIS]), PC, wt, tampa=np.array([0, .016, 2.047]))
    H = Malha('cabelo'); r_ = np.random.default_rng(5); zs = [1.806, 1.828, 1.853, 1.884, 1.915, 1.945, 1.972, 1.996, 2.015, 2.031, 2.043]; G = np.array(grade(zs)); n = G.shape[1]; O_ = G.copy(); dentro = np.zeros(G.shape[:2], bool); C = np.array([0, .018, 1.93])
    for i in range(len(zs)):
        for j in range(n):
            p = G[i, j]; e = (p - C) / np.array([.098, .108, .115]) ** 2; e /= np.linalg.norm(e); e = e * (1 if zs[i] > 1.93 else np.array([1, 1, 0])); e /= np.linalg.norm(e)
            s = min(p[1] - linha(p[0], p[2]), (p[2] - base_cab(p[0], p[1])) * 1.4); k = float(ss(-.012, .016, s)); dentro[i, j] = s > -.012
            alto = (.0165 * float(ss(1.79, 1.875, p[2])) ** .7 + .006 * ss(1.94, 2.02, p[2]) + .004 * ss(.0, .08, p[1])) * (1 + .30 * (r_.random() - .5) + .16 * (-1) ** (i + j) * (zs[i] > 1.88)); O_[i, j] = p + e * (-.007 + (alto + .007) * k)
    casca(H, [list(r) for r in O_], PH, lambda p: {'spine.005': 1.}, usar=lambda q: dentro.reshape(-1)[q], tampa=np.array([0, .018, 2.075]))
    Q = Malha('orelhas')
    for s in (1, -1):                                                    # orelha de abano: borda, concha funda e costas
        borda = [(-.002, 1.858), (-.003, 1.880), (.000, 1.905), (.012, 1.919), (.027, 1.919), (.035, 1.905), (.031, 1.882), (.020, 1.862), (.008, 1.850)]; y0, z0 = .013, 1.886
        abre = lambda y, z, e=0: (s * (it([(-.003, .0975), (.012, .1070), (.035, .1235)], y) - .006 * ss(1.885, 1.850, z) + e), y, z); v = [abre(y, z) for y, z in borda] + [abre(y0 + (y - y0) * .62, z0 + (z - z0) * .66, -.0012) for y, z in borda] + [abre(.010, 1.884, -.009)] + [(s * .094, .012 + (y - .012) * .75, z0 + (z - z0) * .8) for y, z in borda]
        m = len(borda); uvp = lambda k: (PO[0] + 6 + (v[k][1] + .005) / .042 * (PO[2] - 12), PO[1] + 6 + (1.921 - v[k][2]) / .073 * (PO[3] - 12)); f = []
        for k in range(m): b = (k + 1) % m; f += [(k, b, m + b, m + k), (m + k, m + b, 2 * m), (b, k, 2 * m + 1 + k, 2 * m + 1 + b)]
        f = f if s < 0 else [q[::-1] for q in f]; Q.junta(v, f, [[uvp(k) for k in q] for q in f], lambda p: {'spine.005': 1.})
    return M, H, Q
# ── rosto pintado: folha frontal (x, z)
def rosto2():
    S_ = 2; im = Image.new('RGB', (LF, HF), tuple(int(c) for c in SK)); q_ = lambda x, z: ((x + X0F) * K, (Z1F - z) * K); mm = .001
    def por(cor, m, borra, f): im.paste(tuple(int(c) for c in cor), mask=m.filter(ImageFilter.GaussianBlur(borra * K)).point(lambda v: int(v * f)))
    def mancha(pts, cor, borra, f=1.): m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon([q_(*p) for p in bez(list(pts) + [pts[0]], 6)], fill=255); por(cor, m, borra, f)
    def bola(x, z, a, b, cor, borra, f=1.): m = Image.new('L', im.size, 0); X, Y = q_(x, z); ImageDraw.Draw(m).ellipse((X - a * K, Y - b * K, X + a * K, Y + b * K), fill=255); por(cor, m, borra, f)
    def fio(pts, cor, w, borra=.0005, f=1., pontas=.25):
        m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m); c = bez(pts, 14); n = len(c)
        for i, (x, z) in enumerate(c): r = w / 2 * K * max(pontas, abs(math.sin(math.pi * i / (n - 1))) ** .6); X, Y = q_(x, z); d.ellipse((X - r, Y - r, X + r, Y + r), fill=255)
        por(cor, m, borra, f)
    D2 = lambda fn, pts, *a, **k: [fn([(s * x, z) for x, z in pts], *a, **k) for s in (1, -1)]; B2 = lambda x, *a: [bola(s * x, *a) for s in (1, -1)]
    # grandes volumes
    bola(0, 1.982, .056, .036, SK_L, .016, .95); bola(-.010, 1.990, .024, .013, (250, 214, 190), .008, .75); B2(.098, 1.93, .014, .07, SK_S, .010, .55)
    B2(.056, 1.858, .024, .017, (224, 142, 116), .010, .85); B2(.050, 1.868, .014, .007, (240, 176, 148), .006, .75); B2(.092, 1.83, .012, .05, SK_S, .010, .6)
    mancha([(-.080, 1.815), (-.045, 1.835), (0, 1.838), (.045, 1.835), (.080, 1.815), (.076, 1.775), (0, 1.757), (-.076, 1.775)], (176, 126, 106), .010, .50)            # sombra da barba feita
    bola(0, 1.779, .019, .010, (222, 158, 132), .006, .9); D2(mancha, [(.046, 1.800), (.066, 1.810), (.074, 1.785), (.056, 1.772)], (206, 146, 120), .006, .7)              # queixo redondo e bochecha caída
    fio([(-.072, 1.782), (-.046, 1.767), (0, 1.761), (.046, 1.767), (.072, 1.782)], (140, 86, 68), .0050, .0022, .75)                                                 # dobra do queixo → papada
    for z, w, f in ((1.943, .040, .75), (1.955, .050, .75), (1.968, .046, .55), (1.981, .034, .30)): fio([(-w, z - .003), (-w * .45, z + .0020), (0, z - .0005), (w * .45, z + .0020), (w, z - .003)], (148, 92, 72), .0025, .0008, f)
    # órbita: sombra funda junto do nariz, pálpebra gorda caída por fora
    D2(mancha, [(.012, 1.913), (.030, 1.916), (.056, 1.913), (.062, 1.902), (.052, 1.893), (.024, 1.892), (.013, 1.899)], (156, 95, 74), .0035, .95); B2(.0165, 1.903, .0045, .008, (128, 76, 60), .0030, .8)
    D2(mancha, [(.026, 1.9115), (.044, 1.9130), (.058, 1.9075), (.057, 1.9015), (.040, 1.9075), (.026, 1.9075)], (206, 146, 120), .0016, .85)
    D2(mancha, [(.020, 1.8925), (.036, 1.8900), (.054, 1.8935), (.052, 1.8830), (.037, 1.8785), (.023, 1.8830)], (212, 150, 126), .0020, .95); D2(fio, [(.0185, 1.8900), (.027, 1.8815), (.040, 1.8790), (.054, 1.8860)], (122, 70, 56), .0030, .0009, .9)          # bolsa
    D2(fio, [(.021, 1.8935), (.036, 1.8915), (.050, 1.8945)], (150, 92, 76), .0016, .0005, .8)
    e = OLHO
    for s in (1, -1):
        fm = [(s * (e['x'] + e['rx'] * a), e['z'] + e['rz'] * b) for a, b in ((-1, -.35), (-.55, .55), (.0, .72), (.55, .40), (1, -.40), (.45, -.85), (-.35, -.90))]; m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon([q_(*p) for p in bez(fm + [fm[0]], 8)], fill=255)
        ol = Image.new('RGB', im.size, (178, 160, 150)); d = ImageDraw.Draw(ol); X, Y = q_(s * e['x'], e['z'] + .0004)
        for r, c in ((.0060, (56, 38, 28)), (.0046, (88, 62, 44)), (.0026, (16, 11, 10))): r *= K; d.ellipse((X - r, Y - r, X + r, Y + r), fill=c)
        r = .0011 * K; d.ellipse((X - r - 9, Y - r - 7, X + r - 9, Y + r - 7), fill=(240, 240, 240)); im.paste(ol, mask=m.filter(ImageFilter.GaussianBlur(1.5)))
        fio([(s * (e['x'] - .0150), e['z'] - .0018), fm[1], fm[2], fm[3], (s * (e['x'] + .0165), e['z'] - .0038)], (40, 24, 20), .0034, .0004, 1, .5); fio([fm[0], fm[6], fm[5], fm[4]], (122, 70, 58), .0012, .0004, .8)
        fio([(s * .020, 1.9065), (s * .034, 1.9095), (s * .048, 1.9070), (s * .058, 1.8990)], (118, 70, 56), .0020, .0006, .9)
        fio([(s * .0160, 1.9190), (s * .027, 1.9210), (s * .041, 1.9205), (s * .054, 1.9165), (s * .0655, 1.9085)], (76, 52, 43), .0084, .0014, .94, .5); fio([(s * .019, 1.9188), (s * .034, 1.9205), (s * .052, 1.9165)], (50, 34, 29), .0040, .0011, .8)                                 # sobrancelha baixa e quase reta
        for a, b in ((.0665, 1.8985), (.0670, 1.8930), (.0655, 1.8870)): fio([(s * .0575, 1.8945), (s * (a + .004), b)], (158, 102, 82), .0014, .0005, .6)
    fio([(-.0050, 1.9250), (-.0060, 1.9170), (-.0045, 1.9100)], (142, 88, 70), .0020, .0009, .38); fio([(.0050, 1.9250), (.0060, 1.9170), (.0045, 1.9100)], (142, 88, 70), .0020, .0009, .38)
    # nariz largo de ponta redonda
    D2(mancha, [(.0085, 1.908), (.0135, 1.885), (.0240, 1.867), (.0265, 1.851), (.0190, 1.852), (.0100, 1.872)], (174, 112, 88), .0026, .85); mancha([(-.0050, 1.908), (.0050, 1.908), (.0072, 1.868), (-.0072, 1.868)], (240, 188, 160), .0024, .85)
    bola(0, 1.860, .0150, .0100, (230, 158, 132), .0028, .95); bola(-.002, 1.863, .0045, .0036, (252, 216, 196), .0016, .9); B2(.0205, 1.854, .0058, .0062, (212, 144, 118), .0016, .9)
    D2(fio, [(.0240, 1.8635), (.0282, 1.8555), (.0262, 1.8480), (.0195, 1.8462)], (120, 68, 54), .0024, .0006, .85); B2(.0112, 1.8468, .0056, .0022, (58, 28, 24), .0008, .95); fio([(-.0185, 1.8425), (0, 1.8400), (.0185, 1.8425)], (160, 104, 84), .0040, .0020, .6)
    # bigode chinês fundo, boca de canto caído
    D2(fio, [(.0285, 1.8530), (.0360, 1.8390), (.0405, 1.8220), (.0420, 1.8040)], (128, 74, 58), .0042, .0014, .88); D2(mancha, [(.030, 1.846), (.044, 1.838), (.050, 1.815), (.043, 1.812)], (230, 164, 138), .0040, .55)
    fio([(-.0035, 1.8405), (-.0040, 1.8240)], (180, 122, 102), .0018, .0007, .7); fio([(.0035, 1.8405), (.0040, 1.8240)], (180, 122, 102), .0018, .0007, .7); b = BOCA['z']; h = BOCA['hw']
    mancha([(-.0235, b), (-.009, b + .0066), (0, b + .0050), (.009, b + .0066), (.0235, b), (0, b - .0005)], (178, 98, 84), .0009, .95); mancha([(-.0215, b - .0005), (0, b + .0002), (.0215, b - .0005), (.012, b - .0092), (0, b - .0104), (-.012, b - .0092)], (206, 126, 110), .0011, .95); bola(-.002, b - .0050, .0085, .0020, (232, 164, 148), .0014, .7)
    fio([(-h - .001, b - .0014), (-.014, b + .0002), (0, b - .0006), (.014, b + .0002), (h + .001, b - .0014)], (72, 28, 26), .0030, .0004, 1, .5); D2(fio, [(h + .001, b + .0010), (h + .0045, b - .0055)], (150, 94, 76), .0026, .0012, .6); fio([(-.015, b - .0135), (0, b - .0150), (.015, b - .0135)], (142, 88, 72), .0036, .0014, .85)
    bola(.0455, 1.877, .0014, .0014, (120, 70, 56), .0005, .7); bola(-.060, 1.846, .0013, .0013, (120, 70, 56), .0005, .6)
    return np.array(im.filter(ImageFilter.GaussianBlur(2))).astype(float)
def pintar_cabeca(M, H, Q):
    n = TC; im = np.zeros((n, n, 3)); ok = np.zeros((n, n), bool); gr = lambda k: ndi.zoom(rng.random((n // k + 2, n // k + 2)), k, order=1)[:n, :n]
    p, no = mapas(M, (n, n)); s = ~np.isnan(p[..., 0]); p = np.nan_to_num(p); ok |= s; x, y, z = p[..., 0], p[..., 1], p[..., 2]; ax = np.abs(x); F = rosto2(); g = [ndi.gaussian_filter(F[..., c], 1.6) for c in range(3)]
    f3 = np.stack([ndi.map_coordinates(c, [np.clip((Z1F - z) * K, 0, HF - 1), np.clip((x + X0F) * K, 0, LF - 1)], order=1) for c in g], -1); q = (ss(-.020, -.050, y) * ss(1.745, 1.757, z))[..., None]; lat = SK * np.array([.90, .86, .84]); im[s] = (f3 * q + lat * (1 - q))[s]
    pes = s & (z < 1.752); im[pes] = (SK * .87)[None] * (1 - .14 * ss(1.752, 1.735, z))[pes][:, None]; im[s & (y < 0) & (np.abs(z - 1.722 - .10 * (ax * .6) ** 1) < .0022)] = SK * .60; 0
    sd = np.minimum(y - linha(x, z), (z - base_cab(x, y)) * 1.4) + .010 * (gr(10) - .5) + .012 * (gr(4) - .5); k = (np.clip(sd / .010 + .55, 0, 1) * (.80 + .2 * rng.random((n, n))))[..., None]; k = np.where(s[..., None], k, 0); im = im * (1 - k) + CAB_ * 1.15 * k                                  # raiz do cabelo na pele
    p, no = mapas(H, (n, n)); h = ~np.isnan(p[..., 0]); p = np.nan_to_num(p); ok |= h; x, y, z = p[..., 0], p[..., 1], p[..., 2]; from_ = np.stack([x, y, z * .8], -1)[h]                                       # ondas: mechas curvas claro/escuro
    a_ = np.arctan2(x, -(y - .018)); w1 = np.sin(a_ * 17 + 5.0 * np.sin(z * 95 + 3 * gr(24)) + 5 * gr(16)); w2 = np.sin(z * 520 + 4 * np.sin(a_ * 9) + 6 * gr(12)); on = .5 + .30 * w1 + .20 * w2 + .35 * (rng.random((n, n)) - .5); mg = np.clip(.42 * ss(1.985, 1.90, z) * ss(.10, .0, y) + .10 + .5 * (gr(5) - .5), 0, .8)[..., None]
    cor = (CAB_ * (1 - mg) + GRI_ * mg) * (.62 + .85 * np.clip(on, 0, 1.2))[..., None]; im[h] = cor[h]
    p, no = mapas(Q, (n, n)); o = ~np.isnan(p[..., 0]); p = np.nan_to_num(p); ok |= o; y, z = p[..., 1], p[..., 2]; im[o] = SK * np.array([1.0, .92, .90]); d = np.hypot((y - .013) / .0145, (z - 1.889) / .021); m = o & (d < 1); im[m] = np.array([178, 108, 88.]); m = o & (np.hypot((y - .009) / .007, (z - 1.881) / .011) < 1); im[m] = np.array([112, 58, 48.]); m = o & (np.abs(d - 1.12) < .08); im[m] = np.array([232, 172, 146.])
    im[ok] *= (1 + .05 * (gr(3) - .5))[ok][:, None]; im = np.round(np.clip(im, 0, 255) / 255 * 31) / 31 * 255; return salvar(espalhar(im, ok, 4), 'gaul_cabeca')
def montar_cabeca(A):
    M, H, Q = cabeca(); mt = material('gaul_cabeca', pintar_cabeca(M, H, Q))
    for m in (M, H, Q): o = m.objeto(A, mt, (TC, TC)); o.matrix_parent_inverse = A.matrix_world.inverted(); normais(o, 75 if m is not H else 60)
# o corte da boca e dos olhos (rostos_elenco.py) embaralha a luz dos vértices novos: copia de volta a luz da cabeça inteira, ponto a ponto
def guardar_luz(ns):
    from mathutils.geometry import barycentric_transform as bt
    o = bpy.data.objects['head']; me = o.data; me.calc_loop_triangles(); R = o.matrix_world.to_3x3(); V = [o.matrix_world @ v.co for v in me.vertices]; T_ = [tuple(t.vertices) for t in me.loop_triangles]; Lz = [[(R @ me.corner_normals[l].vector).normalized() for l in t.loops] for t in me.loop_triangles]; bv = BVHTree.FromPolygons(V, T_); velho = ns['gravar']
    def gravar(bm, q):
        velho(bm, q); d = q.data; M = q.matrix_world; Ri = M.to_3x3().inverted(); N_ = [None] * len(d.loops)
        for p in d.polygons:
            p.use_smooth = True; c = M @ p.center
            for l in p.loop_indices: a = M @ d.vertices[d.loops[l].vertex_index].co; h, _, i, _ = bv.find_nearest(a.lerp(c, .02)); N_[l] = (Ri @ bt(h, *[V[k] for k in T_[i]], *Lz[i])).normalized()
        d.normals_split_custom_set(N_)
    ns['gravar'] = gravar
