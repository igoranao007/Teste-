"""EP2 parte 1 v3, Bloco 1: som de cada cena. uso: python tools/som_ep2_v3b.py <c04v3|c05v3|c5bv3|c06v3|c6b> <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]
Os tempos vêm da imagem (material/ep2/marcas_<cena>.json, feito por tools/marcas.mjs) e das falas (material/ep2/<cena>.json)."""
import sys, os, json; from somcena import *
CEN = sys.argv[1]; C = Cena(CEN, sys.argv[2], sys.argv[3], sys.argv[5:]); C.id = CEN[:3]; e, f, P, A, nota, FIM = C.e, C.f, C.P, C.A, C.nota, C.dur
Mk = json.load(open(f'{R_}/material/ep2/marcas_{CEN}.json')); globals().update({k: v for k, v in Mk.items() if k != 'cortes'})
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.4, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k)); tem = lambda n: any(os.path.exists(f'{d}/{n}.mp3') for d in C.pastas)
t_ = lambda x: np.arange(len(x)) / SR
def env(x, pts): return x * np.interp(t_(x), [p[0] for p in pts], [p[1] for p in pts])[:, None]
def abafa(x, pts, q=420):                                                                      # pts: (tempo, 0 = normal … 1 = debaixo d'água)
    w = np.interp(t_(x), [p[0] for p in pts], [p[1] for p in pts])[:, None]; return x * (1 - w) + lp(q)(x) * w * 1.15
def apito(t, d, g, h=3400): por(C.X, st(np.sin(2 * np.pi * h * tm(d)) * np.minimum(1, tm(d) * 5) * np.minimum(1, (d - tm(d)) / (d * .7))), t, g)
def tique(a, b, g=.10, pan=0, r=.95, q=3600, per=1.0):                                         # o relógio do pai: tique, taque
    for i, t in enumerate(np.arange(a, b - .05, per / 2)): P('tique_%d' % (1 + i % 2), t, g * (1 if i % 2 == 0 else .72), pan, d=.09, sai=.05, fx=af(r * (1 if i % 2 == 0 else .88), lp(q)))
gar = lambda n, t, g, a=0, d=1.0, r=1.0, p=0, q=None: P(n, t, g, p, a=a, d=d, ent=.03, sai=min(.35, d * .4), fx=af(r, lp(q) if q else None))
def pas(a, b, g=.20, dt=.56, r=.95, p=0, q=2600, casca=.25):
    for i, t in enumerate(np.arange(a, b, dt)):
        P('passos_2', t, g * (1 - .2 * (i % 2)), p + .05 * (-1) ** i, a=[.35, 1.0, 1.65][i % 3], d=min(.33, dt * .9), fx=af(r, lp(q)))
        if casca: P('pedra_1', t + .02, g * casca, p, d=.35, sai=.25, fx=af(1.7, lp(3000)))
def pedra(t, g=.4, r=.7, p=0): P('raspa_2', max(0, t - .6), g * .45, p, d=.9, ent=.1, sai=.3, fx=af(.5, lp(1700))); P('pedra_1', t, g, p, d=1.1, fx=af(r)); por(C.X, grave(.3, 74, 40, 10), t, g * .45)
def longe(L, q=560, g=.26):                                                                    # míssil que cai longe: assobio, e o estouro chega atrasado
    for i, (t, p) in enumerate(L):
        if 0 < t < FIM - .3: P('foguete_%d' % (1 + i % 3), max(0, t - 1.4), g * .30, p, a=.4, d=1.5, ent=1.0, sai=.05, fx=af([1.0, 1.5], lp(2000))); P('expl_g_%d' % (1 + i % 2), t + .25, g, p, d=5, ent=.012, sai=3, fx=lp(q)); por(C.X, grave(2.0, 62, 28, 1.8), t + .25, g * .6)
def cidade(a=0, b=None, fogo=.24, sirene=.045, ent=.6):                                        # a rua queimando
    b = b or FIM; d = b - a; A('fogo_1', a, d, fogo, ent=ent, sai=.3); A('fogo_2', a, d, fogo * .55, a=7, ent=ent, sai=.3, fx=lp(2600)); A('ventania_1', a, d, .06, ent=ent, sai=.3, fx=lp(700)); A('sirenebr_2', a, d, sirene, a=6, ent=ent + 2, sai=.4, fx=lp(1250)); A('sirenebr_1', a + 20, max(1, d - 20), sirene * .5, ent=8, sai=.6, fx=lp(850))
    [P('predio_%d' % (1 + i % 3), t, .12, (-1) ** i * .5, d=4.5, ent=.6, sai=2, fx=lp(800)) for i, t in enumerate(np.arange(a + 9, b - 3, 23.0))]; [P('metal_%d' % (1 + i % 3), t, .045, (-1) ** i * .5, d=1.0, sai=.5, fx=af(.6, lp(1700))) for i, t in enumerate(np.arange(a + 5, b - 1, 7.3))]
fm = fv = None; GM, GE, sala = .75, .85, {i: (SALA, .04) for i in C.F}; K_ = C.id + '_%02d'

def andar(L, a, b, g=.17, dt=.53, r=1.0, p=0, k=.35, q=3600, som='passos_1', i0=SALA):      # passos de sapato em corredor
    for i, t in enumerate(np.arange(a, b, dt)): L(som, t, g * (.88 + .12 * (i % 2)), p + .06 * (-1) ** i, a=[.35, 1.0, 1.65, 2.3][i % 4] if som == 'passos_1' else [.35, 1.0, 1.65][i % 3], d=min(.45, dt * .95), fx=af(r * [1, .97, 1.03, .99][i % 4], eco(k, i0, q)))

