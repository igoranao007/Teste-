# QUAZIN — corpo da fantasia (carregado por quazin.py): camisa do Treze, braços musculosos brancos, calção, pernas e pés de galo.
TC = (1024, 1024)
P_TOR, P_BRA, P_MAO, P_PER, P_CAL, P_PE = (0, 0, 1024, 420), (0, 424, 560, 360), (564, 424, 200, 120), (0, 788, 512, 232), (516, 788, 508, 232), (768, 424, 252, 120)
TORSO = esp([((0, .012, 1.16), (.205, .150, .34)), ((0, .02, 1.43), (.225, .150, .25)), ((.098, -.075, 1.475), (.135, .105, .095)), ((.155, .050, 1.38), (.085, .100, .27)),
             ((.105, .045, 1.655), (.15, .085, .088)), ((0, .012, 1.0), (.200, .150, .22)), ((.045, -.10, 1.27), (.055, .048, .06)), ((.045, -.10, 1.16), (.055, .045, .055)), ((0, .02, 1.72), (.105, .085, .09))])
BRACO = [((.255, .038, 1.602), (.130, .122, .126)), ((.385, .010, 1.592), (.125, .088, .092)), ((.375, .072, 1.560), (.125, .072, .088)), ((.555, .020, 1.556), (.135, .088, .086)), ((.60, .040, 1.545), (.15, .060, .070)), ((.73, .000, 1.538), (.15, .050, .048))]
PERNA = [((.135, -.02, .72), (.112, .118, .30)), ((.15, -.055, .62), (.075, .068, .17)), ((.158, -.015, .47), (.072, .074, .09)), ((.160, .035, .335), (.078, .085, .145)), ((.156, .015, .20), (.050, .052, .19))]

def w_tronco(p):
    z = p[2]; c = [('spine', 1.0), ('spine.001', 1.16), ('spine.002', 1.33), ('spine.003', 1.52)]; w = {}
    if z <= c[0][1]: w = {'spine': 1.}
    elif z >= c[-1][1]: w = {'spine.003': 1.}
    else:
        for (a, za), (b, zb) in zip(c, c[1:]):
            if za <= z <= zb: t = float(ss(za, zb, z)); w = {a: 1 - t, b: t}
    ax = abs(p[0]); s = float(ss(.13, .27, ax) * ss(1.47, 1.62, z)) * .55
    if s > 0: w = {k: x * (1 - s) for k, x in w.items()}; w['shoulder.' + ('L' if p[0] > 0 else 'R')] = s
    q = float(ss(1.06, .90, z)) * float(ss(.03, .12, ax)) * .6
    if q > 0: w = {k: x * (1 - q) for k, x in w.items()}; w['thigh.' + ('L' if p[0] > 0 else 'R')] = q
    return w
def w_braco(L):
    def w(p):
        x = abs(p[0]); a, b, c = float(ss(.17, .30, x)), float(ss(.415, .515, x)), float(ss(.755, .82, x))
        return {'shoulder.' + L: 1 - a, 'upper_arm.' + L: a * (1 - b), 'forearm.' + L: b * (1 - c), 'hand.' + L: c}
    return w
def w_perna(L):
    def w(p):
        z = p[2]; q, k, f = float(ss(1.04, .88, z)), float(ss(.535, .395, z)), float(ss(.12, .06, z))
        return {'spine': 1 - q, 'thigh.' + L: q * (1 - k), 'shin.' + L: k * (1 - f), 'foot.' + L: f}
    return w

NT = 32
def ang(j, N): return -math.pi / 2 + 2 * math.pi * j / N        # coluna 0 = frente (−Y); cresce pro lado +X
def anel_torso(z, inc=0., N=NT):
    return np.array([np.array([0, .012, z]) + np.array([math.cos(a), math.sin(a), 0]) * (raio((0, .012, z), (math.cos(a), math.sin(a), 0), TORSO) + inc) for a in (ang(j, N) for j in range(N))])

