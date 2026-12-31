# ELENCO NOVO DO EP2 (Mobos, Dona Célia, o menino e a repórter) na MESMA BASE do Gusta/Gaul/Ittu (Simple PSX Character, JashiPSX). Rostos pintados à mão, nenhuma foto.
#   python tools/blender/elenco_ep2.py mobos|celia|menino|reporter|afton   → material/producao/personagens/<nome>/exports/{<nome>_anim_v2,<nome>_rosto_v1}.glb — FORA do git (licença da base)
# O paletó do Mobos e o blazer da repórter são o jaleco do Ittu recortado: a própria malha do corpo com gola, lapela e aba.
import sys, os
QUEM = sys.argv[1]; _a = sys.argv; sys.argv = ['x', 'nada.glb']; _ne = __name__; __name__ = 'ittu_lib'
FI_ = open('tools/blender/ittu.py').read()
def troca(s, a, b): assert a in s, a[:80]; return s.replace(a, b)
if QUEM in ('mobos', 'reporter', 'afton'):                                         # jaleco → paletó
    FI_ = troca(FI_, 'zs = [1.000, .955, .90, .83, .74, .65, .56]', 'zs = [1.000, .955, .93, .905, .88, .855, .83]'); FI_ = troca(FI_, 'a0 = math.asin(.085 / .20)', 'a0 = .05'); FI_ = troca(FI_, 'k = max(0, (.955 - z) / .395)', 'k = max(0, (.955 - z) / .30)')
    FI_ = troca(FI_, '[adesivo(s * .150, .79, .088, .115, P_BOLSO, w_saia, sj) for s in (1, -1)]', '[adesivo(s * .135, .905, .085, .030, P_BOLSO, w_saia, sj) for s in (1, -1)]')
    FI_ = troca(FI_, 'mt_ = tr_ & (ax < .085) & (np.abs(z - 1.085) < .020)', 'return_ = 0; mt_ = tr_ & (ax < -1)'); FI_ = troca(FI_, "for q in ([(-.085, 1.105), (.085, 1.105)], [(-.085, 1.065), (.085, 1.065)], [(-.085, 1.065), (-.085, 1.105)], [(.085, 1.065), (.085, 1.105)])]", 'for q in ()]'); FI_ = troca(FI_, 'im[tr_ & (np.hypot(ax - .068, z - 1.085) < .007)] = (118, 122, 132)', '0')
    FI_ = troca(FI_, '(118, 122, 132)) for zb in (1.225, 1.12, 1.015)]', 'BOTAO) for zb in (1.215, 1.095)]')
if QUEM == 'afton':                                                       # bóton maior na lapela; gravata de listra larga
    FI_ = troca(FI_, '(img_cracha(), -.140, 1.405, .062, .083)', '(img_cracha(), -.134, 1.425, .074, .074)'); FI_ = troca(FI_, '.16 * (np.sin((x * .7 + z) * 210) > .72)', '.55 * (np.sin((x * .8 + z) * 130) > .72)')
    FI_ = troca(FI_, '[.50, .95, 1.10, 1.30, 1.50, 1.62, 1.70], [.110, .078, .066, .062, .058, .052, .046]', '[.50, .95, 1.10, 1.21, 1.32, 1.50, 1.62, 1.70], [.05, .004, .003, .008, .036, .056, .054, .046]')      # paletó abotoado
    FI_ = troca(FI_, 'gv = tor & fr & (z > .994)', 'gv = tor & fr & (ax < A_ - .004) & (z > .994)'); FI_ = troca(FI_, 'im[pes_] = PELE * .80; vd', 'im[pes_] = CAM * .92; vd')
