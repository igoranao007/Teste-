"""EP2 parte 1 v2, cena 10B (A chuva): som inteiro. uso: python tools/som_ep2_c0b.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 229)"""
import sys; from somcena import *
C = Cena('c0b', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota; FIM = C.dur
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); hp = lambda q: (lambda y: filt(y, 'high', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.4, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k))
SAI = 1.1; CHEGA = e(1) - .5; OLHA = f(2) + 1.0; ABRE = OLHA + 1.5; ENTRA = ABRE + 1.5
# ── temporal: três camadas (asfalto, marquise, lona do caminhão), vento, trovão junto com cada raio da imagem
A('chuvaforte_1', 0, FIM, .30, ent=.15, sai=.4); A('chuva_1', 0, FIM, .20, a=2, ent=.1, sai=.4, fx=hp(900)); A('chuvaforte_3', 0, FIM, .13, a=3, ent=.3, sai=.4, fx=lp(900)); A('ventania_1', 0, FIM, .10, ent=.5, sai=.5, fx=lp(1300))
[P('trovao_%d' % (1 + i % 3), t, g, p, d=5.0, ent=.01, sai=2.4, fx=lp(q)) for i, (t, g, p, q) in enumerate([(.75, .62, -.3, 3600), (6.9, .30, .4, 900), (f(2) + .85, .70, .2, 4200), (ENTRA + 1.6, .26, -.4, 700)])]
[P('gota_%d' % (1 + i % 3), t, .10, -.3 + .2 * (i % 4), d=.4, fx=af(1.0 + .1 * (i % 3))) for i, t in enumerate(np.arange(.6, ABRE, .83))]
# ── a porta abre com o alarme lá dentro; os passos na água; a cabeça balança nos fios; o caminhão ligado
P('porta_2', SAI - .8, .26, -.2, d=1.5, sai=.5, fx=lp(3000)); A('sirene_1', SAI - .7, 3.8, .09, ent=.4, sai=1.4, fx=lp(1500)); A('sirene_1', 0, FIM, .016, ent=.5, sai=.5, fx=lp(500))
for i, t in enumerate(np.arange(SAI + .5, CHEGA, .66)): P('passos_1', t, .30, .06 * (-1) ** i, a=[.35, 1.0, 1.65, 2.3][i % 4], d=.42, fx=af(.84, lp(2600))); P('gota_%d' % (1 + i % 3), t + .03, .14, d=.35, fx=af(.75)); P('metal_3', t + .22, .035, .15, d=.35, sai=.2, fx=af(1.8)); P('metal_1', t + .02, .06, .2, d=.3, sai=.2, fx=af(.8))
A('tanque_1', 0, ENTRA + 1.0, .05, a=.5, ent=.3, sai=.4, fx=lp(420)); A('zumbido_2', 0, FIM, .03, ent=.4, sai=.4, fx=lp(300)); [P('gota_1', t, .24, .1, d=.4, fx=af(.8)) for t in (f(1) + .15, f(1) + .75, f(1) + 1.3)]
# ── "não é meu"; a porta do caminhão, os faróis em cima da câmera
P('respira_2', f(2) + .25, .16, d=1.5, fx=af(.84)); P('pano_2', OLHA, .10, d=.6); [P('passos_1', ABRE - .5 + .5 * i, .24, .3, a=[1.0, 2.3, .35][i], d=.4, fx=af(.8, lp(2600))) for i in range(3)]; P('clunk_2', ABRE + .30, .40, .3, d=.4, fx=af(.8)); P('metal_2', ABRE + .42, .22, .3, d=1.1, sai=.5, fx=af(.7)); P('porta_3', ENTRA + .35, .50, .2, d=1.0, sai=.4, fx=af(.85))
A('tanque_1', ENTRA + .6, FIM - ENTRA - .6, .34, ent=.5, sai=.25, fx=lp(1500)); por(C.X, grave(2.4, 64, 40, 1.4), ENTRA + .7, .3); P('riser_1', FIM - 1.9, .16, d=1.9, ent=1.2, sai=.03)
# ── música: uma trompa cansada, piano na chuva
C.cama(.3, e(1) - .2, (26, 38), 50, 1.0); [nota('trompa', 1.6 + 2.0 * i, 2.1, n, 48) for i, n in enumerate((38, 41, 40))]; C.cama(e(1), OLHA - e(1) + .8, (34, 41), 32, .7); [nota('piano', t, 4, n, 36) for t, n in ((f(1) + .2, 65), (f(1) + 1.2, 62), (f(2) + .3, 58), (f(2) + 1.6, 57))]; C.cama(OLHA + .6, FIM - OLHA - .7, (26, 38), 66, 1.2); [nota('celloS', ABRE + .42 * i, .40, (38, 38, 41, 38, 43, 41, 38, 44)[i % 8], 58 + 2 * i) for i in range(int((FIM - ABRE - .4) / .42))]; nota('violT', ENTRA, FIM - ENTRA - .2, 74, 52)
C.fecha(sys.argv[3], GM=.8, GE=.62, sala={'c0b_01': (SALA, .06), 'c0b_02': (SALA, .06)})