ORDEM = ['f_index', 'f_middle', 'f_ring', 'f_pinky']
def ossos_rig():
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=RIG)
    a = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]; return {b.name: np.array(a.matrix_world @ b.head_local) for b in a.data.bones}

def tubo(M, eixo, raios, painel, w, N=6, achata=1., cima=(0, 0, 1), fecha=True):   # tubo por uma linha de pontos
    eixo = [np.array(p, float) for p in eixo]; an = []
    for i, p in enumerate(eixo):
        d = eixo[min(i + 1, len(eixo) - 1)] - eixo[max(i - 1, 0)]; d /= np.linalg.norm(d); s = np.cross(d, cima); s /= np.linalg.norm(s); u = np.cross(s, d)
        an.append(np.array([p + (s * math.cos(a) + u * math.sin(a) * achata) * raios[i] for a in (2 * math.pi * j / N for j in range(N))]))
    loft(M, an, painel, w, fecha0=False, fecha1=fecha)

def pecas_corpo():
    global TORSO_BVH, OSSOS
    OSSOS = ossos_rig(); C = Malha('corpo')
    # ── tronco (camisa): barra solta por cima do calção
    zs = [.955, .985, 1.04, 1.10, 1.16, 1.22, 1.28, 1.34, 1.39, 1.43, 1.47, 1.51, 1.55, 1.59, 1.63, 1.665, 1.695, 1.72, 1.742]
    an = [anel_torso(z, .016 if z < .99 else .010 if z < 1.05 else .004) for z in zs][::-1]
    loft(C, an, P_TOR, w_tronco); nt = len(C.v); ntf = len(C.f)
    T_ = Malha('t'); T_.v, T_.f = list(C.v), list(C.f); TORSO_BVH = T_.bvh()
    quad = [np.array([[math.cos(ang(j, 16)) * a, .008 + math.sin(ang(j, 16)) * b, z] for j in range(16)]) for z, a, b in ((1.05, .185, .135), (.97, .190, .140), (.90, .165, .130), (.85, .110, .100), (.825, .05, .06))]
    loft(C, quad, (P_CAL[0], P_CAL[1], P_CAL[2], 60), w_tronco, fecha1=True)                                    # quadril do calção (fecha o vão entre as pernas)
    # gola do pescoço (anel preto da fantasia, onde a máscara encaixa)
    def anel_g(r, z): return np.array([[math.cos(ang(j, 16)) * r, .020 + math.sin(ang(j, 16)) * r * .95, z] for j in range(16)])
    loft(C, [anel_g(.068, 1.742), anel_g(.080, 1.757), anel_torso(1.742, .016, 16), anel_torso(1.72, .015, 16)], (916, 552, 104, 20), lambda p: {'spine.003': .6, 'spine.004': .4})
    # ── braços
    NB = 14; eixo = lambda x: np.array([x, np.interp(x, [.22, .45, .8], [.036, .034, -.006]), np.interp(x, [.22, .45, .8], [1.600, 1.572, 1.535])])
    xs = [.12, .165, .205, .25, .295, .335, .372, .405, .432, .455, .480, .515, .555, .60, .645, .69, .735, .78, .805]
    for s, L in ((1, 'L'), (-1, 'R')):
        an = []
        for x in xs:
            o = eixo(x); inc = .010 * float(x < .405) + .005 * float(.405 <= x < .43)
            enc = float(np.interp(x, [.12, .165, .205, .25, .295], [.30, .52, .76, .95, 1])); an.append(np.array([(o + np.array([0, math.cos(a), math.sin(a)]) * enc * (raio(o, (0, math.cos(a), math.sin(a)), BRACO) + inc)) * (s, 1, 1) for a in (math.pi + 2 * math.pi * j / NB for j in range(NB))]))
        loft(C, an, (P_BRA[0], P_BRA[1], P_BRA[2], P_BRA[3]) if 1 else 0, w_braco(L), fecha1=True)
        # o painel do braço corre em u = ângulo, v = comprimento (ver pintura)
        # ── mão: palma + 4 dedos + polegar (grossos, de luva de mascote)
        m = lambda p: np.array(p) * (s, 1, 1); H = {k[:-2]: v for k, v in OSSOS.items() if k.endswith('.L')}
        def an_p(x, ry, rz, cy, cz): return np.array([[s * x, cy + math.cos(a) * ry * (1 if abs(math.cos(a)) < .9 else .94), cz + math.sin(a) * rz] for a in (math.pi + 2 * math.pi * j / 10 for j in range(10))])
        loft(C, [an_p(.785, .044, .040, -.010, 1.535), an_p(.815, .053, .038, -.013, 1.532), an_p(.850, .062, .035, -.013, 1.530), an_p(.885, .063, .031, -.013, 1.527), an_p(.905, .055, .024, -.013, 1.524)], P_MAO,
             lambda p, L=L: {'hand.' + L: 1.}, fecha1=True)
        for k, d in enumerate(ORDEM):
            a, b, c = H[d + '.01'], H[d + '.02'], H[d + '.03']; y = -.060 + k * .0315; t = c + (c - b) * 1.15 + np.array([.004, 0, 0]); q = [np.array([p[0], y + (p[1] - a[1]) * .5, p[2]]) for p in (a - np.array([.012, 0, 0]), b, c, t)]
            r = [.0185, .0185, .0175, .0125] if k < 3 else [.0165, .016, .015, .011]
            def wd(p, d=d, L=L, q=q):
                x = abs(p[0]); u, v = float(ss(q[1][0] - .012, q[1][0] + .012, x)), float(ss(q[2][0] - .010, q[2][0] + .010, x)); h = float(ss(q[0][0] + .022, q[0][0], x))
                return {'hand.' + L: h, d + '.01.' + L: (1 - h) * (1 - u), d + '.02.' + L: (1 - h) * u * (1 - v), d + '.03.' + L: (1 - h) * v}
            tubo(C, [m(p) for p in q], r, P_MAO, wd, N=6)
        a, b, c = H['thumb.01'], H['thumb.02'], H['thumb.03']; t = c + (c - b) * .95; q = [a + np.array([-.012, .012, .008]), b, c, t]
        def wt(p, L=L, q=q):
            z = p[1]; u, v = float(ss(-.070, -.092, z)), float(ss(-.092, -.114, z)); return {'thumb.01.' + L: 1 - u, 'thumb.02.' + L: u * (1 - v), 'thumb.03.' + L: v}
        tubo(C, [m(p) for p in q], [.024, .021, .019, .012], P_MAO, wt, N=6)
        # ── calção (perna) e perna
        def anel_z(z, bl, inc, cx, cy, N=14, ell=(1, 1)): return np.array([[s * (cx + math.cos(a) * r * ell[0]), cy + math.sin(a) * r * ell[1], z] for a in (ang(j, N) for j in range(N)) for r in [raio((cx, cy, z), (math.cos(a), math.sin(a), 0), bl) + inc]])
        zc = [1.03, .98, .92, .86, .80, .74, .68, .655]; ic = [.0, .012, .020, .024, .028, .033, .040, .042]
        lado = [anel_z(z, PERNA, i, np.interp(z, [.5, 1.02], [.155, .118]), -.004) for z, i in zip(zc, ic)]
        for r in lado: r[:, 0] = np.where(s * r[:, 0] < .004, s * .004, r[:, 0])                     # as duas pernas do calção não se atravessam
        loft(C, lado, P_CAL, w_perna(L))
        zp = [.74, .68, .62, .565, .515, .47, .425, .38, .335, .29, .245, .205, .175]
        loft(C, [anel_z(z, PERNA, 0, np.interp(z, [.2, .8], [.157, .140]), .005) for z in zp], P_PER, w_perna(L))
        # canela amarela (sai de dentro da penugem) e pé de galo: 3 dedos na frente + esporão
        can = [np.array([[s * .156 + math.cos(ang(j, 8)) * r, .016 + math.sin(ang(j, 8)) * r, z] for j in range(8)]) for z, r in ((.23, .034), (.16, .035), (.10, .037), (.065, .046), (.035, .052))]
        loft(C, can, (P_PE[0], P_PE[1], 124, 120), w_perna(L))
        wf = lambda p, L=L: (lambda t: {'foot.' + L: 1 - t, 'toe.' + L: t})(float(ss(-.07, -.13, p[1])))
        for dx, ln in ((-.30, .185), (.06, .215), (.42, .185)):
            d = np.array([s * math.sin(dx), -math.cos(dx), 0]); o = np.array([s * .156, .012, .040])
            tubo(C, [o, o + d * ln * .42 + (0, 0, .006), o + d * ln * .72 + (0, 0, -.004), o + d * ln + (0, 0, -.014)], [.040, .036, .036, .022], (P_PE[0] + 126, P_PE[1], 62, 120), wf, N=7, achata=.80, fecha=True)
            tubo(C, [o + d * ln * .93 + (0, 0, -.010), o + d * (ln + .028) + (0, 0, -.012), o + d * (ln + .058) + (0, 0, -.027)], [.017, .013, .002], (P_PE[0] + 190, P_PE[1], 30, 60), wf, N=5, fecha=False)
        o = np.array([s * .156, .03, .038]); tubo(C, [o, o + (0, .055, -.004), o + (0, .092, -.020)], [.032, .024, .005], (P_PE[0] + 126, P_PE[1], 62, 120), wf, N=6, fecha=True)
    # o painel de cada peça é girado: loft corre u = volta, v = comprimento
    orientar(C)
    # ── escudo e estrela: remendos moldados no peito (recortados na silhueta, sem transparência)
    esc, esc_uv, est = escudo_malhas()
    cam = pintar_corpo(C)
    camE = TEX + '/escudo.png'
    return [(C, cam, TC, .0045), (esc, camE, esc_uv, 0)]

