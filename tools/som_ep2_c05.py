"""EP2 cena 5 (O dominó): som inteiro. uso: python tools/som_ep2_c05.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 205)"""
import sys; from somcena import *
C = Cena('c05', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota; FIM = C.dur
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.4, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k)); ls = np.linspace
PEGA = f(4) - .15; HELI = f(23) + 3.6; RI1 = f(9) + .1; RI2 = f(23) + .45; JOG = [2.9, f(4) + 3.0, e(5) - 2.3, f(16) + .8, e(21) - 2.2]
COL = [PEGA + 2.3, PEGA + 5.0, e(8) + 1.2, RI1 + 5.0, e(11) + .2, e(13) + 1.0, e(15) - 1.6, e(17) + 1.2, f(20) + .5, e(23) - 3.2]
# ── o terraço no fim da tarde: vento manso, a cidade lá embaixo, mar longe
A('vento_1', 0, FIM, .10, ent=1.2, sai=.2, fx=lp(1500)); A('cidade_1', 0, FIM, .055, ent=1.5, sai=.3, fx=lp(1800)); A('mar_1', 0, 9, .05, ent=.8, sai=4, fx=lp(1500)); A('ruabr_1', 6, HELI - 6, .025, ent=3, sai=2, fx=lp(900))
# ── dominó: pega, pousa com estalo; mexe na pilha
for i, t in enumerate(JOG): P('domino_1', t - .05, .10, a=.45, d=.35, sai=.1); P('tique_1', t + .98, .20, d=.14, fx=af(.62)); P('clunk_2', t + .97, .28, d=.18, sai=.08, fx=af(1.7))
P('domino_1', e(15) - .4, .16, a=.4, d=2.2); P('domino_1', f(16) + 2.4, .14, a=.4, d=2.0)
# ── pudim: o pote na laje, a colher
P('clunk_2', e(4) + .45, .10, d=.3, fx=af(1.3)); P('raspa_1', e(4) + .4, .06, d=.5, fx=af(1.3)); P('pano_1', PEGA, .20, d=.8)
for i, t in enumerate(COL): P('tique_2', t - .5, .07, .1, d=.10, fx=af(1.25)); P('mastiga_1', t + .15, .055, .1, a=.2 + .3 * (i % 3), d=.9, sai=.3, fx=lp(2600))
[P('pano_%d' % (1 + i % 3), t, .09, d=.8) for i, t in enumerate([4.6, e(7) - .3, e(10) - .5, e(14) + 2, e(18) - .2, e(21) - .4])]
# ── as risadas: os dois juntos na primeira; na segunda a do Igor acaba antes
P('risoigor_1', RI1 + .2, .30, .15, d=4.6, sai=.9); P('risodom_1', RI1, .32, -.12, d=3.4, sai=.5)
P('risodom_2', RI2, .36, -.12, sai=.2); P('risoigor_2', RI2 + .5, .22, .15, d=1.7, sai=.4); P('respira_3', RI2 + 2.2, .14, .15, d=1.4)   # “hehehe… rapaz.”
P('respira_1', f(14) + .9, .14, .1, d=1.6); P('arfa_1', f(14) + 2.0, .05, .1, d=.6)      # a hora em que ele quase conta
# ── o helicóptero: primeiro o vento, depois as peças voando
A('heli_1', HELI - 1.2, FIM - HELI + 1.2, .34, ent=2.6, sai=.12); A('ventania_1', HELI - .3, FIM - HELI + .3, .34, ent=.9, sai=.12); P('domino_1', HELI + .35, .36, a=.4, d=2.2); P('raspa_2', HELI + .5, .18, d=1.2, fx=af(1.2)); [P('tique_%d' % (1 + i % 3), HELI + .4 + .17 * i, .14, (-1) ** i * .4, d=.12, fx=af(.6 + .07 * (i % 5))) for i in range(12)]
# ── música: violão não tem; piano morno, cordas só quando a verdade encosta
M = [(0, 62), (.9, 69), (1.8, 66), (2.7, 74), (4.0, 73), (5.2, 69), (6.4, 66)]; [nota('piano', .5 + t, 4, n, 42) for t, n in M]; C.cama(.3, 6.2, (38, 45, 54), 30, .7)
[nota('piano', RI1 + 1.6 + t, 4, n, 44) for t, n in [(0, 66), (.7, 69), (1.4, 74), (2.4, 78), (3.6, 76), (4.8, 74), (6.0, 69)]]; C.cama(RI1 + 1.2, e(10) - RI1 - .8, (38, 45, 54), 34, .8)
C.cama(e(10) + .5, e(13) - e(10), (35, 42), 34, .8); [nota('cello', e(10) + 2 + 2.6 * i, 2.7, n, 42) for i, n in enumerate([54, 52, 50, 47])]; [nota('piano', e(12) + t, 4, n, 34) for t, n in [(0, 66), (2.2, 62), (4.4, 59)]]
C.cama(e(14) + 1.5, f(16) - e(14) - .5, (31, 38), 42, .9); nota('violT', f(14) - .4, 4.2, 74, 40); [nota('cello', e(14) + 3 + 2.4 * i, 2.5, n, 46) for i, n in enumerate([55, 54, 50])]; [nota('piano', e(15) + t, 4, n, 32) for t, n in [(.6, 67), (2.6, 62)]]
C.cama(e(18), f(22) - e(18) + .4, (33, 40), 38, .8); nota('violT', e(21) + .2, e(23) - e(21) + .6, 76, 42); [nota('cello', e(21) + t, 2.4, n, 48) for t, n in [(.3, 52), (2.4, 55)]]
[nota('piano', RI2 + 1.8 + t, 4, n, 40) for t, n in [(0, 66), (.9, 62), (2.0, 57)]]; C.cama(RI2 + 1.4, FIM - RI2 - 1.6, (31, 38), 48, 1.0); nota('cello', RI2 + 2.4, FIM - RI2 - 2.8, 43, 54)
C.fecha(sys.argv[3], GE=1.1, sala={f'c05_{i:02d}': (SALA, .03) for i in range(1, 24)})
h = lambda t: '%d:%02d:%05.2f' % (t // 3600, t % 3600 // 60, t % 60); open(sys.argv[3].rsplit('.', 1)[0] + '.ass', 'a', encoding='utf-8').write("Dialogue: 0,%s,%s,L,,0,0,0,,{\\c&H3CD8FF&}DOM: Rapaz...\n" % (h(RI2 + 1.05), h(RI2 + 2.4)))
