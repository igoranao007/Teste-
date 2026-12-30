"""SEIS PLANETAS (vídeo do astronauta): trilha dreamcore original + sons CC0. uso: python tools/som_espaco.py <falas> <vsco-2-ce> <saida.wav> <tv.wav> <pastas…>
Música: piano elétrico, caixinha de música e tapete, tudo passando por uma fita gasta (tom que balança, agudo abafado, chiado) e ouvido de longe, como de outro cômodo."""
import sys; from somcena import *
C = Cena('esp', sys.argv[1], sys.argv[2], sys.argv[5:]); e, f, P, A, FIM, X = C.e, C.f, C.P, C.A, C.dur, C.X; M = C.J['M']; SO = M['SON']; rng = np.random.default_rng(7)
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); hp = lambda q: (lambda y: filt(y, 'high', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r))); hz = lambda n: 440 * 2 ** ((n - 69) / 12)
# ── instrumentos ──
def rhodes(n, d, v): t = tm(d + 1.6); w = 2 * np.pi * hz(n) * t; y = np.sin(w + 1.1 * v * np.exp(-t * 2.2) * np.sin(w) + .25 * np.exp(-t * 9) * np.sin(14 * w)); y *= np.exp(-t * .85) * np.minimum(1, t * 260) * np.clip((d + 1.6 - t) / 1.2, 0, 1); p = .5 + .32 * np.sin(2 * np.pi * 3.1 * t); return np.stack([y * (1.2 - p), y * (.4 + p)], 1) * v
def caixinha(n, v): t = tm(3.2); h = hz(n); y = sum(a * np.sin(2 * np.pi * h * m * t + i) * np.exp(-t * k) for i, (m, a, k) in enumerate(((1, 1, 1.7), (2.98, .32, 4.2), (5.9, .14, 9), (8.1, .06, 16)))); return st(y * np.minimum(1, t * 900) * v)
def tapete(ns, d, v):
    t = tm(d); y = np.zeros((len(t), 2))
    for n in ns:
        for k, dt in enumerate((-.07, .0, .08)): ph = np.cumsum(hz(n + dt) * (1 + .0016 * np.sin(2 * np.pi * (.21 + .06 * k) * t + n))) / SR; s_ = 2 * ((ph + k * .37) % 1) - 1; y[:, k % 2] += s_; y[:, 1 - k % 2] += s_ * .45
    y = filt(y, 'low', 720, 2); return y / rms(y) * v * (np.minimum(1, np.minimum(t / 2.2, (d - t) / 2.6)))[:, None]
fita = np.zeros((C.N + 2 * SR, 2)); longe = np.zeros_like(fita)      # duas pistas: a música normal e a do sonho (mais longe e mais molhada)
BT = 60 / 58; Q = 4 * BT
AC = [(41, 60, 64, 67, 69), (40, 59, 62, 67, 71), (38, 60, 65, 69, 76), (36, 59, 64, 67, 74), (41, 60, 64, 69, 72), (41, 56, 60, 63, 68), (36, 59, 62, 64, 67), (45, 58, 62, 64, 67)]
MEL = [(76, 79, 72, None), (74, None, 71, 67), (76, 74, 72, 69), (71, None, 74, None), (76, 81, 79, 76), (75, None, 72, 68), (67, 71, 74, None), (74, 73, 69, None)]
def bloco(m, t0, t1, i0=0, pad=.040, arp=.10, mel=.0, baixo=.07, passo=1):      # toca a progressão entre t0 e t1
    k = 0
    while t0 + k * Q < t1 - 1.0:
        a, t = AC[(i0 + k) % 8], t0 + k * Q; d = min(Q + 1.4, t1 - t + 1.2); por(m, tapete(a[1:4], d, pad), t)
        if baixo: u = tm(min(Q, d)); por(m, np.sin(2 * np.pi * hz(a[0]) * u) * np.minimum(1, np.minimum(u * 9, (min(Q, d) - u) * 2)), t, baixo)
        if arp:
            for j, n in enumerate((a[1], a[2], a[3], a[4], a[3], a[2], a[4], a[3])[::passo]):
                q = t + j * passo * BT / 2 + rng.uniform(-.018, .018)
                if q < t1: por(m, rhodes(n, BT * .9, .75 + .25 * (j == 0)), q, arp)
        if mel:
            for j, n in enumerate(MEL[(i0 + k) % 8]):
                if n and t + j * BT < t1: por(m, caixinha(n + 12, 1), t + j * BT + rng.uniform(-.02, .02), mel, .25 * (-1) ** j)
        k += 1