exec(FI_)
FC_ = open('tools/blender/gaul_cabeca.py').read(); FC_ = troca(FC_, 'math.exp(-(x / nw) ** 2 * .75)', 'NARIZ * math.exp(-(x / nw) ** 2 * .75)')
FC_ = troca(FC_, 'zs = [1.806, 1.828', 'zs = ZCAB + [1.806, 1.828'); FC_ = troca(FC_, "O_[i, j] = p + e * (-.007 + (alto + .007) * k)", "alto = alto * CHEIO + float(ALTO(p, r_)); O_[i, j] = p + e * (-.007 + (alto + .007) * k)")
FC_ = troca(FC_, 'cor = (CAB_ * (1 - mg) + GRI_ * mg)', 'on = FIOS(p, a_, on, gr); cor = (CAB_ * (1 - mg * GRISALHO) + GRI_ * mg * GRISALHO)'); FC_ = troca(FC_, "'gaul_cabeca')", "QUEM + '_cabeca')"); FC_ = troca(FC_, "material('gaul_cabeca'", "material(QUEM + '_cabeca'")
FC_ = troca(FC_, 'tampa=np.array([0, .018, 2.075])', 'tampa=np.array([0, .022, 2.056 + .012 * CHEIO])')
exec(FC_); __name__ = _ne; sys.argv = _a
DI = RAIZ + '/material/producao/personagens/' + QUEM; TEX = DI + '/texturas'; EXP = DI + '/exports'; [os.makedirs(d, exist_ok=True) for d in (TEX, EXP)]; rng = np.random.default_rng(sum(map(ord, QUEM))); N = 1024
C3 = lambda *c: np.array(c, float); NARIZ = 1.; ZCAB = []; CHEIO = 1.; GRISALHO = 1.; ALTO = lambda p, r: 0; FIOS = lambda p, a, on, gr: on; BOTAO = (20, 20, 24); ESC = 1.; NADA = lambda *a: np.zeros((8, 8, 4)); QUADRIL = 1.
esc_an = lambda f: [(z, w * f(z)[0], yf * f(z)[1], yb, e) for z, w, yf, yb, e in ANEIS]
def lenco():                                                              # lenço branco no bolso de cima
    pil = Image.new('RGBA', (180, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(pil); L = tuple(int(c * .5) for c in JAL); d.polygon([(28, 104), (62, 40), (88, 84), (122, 30), (152, 104)], fill=(236, 234, 226), outline=(150, 150, 150)); d.rectangle((14, 102, 166, 122), fill=tuple(int(c * 1.15) for c in JAL), outline=L, width=5); return np.array(pil)
if QUEM == 'mobos':                                                       # presidente: sessenta e poucos, corpulento, cabelo branco penteado pra trás, bigode, terno azul-marinho risca de giz
    JAL, JAL_S, CAM, GRAV, CAL, SAP = C3(40, 44, 66), C3(26, 28, 44), C3(226, 226, 230), C3(128, 24, 40), C3(38, 41, 60), C3(30, 20, 18); SK, SK_S, SK_L, CAB_, GRI_ = C3(206, 146, 116), C3(150, 92, 70), C3(234, 182, 150), C3(196, 194, 190), C3(222, 220, 214); PELE = SK
    ANEIS = esc_an(lambda z: (1.07 if z < 1.84 else 1.03, 1.03 if z < 1.80 else 1.)); NARIZ = 1.12; img_cracha = NADA; img_bolso = lenco; ESC = 1.02
    linha = lambda x, z: (lambda ax, t: (-.020 - .010 * ss(1.95, 1.99, z) + .014 * ss(1.90, 1.88, z)) * (1 - t) + (-.024 + .012 * ss(.022, .060, ax)) * t)(np.abs(x), ss(1.995, 2.030, z)); CHEIO = .62
    FIOS = lambda p, a, on, gr: .62 + .30 * np.sin(np.where(p[..., 2] > 1.99, p[..., 0] * 900, (p[..., 2] - .25 * p[..., 1]) * 760) + 4 * gr(20)) * .8 + .30 * (rng.random((TC, TC)) - .5)
elif QUEM == 'afton':                                                     # político de uns 30 anos (diretor, 31/12: na base do Gusta): terno azul-marinho, gravata roxa listrada, barba, bóton "VOTE AFTON". Partido nenhum
    JAL, JAL_S, CAM, GRAV, CAL, SAP = C3(38, 46, 78), C3(24, 30, 52), C3(238, 238, 242), C3(88, 38, 118), C3(34, 41, 70), C3(66, 38, 24); SK, SK_S, SK_L, CAB_, GRI_ = C3(222, 168, 136), C3(166, 108, 82), C3(242, 198, 168), C3(72, 44, 28), C3(120, 76, 48); PELE = SK
    ANEIS = esc_an(lambda z: (.90 if z < 1.74 else .93 if z < 1.80 else .955, 1.)); NARIZ = .82; ESC = .985; CHEIO = .95; GRISALHO = .8; ZCAB = [1.782]
    linha = lambda x, z: (lambda ax, t: (-.040 - .012 * ss(1.94, 1.985, z) + .012 * ss(1.90, 1.88, z)) * (1 - t) + (-.066 + .010 * ss(.030, .065, ax)) * t)(np.abs(x), ss(1.975, 2.010, z))
    ALTO = lambda p, r: .020 * float(ss(1.985, 2.03, p[2]) * ss(.03, -.05, p[1])) * (1 + .5 * float(ss(-.05, .05, p[0]))) + .005 * float(ss(1.93, 1.98, p[2]))      # topete penteado pro lado
    FIOS = lambda p, a, on, gr: .52 + .34 * np.sin(np.where(p[..., 2] > 1.985, (p[..., 1] + .55 * p[..., 0]) * 620, (p[..., 2] - .45 * p[..., 1]) * 640) + 4 * gr(24)) + .38 * np.exp(-((p[..., 2] - 2.012) / .014) ** 2) + .28 * (rng.random((TC, TC)) - .5); img_bolso = lenco
    def img_cracha():                                                     # bóton de lapela, desenho próprio
        from PIL import ImageFont; f_ = lambda t: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', t); i = Image.new('RGBA', (300, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(i); d.ellipse((4, 4, 296, 296), fill=(222, 186, 84, 255)); d.ellipse((22, 22, 278, 278), fill=(98, 44, 142, 255)); d.rectangle((22, 118, 278, 206), fill=(246, 244, 238, 255)); d.text((150, 78), 'VOTE', font=f_(62), fill=(255, 255, 255, 255), anchor='mm'); d.text((150, 162), 'AFTON', font=f_(64), fill=(70, 26, 108, 255), anchor='mm'); d.polygon([(150 + (30 if k % 2 == 0 else 13) * math.sin(k * math.pi / 5), 242 - (30 if k % 2 == 0 else 13) * math.cos(k * math.pi / 5)) for k in range(10)], fill=(240, 204, 90, 255)); return np.array(i)
elif QUEM == 'reporter':
    JAL, JAL_S, CAM, GRAV, CAL, SAP = C3(150, 40, 48), C3(100, 24, 30), C3(232, 226, 214), C3(232, 226, 214), C3(34, 34, 42), C3(24, 20, 20); SK, SK_S, SK_L, CAB_, GRI_ = C3(176, 116, 84), C3(126, 74, 52), C3(204, 144, 110), C3(46, 28, 20), C3(94, 58, 38); PELE = SK
    ANEIS = esc_an(lambda z: (.70 if z < 1.74 else .86 if z < 1.80 else .93, 1.)); NARIZ = .68; img_bolso = img_cracha = NADA; ESC = .93; ZCAB = [1.700, 1.725, 1.752, 1.780]
    linha = lambda x, z: (lambda ax, t: (-.050 - .006 * ss(1.95, 1.985, z) + .030 * ss(1.93, 1.86, z)) * (1 - t) + (-.066 - .010 * ss(.0, .05, x + .02)) * t)(np.abs(x), ss(1.955, 2.000, z)); base_cab = lambda x, y: np.where(np.asarray(y) > .0, 1.690, 1.700)
    ALTO = lambda p, r: .006 + .030 * float(ss(1.80, 1.74, p[2])) + .010 * float(ss(1.86, 1.80, p[2])) * (p[1] > -.02); CHEIO = .75; GRISALHO = .7
    FIOS = lambda p, a, on, gr: .55 + .28 * np.sin(a * 34 + 3 * gr(24)) + .45 * np.exp(-((p[..., 2] - 1.985) / .022) ** 2) + .25 * (rng.random((TC, TC)) - .5)
elif QUEM == 'celia':
    JAL, CAM, CAL, SAP = C3(112, 146, 168), C3(222, 216, 200), C3(58, 62, 92), C3(118, 70, 46); SK, SK_S, SK_L, CAB_, GRI_ = C3(150, 98, 70), C3(104, 62, 44), C3(184, 128, 96), C3(150, 148, 148), C3(196, 194, 192); PELE = SK
    ANEIS = esc_an(lambda z: (.80 if z < 1.74 else .97, 1.)); NARIZ = .85; ESC = .88
    linha = lambda x, z: (lambda ax, t: (-.040 - .008 * ss(1.95, 1.985, z) + .012 * ss(1.90, 1.88, z)) * (1 - t) + (-.056 + .004 * ss(.022, .050, ax)) * t)(np.abs(x), ss(1.970, 2.010, z)); CHEIO = .60
    FIOS = lambda p, a, on, gr: .58 + .28 * np.sin(np.arctan2(p[..., 0], p[..., 2] - 1.93) * 40 + 3 * gr(24)) + .30 * (rng.random((TC, TC)) - .5)
else:
    JAL, CAM, CAL, SAP = C3(28, 108, 62), C3(236, 236, 230), C3(40, 52, 92), C3(210, 206, 200); SK, SK_S, SK_L, CAB_, GRI_ = C3(134, 86, 60), C3(92, 54, 38), C3(166, 112, 80), C3(26, 20, 18), C3(48, 36, 30); PELE = SK
    ANEIS = esc_an(lambda z: (.62 if z < 1.74 else .84 if z < 1.80 else .96, .98)); NARIZ = .62; ESC = .74; CHEIO = .55; GRISALHO = .5
    linha = lambda x, z: (lambda ax, t: (-.050 - .010 * ss(1.94, 1.985, z) + .016 * ss(1.90, 1.88, z)) * (1 - t) + (-.070 + .004 * ss(.022, .050, ax)) * t)(np.abs(x), ss(1.955, 1.995, z))
OLHO = dict(x=.0365, z=1.9010, rx=.0150, rz=dict(mobos=.0056, celia=.0056, reporter=.0074, menino=.0082, afton=.0066)[QUEM]); BOCA = dict(z=1.8130, hw=dict(mobos=.0270, celia=.0235, reporter=.0230, menino=.0215, afton=.0245)[QUEM])
# ── rosto pintado: os pincéis do Gaul (rosto2), traços próprios
_r = open('tools/blender/gaul_cabeca.py').read(); _r = _r[_r.index('def rosto2'):_r.index('def pintar_cabeca')]
exec(_r[:_r.index('    # grandes volumes')].replace('def rosto2():', 'def pinceis():') + '    return im, mancha, bola, fio, D2, B2, q_\n')
def rosto2():
    im, mancha, bola, fio, D2, B2, q_ = pinceis(); velho = QUEM in ('mobos', 'celia'); mulher = QUEM in ('celia', 'reporter'); m_ = lambda a, b, t: tuple(a * (1 - t) + b * t); som, luz, linh = SK_S, SK_L, SK_S * .62
    bola(0, 1.978, .056, .034, luz, .016, .8); B2(.098, 1.93, .014, .07, som, .010, .5); B2(.055, 1.858, .022, .016, m_(SK, C3(226, 120, 96), .45), .010, .8); B2(.050, 1.870, .013, .007, luz, .006, .6); B2(.092, 1.83, .012, .05, som, .010, .5); bola(0, 1.777, .017, .009, luz, .006, .6)
    fio([(-.060, 1.778), (0, 1.759), (.060, 1.778)], som, .004, .002, .7 if QUEM == 'mobos' else .35)
    if velho:
        for z, w, f in ((1.944, .040, .65), (1.957, .048, .60), (1.970, .040, .40)): fio([(-w, z - .003), (-w * .45, z + .002), (0, z - .0005), (w * .45, z + .002), (w, z - .003)], m_(SK, som, .9), .0022, .0008, f)
        for a, b in ((.0670, 1.9080), (.0685, 1.9000), (.0670, 1.8920)): D2(fio, [(.0580, 1.9000), (a, b)], som, .0014, .0005, .7)
        D2(fio, [(.0185, 1.8890), (.028, 1.8810), (.040, 1.8790), (.053, 1.8850)], som, .0026, .0009, .8)
    D2(mancha, [(.014, 1.912), (.034, 1.916), (.058, 1.911), (.060, 1.900), (.036, 1.889), (.015, 1.895)], m_(SK, som, .75), .0035, .8 if velho else .5); B2(.0165, 1.903, .0045, .008, som, .0030, .7)
    e = OLHO
    for s in (1, -1):
        fm = [(s * (e['x'] + e['rx'] * a), e['z'] + e['rz'] * b) for a, b in ((-1, -.35), (-.55, .55), (.0, .85), (.55, .55), (1, -.15), (.45, -.80), (-.35, -.85))]; m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon([q_(*p) for p in bez(fm + [fm[0]], 8)], fill=255)
        ol = Image.new('RGB', im.size, (206, 198, 190)); d = ImageDraw.Draw(ol); X, Y = q_(s * e['x'], e['z'] + .0004); iris = dict(mobos=((58, 74, 84), (104, 128, 136)), afton=((50, 66, 44), (98, 124, 78))).get(QUEM, ((44, 26, 18), (78, 48, 30)))
        for r, c in ((.0066, iris[0]), (.0051, iris[1]), (.0028, (12, 9, 9))): r *= K; d.ellipse((X - r, Y - r, X + r, Y + r), fill=c)
        r = .0012 * K; d.ellipse((X - r - 9, Y - r - 7, X + r - 9, Y + r - 7), fill=(245, 245, 245)); im.paste(ol, mask=m.filter(ImageFilter.GaussianBlur(1.5)))
        fio([fm[0], fm[1], fm[2], fm[3], (s * (e['x'] + .0170), e['z'] - .0005)], (30, 18, 16), .0046 if mulher else .0034, .0004, 1, .5); fio([fm[0], fm[6], fm[5], fm[4]], linh, .0012, .0004, .7)
        cor = dict(mobos=(168, 164, 158), celia=(112, 106, 104), reporter=(40, 24, 18), menino=(26, 18, 16), afton=(58, 34, 22))[QUEM]; esp = dict(mobos=.0092, celia=.0046, reporter=.0044, menino=.0056, afton=.0078)[QUEM]; zb = 1.9215 if velho else 1.9255
        fio([(s * .0170, zb - .002), (s * .027, zb + .0010), (s * .041, zb + .0020), (s * .054, zb - .0010), (s * .0640, zb - .0065)], cor, esp, .0009, .95, .4)
    fio([(-.0060, 1.917), (-.0045, 1.908)], som, .0018, .0009, .3)
    k = NARIZ; D2(mancha, [(.0080, 1.906), (.0115, 1.885), (.0205 * k ** .5, 1.866), (.0230 * k ** .5, 1.851), (.0160, 1.852), (.0090, 1.872)], m_(SK, som, .8), .0026, .7); mancha([(-.0045, 1.908), (.0045, 1.908), (.0062, 1.868), (-.0062, 1.868)], luz, .0024, .7); bola(0, 1.861, .012, .009, m_(luz, C3(226, 130, 104), .25), .0028, .8); bola(-.002, 1.864, .004, .0032, m_(luz, C3(255, 255, 255), .4), .0016, .8)
    D2(fio, [(.0205 * k ** .5, 1.8625), (.0245 * k ** .5, 1.8550), (.0215 * k ** .5, 1.8475)], linh, .0020, .0006, .7); B2(.0100, 1.8475, .0048, .0020, linh * .6, .0008, .9); fio([(-.016, 1.843), (0, 1.841), (.016, 1.843)], som, .0036, .002, .5)
    if velho: D2(fio, [(.0270, 1.8520), (.0345, 1.8390), (.0385, 1.8220), (.0390, 1.8060)], linh, .0034, .0014, .75)
    b, h = BOCA['z'], BOCA['hw']; lab = dict(mobos=C3(172, 96, 82), celia=C3(136, 72, 62), reporter=C3(176, 40, 48), menino=C3(128, 68, 58), afton=C3(182, 104, 92))[QUEM]
    mancha([(-h * .92, b), (-.009, b + .0066), (0, b + .0050), (.009, b + .0066), (h * .92, b), (0, b - .0005)], lab * .9, .0009, .95); mancha([(-h * .85, b - .0005), (0, b + .0002), (h * .85, b - .0005), (.012, b - .0090), (0, b - .0102), (-.012, b - .0090)], lab * 1.12, .0011, .95); bola(-.002, b - .0050, .008, .002, tuple(np.minimum(255, lab * 1.4)), .0014, .6)
    c_ = .0018; fio([(-h - .001, b + c_), (-.013, b - .0004), (0, b - .0008), (.013, b - .0004), (h + .001, b + c_)], (62, 24, 22), .0028, .0004, 1, .5); D2(fio, [(h + .001, b + .003), (h + .005, b - .002)], som, .0026, .0012, .6); fio([(-.014, b - .0135), (0, b - .0150), (.014, b - .0135)], som, .0034, .0014, .7)
    if QUEM == 'mobos':                                                   # bigode cheio, aparado em cima do lábio
        D2(mancha, [(.0, 1.8405), (.012, 1.8420), (.026, 1.8370), (.0385, 1.8225), (.0350, 1.8195), (.020, 1.8225), (.0, 1.8240)], (188, 184, 178), .0012, 1); r = np.random.default_rng(3)
        for _ in range(90): x = r.uniform(-.034, .034); z0 = 1.8405 - abs(x) * .36; fio([(x, z0), (x * 1.06, z0 - .007), (x * 1.13, z0 - .0145 + abs(x) * .16)], (226, 224, 218) if r.random() > .45 else (134, 128, 124), .0013, .0003, .8)
    if QUEM == 'afton':                                                   # barba curta e cheia, bigode ligado: base macia + fio por fio; olheira nenhuma, testa lisa
        r = np.random.default_rng(8); ba = m_(SK, CAB_, .80); mancha([(-.092, 1.872), (-.082, 1.846), (-.062, 1.824), (-.044, 1.829), (-.030, 1.838), (-.012, 1.8430), (0, 1.8410), (.012, 1.8430), (.030, 1.838), (.044, 1.829), (.062, 1.824), (.082, 1.846), (.092, 1.872), (.098, 1.800), (.070, 1.752), (0, 1.742), (-.070, 1.752), (-.098, 1.800)], ba, .0030, .92)
        for _ in range(900):
            x = r.uniform(-.092, .092); z = r.uniform(1.750, 1.870); ax = abs(x); topo = float(np.interp(ax, [0, .012, .030, .044, .062, .082, .092], [1.841, 1.843, 1.838, 1.829, 1.824, 1.846, 1.872]))
            if z < topo - .001: fio([(x, z), (x * 1.01, z - .004), (x * 1.03 + r.uniform(-.001, .001), z - .008)], CAB_ * r.uniform(.55, 1.5), .0011, .0002, .7)
        mancha([(-.0235, b - .001), (-.009, b + .0062), (0, b + .0048), (.009, b + .0062), (.0235, b - .001), (.012, b - .0098), (0, b - .0110), (-.012, b - .0098)], lab, .0008, 1); fio([(-h, b + .0012), (-.012, b - .0004), (0, b - .0009), (.012, b - .0004), (h, b + .0012)], (62, 24, 22), .0026, .0004, 1, .5); bola(-.002, b - .0055, .008, .002, tuple(np.minimum(255, lab * 1.3)), .0014, .6)
    if QUEM == 'menino': [bola(s * x, z, .0011, .0011, som, .0004, .55) for s in (1, -1) for x, z in ((.030, 1.872), (.041, 1.876), (.048, 1.868), (.024, 1.880))]
    if QUEM == 'reporter': B2(.0365, 1.9135, .014, .003, (150, 70, 84), .0024, .6)
    return np.array(im.filter(ImageFilter.GaussianBlur(2))).astype(float)
# ── corpo da Dona Célia (vestido, avental) e do menino (camisa da Irmandade, bermuda)
def base_nova():
    A, O = base_ittu(); me = O['body'].data
    for v in me.vertices:
        x, y, z = v.co
        if QUEM == 'mobos' and z > .92: g = math.exp(-((z - 1.12) / .15) ** 2); v.co = (x * (1 + .07 * g), y * (1 + (.30 if y < 0 else .05) * g), z)
        elif QUEM == 'reporter' and z > .92: v.co = (x * float(np.interp(z, [.93, 1.0, 1.15, 1.35, 1.6], [1.02, .98, .84, .90, .90])), y * float(np.interp(z, [.93, 1.15, 1.40, 1.5, 1.6], [1., .90, 1.12 if y < 0 else 1, 1.02, 1.])), z)
        elif QUEM == 'celia' and z > .92: g = math.exp(-((z - 1.12) / .18) ** 2); v.co = (x * (1 + .08 * g), y * (1 + (.32 if y < 0 else .10) * g), z)
        elif QUEM == 'menino' and z > .92: v.co = (x * .90, y * .90, z)
        elif QUEM == 'menino' and z > .10: s = 1 if x > 0 else -1; cx = .150; k = float(np.interp(z, [.12, .30, .50, .52, .60, .90], [.62, .66, .66, 1.05, 1.02, .98])); v.co = (s * cx + (x - s * cx) * k, y * k, z) if abs(x) > .02 else (x, y, z)
    me.update(); normais(O['body']); return A, O
def pinta_simples(O):
    M = mapas_b(O); im = np.zeros((N, N, 3)); ok = np.zeros((N, N), bool); P_ = {}
    for n, m in M.items(): p, no = mapas(m, (N, N)); s = ~np.isnan(p[..., 0]) & ~ok; ok |= s; P_[n] = (np.nan_to_num(p), no, s)
    def risco(sel, a, b_, pts, w, cor, f=1.): c = bez(pts, 8) if len(pts) > 2 else np.linspace(pts[0], pts[1], 40); d = np.min([np.hypot(a - p, b_ - q) for p, q in c], 0); k = (np.clip((w / 2 - d) / .0016 + .5, 0, 1) * sel * f)[..., None]; im[:] = im * (1 - k) + np.array(cor, float) * k
    p, no, s = P_['body']; x, y, z = p[..., 0], p[..., 1], p[..., 2]; ax = np.abs(x); fr = y < 0; tor = s & (z > .944); im[tor] = JAL
    def flor(sel, u, v, c1, c2):                                          # estampa miúda do vestido
        a, b = np.floor(u / .034), np.floor(v / .034); h1 = np.modf(np.abs(np.sin(a * 12.99 + b * 78.2) * 4375.5))[0]; du, dv = u / .034 - a - .3 - .4 * h1, v / .034 - b - .3 - .4 * np.modf(h1 * 7.3)[0]; r = np.hypot(du, dv); im[sel & (r < .24)] = c1; im[sel & (r < .10)] = c2
    vol = 1 - .20 * ss(.14, .24, ax) - .10 * ss(1.15, 1.0, z)
    if QUEM == 'celia':
        flor(tor, x, z, (226, 214, 196), (196, 92, 84)); dec = tor & fr & (z > 1.62) & (ax < (z - 1.62) * .8); im[dec] = PELE * .9; av = tor & fr & (ax < .105) & (z < 1.44); im[av] = CAM; [risco(tor & fr, x, z, [(sx * .100, 1.44), (sx * .115, 1.72)], .020, CAM * .95) for sx in (1, -1)]; risco(tor & fr, x, z, [(-.105, 1.44), (.105, 1.44)], .006, CAM * .7); [risco(tor & fr, x, z, [(sx * .105, 1.44), (sx * .105, .95)], .005, CAM * .7) for sx in (1, -1)]
        risco(tor, ax, z, [(0, 1.02), (.26, 1.02)], .022, CAM * .9); risco(tor & fr, x, z, [(-.05, 1.30), (0, 1.285), (.05, 1.30)], .008, CAM * .82, .7); mancha_ = tor & fr & (np.hypot((x + .03) / .03, (z - 1.17) / .02) < 1); im[mancha_] = CAM * C3(.98, .90, .62)
    else:
        for sx in (1, -1): risco(tor, x * sx, z, [(.17, 1.62), (.19, .95)], .016, CAM)
        gl = tor & (z > 1.655) & (ax < .11); im[gl] = CAM; risco(tor & fr, x, z, [(-.10, 1.47), (.10, 1.47)], .0, CAM); nk = tor & (z > 1.690) & (np.hypot(x, y - .02) < .075); im[nk] = PELE * .8
        esc = Image.open(BRASAO).convert('RGBA'); esc = esc.crop(esc.getbbox()); lw, lh = .150, .150 * esc.height / esc.width; e_ = np.array(esc.resize((180, int(180 * esc.height / esc.width)), Image.LANCZOS)).astype(float); m = tor & fr & (np.abs(x) < lw / 2) & (np.abs(z - 1.40) < lh / 2); i, j = ((1.40 + lh / 2 - z[m]) / lh * (e_.shape[0] - 1)).astype(int), ((x[m] + lw / 2) / lw * (e_.shape[1] - 1)).astype(int); q = e_[i, j]; al = q[:, 3:] / 255; im[m] = im[m] * (1 - al) + q[:, :3] * al
        fig = np.array(Image.new('L', (10, 10)));  bx = tor & ~fr; pil = Image.new('L', (200, 200), 0); from PIL import ImageFont; fo = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 190); ImageDraw.Draw(pil).text((100, 100), '9', font=fo, fill=255, anchor='mm'); n_ = np.array(pil); m = bx & (ax < .09) & (np.abs(z - 1.38) < .13); i, j = ((1.51 - z[m]) / .26 * 199).astype(int), ((.09 - x[m]) / .18 * 199).astype(int); k = (n_[i, j] / 255.)[:, None]; im[m] = im[m] * (1 - k) + CAM * k
    im[tor] *= vol[tor][:, None]
    for sx in (1, -1): risco(tor & fr, x * sx, z, [(.21, 1.40), (.17, 1.375), (.12, 1.385)], .012, JAL * .78, .5)
    im[s & (z > 1.705) & (np.hypot(x, y - .025) < .066)] = PELE * .80; per = s & (z <= .944) & (z > .070)
    if QUEM == 'celia': im[per] = PELE * .92; im[per & (z > .60)] = JAL * .5; im[per & (z < .16)] = PELE * .86
    else:
        im[per] = PELE * .96; im[per & (z > .505)] = CAL; [risco(per, x * sx, z, [(.235, .94), (.235, .51)], .014, CAM) for sx in (1, -1)]; im[per & (z > .495) & (z < .512)] = CAL * .6; im[per & (z < .19)] = CAM * .95; im[per & (z > .170) & (z < .180)] = JAL; im[per & fr & (np.hypot((ax - .15) / .03, (z - .47) / .02) < 1)] = PELE * .82
    im[per] *= (1 - .18 * ss(.05, .10, np.abs(ax - .155)))[per][:, None]; pe = s & (z <= .070); im[pe] = SAP; im[pe & (z < .018)] = SAP * .5
    if QUEM == 'celia': im[pe & (y < -.10) & (z > .03)] = PELE * .9
    p, no, s = P_['arms']; x, y, z = p[..., 0], p[..., 1], p[..., 2]; ax = np.abs(x); im[s] = PELE * .97; ma = s & (ax < (.50 if QUEM == 'celia' else .47)); im[ma] = JAL * .96
    if QUEM == 'celia': flor(ma, ax, np.arctan2(z - 1.56, y - .03) * .06, (226, 214, 196), (196, 92, 84))
    bo = ma & (ax > (.485 if QUEM == 'celia' else .452)); im[bo] = CAM; im[s] *= (1 - .15 * ss(.2, -.8, no[..., 2]))[s][:, None]; im[ok] *= (1 + .04 * (gr(4, N) - .5))[ok][:, None]; return salvar(espalhar(q15(im), ok, 5), QUEM + '_corpo'), M
def saia(A, O, M):                                                        # vestido até a canela com o avental na frente
    bt = M['body'].bvh(); X = Malha('saia'); n = 28; an = []
    for i, z in enumerate([1.030, .985, .93, .85, .74, .62, .50, .42]):
        r = []; k = max(0, (.985 - z) / .565)
        for j in range(n + 1): a = 2 * math.pi * j / n; d = Vector((math.sin(a), -math.cos(a), 0)); h = bt.ray_cast(Vector((0, -.01, 1.0)) + d, -d)[0]; L = (h - Vector((0, -.01, 1.0))).length + (-.012 if i == 0 else .010); q = np.array(d[:2]) * L * (1 + .22 * k) + (0, -.01); q += np.array(d[:2]) * .008 * k * math.sin(j * 2.7); r.append((q[0], q[1], z))
        an.append(r)
    v = [p for r in an for p in r]; U = lambda i, j: (1 + 254 * j / n, 1 + 126 * i / (len(an) - 1)); f = [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(len(an) - 1) for j in range(n)]; uv = [[U(i, j), U(i + 1, j), U(i + 1, j + 1), U(i, j + 1)] for i in range(len(an) - 1) for j in range(n)]
    def w(p): k = float(ss(1.0, .84, p[2])); e = float(ss(-.12, .12, p[0])); return {b: q for b, q in (('spine', 1 - k), ('thigh.L', k * e), ('thigh.R', k * (1 - e))) if q > 0}
    X.junta(v, f, uv, w); X.junta(v, [q[::-1] for q in f], [q[::-1] for q in uv], w); im = np.zeros((128, 256, 3)); im[:] = JAL; Y_, X_ = np.mgrid[0:128, 0:256]
    for _ in range(260): a, b = rng.integers(0, 256), rng.integers(0, 128); c = ((226, 214, 196), (196, 92, 84))[rng.random() > .7]; im[np.hypot(X_ - a, Y_ - b) < 1.6] = c
    av = (np.minimum(X_, 256 - X_) < 34) & (Y_ < 104); im[av] = CAM; im[(np.abs(np.minimum(X_, 256 - X_) - 34) < 1) & (Y_ < 104)] = CAM * .66; im[(np.abs(Y_ - 103) < 1.5) & (np.minimum(X_, 256 - X_) < 34)] = CAM * .66; im[(np.abs(Y_ - 40) < 1) & (np.minimum(X_, 256 - X_) < 22)] = CAM * .7
    im *= (.92 - .14 * (.5 + .5 * np.sin(X_ / 256 * 2 * math.pi * 9)) * (.2 + .8 * Y_ / 128))[..., None]; im[-3:] *= .7; return X, salvar(q15(im), 'celia_saia'), (256, 128)
def bola_malha(X, c, r, uvp, n=8, m=5):
    v = [(c[0] + r[0] * math.sin(math.pi * i / m) * math.cos(2 * math.pi * j / n), c[1] + r[1] * math.cos(math.pi * i / m), c[2] + r[2] * math.sin(math.pi * i / m) * math.sin(2 * math.pi * j / n)) for i in range(m + 1) for j in range(n)]
    f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m) for j in range(n)]; X.junta(v, f, [[uvp] * 4 for _ in f], lambda p: {'spine.005': 1.})
