"""THE GREEN PATH · FINAL DESCARTADO (incursão): balada lenta ORIGINAL em 12/8 (piano, cordas, trompa, tímpano com VSCO 2 CE, CC0) + sons. A música para no meio da frase quando tudo fica branco.
uso: python tools/som_incursao.py <falas> <vsco-2-ce> <saida.wav> <pastas…>"""
import sys; from somcena import *
C = Cena('inc', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, FIM, X = C.e, C.f, C.P, C.A, C.dur, C.X; M = C.J['M']; rng = np.random.default_rng(4)
lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r)))
TV, ST, S2, S3, S4, T1, V1, T3, V2, T4, V3, T5, T6, C1, C2, N1, N2, N3, N4, C3, B1, B2, B3, B4, E1, EE, WH, F1, GV, OFF = (M[k] for k in 'TV ST S2 S3 S4 T1 V1 T3 V2 T4 V3 T5 T6 C1 C2 N1 N2 N3 N4 C3 B1 B2 B3 B4 E1 E2 WH F1 GV OFF'.split())
# ── a balada ── ré maior, sobe um tom na última volta; 33 compassos exatos do aparelho ligado até o branco
T0 = TV + 1.6; BAR = (WH - T0) / 33; o = BAR / 12; n = C.nota
ACO = dict(D=(38, 62, 66, 69), Bm=(35, 59, 62, 66), G=(43, 59, 62, 67), A=(33, 61, 64, 69), Fm=(42, 61, 66, 69), Em=(40, 59, 64, 67), A7=(45, 61, 64, 67), Gm=(43, 58, 62, 67))
A_ = ['D', 'Bm', 'G', 'A', 'Fm', 'G', 'Em', 'A7']; MA = [[(0, 4, 69), (4, 2, 71), (6, 6, 74)], [(0, 4, 73), (4, 2, 71), (6, 6, 66)], [(0, 4, 67), (4, 2, 69), (6, 4, 71), (10, 2, 74)], [(0, 9, 69)], [(0, 4, 69), (4, 2, 73), (6, 6, 76)], [(0, 4, 74), (4, 2, 71), (6, 6, 67)], [(0, 4, 67), (4, 2, 71), (6, 3, 74), (9, 3, 73)], [(0, 9, 69)]]
B_ = ['Bm', 'Fm', 'G', 'D', 'Em', 'Bm', 'Gm', 'A7']; MB = [[(0, 6, 78), (6, 3, 76), (9, 3, 74)], [(0, 9, 73)], [(0, 6, 74), (6, 3, 71), (9, 3, 74)], [(0, 9, 78)], [(0, 6, 79), (6, 3, 78), (9, 3, 76)], [(0, 9, 74)], [(0, 6, 74), (6, 3, 72), (9, 3, 70)], [(0, 6, 73), (6, 6, 76)]]
CO = [('D', None, 0, 0), ('A7', None, 0, 0)] + [(a, m, 1, 0) for a, m in zip(A_, MA)] + [(a, m, 2, 0) for a, m in zip(A_, MA)] + [(a, m, 3, 0) for a, m in zip(B_, MB)] + [(a, m, 4, 2) for a, m in zip(A_, MA)][:7]
for i, (ac, mel, fase, tr) in enumerate(CO):
    t = T0 + i * BAR; b, *tri = [q + tr for q in ACO[ac]]; v = (44, 46, 48, 58, 60)[fase]; tri2 = tri + [tri[0] + 12]
    for j, k in enumerate((0, 1, 2, 3, 2, 1) * 2): n('piano', t + j * o, o * 2.6, tri2[k] + (12 if fase in (0, 1) else 0), v - 8 + 5 * (j % 3 == 0))       # arpejo de tercina, bem doce
    n('pianoG', t, BAR * .95, b, v - 4); n('pianoG', t + 6 * o, BAR * .45, b + 12 if b < 40 else b, v - 12)
    if fase >= 1: [n('cello', t, BAR * 1.02, q - 12, v - 12) for q in tri[:2]]
    if fase >= 2: n('baixo', t, BAR * .98, b if b >= 28 else b + 12, v - 8); [n('violaS', t, BAR * 1.02, q, v - 14) for q in tri]
    for a, d, q in mel or []:
        q += tr
        if fase == 1: n('piano', t + a * o, d * o * 1.1, q, 66); n('piano', t + a * o, d * o * 1.1, q + 12, 48)
        if fase >= 2: n('viol', t + a * o, d * o * 1.04, q, v + 6)
        if fase == 2: n('piano', t + a * o, d * o * 1.1, q + 12, 50)
        if fase >= 3: n('trompa', t + a * o, d * o * .98, q - 12, v)
        if fase == 4: n('viol', t + a * o, d * o * 1.04, q + 12, v + 4)
