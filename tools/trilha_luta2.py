"""TESTE DE LUTA v2 — música original (orquestra gravada, VSCO 2 CE) + efeitos reais (CC0), presos às deixas de material/luta-teste-v2.json. Motor em trilha_luta.py.
uso: python tools/trilha_luta2.py <pasta de trabalho> <pasta do vsco-2-ce> <pasta de sons (+2, 3 e 4)> [musica|mix]"""
import os; os.environ['LUTA'] = 'luta-teste-v2'
import trilha_luta as L; from trilha_luta import *
real = L.real
def musica():
    M = np.zeros((N, 2)); I = {k: [] for k in 'pianoA pianoG celloS baixoS violaS violS cello viol violT trompa trompaS tromb tuba'.split()}
    TK = lambda t, v, ag=0: por(M, taiko(v, ag), t, (.16 + .84 * (v / 118) ** 1.7) * .44, -.14 if ag else .1); BR = lambda t, n=38, d=3.2, g=.5: por(M, metais(n, d), t - .03, g); GO = lambda t, g, d=4.0, go='gongHit_f', k=1.0: por(M, golpe(d, go, k), t, g); CR = lambda t, d, g: por(M, cresc(d), t - d, g)
    OST = [38, 38, 41, 38, 40, 38, 37, 38]; MAU = [26, 26, 27, 26, 26, 29, 27, 26]; TEMA = [(0, 1.5, 62), (1.5, .5, 65), (2, 1.5, 64), (3.5, .5, 58), (4, 1.5, 57), (5.5, .5, 61), (6, 2, 62)]
    def motor(a, b, nb, h, f0, f1, agudo=False, metal=False, B0=OST):
        B = (b - a) / nb
        for k in range(nb * 2):
            t = a + k * B / 2; u = k / (nb * 2); hh = h[int(u * len(h))]; n = B0[k % 8] + (12 if B0 is MAU else 0) + hh; v = f0 + (f1 - f0) * u + (10 if k % 4 == 0 else 0); I['celloS'].append((t, B * .42, n + 12, v)); I['baixoS'].append((t, B * .42, n, v)); I['violaS'] += [(t, B * .2, n + 24, v - 6), (t + B / 4, B * .2, n + 24, v - 20)]
            if agudo: I['violS'] += [(t, B * .22, n + 36, v - 8), (t + B / 4, B * .2, n + 36, v - 24)]
            if k % 4 == 0: TK(t, 100 + 16 * u)
            elif k % 8 in (3, 6, 7): TK(t, 74 + 20 * u, 1)
            if metal and k % 8 == 0: I['tuba'].append((t, B * 3.6, 38 + hh, 100)); I['trompaS'] += [(t, B * .5, 50 + hh, 104), (t, B * .5, 57 + hh, 104)]
        return B
    L0, IM, BU = real('corrida', .24), real('salto', 1.05), real('troca', 2.64); D_ = lambda a: real('dominio', a); R_ = lambda a: real('raio', a); SM, SO = D_(.84), D_(2.885); RA, R2, OL, XC, CO_ = R_(.40), R_(4.72), R_(7.45), R_(10.34), R_(10.74); L2, FI, QB = real('final', .12), real('final', 1.25), real('final', 3.42)
    # ── encarada: tambor chegando; a mira dele trava num golpe seco
    por(M, cama(L0 + .2, (38, 45), 44), 0, 1.0); GO(.05, .5, 4, 'gongHit_mf'); I['violT'] += [(1.6, L0 - 1.7, 74, 44), (1.6, L0 - 1.7, 75, 40)]
    for t, v in [(1.25, 88), (1.45, 60), (2.55, 104), (2.75, 66), (3.5, 92), (3.7, 62), (4.0, 76), (4.35, 106), (4.9, 104), (5.1, 80), (5.3, 96), (5.45, 84), (5.6, 100), (5.75, 90), (5.88, 104), (6.0, 96), (6.1, 112)]: TK(t, v, v < 85)
    BR(2.55, 38, 2, .26); BR(4.92, 39, 2.0, .38); CR(L0, 2.4, .6)
    # ── corrida → salto → troca
    GO(L0, .75, 3); BR(L0, 38, 2.4, .36); motor(L0, IM - .16, 12, [0, 0, -4], 74, 104); CR(IM - .16, 2.2, .5)
    GO(IM, 1.05, 4.5, 'gongHit_fff'); BR(IM, 38, 3, .62); B2 = motor(IM + .02, BU, 12, [0, -4, 1], 92, 116, True, True)
    for a, l, n in TEMA[:5]: t = IM + .02 + a * B2 * 1.5; I['trompa'] += [(t, l * B2 * 1.5, n, 114), (t, l * B2 * 1.5, n - 12, 104)]; I['tromb'].append((t, l * B2 * 1.5, n - 12, 108)); I['viol'].append((t, l * B2 * 1.5, n + 24, 104))
    CR(BU, 1.6, .55); GO(BU, .95, 4, 'gongHit_fff'); BR(BU, 34, 2.8, .5)
    # ── ele some… e volta batendo: três golpes, cada um mais grave
    I['violT'] += [(SM, SO - SM - .25, 86, 46), (SM, SO - SM - .25, 87, 42)]; por(M, cama(2.3, (38, 39), 46), SM - .04, .8); GO(SO, 1.15, 5, 'gongHit_fff'); BR(SO, 33, 2.2, .6); g1, g2 = D_(3.55), D_(4.05); GO(g1, .8, 2.5, 'gongHit_f'); BR(g1, 32, 1.4, .45); GO(g2, 1.1, 4, 'gongHit_fff'); BR(g2, 31, 2.6, .6)
    # ── erguido pelo pescoço: semitons subindo nas cordas, tambor lento feito passo
    a, b = D_(4.72), D_(7.05); por(M, cama(b - a + .6, (31, 32), 60), a, 1.1); q = (b - a) / 6
    for k in range(6): I['violT'] += [(a + k * q, b - a - k * q, 74 + k, 48 + 8 * k)]; I['tuba'].append((a + k * q, q * .8, 26 + (k % 2), 90 + 4 * k)); TK(a + k * q, 84 + 6 * k); TK(a + k * q + q * .5, 60 + 6 * k, 1)
    CR(b, 1.8, .5); t = D_(7.59); GO(t, 1.05, 4.5, 'gongHit_fff'); BR(t, 30, 2.6, .5)
    # ── no chão: piano sozinho; depois o canhão: o tema DELE cresce em marcha
    lv = CE['levanta']['t0']; por(M, cama(4.0, (38, 45), 46), lv - .4, 1.0)
    for a, n, v in [(.15, 74, 60), (.70, 77, 54), (1.25, 76, 58)]: I['pianoA'].append((lv + a, 2.6, n, v))
    I['pianoG'].append((lv + 1.4, 3, 26, 96)); GO(lv + 1.4, .42, 3, 'gongHit_mf'); I['cello'] += [(lv + 1.4, 1.1, 50, 74), (lv + 2.5, 1.2, 53, 84)]
    ca = lv + 3.75; BR(ca, 26 + 12, 2.6, .42); motor(ca, RA - .12, 10, [0, 1, 3], 66, 116, False, True, MAU); I['violT'] += [(ca, RA - ca - .15, 74, 50), (ca + 1.2, RA - ca - 1.35, 75, 62), (ca + 2.4, RA - ca - 2.55, 80, 78)]
    k = 0; t = lv + 5.4
    while t < RA - .14: TK(t, 74 + 42 * (t - lv - 5.4) / (RA - lv - 5.4), k % 2); t += .36 - .24 * (t - lv - 5.4) / (RA - lv - 5.4); k += 1
    CR(RA - .1, 3.4, .66)
    # ── O BAFO: metal grave em segundas menores, compasso pesado (é a música DELE)
    GO(RA, 1.3, 6, 'gongHit_fff'); BR(RA, 38, 4.0, .72); BR(RA + .04, 26 + 12, 4.0, .4); motor(RA, R2, 8, [0, 1, 0, 3], 104, 118, False, True, MAU); q = (R2 - RA) / 8
    for a, l, n in [(0, 2, 50), (2, 2, 51), (4, 2, 50), (6, 1, 56), (7, 1, 55)]: t = RA + a * q; I['tromb'] += [(t, l * q, n, 118), (t, l * q, n - 12, 116)]; I['trompa'] += [(t, l * q, n + 12, 116), (t, l * q, n + 13, 96)]; I['tuba'].append((t, l * q, n - 12, 112))
    CR(R2, 1.6, .5); GO(R2, 1.25, 5, 'gongHit_fff'); BR(R2, 33, 3.4, .72); a, b = R2 + .02, R_(6.55); motor(a, b, 4, [3, 1], 112, 84, False, False, MAU)
    # quase apaga: só um fio de violino e o coração
    I['violT'] += [(R_(6.4), OL - R_(6.4) - .05, 86, 50), (R_(6.4), OL - R_(6.4) - .05, 87, 44)]
    # o olho acende: piano, violoncelo… e o tema dele por inteiro, um degrau a cada passo
    I['pianoG'].append((OL, 3, 26, 108)); I['pianoA'].append((OL, 2.6, 74, 74)); GO(OL, .6, 3, 'gongHit_mf'); q = (XC - .1 - OL) / 8
    for k, (a, l, n) in enumerate(TEMA):
        t = OL + a * q; l *= q; v = 84 + 5.5 * k; I['cello'] += [(t, l, n - 12, v)]; I['viol'] += [(t, l, n + 12, v)]; I['trompa'] += [(t, l, n, v - 4)]
        if a >= 3.5: I['viol'].append((t, l, n + 24, v)); I['tromb'] += [(t, l, n - 12, v), (t, l, n, v - 12)]; I['trompa'].append((t, l, n - 12, v))
    s0 = R_(8.1); motor(s0, XC - .1, 6, [0, 0, -4], 84, 118, True, True)
    for x, g in ((8.56, .6), (9.26, .75), (9.86, .9)): GO(R_(x), g, 2.4, 'gongHit_f', .7); BR(R_(x), 38, 1.0, .3 * g + .1)
    CR(XC - .06, 2.6, .66); GO(XC, 1.3, 5, 'gongHit_fff'); BR(XC, 38, 3.4, .72); GO(CO_, 1.0, 4, 'gongHit_fff'); BR(CO_, 34, 3.0, .5)
    # a cidade caindo lá atrás: acorde aberto, largo, sumindo
    t = R_(11.0); d = L2 - t - .5; I['viol'] += [(t, d, 74, 78), (t, d, 69, 70)]; I['cello'] += [(t, d, 50, 80)]; I['trompa'] += [(t, d * .7, 57, 74), (t, d * .7, 62, 78)]; por(M, cama(d + .6, (38, 45), 54), t, 1.0); CR(L2, 1.4, .4)
    # ── último choque… e silêncio
    motor(L2, FI - .02, 4, [0], 108, 118, True, True); CR(FI, 1.7, .62); GO(FI, 1.25, 6, 'gongHit_fff'); BR(FI, 38, 3.4, .6)
    I['pianoA'] += [(FI + 1.25, 3, 81, 56), (FI + 1.8, 3, 74, 50)]; GO(QB, .8, 4, 'gongHit_f'); BR(QB, 33, 3, .5); b = real('final', 4.6); por(M, cama(TOT - b, (38, 45), 48), b - .3, 1.0); I['cello'] += [(b, 2.0, 50, 78), (b + 2.0, 1.9, 53, 70)]
    for a, n, v in [(.3, 74, 58), (.85, 77, 52), (1.4, 76, 56), (2.0, 70, 50)]: I['pianoA'].append((b + a, 2.6, n, v))
    fz = CE['final']['t0'] + 8.95; CR(fz, 2.0, .45); GO(fz, .9, 2, 'gongHit_f'); BR(fz - .02, 38, 1.4, .5)
    PR = dict(pianoA=('piano', .46, 0, .75), pianoG=('piano', .34, -.1, .6), celloS=('celloS', .50, .25, .22), baixoS=('baixoS', .40, .3, .15), violaS=('violaS', .30, .1, .25), violS=('violS', .24, -.3, .3), cello=('cello', .38, .2, .4), viol=('viol', .34, -.3, .45), violT=('violT', .20, -.2, .5), trompa=('trompa', .50, -.25, .5), trompaS=('trompaS', .34, -.25, .4), tromb=('tromb', .42, .25, .35), tuba=('tuba', .34, .1, .3))
    for k, ns in I.items():
        if not ns: continue
        nome, g_, pan, rv = PR[k]; y = np.zeros((N, 2)); por(y, O.naipe(nome, ns, N), 0, 1, pan); y = rev(y, SALAO, rv); a = np.abs(y).max(1); r = np.percentile(a[a > a.max() * .06], 97) + 1e-9; print(f'{k:7} notas {len(ns):4}', flush=True); M += y / r * g_ * .5
    t = np.arange(N) / SR; k = np.ones(N)
    for a, b_, piso in [(IM - .13, IM, .0), (SM, D_(1.7), .45), (SO - .22, SO - .01, .0), (D_(7.59) + 1.1, lv, .35), (RA - .11, RA, .0), (R_(6.55), OL - .02, .22), (XC - .07, XC, .0), (FI + .55, FI + 1.2, .12)]: k = np.minimum(k, 1 - (1 - piso) * np.clip((t - a) / .08, 0, 1) * np.clip((b_ - t) / .015 + 1, 0, 1))
    return M * k[:, None]