def c04v3():
    global sala, GE
    A('sala_1', 0, CAM + .4, .13, ent=.6, sai=.3); A('feirabr_1', 0, CAM, .030, ent=.8, sai=.5, fx=lp(1400)); A('cidade_1', 0, CAM, .03, ent=1, sai=.5, fx=lp(900)); [P('monitor_1', t, .02, .4, d=.25, fx=lp(2200)) for t in (6.4, 22.0, 46.0)]
    andar(P, .15, PASS - .4, .20, .56, 1, -.1); andar(P, PAS1 - 3.4, PAS1 + 3.6, .13, .60, .9, .35, .5, 2800); P('pano_1', 3.8, .10, d=.7); P('pano_2', 12.4, .14, d=.7); P('vidro_luz_1', 3.6, .035, d=.4, fx=af(1.3)); P('vidro_luz_2', 14.2, .035, d=.4, fx=af(1.3)); P('respira_1', 13.2, .20, d=1.4); P('tosse_1' if tem('tosse_1') else 'respira_3', PAS1 + 1.0, .06, .3, d=.7, fx=lp(2200))
    # vê os dois do outro lado do vidro: o mundo dele encolhe
    P('coracao_2', PASS + .3, .15, d=2.4, sai=.4, fx=lp(240)); andar(P, CHEG - .8, FECHA - 3.0, .06, .60, 1.03, .2, .5, 1500); andar(P, CHEG - .6, FECHA - 3.2, .05, .57, .9, .1, .5, 1300)
    P('porta_3', FECHA - .05, .34, .1, d=1.2, fx=eco(.3)); P('clunk_2', FECHA + .5, .38, fx=af(.8, eco(.4))); P('pano_1', OMB, .10, d=.7, fx=lp(700)); P('peito_1', OMB + .1, .12, d=.5, fx=lp(600)); P('respira_1', RI + .5, .22, d=1.1, sai=.3)
    P('pano_2', APERTO - .35, .16, fx=lp(1200)); P('peito_2', APERTO, .50, d=.7, fx=af(.8, eco(.5))); C.golpe(APERTO + .02, .22, 4, 'gongHit_mf'); por(C.X, grave(2.4, 80, 30), APERTO, .22); P('clunk_1', APERTO + 1.0, .10, d=.4)
    # o Mobos vem na direção dele: passo pesado, sem pressa, e o vidro do prato tremendo
    P('porta_3', SAIM + .4, .22, .1, d=1.2, fx=eco(.4)); andar(P, SAIM + 1.2, ENC, .24, .68, .84, .2, .55, 3000); [P('vidro_luz_%d' % (1 + k % 3), t, .030, -.1, a=.2, d=.3, fx=af(1.5 + .1 * k)) for k, t in enumerate([ENC + .3, f(12) + .3, e(14) + 1.6, f(14) + .5])]
    P('pano_3', e(14) - .2, .12, .1, d=.7); andar(P, IDA, IDA + 5.4, .20, .68, .84, .25, .6, 2400); P('respira_3', OLP + .3, .20, d=1.5); andar(P, PASSO, PASSO + 2.0, .16, .8, 1, -.1); P('porta_3', VOLTA - 1.9, .22, .1, d=1.2, fx=eco(.4)); andar(P, VOLTA - 1.6, f(2) - .3, .16, .50, 1.02, .2, .5, 3000)
    P('servo_1', CAM + .05, .30, d=.9, fx=af(1.3, eco(.3))); P('bip_1', CAM + .85, .14, d=.16, sai=.05); P('estatica_1', CAM + 1.05, .18, d=.35, sai=.1); m = CAM + 1.1; A('monitor_1', m, FIM - m, .11, ent=.05, sai=.4); A('feirabr_2', m + .3, FIM - m - .6, .10, ent=.5, sai=.6, fx=af(1.9, lp(3000))); [P('corre_1', m + .4 + k * .42, .15, -.5 + .25 * k, a=.1 * k, d=.6, sai=.2, fx=af(1.5, lp(2600))) for k in range(9) if m + .4 + k * .42 < FIM - .8]
    # música: piano leve ensaiando junto com ele; some quando ele vê os dois
    [nota('piano', .6 + t, 4, n, v) for t, n, v in [(0, 69, 40), (1.5, 72, 38), (3.2, 70, 38), (10.4, 69, 36), (12.2, 65, 36), (14.6, 64, 34)]]; C.cama(.3, 9, (38, 45), 26, .55); C.cama(PASS, FECHA - PASS + 1, (38, 45), 34, .7); nota('violT', PASS + .3, 6, 81, 30); [nota('cello', CHEG + t, 3, n, 40) for t, n in [(1.0, 50), (5.0, 53), (9.0, 52)]]
    C.cama(FECHA + .4, ENC - FECHA, (33, 40), 42, .9); nota('violT', APERTO + .1, SAIM - APERTO + 3, 80, 40); nota('violT', e(12) - .4, f(14) - e(12) + 1.0, 74, 30); [nota('piano', IDA + t, 5, n, 34) for t, n in [(1.2, 65), (4.0, 62)]]; C.cama(IDA + 1, CAM - IDA, (31, 38), 38, .8); C.cama(CAM + .4, FIM - CAM - .6, (33, 40), 46, 1.0)
    sala = {i: (SALA, .08) for i in C.F}; sala['c04_01'] = (SALAO, .18); GE = 1.15

