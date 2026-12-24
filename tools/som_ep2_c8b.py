"""EP2 parte 1 v2, cena 8B (A ligação): som inteiro. uso: python tools/som_ep2_c8b.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 225)"""
import sys; from somcena import *
C = Cena('c8b', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota; FIM = C.dur
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.4, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k)); tel = lambda x: np.tanh(filt(filt(x, 'high', 420, 2), 'low', 3100, 3) * 2.2) / 1.5
PEGA = .7; D1 = 1.75; ERRA = 3.15; D2 = 3.95; OUVE = D2 + 2.05; LARGOU = f(3) + .55; BAIXA = LARGOU + 1.9; CORTE = FIM - 2.3; SQ = [4, 1, 8, 2]; SQ2 = [4, 1, 8, 5, 0, 3]; PASSO = .31
# ── o laboratório do Gaul de noite: máquina, chuva no vidro, a luminária que ainda range
A('servidor_1', 0, FIM, .10, ent=.3, sai=.12, fx=lp(1500)); A('zumbido_1', 0, FIM, .05, ent=.4, sai=.12, fx=lp(420)); A('chuva_1', 0, FIM, .05, ent=.3, sai=.12, fx=lp(900)); [P('metal_3', t, .025, .3, d=.5, ent=.05, sai=.3, fx=af(1.9, lp(2600))) for t in (.3, 2.1, 4.0, 6.2, 9.1)]; P('trovao_1', 4.6, .12, -.3, d=3.4, ent=.1, sai=1.5, fx=lp(520))
# ── telefone: tom de linha, as teclas (o tom de verdade de cada número), erra, bate no gancho, tenta de novo, chama
TOM = {1: (697, 1209), 2: (697, 1336), 3: (697, 1477), 4: (770, 1209), 5: (770, 1336), 6: (770, 1477), 7: (852, 1209), 8: (852, 1336), 9: (852, 1477), 0: (941, 1336)}
def bipe(fr, d): t = tm(d); return borda(st(sum(np.sin(2 * np.pi * q * t) for q in fr) / len(fr)), .006, .012)
P('clunk_2', PEGA, .26, .1, d=.3, fx=af(1.4)); P('pano_1', PEGA - .3, .08, d=.6); por(C.X, tel(bipe((425,), D1 - PEGA - .35)), PEGA + .3, .05)
for sq, t0 in ((SQ, D1), (SQ2, D2)):
    for i, n in enumerate(sq): por(C.X, tel(bipe(TOM[n], .15)), t0 + PASSO * i, .10); P('tique_%d' % (1 + i % 3), t0 + PASSO * i - .02, .16, .1, d=.07, fx=af(1.1))
[P('clunk_3', ERRA + t, .24, .1, d=.2, fx=af(1.6)) for t in (.0, .22)]; por(C.X, tel(bipe((425,), .35)), ERRA + .36, .05); P('arfa_2', ERRA + .1, .14, d=.7, fx=af(1.15))
por(C.X, tel(bipe((425,), .85)), OUVE + .12, .075); P('clunk_1', e(1) - .28, .12, d=.2, fx=lambda y: tel(y))
# ── o Igor larga o telefone e sai correndo (tudo dentro do fone); linha muda; o fone volta devagar
L_ = LARGOU; [P(n, L_ + t, g, d=d, fx=lambda y: tel(vari(y, r))) for n, t, g, d, r in (('clunk_3', 0, .46, .4, 1.1), ('clunk_1', .30, .30, .3, 1.3), ('porta_2', 1.35, .24, .8, 1.0))]; [P('passos_2', L_ + .35 + .26 * i, .24 * .84 ** i, a=[.35, 1.0, 1.65][i % 3], d=.24, fx=lambda y: tel(y)) for i in range(7)]; A('estatica_1', e(1) - .2, BAIXA - e(1), .012, ent=.05, sai=.1, fx=lambda y: tel(y))
[por(C.X, tel(bipe((425,), .22)), L_ + 2.3 + .44 * i, .03) for i in range(3)]; P('clunk_2', BAIXA + .9, .14, .1, d=.3, fx=af(1.3)); P('pano_3', BAIXA, .08, d=.6); P('arfa_1', PEGA + .2, .10, d=.9, fx=af(1.15)); P('respira_1', BAIXA + .3, .14, d=1.6, fx=af(1.12)); [por(C.X, grave(.22, 56, 36, 13), t, .10) for t in np.arange(.4, CORTE, .74)]
C.cama(.3, e(3) - .3, (33, 34), 38, .8); C.cama(e(3), FIM - e(3) - .1, (31, 38), 46, 1.0); [nota('cello', t, 2.6, n, 42) for t, n in ((e(1), 46), (e(2) - .2, 45), (e(3) + .2, 50), (e(3) + 2.8, 49), (e(3) + 5.2, 46))]; nota('violT', e(3) + 3.0, f(3) - e(3) - 1.0, 74, 40); [nota('piano', L_ + .6 + t, 4, n, 32) for t, n in ((0, 57), (2.2, 53))]; C.cresc(FIM - .05, 1.9, .16)
def fv(v): a, b = int((e(2) - .1) * SR), int((f(2) + .25) * SR); v[a:b] = tel(v[a:b] * 1.1) * 1.25; return v
C.fecha(sys.argv[3], GM=.7, GE=1.0, sala={'c8b_01': (SALA, .10), 'c8b_02': (SALA, 0), 'c8b_03': (SALA, .12)}, fv=fv)