BRASAO = 'material/producao/minisserie/times/irmandade_fc.png'
if __name__ == '__main__':
    A, O = base_nova(); terno = QUEM in ('mobos', 'reporter', 'afton'); tx, M = (pintar_corpo if terno else pinta_simples)(O); mb = material(QUEM + '_corpo', tx)
    for o in O.values(): o.data.materials.clear(); o.data.materials.append(mb); [setattr(p, 'material_index', 0) for p in o.data.polygons]
    if terno: X, tx2 = jaleco(A, O, M); W2 = (NJ, NJ)
    elif QUEM == 'celia': X, tx2, W2 = saia(A, O, M)
    else: X = None
    if X: ob = X.objeto(A, material(QUEM + '_roupa', tx2), W2); ob.matrix_parent_inverse = A.matrix_world.inverted(); normais(ob, 60)
    montar_cabeca(A)
    if QUEM == 'celia':                                                   # coque
        Q = Malha('coque'); bola_malha(Q, (0, .150, 1.985), (.042, .036, .040), (3, 3)); t = np.zeros((8, 8, 3)); t[:] = CAB_ * 1.02; t[::2] *= .86; oq = Q.objeto(A, material('celia_coque', salvar(t, 'celia_coque')), (8, 8)); oq.matrix_parent_inverse = A.matrix_world.inverted(); normais(oq, 80)
    T_ = 0
    for o in bpy.data.objects:
        if o.type == 'MESH': o.data.calc_loop_triangles(); T_ += len(o.data.loop_triangles)
    bpy.ops.export_scene.gltf(filepath=f'{EXP}/{QUEM}_anim_v2.glb', export_format='GLB', export_animations=False); print('OK', QUEM, T_, 'tri')
    fonte = open('tools/blender/rostos_elenco.py').read().replace('(-.95, -.5, 0, .5, .95)', '(-1.08, -.5, 0, .5, 1.08)').replace('+ .006, zl(x)', '+ .003, zl(x)').replace('for r in range(3) for i in range(4)]);', 'for r in range(3) for i in range(4)] + [(0, 5, 10, 15), (15, 10, 5, 0), (4, 9, 14, 19), (19, 14, 9, 4)]);')
    ns = {}; exec(fonte[:fonte.rindex('fazer(sys.argv[-1])')], ns); PX = ns['PX']; px = lambda x: 336.6 + x / PX; pz = lambda z: (2.0 - z) / PX; e, b = OLHO, BOCA
    ns['EL'][QUEM] = (f'{EXP}/{QUEM}_anim_v2.glb', 'head', 2.05, 0, {L: (px(k * e['x'] - e['rx']), px(k * e['x'] + e['rx']), pz(e['z'] + e['rz']), pz(e['z'] - e['rz'])) for L, k in (('R', -1), ('L', 1))}, ((px(-b['hw'] + .001), pz(b['z'])), (px(b['hw'] - .001), pz(b['z']))))
    ler_ = ns['arvore']; pronto = []
    def arvore(o):
        if not pronto: pronto.append(1); guardar_luz(ns)
        return ler_(o)
    ns['arvore'] = arvore; ns['fazer'](QUEM)
