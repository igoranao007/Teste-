"""EP2 cena 3 v2 (O que levantou; o Dom responde o tchau): som inteiro. uso: python tools/som_ep2_c03v2.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 220)"""
import sys; from somcena import *
C = Cena('c03', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota; FIM = C.dur
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.4, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k)); ls = np.linspace
SAI = f(5) + .35; TCHAU = f(5) + 3.0; MAO = f(5) + 5.6; PORTA = MAO + 1.0; BATE = PORTA + 1.35
# ── a sala do teste por dentro da cabeça do Dom: tudo abafado, o coração dele, os aparelhos
A('sala_1', 0, BATE, .16, ent=.8, sai=.2, fx=lp(900)); A('zumbido_1', 0, BATE, .035, ent=1.5, sai=.2, fx=lp(500)); A('servidor_1', 0, BATE, .03, ent=1, sai=.2, fx=lp(700))
for t in np.arange(.8, e(5) - 1, 1.02): por(C.X, grave(.22, 62, 40, 14), t, .16 if t < e(1) else .05); por(C.X, grave(.18, 55, 38, 16), t + .27, .10 if t < e(1) else .03)
[P('monitor_1', t, .045, .3, d=.25, fx=lp(2400)) for t in np.arange(1.0, BATE - .3, 2.04)]
P('respira_1', .5, .26, d=2.2, fx=lp(2600)); P('respira_3', 3.6, .20, d=2, fx=lp(2600)); P('respira_2', f(3) + .1, .10, d=1.2, fx=lp(2200))
# ── o corte na palma se fechando: brilho, vida entrando
P('pano_2', 3.0, .12, d=.7, fx=lp(1600)); P('respira_1', 1.4, .10, d=1.5, fx=lp(1500)); P('lencol_1', 3.2, .07, .1, d=.6)
# ── lá em cima: passo, a mão no vidro, a porta
P('passos_1', e(3) + 2.2, .05, a=.35, d=.45, fx=lp(1200)); P('pano_1', f(4) + .2, .10, fx=lp(1600)); P('clunk_2', f(4) + 1.6, .10, d=.4, fx=lp(900)); P('respira_1', f(4) + .6, .08, d=1.4, fx=lp(1500))
for i, t in enumerate(np.arange(SAI + .1, SAI + 2.1, .5)): P('passos_1', t, .11 - .015 * i, -.2 - .1 * i, a=[.35, 1.0, 1.65, 2.3][i % 4], d=.45, fx=lp(1300))
P('porta_1', SAI + 1.0, .10, -.4, d=1.0, fx=lp(1200)); P('pano_2', TCHAU + .2, .08, d=.7, fx=lp(1600))
# ── o Dom levanta a mão e responde; ela fecha e o corte bate junto com o coração
P('pano_1', MAO - .75, .20, .2, d=.8); P('pano_2', MAO + .2, .10, .2, d=.7); P('lencol_1', BATE - .65, .20, .2, d=.6); P('clunk_3', BATE, .55, fx=af(.6, eco(.7, SALAO))); por(C.X, grave(2.2, 74, 30, 2.2), BATE, .55)
# ── música: frio, uma nota só; quando o Mobos sorri entra o baixo; nada depois da batida
C.cama(.4, e(3) - .4, (38, 45), 34, .7); nota('violT', 2.0, 3.6, 81, 30); [nota('piano', t, 4, n, 34) for t, n in [(2.2, 74), (3.4, 77), (5.0, 81)]]
C.cama(e(4), f(4) - e(4) + 1.5, (36, 43), 38, .8); [nota('piano', e(4) + t, 4, n, 32) for t, n in [(.8, 62), (2.6, 65), (4.6, 60)]]
C.cama(f(4) + .5, BATE - f(4) - .5, (33, 40), 52, 1.1); [nota('cello', e(5) + t, 2.3, n, 52) for t, n in [(0, 45), (2.2, 48), (4.4, 52), (6.4, 51)]]; nota('violT', f(5), 5.6, 76, 40); [nota('piano', TCHAU + t, 4, n, 36) for t, n in [(.3, 69), (1.4, 65)]]
C.cresc(BATE, 2.0, .24)
A('vento_1', BATE + 1.3, FIM - BATE - 1.3, .26, ent=1.4, sai=.05, fx=lp(1500)); A('mar_1', BATE + 1.6, FIM - BATE - 1.6, .22, a=2, ent=1.4, sai=.05, fx=lp(1600))          # v5: o cartão TRÊS MESES já chega com o ar do terraço
ab = lambda v: filt(filt(v, 'low', 2300, 1), 'high', 140, 1) * 1.15          # vozes do lado de lá do vidro
C.fecha(sys.argv[3], sala={f'c03_{i:02d}': (SALA, .28) for i in range(1, 6)}, fv=ab, GE=.9)
