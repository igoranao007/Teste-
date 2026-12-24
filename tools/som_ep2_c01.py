"""EP2 cena 1 (A fita VHS): som inteiro. uso: python tools/som_ep2_c01.py <falas escolhidas> <vsco-2-ce> <saida.wav> <pasta de som 1> [2…]     (tempos = os mesmos de tools/ep2_c01.py)
Tudo passa pela fita (banda estreita, oscilação, chiado) menos a rua: ali a propaganda sai pelas TVs da vitrine e a rua é som limpo."""
import sys; from somcena import *
C = Cena('c01', sys.argv[1], sys.argv[2], sys.argv[4:]); e, f, P, A, nota = C.e, C.f, C.P, C.A, C.nota
A0, A3, B1 = f(3) - 1.6, e(4) - .35, e(4) + 2.2; INV = f(4) + .02; VOL = e(5) - .28; MASC = f(5) + .9; TRAVA = MASC + 2.6
T = np.arange(C.N) / SR; jan = lambda a, b, r=.06: np.clip((T - a) / r, 0, 1) * np.clip((b - T) / r, 0, 1)
RUA = np.zeros((C.N, 2)); FITA = np.zeros((C.N, 2)); lp = lambda q: (lambda y: filt(y, 'low', q, 2)); af = lambda r, k=None: (lambda y: (k or (lambda z: z))(vari(y, r)))
def R(n, t, g, pan=0, fx=None, **k): por(RUA, (fx or (lambda y: y))(C.som(n, **k)), t, g, pan)                                       # som limpo (fora da fita)
# ── a máquina: engole a fita, roda
R('vhsplay_1', 0, .55, d=2.4, sai=.6); R('vhsplay_2', .1, .0)
# ── o que se vê, bem baixinho atrás da voz
A('mar_1', 1.5, e(1) + 5.4 - 1.5 + 1.0, .32, ent=.3, sai=.8); P('porto_2', e(1) + 5.9, .26, .2, d=3.2, sai=1.2); P('fogos_3', e(1) + 7.7, .34, d=1.5, sai=.4)
# futebol: arquibancada, chute, apito, gol
GOL = e(2) - 1.8; EST = GOL - 3.35; P('torcida_2', EST - .1, .40, d=4.2, ent=.3, sai=.8); P('chute_1', EST + 1.75, .70, -.1, d=.5); P('chute_2', EST + 2.75, .85, .15, d=.5); P('apito_1', GOL + .1, .16, d=.9, sai=.2); P('gola_3', GOL - .75, .95, a=3.0, d=3.2, ent=.25, sai=.9)
P('foguete_2', e(2) - .35, .50, d=2.8, ent=.05, sai=.5); P('aviao_1', e(2) + 2.1, .36, a=5, d=3.0, ent=.4, sai=.6); A('mar_2', e(2) + 5.25, 1.6, .24, ent=.2, sai=.4); A('ruabr_1', e(2) + 6.8, 3.8, .22, ent=.2, sai=.5); P('crianca_1', f(2) + .6, .28, d=3.0, ent=.4, sai=.8)
P('porto_3', e(3) + 6.2, .22, d=1.7, sai=.5); P('vidro_3', e(3) + 7.5, .12, d=.5)
# ── a rua: gente, carro passando de um lado pro outro, o táxi, a caixinha
A('ruabr_1', A0 - .02, A3 - A0 + .02, 0); por(RUA, borda(ler(C.arq('ruabr_1'))[int(4 * SR):int((4 + A3 - A0) * SR)], .02, .04), A0, .85); por(RUA, borda(ler(C.arq('ruabr_1'))[int(42 * SR):int((42 + A3 - A0) * SR)], .02, .04), A0, .5)
R('carro_2', A0 + .1, .55, -.2, a=2.6, d=2.6, ent=.4, sai=.8); R('carro_3', A0 + 2.4, .30, .3, d=2.4, ent=.3, sai=.6)
for i in range(13): t = A0 + .15 + i * .52; R('passos_1', t, (.26 if t < A0 + 2.9 else .17) + .03 * (i % 2), .3 * (-1) ** i, a=[.35, 1.0, 1.65, 2.3][i % 4], d=.45, fx=af([1, .93, 1.07, .97][i % 4]))
R('papel_1', A0 + 2.7, .30, .1, d=.9)
# ── o presidente
P('aplauso_1', A3 - .1, .50, d=3.0, ent=.15, sai=.6); P('metal_1', B1 + .1, .10, d=.6); P('projetor_2', B1, .22, d=INV - B1, sai=.02)
# ── INVASÃO: alguém gravou por cima. treze riscos, um círculo
por(FITA, borda(ler(C.arq('estatica_1'))[: int((VOL - INV) * SR)], .004, .03), INV, .62); C.golpe(INV + .02, .85, 3.0, 'gongHit_f'); P('sub_1', INV, .6, d=2.6, sai=.5)
for i in range(13): P('reta_1' if i == 12 else 'bip_1', INV + .55 + i * .062, .30 + .012 * i, -.6 + .1 * i, d=.09, sai=.03, fx=af(1.15 - .03 * i))
P('lamina_1', INV + 1.05, .35, d=.8, fx=af(.8)); A('reta_1', INV + 1.15, VOL - INV - 1.2, .20, ent=.01, sai=.02, fx=af(.8)); P('respira_2', INV + 1.2, .62, .1, d=1.3, ent=.05, sai=.05, fx=af(.72)); P('coracao_1', INV + .9, .55, d=1.4, sai=.1); P('vhs_in_1', VOL - .12, .45, d=.6, sai=.2)
# ── depois: a escola, o jornal, o mapa que racha
P('aviao_3', e(5) + .1, .24, d=1.8, ent=.2, sai=.5); P('crianca_1', e(5) + 1.6, .30, a=6, d=1.5, ent=.1, sai=.2); P('papel_2', e(5) + 3.2, .55, d=1.0); m = e(5) + 6.3; P('trinca_1', m + .75, .60, d=1.4, sai=.5); P('predio_1', m + .85, .30, d=2.4, sai=1.0, fx=lp(700)); C.golpe(m + .9, .42)
# ═══ MÚSICA ═══ propaganda de estatal: piano e cordas em ré maior; vira marcha; em 1991 a mesma melodia aparece em menor e a fita come
B = .60                                                                                                                                     # um tempo
AC = dict(D=(38, 57, 62, 66), A=(45, 57, 61, 64), Bm=(47, 59, 62, 66), G=(43, 59, 62, 67), Em=(40, 59, 64, 67), A7=(45, 55, 61, 64), Fm=(42, 57, 61, 66), Gm=(43, 58, 62, 67), Bb=(46, 58, 62, 65), Dm=(38, 57, 62, 65))
def valsa(t, ac, v=44, cordas=34):                                                                                                         # um compasso de 3: baixo, acorde, acorde
    b, *n = AC[ac]; nota('piano', t, 1.4, b, v + 6); [nota('piano', t + k * B, .55, x, v - 6) for k in (1, 2) for x in n]; [nota('viol', t, 3 * B + .1, x + 12, cordas) for x in n[1:]]; nota('cello', t, 3 * B + .1, b + (12 if b < 43 else 0), cordas + 10)