def c05v3():
    global sala, GE
    A('vento_1', 0, FIM, .26, ent=1.2, sai=.8, fx=lp(1500)); A('cidade_1', 0, FIM, .16, ent=1.5, sai=.8, fx=lp(1800)); A('mar_1', 0, 14, .16, ent=.8, sai=5, fx=lp(1500)); A('ruabr_1', 6, FIM - 8, .022, ent=3, sai=2, fx=lp(900)); [P('carro_%d' % (1 + i % 3), t, .035, (-1) ** i * .5, d=2.2, ent=.8, sai=1.2, fx=lp(600)) for i, t in enumerate([24.5, 57.0, 94.0, 135.0])]
    for i in range(8): t = Mk[f'J{i}']; P('domino_1', t - .05, .10, a=.45, d=.35, sai=.1); P('tique_1', t + .98, .20, d=.14, fx=af(.62)); P('clunk_2', t + .97, .28, d=.18, sai=.08, fx=af(1.7))
    P('clunk_2', PEGA + 1.0, .10, d=.3, fx=af(1.3)); P('raspa_1', PEGA + .4, .06, d=.5, fx=af(1.3)); P('pano_1', PEGA, .18, d=.8); [P('pano_%d' % (1 + i % 3), t, .08, d=.8) for i, t in enumerate([4.6, e(7) - .3, e(10) - .5, e(14) + 2, e(18) - .2, e(21) - .4, GU - .6, BOL])]
    for i, t in enumerate([PEGA + 2.3, PEGA + 5.0, e(8) + 1.2, RI1 + 5.0, e(11) + .2, e(13) + 1.0]): P('tique_2', t - .5, .07, .1, d=.10, fx=af(1.25)); P('mastiga_1', t + .15, .055, .1, a=.2 + .3 * (i % 3), d=.9, sai=.3, fx=lp(2600))
    P('risoigor_1', RI1 + .2, .30, .15, d=4.6, sai=.9); P('risodom_1', RI1, .32, -.12, d=3.4, sai=.5); P('risodom_2', RI2, .36, -.12, sai=.2); P('risoigor_2', RI2 + .5, .22, .15, d=1.7, sai=.4); P('respira_3', RI2 + 2.2, .14, .15, d=1.4)
    P('respira_1', f(14) + .9, .16, .1, d=1.6); P('arfa_1', f(14) + 2.6, .05, .1, d=.6); P('respira_3', f(14) + 5.2, .12, .1, d=1.5); P('tique_2', f(14) + 3.6, .05, .1, d=.1, fx=af(1.25))       # o silêncio dos sete segundos: colher parada, vento
    # guarda as peças, devolve a repetida, bolso
    P('domino_1', GU, .26, a=.4, d=2.2); P('domino_1', GU + 2.0, .22, a=.9, d=1.6); [P('tique_%d' % (1 + i % 3), GU + .5 + .33 * i, .09, -.1, d=.12, fx=af(.62 + .06 * (i % 4))) for i in range(9)]; P('clunk_2', GU + 3.9, .16, d=.25, fx=af(1.3)); P('tique_1', TOMA + .1, .14, d=.14, fx=af(.7)); P('pano_2', BOL + .4, .13, d=.7)
    [P('crianca_1', t, .012, .4, d=2.0, ent=.4, sai=1.0, fx=lp(700)) for t in (12.0,) if tem('crianca_1')]
    # v5: o terraço vivo entre as falas (rajada, lona batendo, rua lá embaixo, roupa e cadeira de quem se mexe)
    [P('vento_%d' % (2 + i % 2), t, .62, (-1) ** i * .4, a=1.0, d=5.0, ent=1.8, sai=2.4, fx=lp(1300)) for i, t in enumerate((6.5, 20.5, 26.0, 46.5, 64.0, 85.0, 103.0, 118.5, 143.0, 161.0))]
    [P('lona_%d' % (1 + i % 3), t, .15, (-1) ** i * .6, d=1.6, ent=.15, sai=.7, fx=lp(1600)) for i, t in enumerate((8.2, 28.6, 48.2, 65.8, 86.8, 104.6, 120.0, 144.8, 150.6))]
    [P('carro_%d' % (1 + i % 3), t, .12, (-1) ** i * .6, d=3.0, ent=1.0, sai=1.5, fx=lp(750)) for i, t in enumerate((10.5, 41.0, 73.0, 88.5, 111.5, 124.0, 147.0, 164.0))]
    [P('crianca_1', t, .04, .45, d=2.4, ent=.5, sai=1.1, fx=lp(850)) for t in (31.0, 71.5, 106.5, 131.0) if tem('crianca_1')]; A('mar_1', 14, FIM - 14, .16, ent=4, sai=3, fx=lp(1200))
    [P('pano_%d' % (1 + i % 3), t, .20, q, d=.7) for i, (t, q) in enumerate(((9.9, -.12), (14.5, .12), (29.2, -.12), (33.4, .12), (39.5, .12), (61.6, -.12), (68.7, .12), (76.9, .12), (84.6, -.12), (97.0, .12), (100.4, -.12), (110.6, .12), (115.8, -.12), (121.4, -.12), (126.7, .12), (129.2, -.12), (136.8, .12)))]
    [P('raspa_2', t, .10, q, a=.1, d=.45, sai=.2, fx=af(.8, lp(2200))) for t, q in ((36.0, -.12), (61.2, -.12), (110.2, .12), (128.9, -.12))]; [P('respira_%d' % (1 + i % 3), t, .11, q, d=1.2, sai=.4) for i, (t, q) in enumerate(((18.6, .12), (44.0, .12), (76.0, -.12), (90.2, -.12), (99.5, .12), (124.6, -.12)))]
    M_ = [(0, 62), (.9, 69), (1.8, 66), (2.7, 74), (4.0, 73), (5.2, 69), (6.4, 66)]; [nota('piano', .5 + t, 4, n, 42) for t, n in M_]; C.cama(.3, 8.2, (38, 45, 54), 30, .7)
    [nota('piano', RI1 + 2.6 + t, 4, n, 44) for t, n in [(0, 66), (.9, 69), (1.8, 74), (3.2, 78), (4.8, 76), (6.4, 74), (8.4, 69), (10.6, 66)]]; C.cama(RI1 + 1.6, e(10) - RI1 - 1.0, (38, 45, 54), 34, .8)
    C.cama(e(10) + .5, e(13) - e(10), (35, 42), 34, .8); [nota('cello', e(10) + 2 + 2.6 * i, 2.7, n, 42) for i, n in enumerate([54, 52, 50, 47])]; [nota('piano', e(12) + t, 4, n, 34) for t, n in [(0, 66), (2.2, 62), (4.4, 59)]]
    C.cama(e(14) + 1.5, f(14) - e(14) - .6, (31, 38), 38, .8); [nota('cello', e(14) + 3 + 2.4 * i, 2.5, n, 44) for i, n in enumerate([55, 54])]; [nota('piano', f(16) + t, 4, n, 32) for t, n in [(1.0, 67), (3.6, 62), (6.0, 59)]]
    C.cama(e(17), f(22) - e(17) + .4, (33, 40), 36, .75); nota('violT', e(21) + .2, f(22) - e(21) + 4, 76, 38); [nota('cello', e(21) + t, 2.8, n, 46) for t, n in [(.3, 52), (3.4, 55)]]
    # o sol cai inteiro: o tema volta devagar, e a última nota fica com o Igor
    [nota('piano', POR + .3 + t, 6, n, v) for t, n, v in [(0, 62, 38), (1.4, 69, 38), (2.9, 66, 38), (4.6, 74, 42), (6.6, 73, 38), (8.6, 69, 36)]]; C.cama(POR, e(30) - POR + 1, (38, 45, 54), 32, .8); [nota('cello', POR + 1 + 2.7 * i, 3.0, n, 42) for i, n in enumerate([50, 54, 57, 55])]
    [nota('piano', DEV + t, 6, n, v) for t, n, v in [(.2, 66, 36), (2.4, 62, 36), (BOL - DEV + .8, 57, 38)]]; C.cama(DEV - .4, FIM - DEV + .2, (31, 38), 40, .9); nota('cello', BOL - .4, FIM - BOL - .3, 43, 46)
    sala = {i: (SALA, .03) for i in C.F}; GE = 1.1