bar = lambda i: T0 + i * BAR
C.cresc(bar(18), 3.2, .20); C.cresc(bar(26), 3.6, .30); C.golpe(bar(18), .20, 4); C.golpe(bar(26), .34, 4.5)
for i in range(22, 33): [por(C.M, grave(1.1, 82, 62, 4), bar(i) + q * o, .10 + .008 * (i - 22)) for q in (0, 6, 9)]                                                   # surdo por baixo, como tímpano
C.cresc(WH, 3.8, .36)
def musica(m):   # fita: caixinha da TV até a imagem encher a tela; balança de leve; corta no branco; o acorde que faltava só vem na gaveta
    t = np.arange(len(m)) / SR; m = vari(m, 1 + .0011 * np.sin(2 * np.pi * .55 * np.linspace(0, len(m) / SR, len(m)))); m = np.concatenate([m, np.zeros((C.N, 2))])[:C.N]; tv = filt(filt(m, 'high', 320, 2), 'low', 3600, 2) * .8; k = np.clip((t - ST + .5) / 1.0, 0, 1)[:, None]; m = tv * (1 - k) + filt(m, 'low', 9500, 1) * k; m *= np.clip((WH + .02 - t) / .04, 0, 1)[:, None]
    fim = np.zeros((C.N, 2)); a = [(GV + 3.95 + .05 * i, 3, q, 50) for i, q in enumerate((38, 57, 62, 66, 74))]; y = rev(C.O.naipe('piano', a, C.N), SALAO, .7, 0)[:C.N]; por(fim, y / np.abs(y).max() * .22, 0); return m + fim