def mais(X, S, PI, choque):
    R_ = lambda a: real('raio', a); m = lambda x: filt(filt(x, 'low', 2400, 1), 'high', 140, 1)                       # voz por dentro da máscara
    def voz(n, t, g, r=1.0, a=0, d=None, pan=-.1): por(X, norm(rev(m(vari(som(n, a, d), r)), SALA, .18)), t, g, pan)
    def raio(t, g):
        a, b, c, f = t, R_(4.7), R_(5.4), R_(10.74); d = f - a; n = int(d * SR); u = np.arange(n) / SR + a
        env = np.interp(u, [a, b, b + .1, c, R_(6.6), R_(7.4), R_(7.5), R_(8.4), R_(10.3), f], [.72, .66, 1.15, .95, .40, .26, .55, .66, 1.05, .95])[:, None]
        for n_, ini, r, k, p in (('raio_2', 1.0, None, .26, .12), ('raio_2', 2.0, .5, .40, -.1), ('raio_3', .5, None, .30, -.3), ('monta_1', 0, .5, .26, .1)):
            x = ambiente(n_, d * (r or 1) + .1, ini, .02, .06); x = vari(x, r) if r else x; x = norm(x[:n]); por(X, x * env[: len(x)], t, k * g, p)
        s = np.sin(2 * np.pi * np.cumsum(34 + 3 * np.sin(2 * np.pi * 5.3 * np.arange(n) / SR)) / SR); por(X, np.stack([np.tanh(1.6 * s)] * 2, 1) * env, t, .20 * g); S('expl_g_1', t, .75 * g, d=3.4, sai=2.4); S('sonico_2', t, .7 * g)
    def carga(t, g):
        d = R_(.36) - t; n = int(d * SR); x = vari(som('raio_2', 0, 9, .3, .05), np.linspace(.3, 1.15, 40)); x = np.tile(x, (int(np.ceil(n / len(x))), 1))[:n]; por(X, x * (np.linspace(.05, 1, n) ** 1.7)[:, None], t, .5 * g, .15); y = norm(ambiente('monta_1', d, 0, .3, .03)); por(X, y * (np.linspace(.1, 1, n) ** 1.4)[: len(y), None], t, .16 * g, .2)
        k = 0; q = t + 1.0
        while q < t + d - .1: PI('zap_1', q, .10 + .16 * (q - t) / d, .1, .9 + .5 * (q - t) / d, .5); q += .5 - .38 * (q - t) / d
    def desvio(t, g): por(X, norm(vari(som('sonico_1'), .7)), t, .5 * g); PI('espada_3', t, .6 * g, -.1, .7)
    return {
     'hud': lambda t, g: [S('trava_1', t + .02, .16 * g, .1, d=.95, sai=.05), PI('bip_1', t + .06, .22 * g, 0, 1.5)], 'trava': lambda t, g: [PI('bip_1', t + k * .085, .26 * g, 0, 2.0, .3) for k in range(3)] + [PI('clunk_2', t, .3 * g)],
     'solta': lambda t, g: [PI('servo_1', t + .15, .4 * g, .3, 1.3, 1.0), PI('servo_2', t + .4, .35 * g, -.2, 1.5, .8), S('monta_3', t, .35 * g, .1, d=.9)],
     'tiro': lambda t, g: [PI('tiro_2', t + .04, .34 * g, .35, 1.25, .8), PI('expl_m_1', t + .14, .30 * g, -.2, 1.25, .8), PI('pedra_1', t + .16, .22 * g, -.2, 1.2, .5)],
     'escudo': lambda t, g: [PI('escudo_2', t, .42 * g, .1, 1.1, 1.2), PI('vidro_luz_1', t + .02, .18 * g, .1, 1.3)], 'escudo_q': lambda t, g: [PI('escudo_1', t, .6 * g, .1), S('vidro_2', t, .5 * g, .1), S('vidro_luz_2', t + .05, .4 * g, .1), S('curto_2', t, .3 * g, .1, d=.8)],
     'garra': lambda t, g: [PI('zap_1', t + .05, .35 * g, .2, 1.2), PI('lamina_2', t + .05, .35 * g, .2, .8)], 'garra_c': lambda t, g: [PI('corte_2', t, .6 * g, 0, .85), PI('zap_1', t, .5 * g, 0, .8), PI('soco_2', t, .6 * g, 0, .8), PI('impacto_1', t, .45 * g), voz('gemido_1', t + .05, .5 * g, .95)],
     'soco': lambda t, g: [PI('soco_3', t, 1.0 * g, 0, .8), PI('soco_2', t, .8 * g, 0, .75), PI('impacto_1', t, .7 * g), S('expl_l_1', t, .5 * g, d=2.2, sai=1.4), voz('gemido_2', t - .75, .5 * g, .8, 0, 1.6)],
     'cabecada': lambda t, g: [PI('soco_1', t, 1.0 * g, 0, .6), PI('impacto_2', t, .8 * g), PI('soco_3', t, 1.2 * g, 0, .75), PI('impacto_1', t, .8 * g), voz('gemido_3', t + .22, .32 * g, .72)], 'trinca': lambda t, g: [PI('trinca_1', t + .02, .7 * g, -.1), PI('trinca_2', t, .6 * g, -.1, .9), PI('trinca_3', t + .09, .5 * g, -.1, .8)],
     'agarra': lambda t, g: [PI('soco_3', t, .6 * g, 0, .9), PI('pano_1', t + .03, .4 * g), PI('clunk_1', t, .5 * g, .1, .8)], 'servo': lambda t, g: [S('hidra_1', t - .05, .32 * g, .15, d=1.5, sai=.8), PI('servo_3', t + .2, .3 * g, .15, .7)],
     'engasga': lambda t, g: voz('estrangula_3', t, .55 * g, 1.0, .15, 1.2), 'engasga2': lambda t, g: voz('estrangula_3', t, .5 * g, .97, 5.0, 1.4),
     'monta': lambda t, g: [S('monta_3', t, .7 * g, .15), PI('hidra_2', t + .35, .5 * g, .15, .8), PI('clunk_1', t + .55, .7 * g, .1, .7), PI('clunk_2', t + .8, .7 * g, .1, .6), PI('metal_2', t + .8, .4 * g, .1, .6)], 'carga_longa': carga, 'raio': raio,
     'raspa': lambda t, g: [por(X, norm(ambiente('raspa_2', 2.7, .1, .03, .3)), t, .42 * g, -.2), por(X, norm(ambiente('desabe_1', 2.6, .1, .1, .6)), t, .22 * g, -.2)] if t > 30 else por(X, som('raspa_2', .1, real('troca', 3.75) - t, .03, .35), t, .45 * g, -.1),
     'raio2': lambda t, g: [PI('impacto_2', t, 1.0 * g), PI('impacto_1', t, .8 * g), S('expl_g_2', t, .8 * g, d=3.5, sai=2.4), S('sonico_2', t, .7 * g), PI('lataria_1', t + .1, .5 * g, -.3, .6)], 'desaba': lambda t, g: [S('tanque_2', t, .55 * g, -.25, sai=1.5), S('lataria_2', t + .2, .4 * g, -.3), S('hidra_3', t, .3 * g, -.2, d=1.5), por(X, vari(som('desabe_1'), .8), t + .6, .4 * g, -.2)],
     'abafa': lambda t, g: por(X, np.stack([grave(3.0, 60, 28, 1.0)] * 2, 1), t, .4 * g), 'passo': lambda t, g: [PI('soco_3', t, .8 * g, -.2, .6), S('pedra_1', t, .55 * g, -.2), PI('impacto_1', t, .4 * g, -.2, .8), voz('forca_2', t - .06, .42 * g, .95, {0: 0.05, 1: .62, 2: 2.82}[min(2, max(0, round((t - R_(8.56)) / .68)))], .55)],
     'grito': lambda t, g: [voz('berroc_2', t, .75 * g, .72), voz('berroc_2', t + .02, .4 * g, .60)], 'choque': lambda t, g: [choque(t, .85 * g, .82), S('expl_l_1', t, .4 * g, d=2, sai=1.2), PI('soco_1', t, .5 * g, 0, .7)] + ([desvio(t, g)] if t > 30 else [voz('berroc_3', t - .42, .4 * g, .8, .1, .9)]),
     'canhao_q': lambda t, g: [S('expl_g_1', t, .8 * g, .2, d=3.5, sai=2.4), S('curto_1', t, .5 * g, .2), S('vidro_1', t, .35 * g, .2), PI('metal_1', t + .1, .5 * g, .2, .6), por(X, vari(som('monta_1', 0, 3), np.linspace(1, .2, 20)), t, .35 * g, .2)],
     'predio': lambda t, g: [S('predio_1', t - .3, .75 * g, -.1, sai=3), por(X, vari(som('predio_3'), .6), t, .45 * g, 0)], 'arfa': lambda t, g: [por(X, norm(m(som('arfa_1', 0, 3.0, .1, .6))), t, .34 * g, .1)]}
if __name__ == '__main__': L.mixar(musica, lambda: L.efeitos(mais, ((CE['levanta']['t0'] + .3, CE['levanta']['t0'] + 2.6), (real('final', 4.8), real('final', 6.2)))), 'luta2')