# ───────── ESCUDO: decalcado da imagem (ampliado 12× e limiarizado: traço limpo)
def escudo_malhas():
    k = 12; x0, y0, x1, y1 = 480, 456, 552, 546
    im = np.array(REF.crop((x0, y0, x1, y1)).resize(((x1 - x0) * k, (y1 - y0) * k), Image.BICUBIC)).astype(float); g = ndi.gaussian_filter(im.mean(2), 3.0)
    poli = [(247, 237), (736, 237), (828, 437), (815, 462), (775, 500), (770, 540), (800, 600), (836, 690), (838, 760), (812, 870), (740, 960), (640, 1020), (560, 1050), (493, 1090), (420, 1045), (330, 1010), (220, 925), (150, 830), (128, 740), (140, 640), (190, 560), (205, 520), (190, 485), (130, 450)]
    poli0 = poli; poli = [((a / 12 + 475 - x0) * k, (b / 12 + 450 - y0) * k) for a, b in poli]
    m = Image.new('L', (im.shape[1], im.shape[0]), 0); ImageDraw.Draw(m).polygon(poli, fill=255); m = np.array(m) > 0
    pb = np.where(g > 118, 245, 10).astype(float); dist = ndi.distance_transform_edt(m); pb[(dist < 13)] = 10            # filete preto de fora
    a = np.repeat(pb[..., None], 3, 2); a[~m] = 10
    # estrela amarela
    cx, cy, R = ((493 / 12 + 475) - x0) * k, ((168 / 12 + 450) - y0) * k, 62
    st = [(cx + math.sin(i * math.pi / 5) * (R if i % 2 == 0 else R * .42), cy - math.cos(i * math.pi / 5) * (R if i % 2 == 0 else R * .42)) for i in range(10)]
    I = Image.fromarray(a.astype(np.uint8)); ImageDraw.Draw(I).polygon(st, fill=(252, 226, 28))
    tam = (128, 160); I.resize(tam, Image.LANCZOS).save(TEX + '/escudo.png'); I.save(TEX + '/escudo_treze_limpo.png')
    M = Malha('escudo'); f = lambda X, Y: ((X / k + x0 - 18), (Y / k + y0 + 1))     # 1 cm pra dentro: longe da dobra do ombro
    def remendo(pol, passo):
        P_ = np.array(pol); mm = Image.new('L', (im.shape[1], im.shape[0]), 0); ImageDraw.Draw(mm).polygon([tuple(p) for p in pol], fill=255); mm = np.array(mm) > 0
        dentro = [(a_, b_) for a_ in np.arange(P_[:, 0].min() + passo / 2, P_[:, 0].max(), passo) for b_ in np.arange(P_[:, 1].min() + passo / 2, P_[:, 1].max(), passo) if mm[int(b_), int(a_)] and ndi.distance_transform_edt is not None]
        pts = np.vstack([P_, dentro]) if dentro else P_; v = []
        for X, Y in pts:
            px, py = f(X, Y); h = TORSO_BVH.ray_cast(Vector((wx(px), -1, wz(py))), Vector((0, 1, 0)))[0]; v.append((wx(px), h.y - .0100, wz(py)))
        fs = []
        for t in Delaunay(pts).simplices:
            c = pts[t].mean(0)
            if not mm[int(c[1]), int(c[0])]: continue
            a_, b_, c_ = pts[t]; t = list(t)
            fs.append(tuple(t[::-1] if (b_[0] - a_[0]) * (c_[1] - a_[1]) - (b_[1] - a_[1]) * (c_[0] - a_[0]) > 0 else t))
        M.junta(v, fs, [[(pts[i][0] * tam[0] / im.shape[1], pts[i][1] * tam[1] / im.shape[0]) for i in t] for t in fs], w_tronco)
    remendo(poli, 95); remendo(st, 400)
    return M, tam, st

