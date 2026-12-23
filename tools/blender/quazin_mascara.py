# QUAZIN — a CABEÇA DO GALO (máscara), decalcada da imagem do diretor. Peças: cabeça/penas, crista, bico (boca + bico de cima), barbelas.
TM = (1024, 1024); KM = 1.5
W_MASC = lambda p: {'spine.005': 1.}
def w_pena(p): t = float(ss(1.63, 1.79, p[2])); return {'spine.003': 1 - t, 'spine.005': t}
cr = lambda L: [(a / 3 + 200, b / 3 + 20) for a, b in L]                      # pontos medidos no recorte ampliado 3×
def poli(p): m = Image.new('L', REF.size, 0); ImageDraw.Draw(m).polygon([tuple(q) for q in p], fill=255); return np.array(m) > 0
suave = lambda p: [tuple(q) for q in bez(p + [p[0]], 8)]
BICO = cr([(303, 832), (330, 806), (372, 806), (420, 823), (465, 813), (505, 768), (557, 743), (612, 763), (652, 808), (700, 828), (760, 798), (800, 801), (826, 832), (800, 880), (772, 955), (722, 1028), (650, 1073), (560, 1090), (470, 1073), (400, 1028), (352, 940), (325, 885)])
BICO_C = cr([(318, 832), (332, 812), (372, 808), (420, 825), (465, 815), (505, 770), (557, 745), (612, 765), (652, 810), (700, 830), (760, 800), (800, 803), (814, 832), (760, 856), (700, 880), (650, 922), (612, 985), (561, 1082), (520, 1000), (480, 940), (430, 903), (372, 868)])
BARB_E = cr([(358, 985), (410, 1035), (480, 1072), (550, 1085), (522, 1140), (512, 1200), (524, 1262), (480, 1283), (420, 1265), (365, 1210), (345, 1130), (348, 1050)])
BARB_D = cr([(548, 1096), (560, 1070), (650, 1080), (720, 1040), (770, 985), (780, 1080), (775, 1180), (742, 1255), (680, 1303), (610, 1308), (550, 1270), (512, 1205), (510, 1150)])

