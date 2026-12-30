"""SEIS PLANETAS, PARTE 2 · A PEGADA: mesma banda da parte 1 (tools/som_espaco.py), outra trilha. uso: python tools/som_espaco2.py <falas> <vsco-2-ce> <saida.wav> <tv.wav> <pastas…>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); _L = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'som_espaco.py'), encoding='utf8').read().split('\n')
_i = next(i for i, l in enumerate(_L) if l.startswith('bloco(fita')); _g = [l for l in _L if l.startswith(('IRG', 'def gasta', 'def motor', 'def cabine', 'def espaco'))]
exec('\n'.join(_L[:_i] + _g).replace("Cena('esp'", "Cena('esp2'").replace("SO = M['SON']", "SO = M['S']"))
S2, S3, O_, L0, PE, TRI, T1, TV, FE, VI, PA, AP, LO, OF = (M[k] for k in 'S2 S3 O L PE TR TV1 TV FEED VIRA PAS APAGA LOGO OFF'.split()); TL = S3 + 1.0
# ── música ── some de vez quando ele acha a pegada
bloco(fita, .4, M['A'] - .3, 4, mel=.03, pad=.035); bloco(fita, M['A'], M['T'] - .4, 0, pad=.055, arp=.09, mel=.045); bloco(fita, M['T'], M['M'] - .4, 2, pad=.05, arp=.10, mel=.04)
por(fita, tapete((38, 45, 53, 57), SO - M['M'] + .3, .055), M['M']); [por(fita, rhodes(n, 2.4, .8), M['M'] + .8 + i * 1.7, .075) for i, n in enumerate((69, 72, 65, 64, 60, 57, 62, 57))]; por(fita, tapete((26, 38, 39), M['S'] - M['M3'] + .5, .07), M['M3'] - .3)
bloco(longe, SO - .2, TL - .3, 0, pad=.05, arp=.07, mel=.13); por(longe, tapete((72, 75, 78), O_ - TL + .5, .022), TL)
por(fita, tapete((29, 36, 43), L0 - O_ + 1.5, .06), O_); [por(fita, caixinha(n, 1), O_ + .6 + i * 2.3, .05) for i, n in enumerate((79, 75, 74, 68))]; por(fita, tapete((26, 33), PE - L0 + 2, .04), L0)
por(fita, tapete((25, 37, 38), AP - VI + .2, .05), VI - .3); [por(fita, caixinha(n + 12, 1), LO + .25 + i * .62, .06) for i, n in enumerate((76, 79, 72, 71, 72))]; por(fita, tapete((36, 55, 64), FIM - LO + .3, .05), LO)
C.M += (gasta(rev(fita, IRG, .55, 0), 4300, 1.0) + .82 * gasta(rev(longe, IRL, 1.15, 0), 2900, 2.2))[:C.N]; C.M[int(AP * SR):int((LO - .1) * SR)] = 0
A('chia_esp', 0, AP, .020, ent=2, sai=.03, fx=hp(900)); A('chia_esp', LO - .4, FIM - LO + .4, .020, ent=.2, sai=.8, fx=hp(900))
# ── nave e anel ──
cabine(0, M['A']); P('clunk_1', 1.75, .28, -.3, d=.3); P('bip_1', 2.0, .15, -.3, d=.4, fx=af(.9)); P('respira_1', .5, .15, 0, d=1.9, ent=.25, sai=.8, fx=af(.84, lp(1500)))
espaco(M['A'], M['A2']); espaco(M['A2'], M['T'], .7); espaco(O_, L0, .4); A('ventania_1', M['A2'], M['T'] - M['A2'], .22, ent=.4, sai=.8, fx=af(.6, lp(900))); t = M['A2'] + .4
while t < M['T'] - .6: P('metal_%d' % rng.integers(1, 3), t, float(rng.uniform(.02, .07)), float(rng.uniform(-.7, .7)), d=.3, ent=.002, sai=.2, fx=af(float(rng.uniform(1.2, 2.4)), hp(600))); t += float(rng.uniform(.18, .7))
for i in range(4): P('whoosh_2', M['A2'] + 1.0 + i * 1.75, .18, (-.8, .8)[i % 2], d=1.6, ent=.5, sai=.9, fx=af(.6, lp(1200)))
for k in ('A', 'T', 'M', 'S', 'O'): P('bip_1', M[k] + .82, .11, -.5, d=.25, fx=af(1.3)); P('teclado_1', M[k] + .95, .07, -.5, d=1.1, sai=.3)
resp = lambda a, b, g=.2: [P('respira_%d' % (1 + i % 3), float(q), g, 0, d=2.0, ent=.3, sai=.8, fx=af(.82, lp(1400))) for i, q in enumerate(np.arange(a, b, 2.9))]
def anda(a, b, g, r, k=1100, p=.60): [P('passos_%d' % (1 + i % 3), float(q), g, .08 * (-1) ** i, d=.45, ent=.004, sai=.25, fx=af(r, lp(k))) for i, q in enumerate(np.arange(a, b, p))]
# ── dois sóis ── vento morno, bandeira batendo
A('vento_1', M['T'], M['M'] - M['T'], .30, ent=.4, sai=.5, fx=lp(1400)); A('vesp_esp', M['T'], M['M'] - M['T'], .10, ent=1, sai=.6); anda(M['T'] + .4, M['T2'] - .1, .22, .76); resp(M['T'] + 1.0, M['M'] - 1.5, .16)
# ── o mar ──
A('bolha_esp', M['M'], SO - M['M'], .50, ent=.3, sai=.8, fx=af(.6, lp(1100))); A('praia_esp', M['M'], SO - M['M'], .8, ent=.3, sai=.8, fx=af(.35, lp(420))); motor(M['M'], SO - M['M'], .34, 1.3, 300); resp(M['M'] + .6, SO - 1, .20); P('metal_1', M['M2'] + .4, .20, -.3, d=1.4, fx=af(.35, lp(700)))
for q in (M['M'] + 2.2, M['M'] + 6.4, M['M2'] + 2.6): u = tm(1.6); por(X, rev(st(np.sin(2 * np.pi * 880 * u) * np.exp(-u * 4.5)), IRG, .9), q, .05)      # sonar
def baleia(t0, f0, f1, d, g): u = tm(d); h = f0 + (f1 - f0) * (.5 - .5 * np.cos(np.pi * u / d)) + 2.2 * np.sin(2 * np.pi * 3.7 * u); p_ = 2 * np.pi * np.cumsum(h) / SR; por(X, rev(st((np.sin(p_) + .5 * np.sin(2 * p_ + .4) + .3 * np.sin(3.01 * p_)) * np.sin(np.pi * u / d) ** 1.2), IRG, 1.1), t0, g)
baleia(M['M3'] - .5, 62, 118, 2.6, .26); baleia(M['M3'] + 1.7, 104, 47, 2.4, .26); por(X, grave(5, 44, 26, .6), M['M3'], .55); por(X, grave(3, 58, 26, 1.0), M['M4'] + .5, .55); P('metal_2', M['M3'] + 1.6, .30, .2, d=1.4, fx=af(.4, lp(900)))
# ── o sonho ── orelhão tocando sozinho
for n_, g, q in (('passaros_esp', .28, af(.78, lp(3400))), ('praia_esp', .7, af(.7, lp(2000)))): A(n_, SO, O_ - SO, g, ent=1.2, sai=1.0, fx=q)
A('sonho_esp', SO - 1.0, O_ - SO + 1.0, .36, ent=1.2, sai=1.2, a=6); anda(SO + .7, S3 + .1, .14, .9, 1500, .62)
def toque(d): u = tm(d); y = sum(a * np.sin(2 * np.pi * h * u + i) for i, (h, a) in enumerate(((1180, 1), (1487, .8), (2710, .35), (3390, .22)))); return st(y * (.35 + .65 * np.abs(np.sin(np.pi * 21 * u))) * np.minimum(1, np.minimum(u * 200, (d - u) * 14)))
t = SO + .8
while t < TL - .2: d = min(1.5, TL - t); por(X, rev(toque(d), IRL, .55), t, .030 + .022 * min(1, (t - SO) / 8)); t += 3.2
P('clunk_2', TL, .30, .3, d=.4, fx=af(1.3)); A('estatica_1', TL + .1, O_ - TL - .5, .10, ent=.1, sai=.1, fx=lambda y: filt(filt(y, 'high', 500, 2), 'low', 2800, 2))
y = rev(borda(filt(rng.normal(size=(int(3.0 * SR), 2)), 'high', 900) * (tm(3.0) / 3.0)[:, None] ** 2.2, .4, .15), SALAO, .7); por(X, y, O_ - 2.9, .06)
# ── o planeta sem sol ── gelo que range, vento de longe, ele respirando
por(X, grave(6, 46, 25, .5), O_ + .5, .45); A('etereo_esp', O_, PE - O_, .10, ent=1.5, sai=2, fx=af(.5, lp(900))); A('ventania_1', L0, AP - L0, .10, ent=1, sai=.03, fx=af(.5, lp(600))); A('hum_esp', L0, AP - L0, .10, ent=1, sai=.03, fx=af(.5, lp(300)))
anda(L0 + 1.9, PE + 1.0, .24, .95, 2600); anda(TRI + .3, T1 + 1.2, .24, .95, 2600); [P('vidro_1', float(q), .03, .2, d=.2, ent=.002, sai=.15, fx=af(.5, lp(2200))) for q in np.arange(L0 + 1.95, PE + .9, .6)]; resp(L0 + .6, FE + 2.5, .22)
for q in (L0 + 3.6, PE + 2.6, TRI + 3.1, FE + 2.2): P('metal_1', q, .10, float(rng.uniform(-.8, .8)), d=1.6, fx=af(.28, lp(800)))
por(X, grave(4, 60, 28, .8), PE + .5, .45)
# ── a TV ──
A('zumbido_1', TRI, AP - TRI, .035, ent=4, sai=.02); tvf = lambda y: filt(filt(y, 'high', 330, 2), 'low', 4600, 2); A('estatica_1', TRI + 1, TV - TRI - 1, .13, ent=3.5, sai=.05, fx=tvf); P('vhs_in_1', TV - 1.1, .30, 0, d=1.3, sai=.3)
tv, sr = sf.read(sys.argv[4]); tv = np.tanh(tvf(st(tv)) / rms(tv) * .46) / 1.6; por(X, rev(borda(tv, .05, .02), SALA, .22), TV, 1.0); A('estatica_1', FE - .05, .9, .18, ent=.01, sai=.1, fx=tvf); A('estatica_1', FE + .8, AP - FE - .8, .035, ent=.1, sai=.02, fx=tvf)
por(X, grave(4, 52, 26, .7), FE + .6, .5)
# coração acelerando e as pegadas chegando: uma pisada pra cada marca (o relógio é o mesmo da cena)
t = FE + 3.0
while t < AP: por(X, grave(.35, 62, 38, 14), t, .26); por(X, grave(.3, 56, 36, 16), t + .17, .17); t += max(.42, .95 - .045 * (t - FE - 3.0))
[P('respira_%d' % (1 + i % 3), VI + .5 + i * 1.25, .30, 0, d=1.2, ent=.1, sai=.5, fx=af(1.05, lp(1700))) for i in range(6)]
for i in range(13):
    q = PA + .5 + i * .37
    if q < AP: P('passos_%d' % (1 + i % 3), q, .07 + .028 * i, .15, d=.35, ent=.003, sai=.2, fx=af(1.12, lp(900 + 190 * i))); P('vidro_%d' % (1 + i % 3), q + .02, .010 + .005 * i, .15, d=.18, ent=.002, sai=.12, fx=af(.55, lp(2400)))
P('trava_2', AP, .5, 0, d=.3); P('respira_2', AP + .75, .34, .75, d=1.3, ent=.2, sai=.5, fx=af(.66, lp(1500)))      # o escuro: alguém respira do lado
P('clunk_3', LO - .45, .25, 0, d=.3); A('estatica_1', LO - .45, .8, .14, ent=.01, sai=.3, fx=tvf); por(X, grave(3, 70, 30, 1.2), LO, .35); P('trava_2', OF, .42, 0, d=.3); P('zap_1', OF + .02, .10, 0, d=.35, fx=tvf)
seco = ir(.45, 3400, 9); C.fecha(sys.argv[3], {f'esp2_{i:02d}': (seco, .05) for i in range(1, 15)}, GM=1.0, GE=.62, cortes=[(e(i) - .3, f(i) + .4, .6) for i in range(1, 15)])
