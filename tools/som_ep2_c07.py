"""EP2 cena 7 (O helicóptero): som inteiro. uso: python tools/som_ep2_c07.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 208)"""
import sys; from somcena import *
C = Cena('c07', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota; FIM = C.dur
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.4, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k)); ls = np.linspace
ABRE = 2.6; REP = e(1) - 1.5; MAPA = e(1) + .75; VOLTA = e(1) + 4.5; MALA = e(1) + 8.1; CRA = e(1) + 10.6; Z = f(1) + 1.5
# ── mata, chuva, fogo; a sirene bem baixa, longe
A('chuvaforte_1', 0, FIM, .26, ent=.5, sai=.5, fx=lp(5200)); A('chuva_1', ABRE, FIM - ABRE, .14, ent=1, sai=.6); A('ventania_1', ABRE, FIM - ABRE - 1, .06, ent=1.5, sai=1, fx=lp(1500)); A('sirenebr_1', .0, 9.5, .055, -.5, ent=.4, sai=3, fx=lp(1500)); A('sirenebr_2', 9.0, FIM - 9.5, .045, .5, ent=3, sai=2, fx=lp(1300)); A('fogo_1', ABRE + .2, Z - ABRE, .14, ent=.8, sai=1.2)
P('chuvaforte_2', ABRE + .8, .30, a=0, d=6, ent=.3, sai=2.5); por(C.X, grave(2.6, 60, 26, 1.6), ABRE + 1.0, .28)
A('vibra_1', 0, 2.4, .05, ent=.2, sai=.4)
for t in np.arange(.2, Z + 3, .9): por(C.X, grave(.06, 900, 700, 60), t, .008)
# ── gente trabalhando: passos na lama, rádio da polícia, metal quente estalando
for i, t in enumerate(np.arange(ABRE + .6, Z, 1.35)): P('passos_%d' % (1 + i % 3), t, .06, (-1) ** i * .5, a=.35, d=.4, fx=lp(1300))
radio = lambda y: np.tanh(filt(filt(y, 'high', 480, 2), 'low', 2700, 2) * 2.2) * .5   # o rádio da polícia, com voz daqui
for n, t, pn in ((1, 3.0, .45), (2, MALA + 1.9, .5), (3, CRA + 3.1, -.4)): P('estatica_1', t - .25, .05, pn, d=.3, sai=.08, fx=lp(2600)); P('radiobr_%d' % n, t, .075, pn, sai=.1, fx=radio); [P('metal_%d' % (1 + i % 3), t, .05, -.4, d=.5, fx=af(1.3, eco(.4))) for i, t in enumerate((ABRE + 3.1, MALA + 1.1, CRA + 1.0))]
# ── o helicóptero da busca: chega, passa por cima com o farol, volta no plano da maleta
A('heli_2', .6, 8.6, .15, -.5, ent=3.2, sai=3.6, fx=lp(2400)); A('heli_3', 6.8, MALA - 6.8, .045, .5, ent=2, sai=1.2, fx=lp(700)); A('heli_2', MALA - .4, FIM - MALA + .2, .15, .3, ent=.9, sai=3, fx=lp(2000))
# ── o plantão: mapa entra e sai; a rota vai bipando até o ponto da queda
P('whoosh_1', MAPA - .2, .22, d=.6, ent=.1, sai=.2); [P('tique_1', MAPA + .5 + .22 * i, .08, d=.10) for i in range(10)]; P('bip_1', MAPA + 2.8, .16, d=.4); por(C.X, grave(1.2, 90, 40, 3), MAPA + 2.8, .34); P('whoosh_2', VOLTA - .2, .20, d=.6, ent=.1, sai=.2)
P('gota_1', MALA + .5, .22, d=.8); P('gota_2', MALA + 1.5, .20, d=.8); P('gota_3', CRA + .6, .2, d=.8); P('clunk_2', MALA + .1, .12, d=.4)
# ── a luz da sirene vira a luminária balançando
P('chave_1', Z + .7, .10, a=.3, d=2.6, ent=.3, sai=1, fx=af(.8)); P('zumbido_1', Z, .08, d=FIM - Z, ent=1, sai=.2)
C.cama(.2, REP - .2, (33, 40), 46, .9); nota('trompa', ABRE + .2, 3.4, 45, 42); nota('violT', ABRE, REP - ABRE + 1, 69, 40); C.cama(REP, MALA - REP, (33, 40), 34, .6); C.cama(MALA - .4, FIM - MALA, (31, 38), 48, 1.0); [nota('cello', MALA + t, 2.6, n, 48) for t, n in [(0, 50), (2.4, 46), (4.8, 43), (7.2, 42)]]; [nota('piano', CRA + t, 4, n, 36) for t, n in [(.1, 74), (1.6, 70), (3.4, 67), (5.4, 62)]]
C.fecha(sys.argv[3], sala={'c07_01': (SALA, .04)}, fv=lambda v: filt(filt(v, 'high', 210, 1), 'low', 5200, 1))
