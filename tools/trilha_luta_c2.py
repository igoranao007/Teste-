"""LUTA COMPLETA · PARTE 2 — a trilha da v3 com o anel remontando devagar (som dourado original, tools/dourado.py) e a cena nova em que o Quazin se levanta. Deixas em material/luta-completa-p2.json. Motor em trilha_luta.py.
uso: python tools/trilha_luta_c2.py <pasta de trabalho> <pasta do vsco-2-ce> <pasta de sons (+2, 3, 4 e 5)> [musica|mix]; depois tools/junta_luta.py"""
import os; os.environ['LUTA'] = 'luta-completa-p2'
import trilha_luta as L; from trilha_luta import *; from dourado import dourado
L.arq = L.T.arq = arq = lambda n: next(f for f in (f'{SONS}{k}/{n}.mp3' for k in ('', '2', '3', '4', '5')) if os.path.exists(f))
R = lambda c: (lambda a: L.real(c, a)); RE, TR, AR, RN, RC, CEU, VI = map(R, 'religa troca arrasta renasce reacao ceu vitoria'.split()); T0 = lambda c: CE[c]['t0']
def musica():
    M = np.zeros((N, 2)); I = {k: [] for k in 'pianoA pianoG celloS baixoS violaS violS cello viol violT trompa trompaS tromb tuba'.split()}
    TK = lambda t, v, ag=0: por(M, taiko(v, ag), t, (.16 + .84 * (v / 118) ** 1.7) * .44, -.14 if ag else .1); BR = lambda t, n=38, d=3.2, g=.5: por(M, metais(n, d), t - .03, g); GO = lambda t, g, d=4.0, go='gongHit_f', k=1.0: por(M, golpe(d, go, k), t, g); CR = lambda t, d, g: por(M, cresc(d), t - d, g)
    OST = [38, 38, 41, 38, 40, 38, 37, 38]; MAU = [26, 26, 27, 26, 26, 29, 27, 26]; TQ = [(0, 1.5, 62), (1.5, .5, 65), (2, 1.5, 64), (3.5, .5, 58), (4, 1.5, 57), (5.5, .5, 61), (6, 2, 62)]   # TQ = tema do Quazin (v1/v2)
    TO = [(0, 1.5, 50), (1.5, .5, 57), (2, 1.5, 58), (3.5, .5, 57), (4, 1, 53), (5, 1, 55), (6, 2, 57), (8, 1.5, 50), (9.5, .5, 57), (10, 1.5, 60), (11.5, .5, 58), (12, 1, 57), (13, 1, 61), (14, 2, 62)]             # tema do OLIVEIRA: quinta aberta nos metais, sobe em degraus e fecha na oitava
    def motor(a, b, nb, h, f0, f1, agudo=False, metal=False, B0=OST):
        B = (b - a) / nb
        for k in range(nb * 2):
            t = a + k * B / 2; u = k / (nb * 2); hh = h[int(u * len(h))]; n = B0[k % 8] + (12 if B0 is MAU else 0) + hh; v = f0 + (f1 - f0) * u + (10 if k % 4 == 0 else 0); I['celloS'].append((t, B * .42, n + 12, v)); I['baixoS'].append((t, B * .42, n, v)); I['violaS'] += [(t, B * .2, n + 24, v - 6), (t + B / 4, B * .2, n + 24, v - 20)]
            if agudo: I['violS'] += [(t, B * .22, n + 36, v - 8), (t + B / 4, B * .2, n + 36, v - 24)]
            if k % 4 == 0: TK(t, 100 + 16 * u)
            elif k % 8 in (3, 6, 7): TK(t, 74 + 20 * u, 1)
            if metal and k % 8 == 0: I['tuba'].append((t, B * 3.6, 38 + hh, 100)); I['trompaS'] += [(t, B * .5, 50 + hh, 104), (t, B * .5, 57 + hh, 104)]
        return B
    def tema(T, a, q, v0, v1, cheio=True, m=99, tr=0):
        E = [e for e in T if e[0] < m]
        for i, (b, l, n) in enumerate(E):
            t = a + b * q; d = l * q; v = v0 + (v1 - v0) * i / max(1, len(E) - 1); n += tr; I['trompa'] += [(t, d, n, v), (t, d, n + 12, v - 6)]; I['tromb'] += [(t, d, n, v)]
            if cheio: I['tromb'].append((t, d, n - 12, v)); I['tuba'].append((t, d, n - 12, v - 6)); I['viol'] += [(t, d, n + 24, v), (t, d, n + 12, v - 6)]; I['cello'].append((t, d, n, v - 6))
    sobe = lambda a, b, v0, v1, p0=.40, p1=.12: [TK(t, v0 + (v1 - v0) * u, k % 2) for k, (t, u) in enumerate(rampa(a, b, p0, p1))]
    def rampa(a, b, p0, p1):
        o = []; t = a
        while t < b - .06: u = (t - a) / (b - a); o.append((t, u)); t += p0 + (p1 - p0) * u
        return o
    X = lambda t, g, n=38, d=3.0, b=.55, go='gongHit_fff': (GO(t, g, 4.5, go), BR(t, n, d, b))
    # ── os dois no chão: piano e quase nada; ele religa — o motor das cordas nasce de baixo
    por(M, cama(3.4, (38, 45), 46), 0, 1.0)
    for a, n, v in [(.35, 74, 56), (.85, 77, 50), (1.3, 76, 52)]: I['pianoA'].append((a, 2.4, n, v))
    I['pianoG'].append((1.45, 3, 26, 100)); GO(1.45, .4, 3, 'gongHit_mf')
    # o anel renasce: a orquestra só respira por baixo do som dourado (si♭ → dó → RÉ MAIOR)… e o rugido apaga a beleza
    g = CE['religa']['gomos']; g0, a1, a2, fe = g[0][0], g[4][1], g[8][1], RE(8.35)
    for a, b, ns, v in ((g0, a1, (46, 58, 62, 69), 44), (a1, a2, (48, 60, 64, 67), 58), (a2, fe, (50, 57, 66, 69), 74), (fe, RE(9.75), (50, 62, 66, 74), 92)): I['cello'] += [(a, b - a + .15, ns[0], v), (a, b - a + .15, ns[1], v - 6)]; I['violT'] += [(a, b - a + .1, ns[2] + 12, v - 8), (a, b - a + .1, ns[3] + 12, v - 10)]
    I['trompa'] += [(a2, fe - a2, 57, 56), (fe, 1.5, 62, 84), (fe, 1.5, 54, 76)]; CR(fe, 1.8, .22); GO(fe, .5, 4, 'gongHit_mf')
    I['tuba'] += [(RE(9.75), .8, 26, 88)]; I['violT'] += [(RE(9.75), .75, 74, 70), (RE(9.75), .75, 75, 72)]; sobe(RE(9.5), RE(10.5), 70, 112, .24, .09); CR(RE(10.53), 1.0, .55); X(RE(10.56), 1.3, 38, 3.2, .75); BR(RE(10.6), 26 + 12, 3.0, .4)
    I['cello'] += [(11.4, 1.2, 50, 80), (12.6, 1.4, 53, 88)]; por(M, cama(3.2, (38, 39), 50), 11.2, .9); [TK(t + 5.2, v, a) for t, v, a in [(7.4, 96, 0), (7.6, 66, 1), (8.0, 100, 0), (8.2, 76, 1), (8.35, 86, 1), (8.55, 104, 0), (8.7, 92, 1), (8.8, 98, 1), (8.9, 106, 1)]]; CR(14.22, 1.5, .5)
    # ── a troca: ele ataca com tudo (tema do Quazin)… e é o Oliveira quem fecha a conta
    X(TR(.02), .7, 38, 2, .35, 'gongHit_f'); motor(TR(.02), TR(1.18), 4, [0], 92, 106, True); b2 = TR(2.51); motor(TR(1.18), b2, 6, [0, 0, 1], 104, 116, True, True); tema(TQ, TR(1.2), (b2 - TR(1.2)) / 4, 102, 114, True, 4); X(b2, .85, 36, 1.0, .4); X(TR(2.95), .9, 34, 1.6, .5)
    m0, m1 = TR(3.6), TR(5.78); motor(m0, m1, 9, [0, -4, 1], 98, 116, True, True); tema(TQ, m0, (m1 - m0) / 8, 100, 112); X(m1, .85, 38, 1.4, .45, 'gongHit_f')
    m0, m1 = TR(6.2), TR(9.0); motor(m0, m1 - .1, 10, [0, 1, 3], 104, 120, False, True, MAU); tema(TO, TR(7.4), (m1 - TR(7.4)) / 6, 104, 118, True, 6)
    for x, g in ((7.08, .4), (7.75, .6), (8.38, .7)): GO(TR(x), g, 2, 'gongHit_f', .6)
    CR(TR(9.05) - .02, 1.6, .6); X(TR(9.05), 1.3, 31, 3.2, .75)
    # ── pega pelo pescoço: marcha pesada dele, semitons subindo; duas pancadas; arremesso
    c0 = T0('arrasta'); por(M, cama(1.6, (31, 32), 56), c0 - .3, 1.0); sobe(c0 + .65, AR(1.38), 84, 110, .2, .1); X(AR(1.4), .8, 33, 1.6, .45, 'gongHit_f'); a, b = AR(1.7), AR(3.4); q = (b - a) / 6
    for k in range(6): I['violT'] += [(a + k * q, b - a - k * q, 74 + k, 52 + 8 * k)]; I['tuba'].append((a + k * q, q * .8, 26 + (k % 2), 92 + 4 * k)); TK(a + k * q, 90 + 5 * k); TK(a + k * q + q * .5, 66 + 6 * k, 1)
    por(M, cama(b - a + .4, (31, 32), 60), a, 1.0); X(AR(3.5), 1.25, 31, 1.4, .65); X(AR(4.22), 1.3, 30, 1.8, .7); CR(AR(5.7), .9, .5); X(AR(5.72), 1.2, 33, 3.4, .65)
    d0 = AR(6.2); motor(d0, AR(7.7), 7, [0, 1, 3], 88, 112, False, True, MAU); I['tromb'] += [(d0, .8, 50, 100), (d0 + .8, .8, 51, 104)]; por(M, cama(3.2, (26, 38), 50), AR(7.6), 1.0)
    # ── ele se levanta: passo do Oliveira na tuba, piano quase parando; o coração; e o tema do Quazin nasce no violoncelo e cresce até ele ficar de pé
    for x in (.9, 1.75, 2.6, 3.45): I['tuba'].append((RN(x), .5, 26, 84)); TK(RN(x), 84)
    por(M, cama(4.4, (38, 39), 46), RN(0), .9)
    for a, n, v in [(.45, 74, 52), (1.2, 77, 46), (1.95, 76, 48)]: I['pianoA'].append((RN(a), 2.6, n, v))
    f0, f1 = RN(3.7), RN(8.7); GO(f0, .6, 4, 'gongHit_mf'); I['pianoG'].append((f0, 3, 26, 104)); q = (f1 - f0) / 8
    for k, (b, l, n) in enumerate(TQ):
        t = f0 + b * q; d = l * q; v = 66 + 7 * k; I['cello'] += [(t, d, n - 12, v)]
        if b >= 2: I['trompa'].append((t, d, n, v - 8)); I['viol'].append((t, d, n + 12, v - 10))
        if b >= 5: I['tromb'].append((t, d, n - 12, v))
    motor(RN(5.4), f1 - .05, 8, [0, 0, 1], 62, 108); sobe(RN(6.9), f1, 66, 114, .3, .1); CR(f1, 1.8, .55); X(f1, 1.0, 38, 2.4, .5)
    # ── os olhos na fumaça: silêncio, piano grave; as lâminas pegam fogo → tema do Quazin inteiro
    o = RC(.35); I['pianoG'].append((o, 3, 26, 108)); I['pianoA'].append((o, 2.6, 74, 70)); GO(o, .5, 3, 'gongHit_mf'); I['violT'] += [(o, RC(2.55) - o, 74, 44), (RC(1.3), RC(2.55) - RC(1.3), 75, 58), (RC(1.9), RC(2.55) - RC(1.9), 81, 72)]; I['cello'] += [(RC(1.0), .8, 50, 84), (RC(1.7), .8, 53, 96)]; sobe(RC(1.3), RC(2.58), 66, 114, .34, .1); CR(RC(2.6), 1.7, .6)
    X(RC(2.6), 1.15, 38, 2.4, .6); m0, m1 = RC(2.62), RC(5.7); motor(m0, m1, 12, [0, 0, -4, 1], 106, 120, True, True); tema(TQ, m0, (m1 - m0) / 8, 108, 120)
    for x in (3.5, 4.12, 4.78, 5.38): GO(RC(x), .55, 1.6, 'gongHit_f', .6)
    h0, h1 = RC(5.75), RC(6.3); I['violT'] += [(h0, h1 - h0, 86, 56), (h0, h1 - h0, 87, 52)]; [TK(h0 + k * .15, 70 + 9 * k, 1) for k in range(4)]; j1 = RC(7.0); motor(h1, j1, 3, [0], 112, 120, True, True); CR(RC(7.70), 2.0, .7); I['viol'] += [(j1, RC(7.6) - j1, 74, 100), (j1, RC(7.6) - j1, 81, 100)]
    # ── ELE SEGURA. nota só, tremendo; a lâmina parte
    s0, s1 = RC(7.72), RC(8.62); X(s0, 1.35, 26 + 12, 2.0, .75); I['violT'] += [(s0 + .1, s1 - s0 - .12, 85, 70), (s0 + .1, s1 - s0 - .12, 86, 74)]; I['tuba'].append((s0 + .1, s1 - s0, 26, 104)); I['cello'].append((s0 + .1, s1 - s0, 39, 96)); CR(s1, .8, .4); GO(s1, .9, 3, 'gongHit_f'); I['pianoA'] += [(s1, 2, 86, 84), (s1, 2, 87, 80)]
    X(RC(9.5), 1.0, 33, 1.4, .5); X(CEU(.4), .8, 34, 1.0, .4, 'gongHit_f'); CR(CEU(.80), .8, .5)
    # ── pro céu: tema do OLIVEIRA cheio, cordas correndo por cima
    u0, u1 = CEU(.82), CEU(4.02); X(u0, 1.35, 38, 3.4, .75); m0 = u0 + .55; motor(m0, u1, 14, [0, -4, -2, 0], 110, 122, True, True); tema(TO, m0, (u1 - m0) / 16, 110, 124)
    for x, g in ((2.5, .8), (3.02, .8), (3.6, 1.0)): GO(CEU(x), g, 2.2, 'gongHit_f', .7)
    v0, im = CEU(4.05), CEU(5.12); I['violT'] += [(v0, .32, 86, 60), (v0, .32, 87, 56)]; CR(im - .16, im - v0 - .5, .85); sobe(CEU(4.32), im - .2, 90, 118, .14, .07); I['viol'] += [(CEU(4.3), im - .2 - CEU(4.3), 74 + k, 110) for k in (0, 1, 7)]; X(im, 1.5, 38, 4.2, .85); X(im + .07, .9, 26 + 12, 4.0, .5); por(M, cama(T0('vitoria') + 4.4 - im - 1.4, (26, 38), 52), im + 1.6, 1.0)
    # ── a poeira baixa: violoncelo sozinho com o tema dele; o último gesto do Quazin no piano; a pisada; o olho apaga
    v = T0('vitoria')
    for b, l, n in TO[:7]: I['cello'].append((v + .5 + b * .44, l * .44, n, 78 + b * 2)); I['trompa'].append((v + .5 + b * .44, l * .44, n, 56 + b * 4))
    for a, n, w in [(4.0, 74, 60), (4.5, 77, 54), (5.0, 76, 58), (5.55, 70, 48)]: I['pianoA'].append((v + a, 2.4, n, w))
    X(v + 6.2, 1.25, 31, 2.6, .65); I['pianoG'].append((v + 7.55, 3.2, 26, 96)); I['pianoA'] += [(v + 7.55, 3, 69, 46), (v + 8.1, 3, 62, 44)]; por(M, cama(2.6, (38, 45), 46), v + 7.2, .9)
    r = v + 9.72; I['violT'] += [(v + 8.6, 1.05, 74, 56), (v + 9.0, .65, 81, 70)]; sobe(v + 8.7, r, 64, 116, .26, .08); CR(r - .02, 1.5, .6); X(r, 1.4, 38, 4.0, .8); motor(r + .02, r + 3.2, 10, [0, -4, -2, 0], 112, 122, True, True); tema(TO, r + .02, .2, 112, 124); t = r + 3.24; X(t, 1.2, 38, 2.2, .6); d = TOT - t - .1
    I['trompa'] += [(t, d, 62, 112), (t, d, 57, 104)]; I['tromb'] += [(t, d, 50, 112), (t, d, 45, 104)]; I['viol'] += [(t, d, 74, 108), (t, d, 81, 104)]; I['tuba'].append((t, d, 26, 104))
    PR = dict(pianoA=('piano', .46, 0, .75), pianoG=('piano', .34, -.1, .6), celloS=('celloS', .50, .25, .22), baixoS=('baixoS', .40, .3, .15), violaS=('violaS', .30, .1, .25), violS=('violS', .24, -.3, .3), cello=('cello', .38, .2, .4), viol=('viol', .34, -.3, .45), violT=('violT', .20, -.2, .5), trompa=('trompa', .54, -.25, .5), trompaS=('trompaS', .34, -.25, .4), tromb=('tromb', .46, .25, .35), tuba=('tuba', .34, .1, .3))
    from concurrent.futures import ThreadPoolExecutor
    def um(kv):
        k, ns = kv; nome, g_, pan, rv = PR[k]; y = np.zeros((N, 2)); por(y, O.naipe(nome, ns, N), 0, 1, pan); y = rev(y, SALAO, rv); a = np.abs(y).max(1); r = np.percentile(a[a > a.max() * .06], 97) + 1e-9; return y / r * g_ * .5
    for kv in I.items():
        if kv[1]: M += um(kv); print(f'{kv[0]:7} notas {len(kv[1]):4}', flush=True)
    t = np.arange(N) / SR; k = np.ones(N)
    for a, b_, piso in [(RE(10.56) - .10, RE(10.56), .0), (f1 - .10, f1, .0), (b2 - .06, b2, .1), (TR(9.05) - .10, TR(9.05), .0), (RC(7.72) - .16, RC(7.72), .0), (CEU(.82) - .08, CEU(.82), .0), (v0 + .02, v0 + .42, .22), (im - .16, im, .0), (v + 6.05, v + 6.2, .15), (r - .08, r, .0)]: k = np.minimum(k, 1 - (1 - piso) * np.clip((t - a) / .06, 0, 1) * np.clip((b_ - t) / .015 + 1, 0, 1))
    return M * k[:, None]
