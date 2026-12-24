"""EP2 cena 9 (Debaixo da porta): som inteiro. uso: python tools/som_ep2_c09.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 210)"""
import sys; from somcena import *
C = Cena('c09', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota; FIM = C.dur
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.4, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k)); ls = np.linspace
PARA = 9.2; AG = 11.4; TOCA = 12.7; OLHA = 13.6; SOBE = f(1) - .5; ABRE = f(1) + .55; ENTRA = ABRE + 1.6; MORTO = ABRE + 3.0; MAPA = MORTO + 3.5; OLHOS = MAPA + 2.9; SOME = OLHOS + 3.0; CORRE = f(2) - .35
# ── luz de emergência, prédio desligado
A('chuvaforte_2', 0, FIM, .08, ent=.2, sai=.1, fx=lp(480)); P('trovao_1', 7.4, .16, -.3, d=4, ent=.05, sai=2, fx=lp(420)); P('trovao_3', OLHOS - 1.6, .20, .3, d=4, ent=.05, sai=2, fx=lp(520)); A('sala_2', 0, FIM, .17, ent=.1, sai=.1, fx=lp(1000)); A('zumbido_2', 0, ABRE, .06, ent=.2, sai=1, fx=lp(900)); A('sirene_1', 0, FIM, .016, ent=1, sai=.1, fx=lp(700)); [P('luzoff_%d' % (1 + i % 3), t, .06, .3, d=.4) for i, t in enumerate((1.6, 5.3, 8.6, 11.9))]
P('gota_2', .02, .55, d=.9, fx=eco(.7, SALAO)); [P('gota_%d' % (1 + i % 3), t, .16, d=.8, fx=eco(.7, SALAO)) for i, t in enumerate((1.4, 6.9, 10.3, 14.6))]
# ── o Igor andando (nenhum som de robô: ninguém sabe ainda), a caneta na prancheta, para
for i, t in enumerate(np.arange(2.0, PARA - .2, .58)): P('passos_1', t, .24, a=[.35, 1.0, 1.65, 2.3][i % 4], d=.5, fx=eco(.5, SALAO))
P('caneta_1', 4.7, .20, d=1.4); P('caneta_2', 6.0, .14, d=.9); P('clunk_2', PARA + .1, .08, d=.3); P('respira_3', PARA + .7, .14, d=1.2)
P('pano_2', AG, .22, d=.9); P('gosma_1', TOCA, .26, d=.7); P('gosma_3', OLHA + .1, .14, d=.6); P('arfa_1', OLHA + .9, .18, d=1.0); P('pano_1', e(1) - .7, .16, d=.7)
P('clunk_1', ABRE - .1, .30, d=.5, fx=eco(.5)); P('porta_2', ABRE + .1, .34, a=0, d=1.8, sai=.5, fx=af(.8, eco(.5, SALAO))); [P('passos_1', ENTRA + .55 * i, .16, a=[.35, 1.0, 1.65][i], d=.5, fx=eco(.4)) for i in range(3)]; P('gosma_2', ENTRA + 1.2, .16, d=.6)
# ── o que tem lá dentro
P('sub_1', MORTO - .2, .40, d=3, sai=1.5); P('estrangula_1', MORTO + .5, .0); P('arfa_2', MORTO + 2.3, .24, d=1.2); [P('gota_%d' % (1 + i % 3), MORTO + .7 + 1.1 * i, .16, .3, d=.8, fx=eco(.6)) for i in range(4)]; P('papel_1', MAPA + .1, .10, d=.7); [P('tique_1', MAPA + .4 + .16 * i, .05, d=.1) for i in range(11)]
A('vibra_2', OLHOS - .4, SOME - OLHOS + .4, .20, ent=1.6, sai=.06); P('rosnado_1', OLHOS + .7, .14, d=2.2, ent=.6, sai=.8, fx=af(.62, lp(700))); P('luzoff_1', SOME - .25, .34, d=.5); P('teleporte_1', SOME - .1, .26, d=1.2, sai=.5, fx=af(.8)); P('luzoff_2', SOME + .15, .24, d=.4)
for t in np.arange(MORTO + 1, CORRE, .62): por(C.X, grave(.2, 62, 40, 14), t, .16); por(C.X, grave(.18, 55, 38, 16), t + .2, .10)
# ── corre
for i, t in enumerate(np.arange(CORRE + .35, FIM, .31)): P('corre_1' if 0 else 'passos_1', t, .34, (-1) ** i * .08, a=[1.0, 2.3, .35, 1.65][i % 4], d=.3, fx=af(1.12, eco(.5, SALAO)))
[P('arfa_%d' % (1 + i % 3), CORRE + .7 + .75 * i, .18, d=.6) for i in range(int((FIM - CORRE) / .75))]; P('clunk_3', CORRE + .1, .22, d=.4)
# ── música
C.cama(.2, PARA - .4, (33, 34), 40, .8); nota('violT', 3, PARA - 3, 81, 32); C.cama(PARA - .1, ABRE - PARA, (31, 32), 54, 1.0); [nota('celloS', PARA + 1.8 * i, 1.8, n, 42 + 4 * i) for i, n in enumerate([43, 44, 43, 46])]; C.golpe(MORTO - .3, .42); nota('viol', MORTO - .3, 4.0, 73, 70); nota('violT', MORTO - .3, 4.0, 74, 66); C.cama(MORTO + .4, OLHOS - MORTO, (28, 34), 56, 1.1)
nota('violT', OLHOS - .3, SOME - OLHOS + .2, 86, 66); nota('trompa', OLHOS + .2, 2.4, 40, 70); C.golpe(OLHOS + .35, .34); C.cresc(SOME - .12, 2.0, .30)
[nota('celloS', CORRE + .1 + .31 * i, .29, (38, 38, 41, 38, 38, 44, 43, 41)[i % 8], 78) for i in range(int((FIM - CORRE) / .31))]; C.cama(CORRE, FIM - CORRE + 1, (26, 38), 70, 1.0); [P('tambor_1', CORRE + .1 + 1.24 * i, .34, d=1.1) for i in range(int((FIM - CORRE) / 1.24) + 1)]
C.fecha(sys.argv[3], sala={'c09_01': (SALA, .30), 'c09_02': (SALA, .24)})