MEL = [(0, 78, 2), (2, 76, 1), (3, 74, 2), (5, 76, 1), (6, 78, 2), (8, 81, 1), (9, 79, 3), (12, 76, 2), (14, 79, 1), (15, 78, 2), (17, 74, 1), (18, 73, 2), (20, 76, 1), (21, 74, 3)]
def marcha(t, d, prog, v=60, bat=.5, cx=1.0):                                                                                               # 4 por 4 com metais; dois acordes por compasso
    n = int(d / bat)
    for i in range(n):
        ac = AC[prog[(i // 4) % len(prog)]]; u = t + i * bat; nota('tuba', u, bat * .8, ac[0] if i % 2 == 0 else ac[0] + 7, v); [nota('violaS', u + bat / 2, .2, x, v - 8) for x in ac[1:]]
        if i % 4 == 0: [nota('viol', u, bat * 4.05, x + 12, v - 14) for x in ac[1:]]; nota('cello', u, bat * 4.05, ac[0] + 12, v - 8)
        por(C.M, borda(filt(norm(C.O.solto('Percussion/BDrumNewhit_v3_rr1_Sum')), 'high', 45)[: int(.35 * SR)], .001, .1), u, (.17 if i % 2 == 0 else .0) * cx); y = np.random.default_rng(i).normal(size=(int(.11 * SR), 2)); por(C.M, filt(y * np.exp(-tm(.11) * 42)[:, None], 'high', 1400), u, (.045 if i % 2 else .0) * cx); por(C.M, filt(y * np.exp(-tm(.11) * 70)[:, None], 'high', 5000), u + bat / 2, .02 * cx)
q0 = 2.0; [valsa(q0 + i * 3 * B, a) for i, a in enumerate(['D', 'Bm', 'G', 'A', 'D', 'G'])]; [nota('piano', q0 + t * B, d * B, n, 58) for t, n, d in MEL if t < 18]; nota('trompa', q0 + 9 * B, 3 * B, 67, 44); nota('trompa', q0 + 12 * B, 3 * B, 66, 48); [nota('viol', q0 + 18 * B, 1.9, n, 50) for n in (78, 81)]; C.cresc(e(2) - .35, 2, .22)
q = e(2) - .30; u = 4.9; [nota('celloS', q + k * .25, .18, [38, 38, 45, 38, 41, 38, 44, 45][k % 8], 66) for k in range(int(u / .25))]; [nota('violT', q + a, 2.4, n, 40) for a, n in [(0, 81), (0, 82), (2.4, 80), (2.4, 81)]]; C.golpe(q, .35)                 # os dois brigando: menor, tenso
q = e(2) + 5.25; marcha(q, 5.0, ['D', 'G', 'A', 'D'], 52, .5, .7); [nota('trompa', q + t, d, n, 64) for t, d, n in [(0, 1.0, 66), (1.0, .5, 69), (1.5, .5, 71), (2.0, 1.5, 74), (3.5, .5, 73), (4.0, 1.2, 74)]]; q = f(2) + .6; valsa(q, 'G', 40); valsa(q + 1.8, 'A', 40); [nota('piano', q + t, 1.2, n, 52) for t, n in [(0, 79), (.6, 78), (1.2, 74), (1.8, 76), (2.4, 73)]]
# a vinheta da ARG: sintetizador dos anos 80 (feito aqui) + metais
def sin80(t, d, n, g, corte=1800, at=.01):
    y = 0; h = 440 * 2 ** ((n - 69) / 12)
    for a, dt in ((0, .997), (1, 1.0), (2, 1.0035)): y = y + 2 * ((h * dt * tm(d) + a * .31) % 1) - 1
    y = filt(y / 3, 'low', min(corte, 9000), 2) * np.minimum(1, tm(d) / at) * np.minimum(1, (d - tm(d)) / .05); por(C.M, rev(st(y), SALAO, .35, 0), t, g)
q = e(3) - .7; [sin80(q + i * .125, .16, [50, 57, 62, 66, 69, 66, 62, 57][i % 8] + 12, .050, 2600) for i in range(int((A3 - q) / .125))]; [sin80(q + a, 2.05, n + k, .035, 1500, .25) for a, k in ((.0, 0), (2.0, -2), (4.0, -4), (6.0, 0), (8.0, -2)) if q + a + 2 < A3 for n in (62, 66, 69)]
[nota('trompa', q + t, d, n, 78) for t, d, n in [(.9, .3, 62), (1.2, .3, 66), (1.5, .3, 69), (1.8, 1.6, 74)]]; [nota('viol', q + 1.8, 1.8, n, 60) for n in (74, 78, 81, 86)]; C.cresc(q + 1.8, 2, .20); C.golpe(q + 1.8, .30); marcha(q + 2.0, A3 - q - 2.0, ['D', 'A', 'Bm', 'G'], 54, .5, 1.0)
q = A3; marcha(q, INV - q, ['D', 'G', 'A7', 'D'], 64, .46, 1.2); [nota('trompa', q + t * .46, d * .46, n, 82) for t, d, n in [(0, 1.5, 69), (1.5, .5, 69), (2, 2, 74), (4, 1, 73), (5, 1, 74), (6, 2, 76), (8, 2, 78)] if q + t * .46 < INV - .3]
[nota('violT', INV + .05, VOL - INV - .1, n, 70) for n in (85, 86, 87)]; nota('baixo', INV, VOL - INV, 37, 74); nota('cello', INV, VOL - INV, 38, 70)
q = VOL + .15; valsa(q, 'D', 46); valsa(q + 1.8, 'A', 42); [nota('piano', q + t, 1.2, n, 54) for t, n in [(0, 78), (1.2, 76), (1.8, 74)]]; q = e(5) + 3.2; [valsa(q + i * 1.8, a, 38, 40) for i, a in enumerate(['Dm', 'Gm', 'Bb', 'Dm', 'Gm', 'A7', 'Dm']) if q + i * 1.8 < TRAVA]; [nota('piano', q + t * B, d * B, n, 50) for t, n, d in [(0, 77, 2), (2, 76, 1), (3, 74, 2), (5, 76, 1), (6, 77, 2), (8, 81, 1), (9, 79, 3), (12, 76, 2), (14, 79, 1), (15, 77, 3)] if q + t * B < TRAVA]; nota('cello', q, 7, 38, 56); nota('baixo', e(5) + 6.8, 4, 38, 60)
# ── FILTROS ── fita: banda, oscilação, chiado; TVs da vitrine: caixinha; o fim: a fita perde a força e engasga
rg = np.random.default_rng(14); WOW = .0030 * np.sin(2 * np.pi * .7 * T) + .0014 * np.sin(2 * np.pi * 6.3 * T + 1)
taxa = np.ones(C.N); m = np.clip((T - MASC) / (TRAVA - MASC), 0, 1); deg = np.repeat(rg.random(C.N // (SR // 9) + 1), SR // 9)[: C.N]; taxa = np.where(T > MASC, np.clip(1 - m ** 1.3, 0, 1) * np.where((deg > .66) & (m > .15), .35, 1), 1); POS = np.where(T > MASC, MASC * SR + np.cumsum(np.where(T > MASC, taxa, 0)), T * SR); POS = POS + np.cumsum(WOW)
def fita(x, k=1.0): x = np.stack([np.interp(POS, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1); y = filt(filt(x, 'high', 110), 'low', 6200, 2); y = y * .25 + y.mean(1, keepdims=True) * .75; return np.tanh(y * 1.8 * k) / (1.8 * k)
loja = jan(A0, A3, .03)[:, None]
def tvs(x): y = filt(filt(x, 'high', 330), 'low', 3400); return rev(y, ir(1.1, 3200, 9), .22, 0)
def fv(v): z = np.zeros_like(v); y = filt(filt(v, 'high', 150), 'low', 5600); y = np.tanh(y * 2.2) / 1.9; y = y.mean(1, keepdims=True) * np.ones((1, 2)); return y * (1 - loja) + (tvs(y) * 1.15) * loja
def fm(M, X):
    chi = filt(rg.normal(size=(C.N, 2)), 'high', 2500, 1) * (.012 * (T > 1.0) * (1 - loja[:, 0]) + .02 * jan(MASC, TRAVA + .1))[:, None]; fim = np.clip((TRAVA - T) / .05, 0, 1)[:, None]
    M = (fita(M) * (1 - loja) + tvs(M) * .85 * loja) * fim; X = (fita(X + FITA) * (1 - loja) + tvs(X) * loja) * fim + chi * fim + RUA; return M, X
# a fita engasgando de verdade, o clique, e a lâmpada fria da próxima cena
R('rewind_3', MASC + .3, .30, d=1.6, ent=.1, sai=.3, fx=af(np.linspace(1.0, .45, 12))); R('mastiga_2', TRAVA - .15, .70, d=2.0, sai=.6); por(RUA, borda(ler(C.arq('vidro_luz_2'))[: int((C.dur + .4 - TRAVA) * SR)], .5, .05), TRAVA, .16)
C.fecha(sys.argv[3], GM=1.15, GE=.95, fv=fv, fm=fm)