def mais(X, S, PI, choque):
    m = lambda x: filt(filt(x, 'low', 2400, 1), 'high', 140, 1)                       # voz do Quazin por dentro da máscara
    def voz(n, t, g, r=1.0, a=0, d=None, pan=.1): por(X, norm(rev(m(vari(som(n, a, d), r)), SALA, .18)), t, g, pan)
    AMB = lambda n, d, t, g, pan=0, r=None, ini=.1, e=.05, s=.3: por(X, (lambda x: norm(vari(x, r)[: int(d * SR)] if r is not None else x))(ambiente(n, d * (float(np.max(r)) if r is not None else 1) + .2, ini, e, s)), t, g, pan)
    def gritos(t, g):                                                                 # um gemido diferente por golpe (nada de repetir o mesmo arquivo)
        T = [(6.2, 'gemido_3', 0, 0.9, 1.4), (17.52, 'gemido_1', 0, 0.9, None), (25.41, 'berroc_2', 0, 0.82, None), (27.5, 'gemido_2', 0, 0.8, 1.6), (31.95, 'forca_1', 0, 0.85, None), (32.87, 'berroc_2', 0, 0.74, None), (42.4, 'forca_2', 2.82, 0.84, 1.5), (55.14, 'berro_1', 0, 0.72, 1.5), (58.62, 'gemido_1', 0, 0.8, None), (59.77, 'gemido_2', 0.6, 0.85, 1.2), (75.25, 'forca_2', 0.62, 0.92, 1.4), (76.79, 'gemido_3', 0, 0.78, 1.6)]
        _, n, a, r, d = min(T, key=lambda x: abs(x[0] - t)); voz(n, t, .62 * g, r, a, d)
    def rugido(t, g, d, r=1.0):                                                       # ele é grande: leão + bicho + os rosnados dele de sempre, tudo mais grave e rasgado
        y = np.zeros((int((d + 1.2) * SR), 2)); env = lambda x: x
        for n, r0, k, at in (('leao_2', .62, 1.0, 0), ('leao_1', .60, .8, .05), ('dino_2', .52, .6, 0), ('rosnado_3', .60, .9, .02), ('dino_1', .55, .45, .1)): x = norm(vari(som(n), np.linspace(r0 * r * 1.08, r0 * r * .88, 20))); por(y, x, at, k); d > 1.9 and por(y, norm(vari(som(n), r0 * r * .9)), at + d * .48, k * .85)
        n_ = len(y); u = np.arange(n_) / SR; y *= (np.minimum(1, u / .06) * np.clip((d + 1.0 - u) / .9, 0, 1))[:, None]; y = norm(np.tanh(2.4 * norm(y))); por(X, rev(y, SALAO, .22), t - .02, .85 * g, -.05); por(X, np.stack([grave(d, 62, 34, .9)] * 2, 1), t, .35 * g)
    def soco(t, g, r=.85): PI('soco_3', t, 1.0 * g, 0, r); PI('soco_2', t, .75 * g, 0, r); PI('impacto_1', t, .6 * g); PI('soco_1', t, .4 * g, 0, r * .8)
    def pancada(t, g): soco(t, g, .7); S('expl_l_1', t, .7 * g, d=2.2, sai=1.4); S('desabe_1', t + .03, .5 * g, d=1.8, sai=1.0); PI('impacto_2', t, .8 * g); S('pedra_1', t + .02, .6 * g); PI('trinca_2', t + .02, .5 * g, 0, .8)
    def onda(t, g): S('sonico_2', t, .9 * g); S('expl_g_1', t, .6 * g, d=3.2, sai=2.2); S('liga_2', t, .4 * g, sai=1); S('desabe_1', t + .1, .3 * g, d=2, sai=1.2)
    def jato(t, g, d): AMB('jato_2', d, t, .55 * g, 0, np.linspace(1.5, .95, 20), .5, .04, .35); PI('chama_3', t + .1, .5 * g, 0, 1.1); PI('sonico_1', t + .03, .4 * g)
    def meteoro(t, g):
        d = CEU(5.12) - t; n = int(d * SR); e = (np.linspace(.12, 1, n) ** 1.6)[:, None]
        for no, r, k in (('jato_2', np.linspace(.8, 1.5, 30), .8), ('fogo_1', np.linspace(.7, 1.2, 30), .5), ('disparo_2', np.linspace(.95, .4, 30), .5)): x = norm(vari(ambiente(no, min(d * 1.7, 6), .1, .02, .05), r))[:n]; por(X, x * e[: len(x)], t, k * g)
    def impacto(t, g): S('expl_g_2', t, 1.0 * g, d=5, sai=3); S('expl_g_1', t, .9 * g, d=4, sai=2.6); S('sonico_2', t, .8 * g); PI('impacto_2', t, 1.0 * g); PI('impacto_1', t, .8 * g); S('trovao_2', t + .05, .5 * g); por(X, np.stack([grave(4.0, 70, 24, .8)] * 2, 1), t, .5 * g)
    def desaba(t, g): S('predio_1', t, .55 * g, -.15, sai=3); por(X, vari(som('desabe_1'), .75), t + .3, .5 * g, .2); S('tanque_3', t + .7, .28 * g, .25, sai=1.5); [S('pedra_1', t + .9 + k * .33, (.34 - .06 * k) * g, (-1) ** k * .4) for k in range(5)]
    def dash(t, g): PI('sonico_1', t + .03, .5 * g, 0, 1.15); PI('chama_3', t + .1, .75 * g, 0, 1.25); PI('teleporte_1', t + .02, .25 * g, 0, 1.2, .8)
    def carne(t, g): PI('corte_2', t, .5 * g); PI('gosma_1', t + .04, .45 * g, 0, 1.2, .7); PI('metal_2', t, .3 * g); S('faisca_2', t, .3 * g, d=.6)
    def corte(n, r): return lambda t, g: (PI(n, t + .03, .55 * g, 0, r), PI('whoosh_1', t, .3 * g, 0, 1.4, 1.4))
    def segura(t, g): choque(t, 1.0 * g, .62); PI('impacto_2', t, .9 * g); S('expl_l_1', t, .7 * g, d=2, sai=1.4); PI('metal_1', t, .8 * g, 0, .6); d = RC(8.62) - t; AMB('raio_2', d, t + .1, .28 * g, 0, None, 1.0); AMB('raspa_2', d - .1, t + .1, .25 * g, 0, np.linspace(.8, 1.3, 10), .1); por(X, vari(som('leao_1'), .5), RC(8.2), .5 * g)
    def quebra(t, g): S('vidro_2', t, .6 * g); PI('espada_1', t, .9 * g, 0, .72); PI('metal_1', t, .7 * g, 0, .85); PI('trinca_1', t, .8 * g); PI('impacto_1', t, .5 * g); S('faisca_2', t + .02, .4 * g); PI('espadac_3', t + .55, .3 * g, .3, 1.2)
    def drones(t, g): PI('monta_3', t + .15, .4 * g); PI('clunk_2', t + .1, .4 * g); PI('servo_1', t + .3, .35 * g, .2, 1.3, 1.0); d = AR(8.4) - t; AMB('zumbe_1', d, t + .1, .30 * g, -.1, None, 1.0, .3, .5); AMB('zumbe_1', d, t + .2, .22 * g, .25, 1.35, 3.0, .3, .5); [PI('bip_1', t + .35 + k * .085, .22 * g, 0, 2.0, .3) for k in range(4)]
    def tiro(t, g): p = .3 * np.sin(t * 40); PI('tiro_2', t + .03, .42 * g, p, 1.2, .8); PI('expl_m_1' if int(t * 10) % 2 else 'expl_m_2', t + .13, .5 * g, .2, 1.1, 1.2); PI('pedra_1', t + .16, .25 * g, .2, 1.2, .5)
    def poder(t, g): onda(t, .55 * g); PI('chama_3', t + .05, 1.0 * g, 0, .8); PI('chama_1', t, .4 * g, 0, .8); voz('berro_1', t - .1, .55 * g, .70, 0, 1.6); AMB('fogo_1', RC(8.62) - t, t, .30 * g, 0, None, 2.0, .1, .3)
    def fogo(t, g): PI('chama_3', t + .1, .8 * g, 0, .9); AMB('fogo_1', RC(2.6) - t, t, .34 * g, .1, None, 1.0, .3, .05); PI('lamina_2', t, .4 * g, 0, .7)
    def liga(t, g): S('estatica_1', t, .20 * g, d=.7, sai=.4); PI('zap_1', t + .06, .4 * g, 0, .7); [PI('tique_1', t + .2 + k * .06, .2 * g, 0, 1.5, .1) for k in range(7)]; PI('bip_1', t + .55, .3 * g, 0, 1.6, .4); PI('bip_1', t + .74, .4 * g, 0, 2.2, .4); PI('sub_1', t + .1, .5 * g, 0, 1, 1.5)
    def ouro(t, g):                                                                   # o som dourado inteiro (já vem no tempo da cena) + cada gomo de metal encostando de leve
        fora = os.environ.get('ANEL')                                                # ANEL=<wav no tempo da cena> troca o som dourado por outro
        por(X, L.T.ler(fora) if fora else dourado(CE['religa']['gomos'], RE(8.35)), 0, 1.0 * g)
        for k, (l, e) in enumerate(CE['religa']['gomos']): PI('metal_2', e, .10 * g, (-1) ** k * .3, 1.5 + .05 * k, .4); PI('tique_1', e, .12 * g, (-1) ** k * .3, 1.2, .1); PI('pedra_1', l + .1, .10 * g, (-1) ** k * .4, 1.5, .3)
    def fecha(t, g): PI('clunk_1', t, .40 * g, 0, .8); PI('metal_1', t, .26 * g, 0, .6); S('liga_2', t, .22 * g, sai=1.2)
    def pulso(t, g): S('coracao_1', t - .06, 1.0 * g, d=1.0, sai=.3); PI('sub_1', t + .03, .6 * g, 0, .9, 1.0); PI('chama_3', t + .06, .28 * g, 0, .7, .8)
    def nasce(t, g): PI('zap_1', t, .35 * g, 0, .55); PI('chama_3', t + .1, .7 * g, 0, .85); PI('lamina_2', t, .45 * g, 0, .7); AMB('fogo_1', RC(1.3) - t, t, .28 * g, .1, None, 1.0, .8, .2)
    def sinais(t, g): PI('trava_1', t + .02, .2 * g); [PI('bip_1', t + .06 + k * (.16 - .008 * k), (.16 + .02 * k) * g, 0, 1.3 + .12 * k, .2) for k in range(9)]
    def carga(t, g): d = (RE(10.54) if t < 20 else VI(9.7)) - t; n = int(d * SR); x = norm(vari(som('raio_2', 0, 9, .1, .05), np.linspace(.4, 1.6, 30)))[:n]; por(X, x * (np.linspace(.08, 1, len(x)) ** 1.5)[:, None], t, .5 * g); y = norm(vari(ambiente('monta_1', d * 2, 0, .1, .03), np.linspace(.6, 1.8, 20)))[:n]; por(X, y * np.linspace(.1, 1, len(y))[:, None], t, .25 * g)
    def explode(t, g): S('expl_g_1', t, 1.0 * g, .3, d=4, sai=2.6); PI('lataria_3', t, .9 * g, .3, .75); PI('impacto_2', t, .8 * g, .2); S('vidro_1', t + .05, .2 * g, .3); PI('soco_1', t, .6 * g, .2, .6)
    def estrang(t, g): voz('estrangula_3', t, .5 * g, 1.0, .15, 1.4); S('hidra_1', t, .28 * g, 0, d=1.5, sai=.8); PI('servo_3', t + .2, .3 * g, 0, .7)
    def apaga(t, g): PI('desliga_1', t + .1, .5 * g); por(X, vari(som('servo_1'), np.linspace(.9, .25, 20)), t + .05, .30 * g); PI('sub_1', t + .15, .6 * g, 0, .8, 1.6)
    def analisa(t, g): PI('trava_1', t + .02, .25 * g); [PI('bip_1', t + .08 + k * .09, .24 * g, 0, 1.6 + .12 * k, .25) for k in range(4 if t < T0('ceu') else 2)]; PI('clunk_2', t + (.48 if t < T0('ceu') else .55), .4 * g)
    def pisao(t, g): soco(t, 1.0 * g, .7); PI('impacto_2', t, .9 * g); S('expl_l_1', t, .6 * g, d=2, sai=1.3); PI('trinca_3', t + .03, .5 * g, 0, .8); PI('espada_1', t + .05, .35 * g, .2, .8); S('pedra_1', t + .05, .5 * g)
    def garra(t, g): PI('zap_1', t + .05, .5 * g, 0, 1.0); PI('lamina_2', t, .35 * g, 0, .8); PI('whoosh_1', t + .12, .5 * g, 0, 1.1, 1.8); PI('corte_1', t + .14, .5 * g, 0, .7)
    def corre(t, g):
        a, b = (t, TR(.9)) if t < 20 else (t, RC(6.93)); x = 0; q = a
        while q < b: PI('soco_3', q, .22 * g, .2, 1.5, .25); PI('passos_1' if x % 2 else 'passos_2', q, .55 * g, .2, 1.0, .35); q += .20; x += 1
    return {'liga': liga, 'dourado': ouro, 'fecha': fecha, 'pulso': pulso, 'fogo_nasce': nasce, 'sinais': sinais, 'passo_o': lambda t, g: (PI('soco_3', t, .45 * g, -.4, .55), PI('clunk_1', t, .18 * g, -.4, .6), PI('servo_1', t - .2, .12 * g, -.4, .8, .6)), 'lamina_r': lambda t, g: (S('raspa_3', t, .28 * g, .1, d=.9, sai=.4), PI('lamina_1', t + .3, .35 * g, .1, .8)), 'grito_q': gritos, 'carga': carga, 'onda': onda, 'rugido': lambda t, g: rugido(t, g, 1.7 if t < 20 else 1.9), 'rugido_final': lambda t, g: rugido(t, .85 * g, 2.7, .95), 'passos_c': corre, 'vento_1': lambda t, g: PI('whoosh_1', t + .04, .5 * g, 0, 1.1, 2.0), 'vento_2': lambda t, g: PI('whoosh_2', t + .04, .55 * g, 0, .95, 2.2),
     'corte_1': corte('corte_1', .92), 'corte_2': corte('corte_3', .85), 'corte_3': corte('corte_1', .72), 'escudo_1': lambda t, g: (choque(t, .7 * g, .95), PI('escudo_2', t, .45 * g, 0, 1.1, 1.2)), 'escudo_2': lambda t, g: (choque(t, .95 * g, .75), PI('escudo_1', t, .7 * g), S('vidro_luz_1', t + .03, .3 * g), S('expl_l_1', t, .5 * g, d=2, sai=1.2)),
     'soco_1': lambda t, g: soco(t, .85 * g, .9), 'soco_2': lambda t, g: soco(t, .8 * g, .98), 'soco_3': lambda t, g: (soco(t, 1.1 * g, .72), PI('impacto_2', t, .8 * g), S('expl_l_1', t, .6 * g, d=2.2, sai=1.4), S('sonico_2', t, .45 * g)), 'chute_1': lambda t, g: (soco(t, .9 * g, .85), PI('corpo_1', t, .5 * g)), 'chute_2': lambda t, g: (soco(t, .7 * g, 1.05), PI('escudo_2', t, .25 * g, 0, 1.2, 1)),
     'garra': garra, 'rola': lambda t, g: (PI('pano_1', t + .1, .5 * g), PI('corpo_2', t + .12, .5 * g), S('raspa_3', t, .3 * g, d=.9, sai=.4)), 'baque': lambda t, g: (PI('corpo_1', t, .9 * g, -.3, .8), PI('soco_3', t, .6 * g, -.3, .7), por(X, som('raspa_2', .1, 1.1, .03, .5), t + .05, .45 * g, -.35), S('pedra_1', t, .4 * g, -.3), S('desabe_1', t, .25 * g, -.3, d=1.4, sai=.9)),
     'propulsor': lambda t, g: jato(t, g, .75 if t < 40 else CEU(4.1) - t), 'agarra': lambda t, g: (PI('soco_3', t, .7 * g, 0, .9), PI('pano_1', t + .03, .5 * g), PI('clunk_1', t, .5 * g, 0, .8)), 'estrangula': estrang, 'pancada_1': pancada, 'pancada_2': lambda t, g: pancada(t, 1.08 * g), 'explode': explode, 'metal': lambda t, g: (S('tanque_2', t + .1, .5 * g, .3, sai=1.5), PI('metal_2', t, .5 * g, .3, .7)), 'drones': drones, 'tiro': tiro,
     'fumaca': lambda t, g: AMB('fogo_1', (RC(0) if t < T0('reacao') else RC(1.3)) - t, t, .35 * g, .2, None, 5.0, .3, .3), 'olho': lambda t, g: (PI('sub_1', t + .05, .7 * g, 0, 1, 1.5), PI('zap_1', t, .3 * g, 0, .55)), 'fogo_liga': fogo, 'passo': lambda t, g: (PI('passos_1', t, .5 * g), PI('soco_3', t, .3 * g, 0, 1.2)), 'poder': poder, 'dash': dash, 'carne': carne, 'metal_c': lambda t, g: (choque(t, .75 * g, .95), PI('impacto_1', t, .3 * g)),
     'analisa': analisa, 'segura': segura, 'lamina_q': quebra, 'cabecada': lambda t, g: soco(RC(9.5), 1.05 * g, .72), 'sobe': lambda t, g: por(X, vari(som('disparo_2'), np.linspace(.5, 1.1, 20)), t, .4 * g), 'silencio': lambda t, g: por(X, ambiente('vento_1', .9, 3, .1, .3), t, .35 * g), 'meteoro': meteoro, 'impacto': impacto, 'desaba': desaba,
     'brasas': lambda t, g: (AMB('fogo_1', TOT - t - .1, t, .34 * g, .2, None, 8.0, .8, 1.0), AMB('vento_1', TOT - t - .1, t, .22 * g, -.2, None, 6.0, .8, 1.0)), 'passo_p': lambda t, g: (PI('soco_3', t, .6 * g, 0, .6), S('pedra_1', t, .4 * g), PI('clunk_1', t, .3 * g, 0, .6), PI('servo_1', t - .25, .22 * g, 0, .8, .7)), 'arrasto': lambda t, g: (S('raspa_3', t, .35 * g, d=1.1, sai=.5), S('pedra_1', t + .3, .25 * g)), 'pisao': pisao, 'apaga': apaga, 'trovao': lambda t, g: S('trovao_1' if t < VI(11) else 'trovao_3', t, .8 * g, .3)}
if __name__ == '__main__': L.mixar(musica, lambda: L.efeitos(mais, ((T0('arrasta') + .1, T0('arrasta') + .9), (RN(.1), RN(2.2)), (RN(4.3), RN(6.4)), (RC(.6), RC(2.2)), (VI(4.0), VI(6.0)))), 'lutac2')
