"""EP2 parte 1 v2, cena 12 (Dez segundos): som inteiro. uso: python tools/som_ep2_c12v2.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 232)"""
import sys; from somcena import *
C = Cena('c12', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota; FIM = C.dur
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.4, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k)); ls = np.linspace
MUDA = e(3) + 7.0; CAI = f(9) + .5; ANDA = CAI + .35; CHEGA = ANDA + 1.75; PUXA = CHEGA + .95; SENTA = f(10) + .5
# ── vinte TVs de tubo zunindo
A('estatica_1', 0, 1.0, .10, ent=.02, sai=.4, fx=lp(4000)); A('zumbido_2', 0, FIM, .09, ent=.1, sai=.3); A('servidor_1', 0, FIM, .06, ent=.1, sai=.3, fx=lp(1200)); [P('tique_1', t, .035, .3, d=.10, fx=af(.8)) for t in np.arange(.5, FIM - .2, 1.0)]
A('chuvaforte_2', 0, FIM, .09, ent=.05, sai=.4, fx=lp(420)); P('trovao_1', f(9) + .4, .18, -.3, d=4, ent=.05, sai=2, fx=lp(420)); P('trovao_3', f(3) + .4, .12, .3, d=4, ent=.05, sai=2, fx=lp(380))
[P(n, t_, g_, a=a_, d=1.1, ent=.03, sai=.35, fx=af(.94, eco(.2, SALA, 4200))) for n, t_, g_, a_ in (('arfa_1', .5, .14, 1.0), ('engasga_3', 3.0, .08, 2.0), ('arfa_2', 5.2, .11, .5), ('tosse_3', f(3) + .5, .16, 0), ('respira_2', e(5) + .4, .10, 0), ('tosse_2', e(7) - .6, .20, 0), ('arfa_3', e(8) + .8, .12, .7))]
# ── o sinal estranho entra em todas
[P('estatica_%d' % (1 + i % 3), MUDA - .3 + .11 * i, .16, (-1) ** i * .5, d=.4, sai=.1) for i in range(6)]; P('liga_1', MUDA, .24, d=1.2); A('estatica_2', MUDA + .4, PUXA - MUDA, .035, ent=.4, sai=.02, fx=lp(3000)); P('clunk_2', f(5) + .5, .10, d=.3); P('tosse_1', f(5) + 1.6, .0)
# ── larga o fone, corre, puxa a alavanca
P('clunk_3', CAI + .35, .34, .3, d=.4, fx=af(1.2)); [P('clunk_2', CAI + .7 + .5 * i, .12 - .02 * i, .3, d=.25) for i in range(4)]; [P('passos_1', ANDA + .1 + .30 * i, .26, a=[1.0, 2.3, .35, 1.65][i % 4], d=.3, fx=af(1.1, eco(.3))) for i in range(5)]
P('metal_1', PUXA - .1, .34, d=.6, fx=af(.8)); P('clunk_3', PUXA, .75, d=.6, fx=af(.75, eco(.5))); P('desliga_2', PUXA + .02, .40, d=1.4); por(C.X, grave(1.6, 80, 30, 2.4), PUXA, .55); A('estatica_1', PUXA + .05, FIM - PUXA, .17, ent=.04, sai=.4, fx=lp(4200))
P('respira_2', PUXA + 1.0, .24, d=1.8); P('pano_3', SENTA + .1, .20, d=.9); P('peito_1', SENTA + .9, .14, d=.5, fx=lp(1200)); P('arfa_2', SENTA + 2.6, .07, d=.8)
[P('tique_2', FIM - 4.0 + .16 * i, .05 + .006 * i, .2, d=.10) for i in range(25)]; A('torcida_1', FIM - 1.8, 1.8, .10, ent=1.6, sai=.02, fx=lp(1600))
# ── música
C.cama(.1, MUDA - .1, (31, 38), 38, .8); [nota('piano', t, 4, n, 34) for t, n in [(1.0, 62), (3.4, 58), (5.8, 57)]]; C.cama(MUDA, e(7) - MUDA, (32, 39), 44, .9); nota('violT', MUDA + .2, e(6) - MUDA, 75, 40); [nota('piano', e(6) + 2.6 * i, 4, n, 34) for i, n in enumerate([63, 68, 67, 63, 60])]; [nota('cello', e(6) + 3 + 2.4 * i, 2.5, n, 42) for i, n in enumerate([51, 53, 55])]
C.cama(e(7), PUXA - e(7), (26, 38), 60, 1.1); [nota('celloS', e(7) + .46 * i, .44, (38, 38, 41, 38, 44, 43)[i % 6], 60 + min(24, i)) for i in range(int((PUXA - e(7)) / .46))]; nota('violT', e(9), PUXA - e(9), 74, 60); C.cresc(PUXA, 2.0, .28)
C.cama(PUXA + 2.2, FIM - PUXA - 2.6, (34, 41), 36, .8); [nota('piano', PUXA + 2.6 + t, 4, n, 34) for t, n in [(0, 62), (2.0, 65), (4.0, 58), (6.4, 57)]]; nota('cello', SENTA + 1, max(3, FIM - SENTA - 2), 46, 46)
tel = lambda x: np.tanh(filt(filt(x, 'high', 380, 2), 'low', 3200, 3) * 2.0) / 1.45; tv = lambda x: np.tanh(filt(filt(x, 'high', 170, 2), 'low', 5200, 2) * 1.5) / 1.25          # Gusta pelo telefone; Dom e Pedro saem das vinte TVs
def fv(v):
    for k, fx in ((3, tel), (8, tel), (4, tv), (5, tv), (6, tv)): a, b = int((e(k) - .1) * SR), int(min(f(k) + .25, e(k + 1) - .1 if k < 9 else 1e9) * SR); v[a:b] = fx(v[a:b] * 1.1) * 1.15
    return v
C.fecha(sys.argv[3], GE=1.0, fv=fv, sala={**{f'c12_{i:02d}': (SALA, .08) for i in (7, 9, 10)}, **{f'c12_{i:02d}': (SALA, .20) for i in (4, 5, 6)}, 'c12_03': (SALA, 0), 'c12_08': (SALA, 0)})