def c5bv3():
    global sala, GM, GE
    A('chuva_1', 0, ENTRA + .4, .13, ent=.8, sai=.5, fx=lp(3800)); A('chuvaforte_2', 0, ENTRA + .3, .07, ent=.8, sai=.5, fx=lp(1300)); A('sala_1', 0, ENTRA, .07, ent=.5, sai=.4, fx=lp(900)); P('trovao_1', 4.75, .16, -.3, d=3.6, ent=.02, sai=1.6, fx=lp(700)); P('trovao_2', PORTA + 4.65, .13, .3, d=3.0, ent=.02, sai=1.2, fx=lp(700))
    A('servidor_1', ENTRA, FORA - ENTRA, .085, ent=.5, sai=.12, fx=lp(1500)); A('zumbido_1', ENTRA, FORA - ENTRA, .06, ent=.8, sai=.12, fx=lp(420)); A('chuva_1', ENTRA + .2, FORA - ENTRA - .2, .022, ent=.6, sai=.1, fx=lp(600)); [P('monitor_1', t, .018, .4, d=.25, fx=lp(2200)) for t in np.arange(ENTRA + 1.2, IMP - .5, 3.7)]
    andar(P, .35, CHEGA - .1, .18, .53); P('tique_2', 1.5, .05, .1, d=.1); P('tique_3', e(1) + 2.2, .05, .1, d=.1); P('pano_2', CHEGA + .1, .08, d=.6)
    for k, t in enumerate([PORTA, PORTA + .34, PORTA + .68, BT2, BT2 + .38]): P('clunk_2', t - .01, .42 + .05 * (k == 2), .05, d=.25, fx=af(.86, eco(.35))); por(C.X, grave(.18, 150, 80, 22), t, .22)
    P('respira_1', BT2 + 1.4, .13, d=1.3); P('clunk_2', ENTRA - .45, .16, d=.35, fx=af(1.2)); P('porta_2', ENTRA - .02, .26, d=1.2, sai=.4, fx=lp(3600)); P('hidra_1', ENTRA, .10, d=.9, sai=.3, fx=lp(2400)); P('hidra_1', ENTRA + 3.6, .07, d=.8, sai=.3, fx=lp(1600))
    for i, t in enumerate([ENTRA + .35, ENTRA + .95, ENTRA + 1.55, ENTRA + 2.15, ENTRA + 2.75, LEVT + 1.2, LEVT + 1.75, LEVT + 2.3, ARM - .1, ARM + .4, GAV + .1, GAV + .7, COMP + .1, IMP + .9, IMP + 1.4, IMP + 1.9]): P('passos_1', t, .15, .06 * (-1) ** i, a=[1.0, 2.3, .35, 1.65][i % 4], d=.45, fx=eco(.5, SALAO, 2600))
    P('pano_3', ABX, .14, d=.8); P('papel_2', APA, .20, -.1, d=.7); P('pano_1', LEVT + .2, .10, d=.7); P('papel_1', POE - .1, .16, .1, d=.6); P('respira_3', CARA + .3, .14, d=1.4); nota('piano', POE + 1.0, 5, 61, 34)
    A('hd' if tem('hd') else 'digita_1', COMP - .2, IMP - COMP + 2, .05, ent=.2, sai=.6, fx=af(1.6, lp(1800))); [P('bip_1', COMP + .2 + .95 * k, .07, .2, d=.14, sai=.05, fx=af(1.2)) for k in range(4)]; P('bip_2', COMP + 1.9, .11, .2, d=.25, fx=lp(3000))
    A('servo_2', IMP + .05, 1.75, .16, ent=.03, sai=.08, fx=af(1.25)); [P('tique_%d' % (1 + k % 3), IMP + .1 + k * .075, .11, .25, d=.06, fx=af(1.5)) for k in range(22)]; P('bip_1', IMP - .15, .10, .25, d=.3); P('papel_3', PEGA - .1, .30, .1, d=.7); P('pano_1', PEGA + .3, .08, d=.6); P('papel_2', LE + .1, .14, d=.6)
    P('tique_1', REL + .1, .22, d=.15, fx=af(.8)); P('coracao_1', REL + .2, .26, d=2.2, sai=.4, fx=lp(260)); P('coracao_2', e(3) - .9, .30, d=2.4, sai=.4, fx=lp(260)); A('heli_1', TREME - .2, FORA - TREME + .3, .20, a=2, ent=1.8, sai=.12, fx=lp(420)); por(C.X, st(grave(3.6, 46, 38, .9)) * np.linspace(0, 1, int(3.6 * SR))[:, None], TREME, .16)
    [P('vidro_luz_%d' % (1 + i % 3), TREME + .3 + i * .23, .035 + .015 * (i % 3), -.35 + .1 * (i % 4), a=.2 + .1 * (i % 5), d=.3, ent=.01, sai=.2, fx=af(1.5 + .13 * (i % 4))) for i in range(16)]; P('respira_1', PEGA + .5, .16, d=1.5); P('arfa_1', e(3) - 1.0, .20, d=.9)
    P('papel_1', CORRE, .20, d=.6); andar(P, CORRE + .3, FORA - .05, .26, .30, 1, 0, .4, 3200, 'passos_2', SALAO); P('porta_2', CORRE + .55, .20, d=1.1, sai=.3, fx=lp(3000))
    # corredor → elevador parado
    d = ESCA - FORA; A('chuva_1', FORA - .05, d + .1, .15, ent=.1, sai=.12, fx=lp(4000)); A('chuvaforte_2', FORA - .05, d + .1, .08, ent=.1, sai=.12, fx=lp(1400)); A('heli_1', FORA - .05, d + .1, .10, a=4, ent=.2, sai=.12, fx=lp(600)); P('trovao_2', FORA + 1.3, .20, .3, d=3.0, ent=.02, sai=1.2, fx=lp(1100)); andar(P, FORA + .15, ELEV - .3, .30, .285, 1, 0, .35, 4200, 'passos_2'); P('porta_3', FORA + .5, .20, d=.9, fx=lp(2600))
    [P('clunk_1', ELEV + .35 + a, .30, -.1, d=.16, sai=.06, fx=af(1.6)) for a in (0, .5, .8, 1.05, 1.3, 1.5)]; [P('bip_1', ELEV + .4 + .9 * k, .07, .1, d=.35, fx=af(.55, lp(1500))) for k in range(3)]; P('lataria_1', ELEV + 2.32, .34, d=.9, sai=.4, fx=af(.9, eco(.3))); P('arfa_2', ELEV + 1.4, .18, d=.8); andar(P, ELEV + 2.9, ESCA - .05, .30, .285, 1, .1, .4, 4200, 'passos_2')
    # escada: tudo ecoa, e a hélice cresce a cada andar
    P('porta_3', ESCA - .25, .30, d=1.0, fx=eco(.6, SALAO)); D = TOPO - ESCA; A('sala_1', ESCA, D, .09, ent=.1, sai=.1, fx=lp(700)); [A('heli_1', ESCA + D * k / 3, D / 3 + .1, .06 + .05 * k, a=2 + k, ent=.3, sai=.3, fx=lp(300 + 160 * k)) for k in range(3)]; u = 0
    for i, t in enumerate(np.arange(ESCA + .02, TOPO - .05, .235)):
        if not (ESCA + 5.6 < t < ESCA + 6.75): P('passos_2', t, .27, .12 * (-1) ** i, a=[.35, 1.0, 1.65][i % 3], d=.24, fx=af(1.05, eco(.75, SALAO, 3600)))
    P('metal_2', ESCA + 5.75, .20, .2, d=.6, fx=af(.8, eco(.5, SALAO))); P('arfa_1', ESCA + 5.8, .34, d=.7, fx=eco(.4, SALAO)); P('arfa_3', ESCA + 6.4, .32, d=.7, fx=eco(.4, SALAO)); [P('arfa_%d' % (1 + i % 3), ESCA + a, .16, d=.7, sai=.2, fx=eco(.4, SALAO)) for i, a in enumerate((1.3, 3.2, 4.6, 7.8))]
    d = BATE - TOPO; A('chuvaforte_1', TOPO, d + .05, .10, ent=.05, sai=.05, fx=lp(1800)); A('heli_1', TOPO, d + .05, .22, a=1, ent=.08, sai=.05, fx=lp(2200)); andar(P, TOPO + .1, BATE - .1, .16, .235, 1, 0, .5, 700, 'passos_2')
    P('clunk_3', BATE - .06, .46, d=.6, fx=af(.9)); P('porta_3', BATE - .02, .42, d=1.3, sai=.5); P('metal_1', BATE + .32, .22, .3, d=1.0, sai=.5, fx=af(.8)); d = FIM - BATE; A('chuvaforte_1', BATE, d, .26, ent=.10, sai=.15, fx=lp(7000)); A('chuva_1', BATE, d, .16, ent=.10, sai=.15); A('heli_1', BATE, d, .32, a=1, ent=.12, sai=.12); A('ventania_1', BATE, d, .24, ent=.10, sai=.15); P('trovao_3', BATE + .35, .34, d=4.2, ent=.01, sai=1.6); P('lona_1', VENTO, .16, d=1.6, sai=.5); P('arfa_2', VENTO + .5, .12, d=.8)
    C.cama(.4, PORTA - .4, (33, 40), 26, .6); [nota('piano', .8 + t, 4, n, 30) for t, n in [(0, 69), (2.2, 65), (4.6, 64)]]; C.cama(POE + .4, TREME - POE, (31, 37), 40, .9); [nota('cello', t, 3.2, n, 44) for t, n in [(ARM, 49), (GAV, 48), (COMP, 46), (PEGA, 45)]]; nota('violT', ARM, 6, 73, 34); nota('violT', PEGA, REL - PEGA + 1.5, 74, 44); [nota('piano', t, 3.5, n, 36) for t, n in [(ARM + .2, 58), (COMP + .2, 56), (LE + .2, 57)]]
    C.cama(TREME, FIM - TREME - .2, (29, 36), 58, 1.0); [nota('cello', CORRE + .1 + k * .31, .30, [41, 41, 44, 41, 46, 41, 44, 48][k % 8], 66) for k in range(int((ELEV - CORRE) / .31))]; [nota('cello', ESCA + k * .31, .30, [41, 41, 44, 41, 46, 41, 44, 48][k % 8] + int(k / 9), 70) for k in range(int((TOPO - ESCA) / .31))]; nota('violT', ESCA + 4, BATE - ESCA - 3.6, 77, 56); C.cresc(BATE, 2.0, .30); por(C.X, grave(2.0, 78, 32, 2.2), BATE, .5)
    GM, GE = .6, 1.1; sala = {'c5b_01': (SALA, .10), 'c5b_02': (SALAO, .16), 'c5b_03': (SALAO, .10)}

