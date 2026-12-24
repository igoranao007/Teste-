"""EP2 parte 1 v2, cena 12A (O esconderijo): som inteiro. uso: python tools/som_ep2_c12a.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 231)"""
import sys; from somcena import *
C = Cena('c12a', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota; FIM = C.dur
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.4, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k)); tel = lambda x: np.tanh(filt(filt(x, 'high', 380, 2), 'low', 3200, 3) * 2.0) / 1.45
OLHO = 2.9; SOLTA = 7.7; CAI = 8.9; CHAOT = 9.7; TOCA = 10.3; PEGA = 12.1; ATENDE = 12.9; FB0 = f(2) + .9; EMP = f(3) + .15; EMPF = EMP + 2.7; LIGA = EMPF + .75
# ── o olho apagado do boneco: a base longe; ao atravessar, entra o chiado da TV e o porão abafado
A('servidor_2', 0, OLHO, .06, ent=.2, sai=.3, fx=lp(700)); P('riser_2', .4, .20, d=OLHO - .4, ent=2, sai=.03); por(C.X, grave(2.0, 70, 30, 2), OLHO, .5); P('estatica_1', OLHO - .02, .34, d=1.0, ent=.01, sai=.6, fx=lp(5000))
A('zumbido_2', OLHO, FB0 - OLHO, .10, ent=.05, sai=.03); A('estatica_2', OLHO, FB0 - OLHO, .035, ent=.1, sai=.03, fx=lp(3400)); A('chuvaforte_2', OLHO, FB0 - OLHO, .10, ent=.4, sai=.03, fx=lp(420)); P('trovao_2', 6.0, .16, -.3, d=4, ent=.05, sai=2, fx=lp(380)); [P('gota_%d' % (1 + i % 3), t, .09, .5, d=.6, fx=eco(.5, CELA)) for i, t in enumerate(np.arange(3.9, FB0 - .3, 2.7))]
[P('tique_1', t, .03, .3, d=.1, fx=af(.8)) for t in np.arange(OLHO + .3, FB0, 1.0)]
# ── o Igor de verdade sufocando junto com o boneco: o colar apertando, a cadeira batendo, até soltar
g = lambda n, t, v, a=0, d=1.0, r=.94: P(n, t, v, a=a, d=d, ent=.03, sai=min(.35, d * .4), fx=af(r, eco(.22, SALA, 4200)))
g('estrangula_3', OLHO + .1, .34, a=.3, d=2.5); g('engasga_3', 5.2, .40, a=.4, d=1.6); g('estrangula_2', 6.5, .44, a=.5, d=1.3); [P('servo_1', t, .06, d=.5, fx=af(1.4)) for t in (OLHO + .4, 4.6, 6.2)]; A('vibra_1', OLHO + .1, SOLTA - OLHO - .1, .05, ent=.2, sai=.03, fx=lp(900)); [P('metal_3', t, .07, d=.3, fx=af(1.3)) for t in (4.1, 5.6, 6.9, 7.3)]; [P('pano_%d' % (1 + i % 3), t, .14, d=.5) for i, t in enumerate((3.6, 4.9, 5.9, 7.0))]
[por(C.X, grave(.24, 64, 36, 12), t, .16 + .14 * (t - OLHO) / (SOLTA - OLHO)) for t in np.arange(OLHO + .2, SOLTA, .46)]
P('trava_1', SOLTA - .04, .46, d=.4, fx=af(1.2)); [P('metal_%d' % (1 + i % 2), SOLTA + t, v, .1, d=.35, sai=.2, fx=af(1.7 - .1 * i, eco(.3))) for i, (t, v) in enumerate(((.42, .34), (.58, .20), (.70, .12), (.80, .07)))]
g('tosse_1', SOLTA + .1, .46, d=1.6, r=1.0); P('corpo_1', CHAOT - .15, .40, d=1.1, fx=af(1.05, eco(.25))); P('metal_2', CAI + .15, .20, .2, d=.8, sai=.4, fx=af(1.1)); g('engasga_2', CHAOT + .5, .26, a=2.2, d=1.7); g('tosse_2', PEGA - .3, .28, d=.8); g('arfa_1', 12.5, .20, a=1.0, d=1.2)
# ── o telefone
[P('fone_1', TOCA + 1.05 * i, .26, .3, a=0, d=.85, sai=.12) for i in range(3) if TOCA + 1.05 * i < ATENDE - .3]; P('clunk_1', ATENDE - .05, .24, .2, d=.4); P('pano_2', PEGA, .14, d=.7); A('estatica_1', ATENDE, f(2) - ATENDE + .4, .010, ent=.05, sai=.1, fx=lambda y: tel(y))
[g(n, t, v, a=a, d=.8) for n, t, v, a in (('arfa_2', e(1) + 2.0, .10, .5), ('engasga_3', e(1) + 3.6, .09, 2.0), ('arfa_3', e(1) + 5.6, .10, .8), ('tosse_3', e(2) - .55, .24, 0), ('respira_2', f(2) + .1, .16, 0))]
# ── aquela manhã: passarinho nenhum, luz, a TV com a notícia; empurra o guarda-roupa na frente da porta; liga as TVs uma por uma
P('whoosh_2', FB0 - .35, .26, d=.8, ent=.3, sai=.3); A('sala_1', FB0, FIM - FB0, .12, ent=.05, sai=.2, fx=lp(2200)); A('cidade_1', FB0, LIGA - FB0, .05, ent=.3, sai=.4, fx=lp(700)); A('zumbido_2', FB0, FIM - FB0, .04, ent=.1, sai=.2); A('estatica_1', FB0, f(3) - FB0, .008, ent=.05, sai=.1, fx=lambda y: tel(y)); P('clunk_2', f(3) + .02, .18, d=.3)
A('raspa_2', EMP + .1, EMPF - EMP - .05, .30, ent=.12, sai=.08, fx=af(.55, eco(.25, SALA, 1800))); [P('passos_2', EMP + .15 + .42 * i, .22, (-1) ** i * .1, a=[.35, 1.0, 1.65][i % 3], d=.35, fx=af(.95)) for i in range(6)]; P('arfa_3', EMP + 1.0, .16, a=.6, d=1.0); P('porta_3', EMPF - .04, .44, d=.8, sai=.4, fx=af(.75, eco(.35)))
for i in range(12): P('clunk_%d' % (1 + i % 3), LIGA + .13 * i + .02 * (i % 3), .20, (-1) ** i * .5, d=.14, fx=af(1.2 + .06 * (i % 4))); P('liga_%d' % (1 + i % 3), LIGA + .05 + .13 * i, .08, (-1) ** i * .4, d=.7, sai=.3, fx=af(1.0 + .05 * (i % 5)))
A('estatica_1', LIGA + .3, FIM - LIGA - .3, .10, ent=1.0, sai=.02, fx=lp(4200)); A('zumbido_1', LIGA, FIM - LIGA, .08, ent=1.2, sai=.02, fx=lp(500))
# ── música
C.cresc(OLHO, 2.0, .24); C.golpe(OLHO, .40); C.cama(OLHO, SOLTA - OLHO, (26, 33), 62, 1.2); [nota('celloS', OLHO + .2 + .46 * i, .44, (38, 41, 39, 44)[i % 4], 56 + 3 * i) for i in range(10)]; nota('violT', OLHO + 1, SOLTA - OLHO - 1, 77, 54); C.cama(SOLTA + 1.4, e(2) - SOLTA - 1, (34, 41), 30, .7)
[nota('piano', t, 4, n, 34) for t, n in ((e(2) + .3, 62), (e(2) + 2.2, 58), (FB0 + .4, 65), (FB0 + 2.4, 62), (e(3) + 1.2, 60), (e(3) + 3.2, 57))]; C.cama(FB0 + .2, FIM - FB0 - .3, (31, 38), 42, .9); [nota('cello', EMP + 1.1 * i, 1.2, n, 48) for i, n in enumerate((46, 48, 50, 53, 55))]; nota('violT', LIGA, FIM - LIGA - .1, 74, 48)
def fv(v):
    for k in (1, 3): a, b = int((e(k) - .1) * SR), int((f(k) + .25) * SR); v[a:b] = tel(v[a:b] * 1.1) * 1.2
    return v
C.fecha(sys.argv[3], GM=.75, GE=.9, sala={'c12a_01': (SALA, 0), 'c12a_02': (SALA, .12), 'c12a_03': (SALA, 0)}, fv=fv)