def pecas_mascara():
    A = np.array(REF).astype(float); H, W = A.shape[:2]; r, g, b = A[..., 0], A[..., 1], A[..., 2]; yy, xx = np.mgrid[0:H, 0:W]
    verm = (r > 130) & (g < 70) & (b < 70); topo = verm & (yy < 232)
    lab, n = ndi.label(ndi.binary_closing(np.pad(topo, 12), iterations=5)[12:-12, 12:-12]); crista = lab == (1 + np.argmax(ndi.sum(np.ones_like(lab), lab, range(1, n + 1)))); crista = ndi.binary_fill_holes(crista)
    M = Malha('galo_mascara')
    # ── cabeça branca: silhueta da imagem (lado direito, sem a crista na frente) nos dois lados
    pr = [(153, 40), (160, 66), (172, 84), (190, 97), (212, 106), (237, 109), (262, 104), (280, 111), (300, 121), (322, 127), (345, 139), (362, 148)]        # (py, meia largura em px)
    N = 28; an = []; angs = [ang(j, N) for j in range(N)]
    for k, (py, hw) in enumerate(pr):
        z = wz(py); hw = hw * E; t = np.interp(py, [153, 212, 262, 362], [.45, 1, 1, 1]); df = np.interp(py, [153, 175, 212, 262, 300, 345, 362], [.060, .110, .150, .156, .160, .172, .178]); db = np.interp(py, [153, 175, 212, 262, 300, 345, 362], [.075, .125, .165, .165, .160, .165, .170])
        ringue = []
        for a in angs:
            c, s_ = math.cos(a), math.sin(a); e = 2.25; c2, s2 = math.copysign(abs(c) ** (2 / e), c), math.copysign(abs(s_) ** (2 / e), s_); yv = .012 + s2 * (df if s_ < 0 else db)
            if s_ < 0:                                                     # arcada da sobrancelha brava + órbita dos olhos
                xv = c2 * hw; br = math.exp(-((abs(xv) - .050) / .035) ** 2); yv -= .014 * br * math.exp(-((z - (1.885 + (abs(xv) - .05) * .5)) / .016) ** 2); yv += .008 * math.exp(-((abs(xv) - .062) / .03) ** 2 - ((z - 1.848) / .018) ** 2)
            ringue.append([c2 * hw, yv, z])
        an.append(np.array(ringue))
    # pelerine de penas: desce até a borda interna da gola em V, apoiada no peito
    fim = []
    for a in angs:
        c, s_ = math.cos(a), math.sin(a); x = c * .205; zc_ = 1.728 - .150 * (1 - min(1, abs(x) / .205)) ** .90 if s_ < 0 else 1.728 - .062 * abs(s_) ** .8 + .007 * (1 if len(fim) % 2 else -1) * abs(s_)
        o = Vector((x, -1 if s_ < 0 else 1, zc_)); h = TORSO_BVH.ray_cast(o, Vector((0, 1 if s_ < 0 else -1, 0)))[0]
        yv = (h.y if h and abs(c) < .93 else .04 + s_ * .05); fim.append([x, yv + s_ * .012, zc_ + .004 + .010 * abs(c)])
    fim = np.array(fim); base = an[-1]
    for f in (.35, .7, 1.): an.append(base * (1 - f) + fim * f + (np.array([0, -.012 * math.sin(math.pi * f), 0]) * (np.array([max(0, -math.sin(a)) for a in angs])[:, None])))
    dent = fim * (.90, .90, 1) + (0, .002, .012); an.append(dent)                                          # dobra pra dentro (não fica papel solto)
    # UV da cabeça: planar — frente e costas
    cx0, cy0 = 230, 150; pf = lambda a, b_: ((a - cx0) * KM + 4, (b_ - cy0) * KM + 4); pb = lambda a, b_: ((a - cx0) * .75 + 4, (b_ - cy0) * .75 + 516)
    v = [p for q in an for p in q]; f, uv = [], []; R = len(an); inv = lambda p: (p[0] / E + X0, Y0 - (p[2] - Z0) / E)
    for i in range(R - 1):
        for j in range(N):
            q = (i * N + j, i * N + (j + 1) % N, (i + 1) * N + (j + 1) % N, (i + 1) * N + j); m = (angs[j] + math.pi / N); fr = math.sin(m) < 0 and i < R - 2
            f.append(q); uv.append([(pf if fr else pb)(*inv(v[t])) for t in q])
    c = len(v); v.append(np.mean(an[0], 0) + (0, 0, .012))
    for j in range(N): q = (c, (j + 1) % N, j); fr = math.sin(angs[j] + math.pi / N) < 0; f.append(q); uv.append([(pf if fr else pb)(*inv(v[t])) for t in q])
    c = len(v); v.append(np.mean(an[-1], 0) + (0, 0, .07)); b0 = (R - 1) * N                                   # fundo escuro (a máscara solta não fica furada)
    for j in range(N): f.append((c, b0 + j, b0 + (j + 1) % N)); uv.append([(975, 920)] * 3)
    M.junta(v, f, uv, w_pena); cab = M.bvh()
    def yh(a, b_, pad=-.03):
        h = cab.ray_cast(Vector((wx(a), -1, wz(b_))), Vector((0, 1, 0)))[0]; return h.y if h else pad
    def dt(m): return ndi.distance_transform_edt(m)
    def em(D, a, b_): return D[int(np.clip(round(b_), 0, H - 1)), int(np.clip(round(a), 0, W - 1))]
    # ── crista: três gomos inflados; na testa ela encosta na cabeça (o bico em V)
    cE = ndi.binary_erosion(crista, iterations=1); D = dt(cE)
    linha = lambda P_, a, b_: min(math.hypot(a - p[0], b_ - p[1]) for p in P_)
    g1, g2 = bez(cr([(205, 200), (300, 185), (400, 210), (470, 260), (520, 318)])), bez(cr([(455, 65), (530, 105), (590, 180), (628, 280)]))
    def inf(a, b_): d_ = em(D, a, b_); h = .088 * math.sqrt(max(0, 1 - (1 - min(d_, 44) / 44) ** 2)); s_ = 1 - .34 * math.exp(-(linha(g1, a, b_) / 7) ** 2) - .34 * math.exp(-(linha(g2, a, b_) / 7) ** 2); return h * s_
    recuo = lambda a, b_: .012 + (a - 340) / 130 * .030                      # os gomos de trás ficam mais recuados
    cf = lambda a, b_: min(recuo(a, b_) - inf(a, b_), yh(a, b_, 9) - .014 - .10 * inf(a, b_)); ct = lambda a, b_: recuo(a, b_) + inf(a, b_) * 1.05
    def meio_c(a, b_): h = yh(a, b_, 9); return min(recuo(a, b_), h - .004) if h < 9 else recuo(a, b_)
    k0 = (222, 32); almofada(M, cE, 21, cf, ct, meio_c, lambda a, b_: ((a - k0[0]) * KM + 470, (b_ - k0[1]) * KM + 4), lambda a, b_: ((a - k0[0]) * .75 + 240, (b_ - k0[1]) * .75 + 516), W_MASC, tol=1.6)
    # ── boca (bico de baixo + dentes) e bico de cima
    mb, mc = poli(suave(BICO)), poli(suave(BICO_C)); Db, Dc = dt(mb), dt(mc)
    yb_ = lambda a, b_: yh(a, b_) + .004
    baixo = lambda a, b_: float(ss(300, 372, b_)) * math.exp(-((a - X0) / 52) ** 2)
    fb = lambda a, b_: yh(a, b_) - .012 - .020 * min(1, em(Db, a, b_) / 9) - .045 * baixo(a, b_) * min(1, em(Db, a, b_) / 7)
    k1 = (292, 262); almofada(M, mb, 13, fb, yb_, lambda a, b_: yh(a, b_) - .002 - .040 * baixo(a, b_), lambda a, b_: ((a - k1[0]) * KM + 470, (b_ - k1[1]) * KM + 320), lambda a, b_: ((a - k1[0]) * KM + 470, (b_ - k1[1]) * KM + 320), W_MASC, tol=1.0)
    def fc(a, b_):                                                          # quilha: sai da testa, avança e termina em gancho
        q = max(0, 1 - abs(a - X0) / 62) ** 1.15; t = np.clip((b_ - 268) / 112, 0, 1); pro = np.interp(t, [0, .15, .4, .65, .85, 1], [.012, .050, .108, .142, .142, .118])
        return yh(a, b_) - np.interp(t, [0, .3], [.010, .030]) - pro * .70 * q
    def mc_(a, b_): q = max(0, 1 - abs(a - X0) / 62) ** 1.15; t = np.clip((b_ - 268) / 112, 0, 1); return yh(a, b_) - np.interp(t, [0, .3], [.004, .024]) - q * .70 * np.interp(t, [0, .15, .4, .65, .85, 1], [.0, .008, .030, .062, .092, .110])
    k2 = (292, 262); almofada(M, mc, 12, fc, lambda a, b_: mc_(a, b_) + .018, mc_, lambda a, b_: ((a - k2[0]) * KM + 740, (b_ - k2[1]) * KM + 320), lambda a, b_: ((a - k2[0]) * .3 + 960, (b_ - k2[1]) * .3 + 960), W_MASC, tol=.9)
    # ── barbelas
    for P_, off, dy in ((BARB_E, (470, 520), .0), (BARB_D, (700, 520), -.010)):
        mk = poli(suave(P_)); Dk = dt(mk); q0 = (min(p[0] for p in P_) - 4, min(p[1] for p in P_) - 4)
        ce = lambda a, b_: yh(a, b_) - .030 - .020 * float(ss(420, 350, b_)) + dy
        inz = lambda a, b_: .034 * math.sqrt(max(0, 1 - (1 - min(em(Dk, a, b_), 22) / 22) ** 2))
        uvf = lambda a, b_, q0=q0, off=off: ((a - q0[0]) * KM + off[0], (b_ - q0[1]) * KM + off[1])
        almofada(M, mk, 15, lambda a, b_: ce(a, b_) - inz(a, b_), lambda a, b_: ce(a, b_) + inz(a, b_) * .7, ce, uvf, uvf, W_MASC, tol=1.2)
    orientar(M)
    # ───── pintura: decalque da imagem, peça por peça
    T = np.zeros((TM[1], TM[0], 3)); T[:] = (246, 246, 248); up = lambda im, k: np.array(Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).resize((int(im.shape[1] * k), int(im.shape[0] * k)), Image.LANCZOS)).astype(float)
    def colar(im, box, dest, k):
        x0, y0, x1, y1 = box; p = up(im[y0:y1, x0:x1], k); X, Y = dest; h = min(p.shape[0], TM[1] - Y); w = min(p.shape[1], TM[0] - X); T[Y:Y + h, X:X + w] = p[:h, :w]
    lum = A.mean(2); sat = A.max(2) - A.min(2)
    def estender(im, ok):                                                   # preenche fora da região com o pixel válido mais próximo
        i = ndi.distance_transform_edt(~ok, return_distances=False, return_indices=True); return im[i[0], i[1]]
    # cabeça: só o branco e o nanquim de dentro; o traço da silhueta sai (o contorno é a casca)
    silh = poli([(X0 + 40, 150)] + [(X0 + hw, py) for py, hw in pr] + [(X0 + 150, 376), (X0, 484), (X0 - 150, 376)] + [(X0 - hw, py) for py, hw in pr[::-1]] + [(X0 - 40, 150)])
    hB = A.copy(); cor = ndi.binary_dilation(crista, iterations=2) | ndi.binary_dilation(mb, iterations=2) | ndi.binary_dilation(poli(suave(BARB_E)) | poli(suave(BARB_D)), iterations=2); hB[cor | (sat > 60)] = (8, 8, 8)
    fundo = ndi.distance_transform_edt(cor | (sat > 60)); hB[(fundo > 6) & (yy > 236)] = (206, 206, 214); hB[(fundo > 6) & (yy <= 236)] = (246, 246, 248)     # por baixo das peças: só um filete preto na borda
    Ds = ndi.distance_transform_edt(silh); hB[Ds < 11] = (246, 246, 248); hB[(Ds >= 11) & (lum > 200) & ~cor] = np.maximum(hB, 236)[(Ds >= 11) & (lum > 200) & ~cor]
    gv = yy > 0; vz_ = 375 + 120 * (1 - np.clip(np.abs(xx - X0) / 158, 0, 1)) ** .90 - 16; hB[(yy > vz_ - 3) & ~cor] = (246, 246, 248)
    colar(hB, (230, 150, 545, 490), (4, 4), KM)
    back = Image.new('RGB', (315, 340), BR); d = ImageDraw.Draw(back)
    for i, (a, b_, l) in enumerate([(70, 175, 26), (245, 175, 26), (110, 205, 30), (205, 205, 30), (157, 190, 28), (50, 222, 26), (265, 222, 26), (90, 60, 20), (225, 62, 20), (157, 90, 24), (130, 135, 22), (185, 135, 22)]): traco(d, [(a - 5, b_ - l / 2), (a, b_), (a + 5, b_ + l / 2 - 4)], 6); traco(d, [(a + 14, b_ - l / 2 + 4), (a + 8, b_ + 2), (a + 5, b_ + l / 2 - 4)], 5)
    colar(np.array(back).astype(float), (0, 0, 315, 340), (4, 516), .75)
    # crista
    dC = ndi.binary_erosion(crista, iterations=2); nank = A.copy(); clar = (lum > 150) & crista & (sat < 120); nank[clar] = (232, 0, 13); cc = estender(nank, dC); colar(cc, (222, 32, 475, 240), (470, 4), KM)
    cb = np.zeros_like(A); cb[:] = (214, 2, 14); I = Image.fromarray(cb.astype(np.uint8)); d = ImageDraw.Draw(I)
    for L in ([(205, 200), (300, 185), (400, 210), (470, 260), (520, 318)], [(455, 65), (530, 105), (590, 180), (628, 280)]): traco(d, cr(L), 7, (8, 8, 8), (1, 0))
    colar(np.array(I).astype(float), (222, 32, 475, 240), (240, 516), .75)
    # boca: onde o bico de cima cobre, preto; bico de cima: só ele
    bB = A.copy(); bB[ndi.binary_dilation(mc, iterations=1)] = (10, 8, 6); okb = ndi.binary_erosion(mb, iterations=2); colar(estender(bB, okb), (292, 262, 480, 392), (470, 320), KM)
    okc = ndi.binary_erosion(mc, iterations=3) & ((sat > 90) | ((yy < 305) & (lum < 60) & (np.abs(xx - X0) > 8) & (np.abs(xx - X0) < 30) & (yy > 282))); colar(estender(A, okc), (292, 262, 480, 392), (740, 320), KM)
    T[950:, 950:] = (196, 96, 8); T[900:940, 950:1000] = (14, 14, 16)
    for P_, off in ((BARB_E, (470, 520)), (BARB_D, (700, 520))):
        mk = poli(suave(P_)); q0 = (int(min(p[0] for p in P_)) - 4, int(min(p[1] for p in P_)) - 4); ok = ndi.binary_erosion(mk, iterations=1) & (r > 120) & (g < 90) & (sat > 90); colar(estender(A, ok), (q0[0], q0[1], q0[0] + 104, q0[1] + 120), off, KM)
    return [(M, salvar(T, 'mascara'), TM, .0045)]