# ── o quarto da fita ──
A('zumbido_1', 0, ST, .025, ent=.6, sai=.3); P('clunk_2', 1.6, .08, 0, d=.3); P('vhs_in_1', TV - 1.3, .42, .1, sai=.3); P('vhsplay_1', TV + .1, .30, .1, sai=.3); A('estatica_1', TV, 1.6, .12, ent=.02, sai=.1, fx=lp(4000))
# ── a rua: passarinho e carro, e de repente nada ──
A('ruabr_1', ST - .3, S2 + .9 - ST, .26, ent=.4, sai=.5); A('passaros_esp', ST - .3, S2 + .7 - ST, .50, ent=.4, sai=.05); C.golpe(S2 + .6, .30, 4, 'gongHit_p')
def ronco(a, b, g0, g1, c=170): t = tm(b - a); y = filt(rng.normal(size=(len(t), 2)), 'low', c, 2); por(X, borda(y / rms(y) * np.linspace(g0, g1, len(t))[:, None], 1.0, .5), a, 1)
ronco(S2 + .6, V1, .03, .11); ronco(T3, C1, .06, .10); ronco(C1 - .4, B1 + .3, .16, .30, 260); ronco(B1, E1 + .4, .14, .20, 240); ronco(E1, WH, .20, .42, 300); A('vento_1', S2 + 1.2, V1 - S2 - 1.2, .16, ent=1, sai=.3); A('vento_1', T5, C1 - T5, .14, ent=.3, sai=.5); A('vento_2', C1, WH - C1, .16, ent=1, sai=.02, fx=lp(2200))
for t in (V1, T3, V2, T4, V3, T5): P('estatica_1', t - .15, .13, 0, d=.35, ent=.03, sai=.15); P('whoosh_2', t - .25, .10, 0, d=.9, ent=.2, sai=.5, fx=af(.7, lp(1800)))
for a, b in ((V1, T3), (V2, T4), (V3, T5)): A('passaros_esp', a, b - a, .55, ent=.15, sai=.15); A('ruabr_2', a, b - a, .13, ent=.15, sai=.15)
[P('passos_%d' % (1 + i % 3), float(q), .10, .06 * (-1) ** i, d=.4, sai=.2) for i, q in enumerate(np.arange(V1 + .3, V1 + 6.2, .52))]
# ── o caos: fogo, grito, sirene, prédio batendo em prédio; a música doce continua por cima ──
A('fogo_1', C1, N2 - C1, .20, ent=1, sai=.3); A('fogo_2', N2 - .2, WH - N2 + .2, .10, ent=.3, sai=.02, fx=lp(2600))
for i, t in enumerate((C1 + 2.6, C2 + .3, C2 + 1.5, C2 + 2.9, C2 + 4.3, C2 + 5.6, N1 + .4, N1 + 3.6, N2 + 2.6, C3 + 2.0, C3 + 5.0, B1 + .6, E1 + .8, E1 + 2.9)): perto = C2 <= t < N1; P('berro_%d' % (1 + i % 3), t, .17 if perto else .06, (-.7, .5, -.2, .8, 0)[i % 5], d=2.2, sai=.8, fx=af((.92, 1.12, 1.0, 1.22, .86)[i % 5], lp(3800 if perto else 1500)))
for i, (a, b) in enumerate(((C2, N1), (N1, N2))): A('corre_%d' % (1 + i), a, b - a, .20, ent=.1, sai=.3); A('corre_3', a + .4, b - a - .4, .14, ent=.1, sai=.3, fx=af(1.12))
for i, t in enumerate([C1 + q for q in (.4, 1.3, 2.2, 3.4, 4.3)] + [N2 + .8, N3 + 1.0, C3 + 2.6, C3 + 5.2, B1 + 1.6, B1 + 4.5, B2 + 1.4, B3 + .7, B4 + .9, B4 + 2.4, N4 + .8, N4 + 2.6] + [E1 + .3 + k * .95 for k in range(13)]): g = .34 if t < C2 else .22 if t < E1 else .26 + .012 * (i - 17); P(('expl_g_2', 'expl_g_3', 'expl_m_1', 'expl_g_1', 'expl_m_3')[i % 5], float(t) + .12, g, float(rng.uniform(-.7, .7)), sai=1.0, fx=af(float(rng.uniform(.5, .75)), lp(1500)))
for t in (E1 + 1.2, E1 + 4.6, EE + 1.6, EE + 4.0): P('desabe_1', t, .24, float(rng.uniform(-.5, .5)), d=4.0, ent=.3, sai=1.4, fx=af(.75, lp(1900)))
for i, t in enumerate((C2 + 1.0, C2 + 3.4, N1 + 1.6)): P('vidro_%d' % (1 + i), t, .14, (-.6, .6, .2)[i], d=1.4, sai=.5)
for i in range(5): P('tiro_%d' % (1 + i % 3), N3 + .5 + i * .42, .40, .1, d=1.0, sai=.5)
[P('corre_1', f(8) + .2, .22, -.2, d=2.2, ent=.02, sai=1.0)]; P('desabe_1', B1 - 2.0, .30, 0, d=2.4, ent=.2, sai=.3, fx=af(.8, lp(2400)))
A('sirenebr_1', C1, C3 - C1, .10, ent=1.5, sai=.6, fx=lp(1700))
for i, t in enumerate(np.arange(C1 + .5, B1 - .4, .85)): P(('metal_1', 'tombo_1', 'pedra_1', 'tombo_2', 'metal_2')[i % 5], float(t), .15, float(rng.uniform(-.7, .7)), d=1.6, sai=.8, fx=af(float(rng.uniform(.38, .6)), lp(1500)))
for t in (C1 + 1.4, C1 + 4.4, C2 + 2.0, C2 + 5.0): P('expl_g_2', t, .26, float(rng.uniform(-.5, .5)), sai=1.2, fx=af(.45, lp(700)))
P('whoosh_2', C3 + .4, .24, 0, d=1.0, ent=.4, sai=.3, fx=af(.6, lp(1500))); P('expl_g_1', C3 + 1.2, .40, 0, d=2.6, sai=1.5, fx=af(.6, lp(1800))); por(X, grave(3, 70, 28, 1.4), C3 + 1.2, .7); [P('metal_%d' % (1 + i % 3), C3 + q, .11, -.3 + .3 * i, d=1.8, sai=.9, fx=af(.4, lp(1200))) for i, q in enumerate((2.6, 4.2, 5.8))]
[P('tombo_2', float(q), .12, 0, d=.5, fx=af(.45, lp(260))) for q in np.arange(B1 + .5, B4 + .5, .92)]; P('whoosh_1', B3 + 1.2, .10, 0, d=1.6, ent=.5, sai=.8, fx=af(.5, lp(1500)))
u = tm(2.4); por(X, st(np.sin(2 * np.pi * 2900 * u) * np.exp(-u * 1.6)), WH, .018)
# ── de volta no quarto ──
A('estatica_1', WH + .56, F1 + 1.2 - WH, .16, ent=.02, sai=.8, fx=lp(4500)); A('zumbido_1', WH + .6, OFF - WH - .6, .025, ent=.3, sai=.05); P('vhs_in_2', f(4) - .7, .30, .1, sai=.3); P('clunk_1', GV + 1.36, .34, 0, d=.4); P('servo_1', GV + 3.2, .10, 0, d=.7, fx=lp(1200)); P('trava_2', GV + 3.88, .34, 0, d=.4, fx=af(.8))
def baixa(x):      # efeito abre espaço pra fala
    t = np.arange(len(x)) / SR; g = np.ones(len(x))
    for i in range(1, 9): g *= 1 - .66 * np.clip((t - e(i) + .3) / .25, 0, 1) * np.clip((f(i) + .35 - t) / .3, 0, 1)
    return x * g[:, None]
aberto = ir(.6, 3200, 5); C.fecha(sys.argv[3], {f'inc_{i:02d}': ((SALA if i == 4 else aberto), .07) for i in range(1, 9)}, GM=.66, GE=.54, cortes=[(e(i) - .3, f(i) + .4, .46) for i in range(1, 9)], fm=lambda m, x: (musica(m), baixa(x)))
