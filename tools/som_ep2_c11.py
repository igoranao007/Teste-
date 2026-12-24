"""EP2 cena 11 (O Expurgo): som inteiro. uso: python tools/som_ep2_c11.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 213)"""
import sys; from somcena import *
C = Cena('c11', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota; FIM = C.dur
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.4, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k)); ls = np.linspace
DIG = f(10) + 1.0; TEC = [DIG + .27 * i + .03 * (i % 2) for i in range(7)]; FIMD = TEC[6] + .75; RAD = 3.4
# ── base: computadores velhos, gerador, gente longe
A('servidor_2', 0, FIM, .14, ent=.1, sai=.1, fx=lp(1800)); A('sala_2', 0, FIM, .12, ent=.3, sai=.2, fx=lp(900)); A('zumbido_2', 0, FIM, .04, ent=.4, sai=.2, fx=lp(600)); [P('bip_%d' % (1 + i % 2), t, .035, (-1) ** i * .5, d=.2, fx=af(.8, eco(.3))) for i, t in enumerate(np.arange(4.4, DIG, 6.3))]
P('clunk_1', 0, .40, d=.4); P('estatica_1', .1, .20, a=0, d=RAD - .2, ent=.1, sai=.15, fx=lp(3600)); P('estatica_2', .75, .16, d=.7); P('clunk_2', RAD, .24, d=.3); [P('faisca_%d' % (1 + i), .02 + .73 * i, .10, d=.5) for i in range(2)]
# ── o telão: mapa, rota, TV; o Pedro mexendo na câmera
P('liga_1', e(2) + 2.2, .10, d=1.2, fx=lp(2600)); [P('tique_1', e(2) + 2.6 + .17 * i, .07, d=.1) for i in range(11)]; P('whoosh_1', e(4) + 2.0, .10, d=.6, ent=.2, sai=.2); [P('tique_2', e(4) + 2.4 + .3 * i, .05, d=.1) for i in range(int((f(4) - e(4) - 2.4) / .3))]; P('estatica_3', e(6) + 1.0, .14, d=.8, sai=.3, fx=lp(3000)); P('vcr_1', e(6) + 1.7, .12, .4, d=1.4, sai=.4)
[P('clunk_2', t, .07, .5, d=.3, fx=af(1.5)) for t in (2.6, 5.4, e(1) + 2, e(2) + 4, e(4) + 1.4, f(8) + .7)]; [P('pano_%d' % (1 + i % 3), t, .10, d=.8) for i, t in enumerate((e(1) - .4, e(3) - .4, e(5) - .4, e(7) - .4, e(9) - .4))]; P('metal_3', e(1) - .5, .10, -.3, d=.5, fx=af(.8)); P('gota_2', f(7) + .9, .16, d=.8); P('servo_1', e(5) - .2, .03, -.3, d=.6, fx=af(.8))
P('respira_2', f(8) + .5, .14, d=1.6)
# ── Expurgo
por(C.X, grave(2.8, 70, 28, 1.5), e(10) + .1, .55); [P('teclado_%d' % (1 + i % 3), t, .30, a=0, d=.16, sai=.05) for i, t in enumerate(TEC)]; [P('tique_1', t, .16, d=.12, fx=af(.7)) for t in TEC]; P('clunk_1', FIMD - .1, .46, d=.4, fx=af(.8, eco(.6, SALAO))); P('liga_2', FIMD, .20, d=1.4, sai=.5); P('riser_2', FIMD - .3, .28, d=min(4, FIM - FIMD + .3), ent=1, sai=.05); A('estatica_1', FIM - 1.1, 1.1, .18, ent=.9, sai=.02)
# ── música: marcha surda, relógio
C.cama(.3, e(3) - .3, (31, 38), 44, .9); [P('tambor_1', t, .10, d=1.0, fx=lp(500)) for t in np.arange(5.0, e(10) - 2, 2.4)]; [nota('celloS', e(1) + 2.4 * i, 2.4, n, 42) for i, n in enumerate([43, 46, 45, 43])]
C.cama(e(3), e(5) - e(3), (29, 36), 44, .9); [nota('celloS', e(3) + 2.4 * i, 2.4, n, 42) for i, n in enumerate([41, 44, 43, 41, 39])]; [nota('piano', e(5) + t, 4, n, 34) for t, n in [(.4, 67), (1.8, 63)]]; C.cama(e(5), f(6) - e(5) + .6, (32, 39), 40, .8); [nota('cello', e(6) + 2.4 * i, 2.5, n, 46) for i, n in enumerate([51, 53, 55, 56])]
C.cama(e(7) + .4, e(9) - e(7), (31, 37), 46, 1.0); nota('violT', e(7) + .6, e(9) - e(7) - .8, 79, 44); C.cama(e(9), e(10) - e(9) - .1, (30, 36), 48, 1.0)
C.golpe(e(10) + .1, .46); C.cama(e(10) + .2, FIM - e(10), (24, 36), 68, 1.2); [nota('trompa', e(10) + .6 + 1.7 * i, 1.8, n, 62 + 5 * i) for i, n in enumerate([43, 46, 51, 50])]; nota('violT', DIG, FIM - DIG - .1, 75, 60); C.cresc(FIM - .1, 2.4, .26)
C.fecha(sys.argv[3], GE=1.0, sala={f'c11_{i:02d}': (SALA, .22) for i in range(1, 11)})