def c06v3():
    global GE, sala
    DEC = VOA + .1; LONGE = JAN - .1
    A('heli_1', 0, 3.4, .30, ent=.4, sai=1.2); A('heli_1', 1.8, GIRA - 1.0, .070, a=2, ent=1.2, sai=1.0, fx=lp(2600)); A('heli_1', GIRA - .4, ABR - GIRA + .8, .11, a=1, ent=1.0, sai=1.2, fx=lp(2600)); A('heli_1', ABR - .3, SOLTA - ABR + .8, .040, a=4, ent=1.0, sai=1.0, fx=lp(700)); A('heli_1', SOLTA - .2, VOA - SOLTA + .8, .16, a=1, ent=1.2, sai=.8, fx=lp(3800))
    A('heli_1', VOA - .3, LONGE - VOA + .5, .42, a=3, ent=.8, sai=.12, fx=lambda y: vari(y, np.linspace(1.0, 1.10, 12))); P('ventania_2', DEC, .30, d=5.0, ent=.5, sai=1.0); A('ventania_1', 0, FIM - .2, .05, ent=.4, sai=1.0, fx=lp(3200)); [por(C.X, grave(.16, 70, 45, 9), t, .10) for t in np.arange(VOA, LONGE, .172)]
    # dentro da cabine: motor fechado e chuva na lataria; embaixo: a hélice vai embora e sobra a chuva
    d = EMB - LONGE; A('heli_1', LONGE, d, .20, a=2, ent=.08, sai=.1, fx=lp(520)); A('chuvaforte_2', LONGE, d, .16, ent=.08, sai=.1, fx=lp(1500)); A('servidor_1', LONGE, d, .05, ent=.1, sai=.1, fx=lp(300)); P('metal_1', JAN + 1.4, .03, .3, d=.6, fx=af(1.3, lp(1600))); [P('vidro_luz_1', ESP + a, .02, .2, d=.3, fx=af(1.2)) for a in (.6, 2.9)]
    P('helipasa_1', EMB - .3, .26, .2, d=min(8, FIM - EMB), ent=.3, sai=6.0, fx=lp(1500)); A('heli_1', EMB, 6.0, .10, a=1, ent=.1, sai=5.6, fx=lp(900))
    A('chuvaforte_1', 0, FIM - .1, .15, ent=.3, sai=1.4, fx=lp(6500)); A('chuva_1', 0, FIM - .1, .12, ent=.3, sai=1.4); A('chuvaforte_2', SENTA, FECHA - SENTA + .8, .14, ent=.4, sai=.5, fx=lp(1500)); C.X[int(LONGE * SR):int(EMB * SR)] *= .92
    for q, g, r in ((.5, .60, .9), (f(5) + .9, .30, .85), (f(6) + .9, .30, .8), (f(9) + .6, .22, .9), (f(11) + .5, .32, .95), (VOA + 3.4, .50, .85), (MEIO + .3, .10, .75)): P('trovao_1', q, g, .2, d=3.6 if q < 1 else 5, sai=2.2, fx=af(r))
    for i, t in enumerate(np.arange(.25, CHEGA, .50)): P('passos_1', t, .24, .25, a=[.35, 1.0, 1.65, 2.3][i % 4], d=.45, fx=af(.95))
    for i, t in enumerate(np.arange(1.7, e(1) + .5, .33)): P('passos_1', t, .20 + .02 * i, -.3 + .03 * i, a=[1.0, 2.3, .35, 1.65][i % 4], d=.32, fx=af(1.12))
    P('arfa_1', e(1) - .9, .20, d=.8); P('pano_1', e(1) + .6, .2, d=.7); P('pano_3', e(3) + .3, .26, d=.8); P('clunk_2', e(3) + .7, .16, fx=af(1.2)); P('pano_2', e(7) - .2, .22); P('clunk_1', e(7) + .5, .14, d=.4); P('respira_3', f(10) + .05, .16, d=.8); P('respira_1', f(6) + .8, .12, d=1.2)
    # sobe um degrau, para, desce, abraça
    [P('passos_1', t, .24, .05, a=[.35, 1.65][k % 2], d=.45) for k, t in enumerate([GIRA + .3, GIRA + .8, DESC + .75, DESC + 1.1, DESC + 1.45, SOLTA + .5, SOLTA + .95])]; P('metal_2', DEG - .25, .22, d=.5, fx=af(.9)); P('metal_2', DESC + .3, .18, d=.5, fx=af(.8)); P('respira_1', DEG + .5, .18, d=1.4); P('pano_1', ABR - .3, .34, d=.9); P('peito_1', ABR, .34, d=.5, fx=lp(1400)); P('pano_2', ABR + 1.3, .22, d=.9); P('respira_3', ABR + 1.6, .22, -.1, d=1.6); P('respira_1', ABR + 3.4, .12, .1, d=1.5); P('pano_3', SOLTA, .22, d=.8)
    P('passos_1', SOBE + .5, .24, a=.35, d=.45); P('metal_2', SOBE + .85, .20, d=.5, fx=af(.9)); P('metal_1', SOBE + 1.35, .22, d=.5, fx=af(.8)); P('pano_3', SENTA + .2, .24, d=.8); P('clunk_1', SENTA + .7, .20, d=.4); P('vandoor_2', FECHA, .62, d=1.6, sai=.4); P('clunk_3', FECHA + .82, .55, fx=af(.75, eco(.3)))
    andar(P, EMB + .1, MEIO - .1, .13, .62, .95, 0, .1, 2600); [P('gota_%d' % (1 + i % 3), t, .06, .1 * (-1) ** i, d=.4) for i, t in enumerate(np.arange(PECA + 2.7, PECA + 5.4, .55))]; P('pano_2', PECA + .2, .16, d=.8); P('tique_1', PECA + 1.7, .10, d=.14, fx=af(.7)); P('respira_3', PECA + 3.6, .12, d=1.5)
    C.cama(e(4), f(4) - e(4), (38, 41), 34, .6); nota('violT', e(6) + 1.6, f(6) - e(6) + 1.6, 74, 36); [nota('piano', e(7) + t, 4, n, v) for t, n, v in [(.2, 62, 38), (1.8, 65, 38), (3.4, 69, 42), (5.2, 67, 38), (7.0, 65, 36)]]; C.cama(e(7), f(7) - e(7) + 1, (38, 45), 34, .7); [nota('cello', e(9) + t, l, n, v) for t, l, n, v in [(0, 2.4, 50, 42), (2.4, 2.0, 53, 42), (4.4, 2.6, 57, 46), (7.0, 2.4, 55, 42)]]
    # o abraço: o tema dos dois, só violoncelo e piano
    C.cama(DESC + .6, SOBE - DESC + .6, (38, 45, 50), 40, .95); [nota('cello', ABR + t, l, n, v) for t, l, n, v in [(-.2, 2.0, 57, 58), (1.7, 1.6, 60, 60), (3.2, 2.4, 62, 62), (5.5, 2.0, 57, 48)]]; [nota('piano', ABR + t, 5, n, v) for t, n, v in [(.3, 69, 42), (1.8, 74, 44), (3.3, 77, 46), (5.2, 72, 38)]]; nota('violT', ABR + .4, 5.4, 81, 34)
    [nota('piano', e(12) + t, 4, n, v) for t, n, v in [(0, 69, 38), (2.2, 65, 36), (4.4, 62, 38)]]; C.cama(e(12), VOA - e(12), (34, 41), 38, .8); q = VOA + .2; [nota('cello', q + t, l, n, v) for t, l, n, v in [(0, 1.6, 57, 68), (1.6, 1.6, 60, 70), (3.2, JAN - q - 1.0, 62, 70)]]; nota('violT', q, JAN - q + 2.5, 69, 54); C.cama(q, JAN - q + .8, (38, 45), 56, 1.0)
    # o espelho: alguma coisa errada; embaixo: três notas e a chuva
    C.cama(ESP - .4, EMB - ESP + .6, (30, 37), 54, 1.0); nota('violT', ESP + .3, EMB - ESP - .2, 73, 48); nota('violT', ESP + 1.8, EMB - ESP - 1.7, 74, 48); por(C.X, grave(1.8, 60, 30, 2), ESP + 1.8, .11); [nota('piano', PECA + t, 7, n, v) for t, n, v in [(.6, 66, 36), (2.8, 62, 36), (5.2, 57, 38)]]; nota('cello', PECA + 2.2, FIM - PECA - 2.8, 43, 42)
    GE = 2.1; sala = {}

