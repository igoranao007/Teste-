"""EP2 cena 4 (O aperto de mão): som inteiro. uso: python tools/som_ep2_c04.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 204)"""
import sys; from somcena import *
C = Cena('c04', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota
FECHA = f(1) - .55; OMB = FECHA + 1.25; RI = OMB + 1.5; APERTO = OMB + 3.0; CAM = f(2) + .25; MON = CAM + 1.1; PARA = f(1) - 2.0; FIM = C.dur
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.5, i=SALAO, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k))
# ── o hall: ar-condicionado, gente ao longe; do lado de lá do vidro fica abafado
A('sala_1', 0, MON + .3, .16, ent=.3, sai=.2); A('multidao_1', 0, MON, .035, ent=.5, sai=.3, fx=lp(1400)); A('vibra_1', FECHA + .4, MON - FECHA - .4, .03, ent=.4, sai=.2)
# ── dois pares de passos andando juntos, fora de compasso um do outro
for q, (pas, g, pan, r) in enumerate([(.56, .30, -.15, .92), (.60, .26, .18, 1.06)]):
    for i, t in enumerate(np.arange(.12 + .21 * q, PARA - .05, pas)): P('passos_1', t, g * (.9 + .1 * (i % 2)), pan, a=[.35, 1.0, 1.65, 2.3][(i + q) % 4], d=.45, fx=af(r * [1, .97, 1.03, .99][i % 4], eco(.45)))
P('pano_1', e(1) + 1.2, .16, d=.8); P('pano_2', PARA + .4, .16)
# ── o Igor chegando com o dominó; a porta fecha na cara dele e a conversa some
for i, t in enumerate(np.arange(FECHA - 5.2, FECHA - 1.2, .60)): P('passos_1', t, .06 + .03 * i, .45 - .05 * i, a=[1.0, .35, 2.3, 1.65][i % 4], d=.45, fx=af(.9, eco(.6)))
P('porta_3', FECHA - 4.2, .16, .1, d=1.2, fx=eco(.4)); P('porta_3', FECHA - .05, .34, .1, d=1.2, fx=eco(.3)); P('clunk_2', FECHA + .5, .38, fx=af(.8, eco(.4)))
P('vidro_luz_1', FECHA + .52, .05, d=.6); P('pano_1', OMB, .10, d=.7, fx=lp(700)); P('peito_1', OMB + .1, .12, d=.5, fx=lp(600))
P('respira_1', RI + .5, .26, d=1.1, sai=.3)
# ── o aperto de mão: o único som que atravessa o vidro
P('pano_2', APERTO - .35, .16, fx=lp(1200)); P('peito_2', APERTO, .50, d=.7, fx=af(.8, eco(.5))); C.golpe(APERTO + .02, .30, 4, 'gongHit_mf'); por(C.X, grave(2.4, 80, 30), APERTO, .26)
P('clunk_1', APERTO + 1.0, .12, d=.4); P('respira_3', APERTO + 1.6, .28, d=1.5, sai=.4)
# ── a câmera de segurança acorda e a tarde passa correndo
P('servo_1', CAM + .15, .34, d=.9, fx=af(1.3, eco(.3))); P('bip_1', CAM + .95, .16, d=.16, sai=.05); P('estatica_1', MON - .05, .22, d=.35, sai=.1)
A('monitor_1', MON, FIM - MON, .12, ent=.05, sai=.4); A('multidao_2', MON + .3, FIM - MON - .6, .10, ent=.5, sai=.6, fx=af(1.9, lp(3000)))
for i in range(5): t = MON + .55 + i * .42; P('corre_1', t, .16, -.5 + .25 * i, a=.1 * i, d=.6, sai=.2, fx=af(1.5, lp(2600)))
A('digita_1', MON + .3, FIM - MON - .8, .06, ent=.2, sai=.2, fx=af(1.8))
# ── música: o tema do DOM quase alegre; quando a porta fecha, só o grave fica
for t, l, n, v in [(.4, 2.2, 50, 44), (2.6, 1.0, 53, 42), (3.6, 2.8, 57, 44), (6.4, 2.4, 55, 42), (8.8, 1.8, 53, 40)]:
    if t < FECHA - .3: nota('cello', t, min(l, FECHA - t), n, v)
[nota('piano', t, 3, n, 34) for t, n in [(1.4, 69), (4.2, 72), (7.0, 70)] if t < FECHA - .5]
C.cama(FECHA + .4, MON - FECHA, (38, 45), 38, .8); nota('violT', APERTO + .1, MON - APERTO, 81, 44); nota('violT', APERTO + 1.4, MON - APERTO - 1.3, 80, 40); [nota('piano', APERTO + 1.9 + t, 4, n, v) for t, n, v in [(0, 65, 40), (1.0, 62, 38)]]
C.cama(MON + .2, FIM - MON - .2, (33, 40), 48, 1.0); C.cresc(FIM - .1, 2, .28)
C.fecha(sys.argv[3], sala={'c04_01': (SALAO, .16)})