# ───────── PINTURA do corpo
BR, PT, CZ = (246, 246, 248), (27, 27, 29), (222, 222, 228)
def pintar_corpo(C):
    W, H = TC; pos, nor = mapas(C, TC); ok = ~np.isnan(pos[..., 0]); x, y, z = pos[..., 0], pos[..., 1], pos[..., 2]; ax = np.abs(x)
    yy, xx = np.mgrid[0:H, 0:W]; im = np.zeros((H, W, 3)); im[:] = BR
    def dentro(p): return ok & (xx >= p[0]) & (xx < p[0] + p[2]) & (yy >= p[1]) & (yy < p[1] + p[3])
    # ── camisa
    T = dentro(P_TOR); ref = anel_torso(1.45); u = (xx - P_TOR[0]) / P_TOR[2] * NT; uu = np.minimum(u, NT - u)      # 0 = frente, NT/2 = costas
    arco = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(ref[:NT // 2 + 1], axis=0), axis=1))])
    s = np.interp(uu, np.arange(NT // 2 + 1), arco); xf = np.interp(uu, np.arange(NT // 2 + 1), np.maximum.accumulate(ref[:NT // 2 + 1, 0])); frente = uu < NT * .235
    s0 = np.interp(.235, np.maximum.accumulate(ref[:NT // 4 + 1, 0]), arco[:NT // 4 + 1]) if ref[:, 0].max() > .235 else arco[NT // 4]
    tot = arco[-1]; q = (tot - s) ; larg = .068
    graus = uu / (NT / 2) * 180; preto = np.where((graus < 74) | (graus > 106), (ax < larg) | (ax > .125), z > 1.50)
    im[T & preto] = PT; im[T & ~preto] = BR
    # gola em V: borda externa como na referência (px 228,375 → 387,495)
    vz = lambda a: 1.72 - .163 * (1 - np.clip(a / .214, 0, 1)) ** .90; costas_z = 1.705
    zi = np.where(y < .03, vz(ax), costas_z); d_ = z - zi                                                   # > 0 = dentro do decote (branco da fantasia)
    aa = lambda lim: (np.clip((d_ - lim) / .0026 + .5, 0, 1) * T)[..., None]                                    # borda suavizada
    forro = np.array([176, 177, 186.]) * (1 - .22 * ((np.abs(((x + z) * 34) % 1 - .5) < .06) | (np.abs(((x - z) * 34) % 1 - .5) < .06)))[..., None]     # forro acolchoado (só aparece sem a cabeça)
    for lim, c in ((-.006, np.array([6, 6, 6.])), (0, np.array(BR, float)), (.030, np.array([6, 6, 6.])), (.036, forro)): k_ = np.nan_to_num(aa(lim)); im = im * (1 - k_) + np.nan_to_num(c) * k_
    # nanquim da camisa: peitoral, vincos, barriga (px do painel)
    I = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(I)
    zc = {}; col = P_TOR[2] / NT
    zv = np.array([np.nanmean(np.where(T[r], z[r], np.nan)) if T[r].any() else np.nan for r in range(P_TOR[3])]); rz = lambda zz: float(np.interp(-zz, -zv[~np.isnan(zv)], np.nonzero(~np.isnan(zv))[0]))
    xs_ = np.maximum.accumulate(ref[:NT // 4 + 1, 0]); ux = lambda xv: (np.interp(abs(xv), xs_, np.arange(NT // 4 + 1)) * col) * (1 if xv >= 0 else -1)
    def tr(pts, w, cor=(5, 5, 5), pontas=(0, 0), esp2=True):
        for e in ((1, -1) if esp2 else (1,)):
            p = [(ux(a * e), rz(b)) for a, b in pts]
            for off in (0, P_TOR[2]): traco(d, [(a + off, b) for a, b in p], w, cor, pontas)
    tr([(.004, 1.545), (.007, 1.50), (.004, 1.455)], 5); tr([(.010, 1.425), (.055, 1.398), (.115, 1.402), (.175, 1.432), (.215, 1.475)], 8)
    tr([(.030, 1.440), (.075, 1.415), (.12, 1.418)], 4, (58, 58, 62)); tr([(.205, 1.55), (.185, 1.515), (.180, 1.49)], 4)
    tr([(.215, 1.40), (.180, 1.375), (.150, 1.372)], 6); tr([(.218, 1.345), (.185, 1.325), (.165, 1.33)], 5)
    tr([(.0, 1.36), (.004, 1.28), (.0, 1.20)], 4); tr([(.012, 1.315), (.045, 1.305), (.078, 1.318)], 5); tr([(.012, 1.215), (.045, 1.205), (.075, 1.218)], 5); tr([(.012, 1.11), (.04, 1.10), (.07, 1.112)], 4)
    tr([(.10, 1.34), (.112, 1.25), (.10, 1.15)], 4); tr([(.20, 1.24), (.175, 1.17), (.185, 1.09)], 5); tr([(.21, 1.10), (.18, 1.04), (.15, 1.02)], 5); tr([(.09, 1.03), (.12, .995), (.125, .965)], 4)
    # costas: espinha, escápulas, lombar
    for e in (1, -1):
        cx = P_TOR[2] / 2
        for pts, w in (([(0, 1.64), (2, 1.45), (0, 1.15)], 4), ([(20, 1.60), (62, 1.55), (88, 1.47), (70, 1.40)], 7), ([(28, 1.38), (60, 1.33), (112, 1.36)], 5), ([(16, 1.20), (34, 1.12), (30, 1.04)], 5), ([(130, 1.30), (104, 1.22), (110, 1.12)], 5)):
            traco(d, [(cx + e * a, rz(b)) for a, b in pts], w, (5, 5, 5))
    im = np.array(I).astype(float)
    bar = T & (z < .967); im[bar] = (8, 8, 8)
    # ── braços: painel u = volta (0 = frente −Y, desce por baixo... ver ângulo), v = comprimento
    B = dentro(P_BRA); av = ax
    arm = np.zeros_like(im); arm[:] = BR; ar = P_BRA; NBv = 14
    xi = np.array([np.nanmean(np.where(B[r], av[r], np.nan)) if B[r].any() else np.nan for r in range(ar[1], ar[1] + ar[3])]); good = ~np.isnan(xi); rx = lambda v: ar[1] + float(np.interp(v, xi[good], np.nonzero(good)[0]))
    A = Image.fromarray(arm.astype(np.uint8)); d = ImageDraw.Draw(A)
    # ângulo: 0° = frente (−y), 90° = baixo (−z), 180° = trás, 270° = cima
    ua = lambda g: ar[0] + (g % 360) / 360 * ar[2]
    def ta(pts, w, cor=(5, 5, 5), pontas=(0, 0)):
        for off in (-360, 0, 360): traco(d, [(ar[0] + (g + off) / 360 * ar[2], rx(v)) for v, g in pts], w, cor, pontas)
    def mancha(pts, cor):
        for off in (-360, 0, 360): d.polygon([(ar[0] + (g + off) / 360 * ar[2], rx(v)) for v, g in pts], fill=cor)
    mancha([(.43, 40), (.55, 50), (.70, 55), (.80, 60), (.80, 140), (.62, 145), (.43, 140)], (228, 228, 233))                 # sombra leve por baixo, como na referência
    # manga preta até o meio do bíceps + brilho cinza do ombro + punho branco com filetes
    d.rectangle((ar[0], ar[1], ar[0] + ar[2], rx(.405)), fill=PT)
    ta([(.20, 292), (.27, 300), (.345, 296), (.385, 280)], 13, (92, 92, 98)); ta([(.21, 308), (.28, 318), (.35, 312)], 6, (58, 58, 62)); ta([(.19, 245), (.27, 238), (.35, 246)], 8, (58, 58, 62))
    # painel branco da cava (px 153–210 da referência)
    mancha([(.200, -42), (.226, -38), (.248, 0), (.262, 45), (.262, 88), (.200, 88)], BR)
    ta([(.200, -42), (.226, -38), (.248, 0), (.262, 45), (.262, 88)], 5, (5, 5, 5), (1, 1)); ta([(.250, 14), (.232, 10), (.212, 16)], 5); ta([(.258, 40), (.238, 36), (.214, 42)], 5); ta([(.355, 20), (.33, 5), (.30, 6)], 5)
    for v, h, c in ((.3985, 5, (5, 5, 5)), (.4125, 16, BR), (.4265, 5, (5, 5, 5))): r = rx(v); d.rectangle((ar[0], r - h / 2, ar[0] + ar[2], r + h / 2), fill=c)
    # músculos
    ta([(.435, 62), (.47, 50), (.50, 28), (.515, 5)], 7); ta([(.437, -28), (.465, -34), (.49, -28)], 6); ta([(.445, 105), (.485, 112), (.52, 100)], 6); ta([(.44, 185), (.485, 176), (.525, 182)], 6)
    ta([(.505, -62), (.56, -40), (.62, -22), (.69, -14)], 8); ta([(.53, 22), (.585, 32), (.64, 28)], 7); ta([(.545, 60), (.60, 66), (.66, 58)], 5); ta([(.52, 230), (.58, 222), (.66, 226)], 7)
    ta([(.56, 268), (.62, 262), (.70, 266)], 6); ta([(.575, -8), (.615, 2), (.655, 4)], 5); ta([(.70, 18), (.745, 24), (.785, 20)], 5); ta([(.70, 150), (.74, 146), (.78, 152)], 5); ta([(.55, 140), (.61, 146), (.67, 140)], 5)
    ta([(.79, -40), (.797, 0), (.79, 40)], 4); ta([(.79, 140), (.797, 180), (.79, 220)], 4)
    a = np.array(A).astype(float); im[B] = a[B]
    # ── mãos (brancas, juntas marcadas)
    m_ = dentro(P_MAO); im[m_] = BR; lx = (yy - P_MAO[1]) / P_MAO[3]; im[m_ & (np.abs(lx - .36) < .012)] = (150, 150, 158); im[m_ & (np.abs(lx - .66) < .012)] = (150, 150, 158)
    # ── calção preto com faixa branca do lado
    K = dentro(P_CAL); im[K] = PT; g = ((xx - P_CAL[0]) / P_CAL[2] * 360) % 360; fora = np.abs(g - 90) < 13; im[K & (np.abs(g - 90) < 16)] = (6, 6, 6); im[K & fora] = BR
    I = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(I); px = lambda gr, t: (P_CAL[0] + (gr % 360) / 360 * P_CAL[2], P_CAL[1] + t * P_CAL[3])
    for a_, b_, c_ in (((20, .35), (42, .55), (36, .80)), ((335, .30), (320, .50), (330, .75)), ((130, .40), (150, .60), (142, .85)), ((205, .30), (188, .55), (196, .85)), ((60, .55), (66, .75), (58, .95))): traco(d, [px(*a_), px(*b_), px(*c_)], 6, (62, 62, 66)); traco(d, [(p[0] + 5, p[1]) for p in (px(*a_), px(*b_), px(*c_))], 4, (4, 4, 4))
    d.rectangle((P_CAL[0], P_CAL[1] + P_CAL[3] * .93, P_CAL[0] + P_CAL[2], P_CAL[1] + P_CAL[3] * .955), fill=(210, 210, 214))
    # ── pernas: músculos + penugem em bico na canela
    p_ = P_PER; zz_ = [.74, .175]; pl = lambda gr, zv_: (p_[0] + gr / 360 * p_[2], p_[1] + (.74 - zv_) / (.74 - .175) * p_[3])
    for pts, w in (([(20, .60), (30, .55), (26, .505)], 6), ([(338, .60), (328, .555), (334, .51)], 6), ([(338, .452), (350, .436), (366, .434), (378, .446)], 5), ([(12, .40), (14, .33), (8, .26)], 5),
                   ([(95, .64), (108, .56), (100, .49)], 6), ([(262, .64), (250, .56), (258, .49)], 6), ([(62, .42), (74, .34), (58, .27)], 7), ([(298, .42), (286, .34), (302, .27)], 7), ([(180, .43), (184, .35), (180, .29)], 6), ([(140, .46), (180, .475), (220, .46)], 5), ([(150, .30), (128, .27), (120, .30)], 5), ([(210, .30), (232, .27), (240, .30)], 5)): traco(d, [pl(*q_) for q_ in pts], w)
    for i in range(18):                                                                                     # pontas de pena
        c = i * 20 + 10; A_, B_, C_ = pl(c - 10, .178), pl(c, .215), pl(c + 10, .178); d.polygon([A_, B_, C_], fill=(245, 168, 20)); d.line([A_, B_, C_], fill=(5, 5, 5), width=3)
        if i % 2: traco(d, [pl(c - 4, .245), pl(c - 1, .265), pl(c - 3, .285)], 4)
    # ── pés e canelas amarelos com escamas; unhas escuras
    a, b, l, h = P_PE; d.rectangle((a, b, a + 188, b + h), fill=(253, 190, 12))
    for i in range(9): r = b + 6 + i * 13; d.line((a, r, a + 124, r), fill=(226, 120, 10), width=3)
    for i in range(6): r = b + 14 + i * 18; d.line((a + 126, r, a + 188, r), fill=(226, 120, 10), width=3)
    d.rectangle((a + 189, b, a + l, b + h), fill=(48, 40, 34))
    d.rectangle((914, 550, 1023, 574), fill=(18, 18, 20)); d.line((914, 562, 1023, 562), fill=(70, 70, 76), width=2)
    im = np.array(I).astype(float)
    return salvar(espalhar(im, ok), 'corpo')