bloco(fita, .4, M['C'] - .3, 0, mel=.035); bloco(fita, M['C'], M['D'] - .6, 2, pad=.05, arp=.07, mel=.0)
por(fita, tapete((29, 36, 44), M['E'] - M['D'], .055), M['D']); por(fita, caixinha(80, 1), e(4) - 1.3, .05); por(fita, caixinha(75, 1), f(4) + .5, .05)
bloco(fita, M['E'], M['G'] - .5, 4, pad=.045, arp=.085, passo=2); por(fita, tapete((38, 45, 53, 57), SO - M['G'] - .2, .05), M['G']); [por(fita, rhodes(n, 2, .8), M['G'] + 1.0 + i * 2.1, .07) for i, n in enumerate((69, 65, 64, 57, 62))]
bloco(longe, SO - .2, M['H'] - .5, 0, pad=.05, arp=.07, mel=.13); bloco(fita, M['H'] + .2, M['J'] - .3, 0, pad=.05, arp=.09, mel=.05); bloco(fita, M['J'], M['TV'] - .5, 4, pad=.035, arp=.055, baixo=.04)
por(fita, tapete((41, 53, 60), 5.6, .035), M['FTV'] + .3); [por(fita, caixinha(n + 12, 1), M['LOGO'] + .25 + i * .62, .06) for i, n in enumerate((76, 79, 72, 71, 72))]; por(fita, tapete((36, 55, 64), FIM - M['LOGO'] + .3, .05), M['LOGO'])
IRG = ir(5.5, 3600, 11); IRL = ir(7.5, 2100, 12)
def gasta(m, corte, mola): t = np.arange(len(m)) / SR; w = np.cumsum(rng.normal(size=len(t) // 2205 + 2)); w = np.interp(t, np.arange(len(w)) * .05, w - np.convolve(w, np.ones(41) / 41, 'same')); d = mola * (.0019 * np.sin(2 * np.pi * .43 * t) + .00020 * np.sin(2 * np.pi * 6.1 * t) + .00030 * np.clip(w, -4, 4)); i = np.clip(t - d - .012, 0, t[-1]) * SR; m = np.stack([np.interp(i, np.arange(len(m)), m[:, c]) for c in (0, 1)], 1); return np.tanh(filt(filt(m, 'low', corte, 2), 'high', 55) * 1.6) / 1.6
C.M += (gasta(rev(fita, IRG, .55, 0), 4300, 1.0) + .82 * gasta(rev(longe, IRL, 1.15, 0), 2900, 2.0))[:C.N]
# chiado de fita por baixo de tudo, com estalinhos
A('chia_esp', 0, FIM, .020, ent=2, sai=1.5, fx=hp(900)); [por(X, filt(rng.normal(size=int(.004 * SR)), 'high', 1500), float(q), .06, float(rng.uniform(-.5, .5))) for q in rng.uniform(1, FIM, 46)]
# ── lugares ──
def motor(t0, d, g, r=1.0, corte=420): n = tm(d); y = filt(rng.normal(size=(len(n), 2)), 'low', corte * r, 2); y = y / rms(y) * .12 + st(.10 * np.sin(2 * np.pi * 52 * r * n) + .05 * np.sin(2 * np.pi * 78.3 * r * n)); por(X, borda(y, min(1.2, d / 3), min(1.4, d / 3)), t0, g)
A('sonho2_esp', 0, M['C'], .10, ent=2, sai=1.5); P('jato_1', .9, .34, .5, d=5.0, ent=1.6, sai=2.6, fx=af(.62, lp(1500))); por(X, grave(4, 60, 28, .9), 2.0, .28); motor(.6, M['B'] - .9, .5)
def cabine(a, b): A('sala_esp', a, b - a, .42, ent=.4, sai=.5, fx=hp(45)); A('hum_esp', a, b - a, .22, ent=.4, sai=.5, fx=hp(50)); A('comp_esp', a, b - a, .11, ent=.4, sai=.5, a=3, fx=hp(200)); motor(a, b - a, .30)
cabine(M['B'], M['C']); P('clunk_1', M['B'] + 1.75, .30, -.3, d=.3); P('bip_1', M['B'] + 2.05, .16, -.3, d=.4, fx=af(.9)); P('servo_1', M['B'] + 2.9, .10, .2, d=.8); [P('respira_%d' % (1 + i % 3), t, .15, 0, d=1.9, ent=.25, sai=.8, fx=af(.84, lp(1500))) for i, t in enumerate((M['B'] + .4, M['B'] + 5.6))]
def espaco(a, b, g=.5, nota=None): motor(a, b - a, .42 * g * 2); A('sonho_esp', a, b - a, .22, a=(a * 3.7) % 30, ent=.8, sai=.8)
for a, b in ((M['C'], M['D']), (M['D'], M['E']), (M['E'], M['F']), (M['F'], M['G']), (M['H'], M['I'])): espaco(a, b)
for k in 'CDEFGH': P('whoosh_2', M[k] + .1, .20, .3, d=2.0, ent=.6, sai=1.2, fx=af(.55, lp(1300))); P('bip_1', M[k] + .82, .11, -.5, d=.25, fx=af(1.3)); P('teclado_1', M[k] + .95, .07, -.5, d=1.1, sai=.3)
P('bip_1', SO + .82, .10, -.5, d=.25, fx=af(.6))
# HD 189733 b: vento e vidro batendo no casco
g1, g2 = e(3) + .36 * (f(3) - e(3)), M['D']; A('ventania_1', g1, g2 - g1, .62, ent=.25, sai=.8, fx=af(1.05)); A('vesp_esp', g1, g2 - g1, .5, ent=.2, sai=.8); t = g1 + .1
while t < g2 - .5: P('vidro_%d' % rng.integers(1, 4), t, float(rng.uniform(.03, .10)), float(rng.uniform(-.7, .7)), a=float(rng.uniform(.05, .5)), d=.35, ent=.002, sai=.25, fx=af(float(rng.uniform(1.3, 2.2)), hp(1800))); t += float(rng.uniform(.05, .22))
for t in (g1 + 1.1, g1 + 3.4, f(3) + .2): P('metal_%d' % (1 + int(t) % 2), t, .22, .2, d=1.0, fx=af(.55, lp(1200)))
# TrES-2 b: vazio pesado
A('etereo_esp', M['D'] + 1, M['E'] - M['D'] - 1.5, .10, ent=2.5, sai=2, fx=af(.5, lp(900))); por(X, grave(6, 48, 26, .5), M['D'] + 1.0, .5)
# 55 Cancri e: fogo, lava borbulhando, passo na pedra
L_ = (M['E'] + e(5) + 1.2) / 2 + 1.4; d = M['F'] - L_; A('fogo_1', L_, d, .30, ent=.15, sai=.7, fx=af(.7, lp(2200))); A('bolha_esp', L_, d, .60, ent=.2, sai=.7, fx=af(.42, lp(700))); A('vento_1', L_, d, .20, ent=.3, sai=.7, fx=lp(700)); por(X, grave(5, 42, 24, .5), L_, .42)
for i, q in enumerate(np.arange(L_ + .75, L_ + 3.1, .60)): P('passos_%d' % (1 + i % 3), float(q), .26, 0, d=.45, ent=.004, sai=.25, fx=af(.72, lp(1100)))
[P('respira_%d' % (1 + i % 3), t, .24, 0, d=2.0, ent=.3, sai=.8, fx=af(.82, lp(1400))) for i, t in enumerate((L_ + .3, L_ + 3.3, L_ + 5.6))]
# WASP-76 b: chuva de ferro no casco
g1, g2 = e(6) + .52 * (f(6) - e(6)), M['G']; A('chuvaforte_1', g1, g2 - g1, .18, ent=.2, sai=.8, fx=af(.75, lp(3200))); A('lataria_1', g1, g2 - g1, .14, ent=.3, sai=.8, fx=af(.8)); t = g1 + .1
while t < g2 - .5: P('metal_%d' % rng.integers(1, 3), t, float(rng.uniform(.03, .11)), float(rng.uniform(-.7, .7)), d=.3, ent=.002, sai=.2, fx=af(float(rng.uniform(1.4, 2.6)), hp(700))); t += float(rng.uniform(.04, .16))
# pulsar: gira 161 vezes por segundo de verdade, por isso o som dele é uma nota grave; e a batida do feixe passando na tela
n = tm(SO - M['G'] - .2); zz = ((161 * n) % 1 < .12).astype(float) - .12; fx_ = np.maximum(0, np.cos(2.6 * (n + M['G']) * 1.0)) ** 10; y = st(filt(zz, 'low', 1900, 2) * (.05 + .55 * fx_) + filt(rng.normal(size=len(n)), 'low', 2600, 2) * .10 * fx_); por(X, rev(borda(y, 1.0, 1.0), SALAO, .5, 0), M['G'], .24); A('esp7_esp', M['G'], SO - M['G'], .16, ent=1, sai=1.5)
# ── o sonho ── passarinho longe, água de piscina, zumbido de lâmpada, música de outro cômodo; quando o olho abre, tudo some
D1, D2, D3 = SO + 9.3, SO + 11.9, M['H']; mudo = lambda a, b, g: A
for n_, g, q in (('passaros_esp', .34, af(.82, lp(3800))), ('praia_esp', .9, af(.8)), ('bolha_esp', .16, af(.8, lp(1500)))): A(n_, SO, D1 - SO + .5, g, ent=1.2, sai=.8, fx=q); A(n_, D2, D3 - D2, g * .7, a=1.5, ent=1.2, sai=1.2, fx=q)
A('zumbido_1', SO + .5, D3 - SO - .5, .045, ent=1.5, sai=1.2); A('sonho_esp', SO - 1.0, D3 - SO + 1.0, .38, ent=1.2, sai=1.4, a=6)
pq = lambda t: P('passos_%d' % (1 + int(t * 7) % 3), t, .15, 0, d=.4, ent=.004, sai=.25, fx=af(.9, lp(1500)))
for q in np.arange(SO + .7, SO + 8.8, .62): pq(float(q))
for q in np.arange(SO + 12.9, SO + 16.6, .62): pq(float(q))
por(X, rev(filt(st(vari(st(rng.normal(size=int(.30 * SR))), 1)), 'low', 500) * np.hanning(int(.30 * SR))[:len(vari(st(np.zeros(int(.30 * SR))), 1)), None], SALAO, .8), SO + 9.75, .5); por(X, grave(3.5, 55, 27, .9), SO + 9.75, .42); u = tm(2.4); por(X, rev(st(np.sin(2 * np.pi * (311 * u + 6 * np.sin(2 * np.pi * 4.3 * u) / 4.3)) * np.hanning(len(u))), IRL, 1.4), SO + 9.8, .05)
A('estatica_1', SO + 5.0, 4.5, .035, ent=1.5, sai=.2, fx=hp(600)); P('trava_1', SO + 12.75, .24, 0, d=.35, fx=af(.85)); P('porta_1', SO + 12.9, .26, 0, d=1.6, ent=.05, sai=.7, fx=af(.8)); y = rev(borda(filt(rng.normal(size=(int(4.2 * SR), 2)), 'high', 900) * (tm(4.2) / 4.2)[:, None] ** 2.2, .5, .25), SALAO, .7); por(X, y, M['H'] - 4.0, .075); por(M_ := C.M, sum(tapete((n,), 6.0, .02) for n in (72, 76, 79, 83)), M['H'] - 4.2, 1.0)
# TRAPPIST-1 e: vento manso, passo, comporta
A('vento_1', M['I'], M['J'] - M['I'], .30, ent=.6, sai=.8, fx=lp(1300)); A('vesp_esp', M['I'], M['J'] - M['I'], .12, ent=1, sai=1); a, b = e(9) + .40 * (f(9) - e(9)), e(9) + .78 * (f(9) - e(9))
for i, q in enumerate(np.arange(M['I'] + .6, f(9) + 1.9, .60)): P('passos_%d' % (1 + i % 3), float(q), .22 if a < q < b else .08, 0, d=.45, ent=.004, sai=.25, fx=af(.74, lp(1200)))
[P('respira_%d' % (1 + i % 3), t, .18, 0, d=2.0, ent=.3, sai=.8, fx=af(.82, lp(1400))) for i, t in enumerate((a + .2, a + 2.6))]; P('servo_1', M['J'] - 1.3, .22, 0, d=1.0, fx=af(.7)); P('clunk_2', M['J'] - .35, .34, 0, d=.5, fx=af(.7))
# ── a casa ── máquinas, relógio, TV
A('sala_esp', M['J'], M['OFF'] - M['J'] + .8, .30, ent=.5, sai=.8, fx=hp(45)); A('zumbido_1', M['J'], M['OFF'] - M['J'], .035, ent=.5, sai=.1); tvf = lambda y: filt(filt(y, 'high', 330, 2), 'low', 4600, 2)
A('estatica_1', M['J'], M['TV'] - M['J'] + .2, .13, ent=.4, sai=.05, fx=tvf); P('vhs_in_1', M['TV'] - 1.1, .30, 0, d=1.3, sai=.3)
tv, sr = sf.read(sys.argv[4]); tv = vari(st(tv), sr / SR) if sr != SR else st(tv); tv = np.tanh(tvf(tv) / rms(tv) * .46) / 1.6; por(X, rev(borda(tv, .05, .02), SALA, .22), M['TV'], 1.0)
A('estatica_1', M['FTV'], M['LOGO'] - M['FTV'], .16, ent=.01, sai=.05, fx=tvf); P('impacto_1', M['FTV'], .20, 0, d=.8, fx=tvf)
P('sonico_1', M['VERDE'] + .1, .34, .6, d=2.6, ent=.7, sai=1.4, fx=af(.8, lp(1500))); P('jato_1', M['VERDE'] - .1, .20, .7, d=2.4, ent=.8, sai=1.2, fx=lp(1100)); [P('vidro_1', M['VERDE'] + q, .025, .5, d=.25, fx=af(.6, lp(1400))) for q in (.9, 1.05, 1.2)]
P('clunk_3', M['LOGO'], .22, 0, d=.3); por(X, grave(3, 70, 30, 1.2), M['LOGO'], .35); P('trava_2', M['OFF'], .42, 0, d=.3); P('zap_1', M['OFF'] + .02, .10, 0, d=.35, fx=tvf)
seco = ir(.45, 3400, 9); C.fecha(sys.argv[3], {f'esp_{i:02d}': (seco, .05) for i in range(1, 13)}, GM=1.0, GE=.62, cortes=[(e(12) - .3, f(12) + .4, .5), (e(6) - .3, f(6) + .4, .6)])