def c6b():
    global sala, fv, GE, GM
    A('sala_1', 0, FIM, .08, ent=1.2, sai=1.2, fx=lp(700)); A('chuva_1', 0, FIM, .055, ent=1.2, sai=1.4, fx=lp(1500)); A('chuvaforte_2', 0, FIM, .035, ent=1.2, sai=1.4, fx=lp(500)); A('zumbido_1', 0, FIM, .028, ent=1.2, sai=1.0, fx=lp(500)); P('trovao_1', 2.0, .12, -.4, d=5, ent=.1, sai=3, fx=lp(420)); P('trovao_2', BAIXA + 3.4, .08, -.4, d=5, ent=.1, sai=3, fx=lp(380)); [P('zap_1' if tem('zap_1') else 'tique_3', t, .025, -.3, d=.3, fx=lp(3000)) for t in (9.05, 18.05, 36.05)]
    # sapato encharcado no taco: cada passo é passo + água
    def molhado(a, b, g=.16, dt=.60, some=0):
        n = len(np.arange(a, b, dt))
        for i, t in enumerate(np.arange(a, b, dt)): k = 1 - some * i / n; P('passos_1', t, g * k, .05 * (-1) ** i, a=[.35, 1.0, 1.65, 2.3][i % 4], d=.45, fx=af(.92, eco(.35, SALA, 2400))); P('gosma_%d' % (1 + i % 3), t + .03, g * .34 * k, .05 * (-1) ** i, a=.05, d=.26, sai=.12, fx=af(1.35, lp(2600)))
    molhado(1.1, CHEGA + .2); molhado(TESTA - .8, TESTA, .08, .5); molhado(SOLTA + .2, ABRE - .2, .15, .60, .85); P('madeira' if tem('madeira') else 'raspa_1', 4.0, .03, d=.5, fx=af(.5, lp(900)))
    r = np.random.default_rng(6)
    for i, t in enumerate(np.sort(r.uniform(CHEGA, ABRE - 1.0, 46))): P('gota_%d' % (1 + i % 3), t, .030 + .05 * r.random() * (1.6 if BAIXA + 2.6 < t < TESTA else 1), r.uniform(-.2, .2), d=.35, fx=af(r.uniform(.85, 1.25)))
    P('arfa_1', CHEGA + .4, .14, d=.8); P('respira_1', MAO - 1.6, .20, d=1.5); P('pano_1', MAO - .6, .10, d=.7); P('respira_3', f(1) + .5, .12, d=1.0, fx=af(1.15)); P('pano_2', BAIXA + .3, .08, d=.8); P('respira_3', BAIXA + 3.6, .18, d=1.6); P('peito_1', TESTA + .02, .16, d=.4, fx=lp(900)); P('clunk_2', TESTA, .09, d=.25, fx=af(.7, lp(900))); P('respira_1', e(3) - 1.7, .18, d=1.5)
    [P('passos_1', t, .035, .05, a=[.35, 1.65][k % 2], d=.4, fx=lp(420)) for k, t in enumerate([3.0, 3.8, 9.6, 10.5, 12.6, f(1) + 1.0, f(1) + 1.7, e(2) + 4.0, e(2) + 6.4, f(2) + 1.6])]; P('fone_2' if tem('fone_2') else 'clunk_1', f(2) + 1.0, .06, .05, d=.5, fx=lp(700)); P('clunk_1', f(2) + 1.0, .10, .05, d=.3, fx=af(.8, lp(700)))
    P('clunk_1', ABRE - .15, .20, d=.3, fx=af(1.3)); P('porta_3', ABRE, .20, d=1.3, fx=af(.85, eco(.3, SALA, 2600))); P('raspa_1', ABRE + .2, .05, d=.8, fx=af(.45, lp(1300))); P('pano_3', ABRE + .8, .08, d=.7); P('gota_1', POCA + 1.8, .16, d=.6, fx=eco(.4)); P('gota_2', POCA + 4.0, .11, d=.6, fx=eco(.4)); P('respira_3', OLHA + 1.0, .08, d=1.2)
    C.cama(CHEGA - .6, e(1) - CHEGA + 1.4, (33, 40), 26, .6); [nota('piano', t, 6, n, v) for t, n, v in [(f(1) + .4, 69, 30), (f(1) + 1.8, 72, 30), (e(2) + 6.9, 65, 32), (f(2) + .5, 64, 32), (BAIXA + 1.6, 62, 32), (BAIXA + 4.4, 57, 34)]]; C.cama(e(2) + 5.0, TESTA - e(2) - 4.0, (38, 45), 32, .7); nota('cello', BAIXA, 3.6, 53, 40); nota('cello', BAIXA + 3.4, 4.0, 52, 42)
    C.cama(TESTA - .6, ABRE - TESTA + .8, (31, 38), 40, .85); nota('cello', TESTA + .2, 4.4, 50, 44); nota('cello', f(3) + .4, 5.0, 47, 46); nota('violT', TESTA + 1, 7, 74, 28); [nota('piano', t, 7, n, 34) for t, n in [(f(3) + .6, 66), (VAI + 2.2, 62), (POCA + 1.6, 57)]]; nota('cello', POCA + .4, FIM - POCA - 1.0, 43, 40)
    w = lambda v: v; pt = [(0, 1), (f(2) + .4, 1), (f(2) + .5, 0), (FIM, 0)]; fv = lambda v: rev(abafa(v, pt, 780), SALA, .10)[:len(v)] * np.interp(t_(v), [0, f(2) + .4, f(2) + .5, FIM], [1.05, 1.05, .82, .82])[:, None]
    sala = {'c6b_01': (SALA, .22), 'c6b_02': (SALA, .22), 'c6b_03': (SALA, .07)}; GM, GE = .62, 2.2

globals()[CEN](); C.fecha(sys.argv[4], GM=GM, GE=GE, sala=sala, fv=fv, fm=fm)
