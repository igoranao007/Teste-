"""SEIS PLANETAS, PARTE 3 · LUZ VELHA: música CC0 do OpenGameArt acompanhando + sons de cada mundo. uso: python tools/som_espaco3.py <falas> <vsco-2-ce> <saida.wav> <tv.wav> <pasta das músicas> <pastas…>
Músicas: "Exploration Theme" (megaconde), "The Magnificent Cosmos" (Tsorthan Grove), "Steller Dreams" (MedicineStorm), todas CC0."""
import sys; from somcena import *
C = Cena('esp3', sys.argv[1], sys.argv[2], sys.argv[6:]); e, f, P, A, FIM, X = C.e, C.f, C.P, C.A, C.dur, C.X; M = C.J['M']; rng = np.random.default_rng(9)
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); hp = lambda q: (lambda y: filt(y, 'high', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r)))
V, Q, F, F2, F3, G, H, W, K, C1, C2, C3, P_, R, R2, R3, R4, IMP, O2, Z, ZT, LO, OF = (M[k] for k in 'V Q F F2 F3 G H H2 K C C2 C3 P R R2 R3 R4 IMP O2 Z ZTV LOGO OFF'.split())
def musica(n, t0, t1, a, alvo, ent, sai): x = ler(f'{sys.argv[5]}/{n}')[int(a * SR):][:int((t1 - t0) * SR)]; por(C.M, borda(x / rms(x) * alvo, ent, sai), t0)
musica('exploration_theme.ogg', .2, P_ + .6, 18, .115, 2.0, 2.2); musica('the_magnificent_cosmos_0.mp3', P_ - .4, IMP + .25, 57, .15, 2.2, .20); musica('steller_dreams.ogg', O2 - .8, FIM, 2, .115, 3.0, 2.2)
# ── noite do telescópio e a luz viajando ──
for a, b in ((0, V), (O2 - .5, Z)): A('vento_1', a, b - a, .16, ent=.8, sai=.6, fx=lp(900)); A('esp7_esp', a, b - a, .12, ent=1, sai=.8)
P('clunk_1', 1.0, .10, -.2, d=.3); P('servo_1', 1.3, .06, -.2, d=.8); P('riser_1', V, .16, 0, d=max(1.5, Q - V), ent=.5, sai=.6, fx=lp(2600)); P('whoosh_2', Q - 1.0, .22, 0, d=1.8, ent=.7, sai=.8, fx=af(.7, lp(1800)))
def motor(t0, d, g): n = tm(d); y = filt(rng.normal(size=(len(n), 2)), 'low', 400, 2); y = y / rms(y) * .12 + st(.10 * np.sin(2 * np.pi * 52 * n)); por(X, borda(y, min(1.2, d / 3), min(1.4, d / 3)), t0, g)
for a, b in ((Q, F), (G, H), (K, C1)): motor(a, b - a, .34); P('whoosh_2', a + .1, .16, .3, d=2.0, ent=.6, sai=1.2, fx=af(.55, lp(1300)))
for t in (Q, G, K, F + .0, H, C1, R + 2.8): P('bip_1', t + .6, .09, -.5, d=.25, fx=af(1.3)); P('teclado_1', t + .8, .05, -.5, d=1.0, sai=.3)
def anda(a, b, g, r, k, p=.60): [P('passos_%d' % (1 + i % 3), float(q), g, .08 * (-1) ** i, d=.45, ent=.004, sai=.25, fx=af(r, lp(k))) for i, q in enumerate(np.arange(a, b, p))]
# ── mata preta: inseto grave, rio, folha; bichos de casco ──
A('sonho_esp', F, G - F, .20, ent=.5, sai=.5, fx=af(.8)); A('praia_esp', F, G - F, .45, ent=.5, sai=.5, fx=af(.8, lp(1800))); A('vento_2', F, G - F, .12, ent=.5, sai=.5, fx=lp(1200)); anda(F + .3, F2 - .1, .16, .8, 1100)
def chama(t, f0, f1, d, g, pan=0): u = tm(d); h = f0 + (f1 - f0) * np.sin(np.pi * u / d) + 9 * np.sin(2 * np.pi * 7 * u); p_ = 2 * np.pi * np.cumsum(h) / SR; por(X, rev(st((np.sin(p_) + .4 * np.sin(2.01 * p_)) * np.sin(np.pi * u / d) ** .8), SALAO, .7), t, g, pan)
for t, a, b, d, p in ((F + 2.2, 520, 760, .35, -.6), (F + 2.7, 540, 800, .30, -.6), (F2 + 5.2, 480, 700, .4, .6), (F3 + 1.0, 330, 420, .30, .2), (F3 + 1.4, 350, 440, .22, .2), (F3 + 3.0, 300, 410, .34, -.2)): chama(t, a, b, d, .035, p)
[P('tique_%d' % (1 + i % 3), float(q), .05, float(rng.uniform(-.4, .4)), d=.12, ent=.002, sai=.08, fx=af(float(rng.uniform(.6, .9)))) for i, q in enumerate(np.arange(F3 + .2, G - .3, .11))]
# ── gelo e mar ── depois, por baixo dele
A('praia_esp', H, W - H, 1.1, ent=.5, sai=.3); A('ventania_1', H, W - H, .14, ent=.5, sai=.4, fx=lp(1400)); anda(H + .4, H + 6.2, .20, 1.0, 2600); [P('trinca_%d' % (1 + i % 3), t, .09, p, d=1.0, fx=af(.5, lp(1500))) for i, (t, p) in enumerate(((H + 2.4, .7), (H + 6.0, -.6)))]
A('bolha_esp', W, K - W, .50, ent=.2, sai=.5, fx=af(.6, lp(1300))); A('praia_esp', W, K - W, .8, ent=.2, sai=.5, fx=af(.35, lp(420))); por(X, grave(4, 50, 30, .6), W + .1, .35); chama(W + 1.2, 180, 260, 1.6, .06, -.3); chama(W + 3.4, 150, 230, 1.8, .06, .4)
# ── o vale ── passarinho, rio, vento, mugido dos bichos
A('passaros_esp', C1, C3 - C1, .42, ent=.5, sai=.5); A('praia_esp', C1, C3 - C1, .5, ent=.5, sai=.5, fx=af(1.1, hp(300))); A('vento_1', C1, C3 - C1, .12, ent=.5, sai=.5); anda(C1 + .3, C1 + 3.8, .14, .9, 1500)
for t, r, p in ((C1 + 5.0, .55, .4), (C2 + 1.2, .5, .3), (C2 + 3.2, .62, -.3)): P('rosnado_1', t, .10, p, d=1.8, ent=.2, sai=.8, fx=af(r, lp(900)))
[P('tombo_1', float(q), .05, .2, d=.4, fx=af(.6, lp(260))) for q in np.arange(C2, C3 - .3, .52)]
A('esp7_esp', C3, P_ - C3, .16, ent=.8, sai=.6); [P('liga_%d' % (1 + i % 3), C3 + q, .05, float(rng.uniform(-.6, .6)), d=.3, fx=af(1.4)) for i, q in enumerate((1.2, 1.7, 2.3, 2.8, 3.6, 4.4))]
# ── recuo até 66 milhões ──
P('riser_2', P_ + .8, .24, 0, ent=.8, sai=.5, fx=lp(3000)); [P('whoosh_1', P_ + q, .20, 0, d=1.4, ent=.3, sai=.8, fx=af(.6, lp(1800))) for q in (1.6, 2.6, 3.6, 4.8)]; [P('tique_1', P_ + q, .14, 0, d=.15) for q in (.3, 1.7, 2.6, 3.4, 5.1, 6.1)]; por(X, grave(4, 60, 28, .7), R - .1, .4); P('clunk_2', R + .02, .16, 0, d=.4)
# ── dinossauro ── passo que treme o chão, urro, inseto
A('sonho_esp', R, IMP - R, .20, ent=.5, sai=.02, a=8); A('passaros_esp', R, R4 - R, .16, ent=.5, sai=.8, fx=af(.5, lp(2400))); A('vento_1', R, IMP - R, .16, ent=.5, sai=.02, fx=lp(1300))
for q in np.arange(R + .6, R3, 1.18): por(X, grave(.9, 52, 26, 5), float(q), .24); P('tombo_2', float(q), .10, .3, d=.6, fx=af(.5, lp(400)))
P('leao_1', R + 1.0, .16, .5, d=2.6, ent=.3, sai=1.0, fx=af(.45, lp(1400))); P('leao_2', R2 + 1.6, .16, .3, d=2.0, ent=.15, sai=.9, fx=af(.55, lp(1600)))
for q in np.arange(R3 + .1, R3 + 5.2, .90): por(X, grave(1.0, 60, 27, 4.5), float(q), .40); P('tombo_1', float(q), .22, 0, d=.6, fx=af(.55, lp(600)))
P('dino_1', R3 + 2.2, .50, .1, ent=.02, sai=.8, fx=af(.72)); P('rosnado_2', R3 + .5, .20, -.2, d=1.6, ent=.2, sai=.6, fx=af(.6, lp(1500)))
# ── o meteoro ──
u = tm(4.8); y = filt(rng.normal(size=(len(u), 2)), "low", 520, 2); por(X, borda(y / rms(y) * (np.minimum(1, u / 3.6) ** 1.6)[:, None] * .5, .01, .5), IMP + .4, .55)
n = tm(IMP - R4 - .2); w = (n / n[-1]) ** 2; y = filt(rng.normal(size=(len(n), 2)), 'low', 900, 2); por(X, y / rms(y) * w[:, None] * .5, R4 + .2, .42); P('dino_2', R4 + 2.4, .16, .3, sai=.8, fx=af(.7, lp(2000)))
P('expl_g_1', IMP + .02, .85, 0, sai=1.5, fx=af(.7)); P('expl_g_2', IMP + .1, .55, 0, sai=1.5, fx=af(.5, lp(1500))); por(X, grave(5, 70, 20, .7), IMP, 1.0); u = tm(4.6); por(X, st(np.sin(2 * np.pi * 3100 * u) * np.minimum(1, u * 3) * np.clip((4.6 - u) / 2.5, 0, 1)), IMP + .3, .012)
# ── a plateia ──
A('sonho_esp', Z, FIM - Z, .22, ent=1, sai=1.0, fx=af(.8)); A('zumbido_1', Z, OF - Z, .025, ent=.5, sai=.05)
for i, t in enumerate(np.arange(Z + 1.0, FIM - 1, 1.35)): chama(float(t), 420 + 40 * (i * 3 % 5), 640 + 60 * (i * 2 % 4), .26, .022, (-.5, .4, -.2, .6)[i % 4])
tvf = lambda y: filt(filt(y, 'high', 330, 2), 'low', 4600, 2); tv, sr = sf.read(sys.argv[4]); tv = vari(st(tv), sr / SR); tv = np.tanh(tvf(tv) / rms(tv) * .40) / 1.6; T0 = LO - 8; por(X, rev(borda(np.concatenate([tv, tv]), .3, .02)[int(max(0, 8 - (T0 - Z)) * SR):][:int((LO - Z) * SR)], SALA, .22) * .55, Z, 1.0)
A('estatica_1', LO, .5, .12, ent=.01, sai=.2, fx=tvf); P('clunk_3', LO, .20, 0, d=.3); por(X, grave(3, 70, 30, 1.2), LO, .30); P('trava_2', OF, .40, 0, d=.3); P('zap_1', OF + .02, .10, 0, d=.35, fx=tvf); chama(OF + .7, 520, 820, .30, .05, .2)
seco = ir(.45, 3400, 9); C.fecha(sys.argv[3], {f'esp3_{i:02d}': (seco, .05) for i in range(1, 15)}, GM=.8, GE=.60, cortes=[(e(i) - .3, f(i) + .4, .62) for i in range(1, 15)])
