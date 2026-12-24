"""EP2 cena 6 v2 (Gaul vai embora, chuva pesada): som inteiro. uso: python tools/som_ep2_c06v2.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos da página 219)"""
import sys; from somcena import *
C = Cena('c06', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota
CHEGA = 3.7; SOBE = f(11) + .5; SENTA = SOBE + 2.1; FECHA = f(12) + .35; VOA = FECHA + 1.15; FIM = C.dur
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); eco = lambda k=.3, i=SALA, q=None: (lambda y: rev(filt(y, 'low', q) if q else y, i, k))
# ── o helicóptero o tempo todo: chega forte, recua debaixo da conversa, engole tudo quando decola
A('heli_1', 0, 3.4, .30, ent=.4, sai=1.2); A('heli_1', 1.8, SOBE - 1.4, .075, a=2, ent=1.2, sai=1.0, fx=lp(2600)); A('heli_1', SOBE - .4, VOA - SOBE + .8, .18, a=1, ent=1.0, sai=.8, fx=lp(3800))
A('heli_1', VOA - .3, 5.2, .44, a=3, ent=.8, sai=2.4, fx=lambda y: vari(y, np.linspace(1.0, 1.14, 12))); P('helipasa_1', VOA + 2.6, .40, .2, d=min(9, FIM - VOA - 2.4), ent=1.2, sai=2.0)
A('ventania_1', 0, FIM - .2, .05, ent=.4, sai=1.0, fx=lp(3200)); P('ventania_2', VOA + .1, .30, d=5.5, ent=.5, sai=2.0)
P('heli_2', VOA - 1.2, .50, a=22, d=min(11, FIM - VOA + 1), ent=1.4, sai=2.2)
# ── chuva pesada: no concreto, na lataria (só com a câmera dentro da cabine) e os trovões entre as falas
A('chuvaforte_1', 0, FIM - .1, .15, ent=.3, sai=1.2, fx=lp(6500)); A('chuva_1', 0, FIM - .1, .12, ent=.3, sai=1.2); A('chuvaforte_2', SENTA, FECHA - SENTA + .8, .16, ent=.4, sai=.5, fx=lp(1500))
for q, g, r in ((.5, .60, .9), (f(6) + .5, .42, .8), (f(11) + .4, .50, .95), (VOA + 3.4, .55, .85)): P('trovao_1', q, g, .2, d=3.6 if q < 1 else 5, sai=2.2, fx=af(r))
# ── a rotação da pá: batida grave que acompanha
for i, t in enumerate(np.arange(VOA, min(VOA + 5, FIM - 1), .172)): por(C.X, grave(.16, 70, 45, 9), t, .10 * np.exp(-max(0, t - VOA - 1.5) * .7))
# ── gente: o Gaul andando com pressa, o Igor correndo atrás
for i, t in enumerate(np.arange(.25, CHEGA, .50)): P('passos_1', t, .24, .25, a=[.35, 1.0, 1.65, 2.3][i % 4], d=.45, fx=af(.95))
for i, t in enumerate(np.arange(1.7, e(1) + .5, .33)): P('passos_1', t, .20 + .02 * i, -.3 + .03 * i, a=[1.0, 2.3, .35, 1.65][i % 4], d=.32, fx=af(1.12))
P('arfa_1', e(1) - .9, .20, d=.8); P('pano_1', e(1) + .6, .2, d=.7); P('pano_3', e(3) + .3, .26, d=.8); P('clunk_2', e(3) + .7, .16, fx=af(1.2)); P('pano_2', e(7) - .2, .22); P('clunk_1', e(7) + .5, .14, d=.4)
P('pano_1', e(9) + .3, .26, d=.8); P('peito_1', e(9) + .65, .18, d=.4); P('respira_3', f(10) + .05, .16, d=.8)
# ── sobe, senta, fecha a porta
P('passos_1', SOBE + .5, .24, a=.35, d=.45); P('metal_2', SOBE + .85, .20, d=.5, fx=af(.9)); P('metal_1', SOBE + 1.35, .22, d=.5, fx=af(.8)); P('pano_3', SENTA + .2, .24, d=.8); P('clunk_1', SENTA + .7, .20, d=.4)
P('vandoor_2', FECHA, .62, d=1.6, sai=.4); P('clunk_3', FECHA + .82, .55, fx=af(.75, eco(.3)))
# ── o fim: a luz vermelha pulsa e já é a sirene da cena 7 (baixa)
A('sirene_1', FIM - 2.0, 2.3, .06, ent=1.6, sai=.1, fx=lp(1800)); [P('bip_1', FIM - 2.2 + .77 * i, .06, d=.16, sai=.05, fx=af(.6)) for i in range(3)]
# ── música: despedida. piano espaçado, cello, cresce na decolagem
C.cama(e(4), f(4) - e(4), (38, 41), 34, .6); nota('violT', e(6) + 1.6, f(6) - e(6) + .8, 74, 36)
[nota('piano', e(7) + t, 4, n, v) for t, n, v in [(.2, 62, 38), (1.8, 65, 38), (3.4, 69, 42), (5.2, 67, 38), (7.0, 65, 36)]]; C.cama(e(7), f(7) - e(7) + 1, (38, 45), 34, .7)
[nota('cello', e(9) + t, l, n, v) for t, l, n, v in [(0, 2.4, 50, 42), (2.4, 2.0, 53, 42), (4.4, 2.6, 57, 46), (7.0, 2.4, 55, 42)]]
[nota('piano', e(12) + t, 4, n, v) for t, n, v in [(0, 69, 38), (2.2, 65, 36), (4.4, 62, 38), (6.4, 60, 36)]]; C.cama(e(12), VOA - e(12), (34, 41), 38, .8)
q = VOA + .2; [nota('cello', q + t, l, n, v) for t, l, n, v in [(0, 1.6, 57, 72), (1.6, 1.6, 60, 74), (3.2, FIM - q - 3.6, 62, 78)]]; [nota('violT', q + t, l, n, v) for t, l, n, v in [(0, 3.2, 69, 62), (3.2, FIM - q - 3.6, 74, 68)]]; C.cama(q, FIM - q - .4, (38, 45), 62, 1.1); C.cresc(VOA + .3, 2, .30)
C.fecha(sys.argv[3], GE=2.3)
