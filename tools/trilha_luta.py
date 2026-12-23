"""TESTE DE LUTA Quazin × Oliveira — música original (orquestra gravada, VSCO 2 CE) + efeitos reais (CC0), presos às deixas de material/luta-teste.json (exportado de videos/190-teste-luta/cenas.js).
uso: python tools/trilha_luta.py <pasta de trabalho> <pasta do vsco-2-ce> <pasta de sons (usa também <pasta>2 e <pasta>3)> [musica|mix]"""
import sys, os, json
_mod = sys.argv[4] if len(sys.argv) > 4 else 'mix'; sys.path.insert(0, os.path.dirname(__file__)); import trilha_ep2_v2 as T; from trilha_ep2_v2 import *
D, VSCO, SONS = sys.argv[1:4]; J = json.load(open(os.path.join(os.path.dirname(__file__), f"../material/{os.environ.get('LUTA', 'luta-teste')}.json"))); TOT = J['dur']; N = int((TOT + 1) * SR); CE = {c['nome']: c for c in J['cenas']}
T.arq = lambda n: next(f for f in (f'{SONS}{k}/{n}.mp3' for k in ('', '2', '3', '4')) if os.path.exists(f)); arq = T.arq
def real(c, a):                                           # tempo de ação da cena → segundo do filme (mesma conta do cenas.js)
    c = CE[c]; R = c['ritmo']; t = 0; ac = 0
    for i, (t0, v) in enumerate(R):
        t1 = R[i + 1][0] if i + 1 < len(R) else 1e9
        if ac + (t1 - t0) * v >= a: return c['t0'] + t0 + (a - ac) / v
        ac += (t1 - t0) * v
def musica():
    M = np.zeros((N, 2)); I = {k: [] for k in 'pianoA pianoG celloS baixoS violaS violS cello viol violT trompa trompaS tromb tuba'.split()}
    TK = lambda t, v, ag=0: por(M, taiko(v, ag), t, (.16 + .84 * (v / 118) ** 1.7) * .44, -.14 if ag else .1); BR = lambda t, n=38, d=3.2, g=.5: por(M, metais(n, d), t - .03, g); GO = lambda t, g, d=4.0, go='gongHit_f', k=1.0: por(M, golpe(d, go, k), t, g); CR = lambda t, d, g: por(M, cresc(d), t - d, g)
    OST = [38, 38, 41, 38, 40, 38, 37, 38]; TEMA = [(0, 1.5, 62), (1.5, .5, 65), (2, 1.5, 64), (3.5, .5, 58), (4, 1.5, 57), (5.5, .5, 61), (6, 2, 62)]
    L0, IM, BU = real('corrida', .24), real('salto', 1.05), real('troca', 2.64); SO, RA, XC = real('sumico', 2.885), real('raio', .14), real('raio', 4.43); L2, FI, QB = real('final', .12), real('final', 1.25), real('final', 3.42)
    # ── encarada: o tambor chega perto; dois metais secos quando ele solta as lâminas
    por(M, cama(L0 + .2, (38, 45), 44), 0, 1.0); GO(.05, .5, 4, 'gongHit_mf'); I['violT'] += [(1.6, L0 - 1.7, 74, 44), (1.6, L0 - 1.7, 75, 40)]
    for t, v in [(1.25, 88), (1.45, 60), (2.55, 104), (2.75, 66), (3.6, 96), (3.8, 72), (4.0, 100), (4.4, 84), (4.6, 92), (4.8, 100), (5.0, 106), (5.1, 80), (5.2, 110), (5.3, 90)]: TK(t, v, v < 85)
    BR(2.55, 38, 2, .26); BR(4.05, 39, 2.2, .34); CR(L0, 2.6, .6)
    # ── corrida → salto → troca: ostinato cheio, um pouco mais rápido depois do primeiro choque
    def motor(a, b, nb, h, f0, f1, agudo=False, metal=False):
        B = (b - a) / nb
        for k in range(nb * 2):
            t = a + k * B / 2; u = k / (nb * 2); hh = h[int(u * len(h))]; n = OST[k % 8] + hh; v = f0 + (f1 - f0) * u + (10 if k % 4 == 0 else 0); I['celloS'].append((t, B * .42, n + 12, v)); I['baixoS'].append((t, B * .42, n, v)); I['violaS'] += [(t, B * .2, n + 24, v - 6), (t + B / 4, B * .2, n + 24, v - 20)]
            if agudo: I['violS'] += [(t, B * .22, n + 36, v - 8), (t + B / 4, B * .2, n + 36, v - 24)]
            if k % 4 == 0: TK(t, 100 + 16 * u)
            elif k % 8 in (3, 6, 7): TK(t, 74 + 20 * u, 1)
            if metal and k % 8 == 0: I['tuba'].append((t, B * 3.6, 38 + hh, 100)); I['trompaS'] += [(t, B * .5, 50 + hh, 104), (t, B * .5, 57 + hh, 104)]
        return B
    GO(L0, .75, 3); BR(L0, 38, 2.4, .36); motor(L0, IM - .16, 12, [0, 0, -4], 74, 104); CR(IM - .16, 2.2, .5)
    GO(IM, 1.05, 4.5, 'gongHit_fff'); BR(IM, 38, 3, .62); B2 = motor(IM + .02, BU, 12, [0, -4, 1], 92, 116, True, True)
    for a, l, n in TEMA[:5]: t = IM + .02 + a * B2 * 1.5; I['trompa'] += [(t, l * B2 * 1.5, n, 114), (t, l * B2 * 1.5, n - 12, 104)]; I['tromb'].append((t, l * B2 * 1.5, n - 12, 108)); I['viol'].append((t, l * B2 * 1.5, n + 24, 104))
    CR(BU, 1.6, .55); GO(BU, .95, 4, 'gongHit_fff'); BR(BU, 34, 2.8, .5)
    # ── ele some: quase nada. Só uma segunda menor lá em cima e o coração (que está nos efeitos)
    I['violT'] += [(real('sumico', .84), SO - real('sumico', .84) - .25, 86, 46), (real('sumico', .84), SO - real('sumico', .84) - .25, 87, 42)]; por(M, cama(2.3, (38, 39), 46), real('sumico', .8), .8); GO(SO, 1.15, 5, 'gongHit_fff'); BR(SO, 33, 3.0, .6)
    # ── no chão: piano sozinho, violoncelo; a subida até o raio
    lv = CE['levanta']['t0']; por(M, cama(5.2, (38, 45), 46), lv - .4, 1.0)
    for a, n, v in [(.2, 74, 60), (.75, 77, 54), (1.3, 76, 58)]: I['pianoA'].append((lv + a, 2.6, n, v)); 
    ol = real('levanta', 1.62); I['pianoG'].append((ol, 3, 26, 96)); GO(ol, .42, 3, 'gongHit_mf'); I['cello'] += [(ol, 1.3, 50, 74), (ol + 1.3, 1.2, 53, 84), (ol + 2.5, 1.0, 52, 96), (ol + 3.4, .8, 58, 108)]; I['trompa'] += [(ol + 1.3, 1.2, 57, 70), (ol + 2.5, 1.7, 58, 92)]
    k = 0; t = lv + 2.8
    while t < RA - .08: TK(t, 66 + 50 * (t - lv - 2.8) / (RA - lv - 2.8), k % 2); t += .42 - .26 * (t - lv - 2.8) / (RA - lv - 2.8); k += 1
    CR(RA, 4.2, .62)
    # ── o raio: tema CHEIO; cada passo dele leva um golpe
    GO(RA, 1.05, 5, 'gongHit_fff'); BR(RA, 38, 3.6, .6); q = motor(RA, XC, 10, [0, 0, -4, 1], 98, 116, True, True) * 10 / 8
    for a, l, n in TEMA: t = RA + a * q; l *= q; I['trompa'] += [(t, l, n, 118), (t, l, n - 12, 112)]; I['tromb'] += [(t, l, n - 12, 118), (t, l, n, 100)]; I['viol'] += [(t, l, n + 24, 114), (t, l, n + 12, 108)]; I['cello'].append((t, l, n - 12, 108))
    for x in (2.36, 2.97, 3.5): GO(real('raio', x), .5, 2, 'gongHit_mf', .5)
    CR(XC, 1.3, .5); GO(XC, 1.1, 4, 'gongHit_fff'); BR(XC, 38, 2.6, .55)
    # ── último choque: quatro tempos… e silêncio
    motor(L2, FI - .02, 4, [0], 108, 118, True, True); CR(FI, 1.7, .62); GO(FI, 1.25, 6, 'gongHit_fff'); BR(FI, 38, 3.4, .6)
    I['pianoA'] += [(FI + 1.25, 3, 81, 56), (FI + 1.8, 3, 74, 50)]; GO(QB, .8, 4, 'gongHit_f'); BR(QB, 33, 3, .5); b = real('final', 4.6); por(M, cama(TOT - b, (38, 45), 48), b - .3, 1.0); I['cello'] += [(b, 2.0, 50, 78), (b + 2.0, 1.9, 53, 70)]
    for a, n, v in [(.3, 74, 58), (.85, 77, 52), (1.4, 76, 56), (2.0, 70, 50)]: I['pianoA'].append((b + a, 2.6, n, v))
    fz = CE['final']['t0'] + 8.75; CR(fz, 2.0, .45); GO(fz, .9, 2, 'gongHit_f'); BR(fz - .02, 38, 1.4, .5)
    PR = dict(pianoA=('piano', .46, 0, .75), pianoG=('piano', .34, -.1, .6), celloS=('celloS', .50, .25, .22), baixoS=('baixoS', .40, .3, .15), violaS=('violaS', .30, .1, .25), violS=('violS', .24, -.3, .3), cello=('cello', .38, .2, .4), viol=('viol', .34, -.3, .45), violT=('violT', .20, -.2, .5), trompa=('trompa', .50, -.25, .5), trompaS=('trompaS', .34, -.25, .4), tromb=('tromb', .42, .25, .35), tuba=('tuba', .34, .1, .3))
    for k, ns in I.items():
        if not ns: continue
        nome, g_, pan, rv = PR[k]; y = np.zeros((N, 2)); por(y, O.naipe(nome, ns, N), 0, 1, pan); y = rev(y, SALAO, rv); a = np.abs(y).max(1); r = np.percentile(a[a > a.max() * .06], 97) + 1e-9; print(f'{k:7} notas {len(ns):4}', flush=True); M += y / r * g_ * .5
    t = np.arange(N) / SR; k = np.ones(N)
    for a, b_, piso in [(IM - .13, IM, .0), (real('sumico', .84), real('sumico', 1.7), .45), (SO - .22, SO - .01, .0), (SO + 1.6, lv, .4), (RA - .10, RA, .0), (FI + .55, FI + 1.2, .12)]: k = np.minimum(k, 1 - (1 - piso) * np.clip((t - a) / .08, 0, 1) * np.clip((b_ - t) / .015 + 1, 0, 1))
    return M * k[:, None]
def efeitos(mais=None, respira=((23.4, 25.0), (39.3, 40.6))):    # mais(X, S, PI, choque) → dicionário de deixas novas (v2)
    X = np.zeros((N, 2)); S = lambda n, t, g, pan=0, **k: por(X, som(n, **k), t, g, pan); G = lambda a, b=None: (lambda x: vari(x, a)); PI = lambda n, t, g, pan=0, r=1.0, d=None: pico_em(X, vari(som(n, 0, d), r), t, g, pan)
    por(X, ambiente('vento_1', TOT, 0, .5, .3), 0, .16); por(X, ambiente('fogo_1', TOT, 0, .5, .3), 0, .07, -.3)
    pan = {'encarada': -.2, 'sumico': 0}
    def passos(t0, t1, passo, g, p0, p1):                 # um pé por vez, na cadência MEDIDA da corrida (meia passada = 1,885 m)
        x = ler(arq('corre_2'))[: int(.16 * SR)]; k = 0; t = t0
        while t < t1: PI('soco_3', t, g * .35, p0 + (p1 - p0) * (t - t0) / (t1 - t0), 1.5 + .1 * (k % 2), .25); PI('passos_1' if k % 2 else 'passos_2', t, g, p0 + (p1 - p0) * (t - t0) / (t1 - t0), 1.0, .35); t += passo; k += 1
    def choque(t, g, r=1.0, p=0): PI('espada_1', t, g, p, r); PI('espadac_3', t, g * .7, p, r * .8); PI('metal_1', t, g * .35, p, r); S('faisca_2', t, g * .3, p, d=.6)
    R1 = {
     'lamina_1': lambda t, g: S('lamina_1', t, .55 * g, -.3), 'lamina_2': lambda t, g: S('lamina_2', t, .5 * g, .1), 'olhos': lambda t, g: (PI('sub_1', t + .05, .5 * g, 0, 1.0, 1.5), PI('zap_1', t, .30 * g, -.1, .6)),
     'rosnado_1': lambda t, g: (S('rosnado_1', t, .75 * g, .15), por(X, vari(som('rosnado_2'), .7), t, .45 * g, .15)), 'rosnado_2': lambda t, g: S('rosnado_2', t, .6 * g, .2, d=1.4), 'rosnado_3': lambda t, g: (S('rosnado_3', t, .8 * g, .1), por(X, vari(som('rosnado_1'), .66), t + .05, .6 * g, .1)),
     'vibra': lambda t, g: por(X, som('vibra_1', 2, 1.3, .4, .3), t, .30 * g, .2), 'arranca': lambda t, g: (PI('soco_3', t, .5 * g, -.2, .8), PI('corte_1', t + .06, .4 * g, -.1, .7)),
     'passos': lambda t, g: passos(t, CE['corrida']['t0'] + 2.0, .355, .5 * g, -.3, .2), 'passos_c': lambda t, g: passos(t, t + (.3 if t < 20 else .75), .355, .5 * g, -.3, 0),
     'disparo': lambda t, g: (S('disparo_1', t - .05, .55 * g, .4), PI('zap_1', t, .25 * g, .4)), 'expl_a': lambda t, g: (S('expl_m_1', t, .75 * g, -.35, d=2.4, sai=1.2), S('pedra_1', t + .1, .5 * g, -.3)), 'expl_b': lambda t, g: (S('expl_m_2', t, .75 * g, -.1, d=2.4, sai=1.2), S('pedra_1', t + .12, .5 * g, -.1)),
     'zunido': lambda t, g: por(X, vari(som('disparo_2'), np.concatenate([np.linspace(.62, .55, 20), np.linspace(.5, .32, 30)])), t - .25, .6 * g, -.2), 'capa': lambda t, g: PI('pano_1', t + .1, .4 * g, 0, 1, 1.0),
     'corte_1': lambda t, g: PI('corte_1', t + .04, .42 * g, -.1, .95), 'corte_2': lambda t, g: PI('corte_3', t + .04, .42 * g, .1, .85), 'choque': lambda t, g: (choque(t, .85 * g, .82), S('expl_l_1', t, .4 * g, d=2, sai=1.2), PI('soco_1', t, .5 * g, 0, .7)), 'choque_b': lambda t, g: choque(t, .7 * g, 1.0, .15), 'choque_c': lambda t, g: choque(t, .7 * g, 1.12, .2),
     'grave': lambda t, g: por(X, np.stack([grave(2.6, 95, 30, 1.7)] * 2, 1), t, .55 * g), 'pedra': lambda t, g: (S('desabe_1', t, .45 * g, d=1.8, sai=1.0), S('pedra_1', t, .5 * g)), 'pouso': lambda t, g: (PI('corpo_1', t, .55 * g), PI('soco_3', t, .3 * g, 0, .8)),
     'carne': lambda t, g: (PI('corte_2', t, .4 * g, .2), PI('gosma_1', t + .05, .5 * g, .2, 1.2, .7), choque(t, .4 * g, 1.3, .2)), 'onda': lambda t, g: (S('sonico_2', t, .8 * g, .1), S('expl_l_2', t, .45 * g, d=2.4, sai=1.4)),
     'raspa': lambda t, g: por(X, som('raspa_2', .1, real('troca', 3.75) - t, .03, .35), t, .45 * g, -.1), 'raspa_c': lambda t, g: (S('raspa_3', t, .4 * g, .2), PI('corre_2', t + .15, .3 * g, .2)),
     'carga': lambda t, g: por(X, norm(vari(som('teleporte_2', .2, 2.5), np.linspace(.6, 1.8, 30)))[: int(.6 * SR)] * np.linspace(0, 1, int(.6 * SR))[:, None], t, .5 * g, .2), 'some': lambda t, g: (S('sonico_1', t, .6 * g, .3), por(X, vari(som('teleporte_1'), .7), t - .1, .5 * g, .3)),
     'atras': lambda t, g: (por(X, chegada_()[int(.9 * SR): int(2.7 * SR)], t - .9, .75 * g, -.65)), 'aparece': lambda t, g: (S('sonico_1', t, .7 * g, .1), PI('zap_1', t, .4 * g, .1)),
     'coracao': lambda t, g: S('coracao_1', t, .9 * g, d=1.6, sai=.4), 'soco': lambda t, g: (PI('soco_3', t, 1.0 * g, 0, .8), PI('soco_2', t, .8 * g, 0, .75), PI('impacto_1', t, .7 * g), S('expl_l_1', t, .5 * g, d=2.2, sai=1.4)), 'voo': lambda t, g: por(X, vari(som('disparo_2'), np.linspace(.8, .5, 20)), t - .1, .5 * g, -.3),
     'lataria': lambda t, g: (PI('lataria_3', t, .9 * g, -.4, .75), PI('soco_1', t, .8 * g, -.4, .6), PI('metal_2', t, .5 * g, -.4, .7), S('vidro_1', t + .05, .15 * g, -.4)), 'lona': lambda t, g: S('lona_1', t, .3 * g, -.4, d=1.2),
     'carga_longa': lambda t, g: (lambda d: (por(X, vari(som('raio_2', 0, 8, .3, .05), np.linspace(.35, 1.1, 40))[: int(d * SR)] * (np.linspace(.05, 1, int(d * SR)) ** 1.6)[:, None], t, .45 * g, .15), por(X, ambiente('eletrico_1' if os.path.exists(f'{SONS}3/eletrico_1.mp3') else 'curto_1', d, 0, .4, .03), t, .16 * g, .2)))(real('raio', .10) - t),
     'raio': lambda t, g: (lambda d: (por(X, ambiente('raio_2', d, 1.0, .02, .06), t, .30 * g, .1), por(X, vari(ambiente('raio_2', d * .6, 2.0, .02, .06), .55), t, .34 * g, -.1), por(X, ambiente('raio_3', d, .5, .02, .06), t, .40 * g, -.3), S('expl_g_1', t, .5 * g, d=3, sai=2)))(real('raio', 4.43) - t),
     'passo': lambda t, g: (PI('soco_3', t, .7 * g, -.2, .6), S('pedra_1', t, .5 * g, -.2)), 'final': lambda t, g: (choque(t, 1.0 * g, .7), S('expl_g_2', t, .8 * g, d=4.5, sai=3), S('sonico_2', t, .7 * g), PI('impacto_2', t, .8 * g)),
     'quebra': lambda t, g: (S('vidro_2', t, .7 * g, -.2), S('vidro_luz_1', t + .03, .5 * g, -.2), S('curto_1', t, .4 * g, -.2, d=1.2), por(X, vari(som('servo_1'), np.linspace(1, .4, 20)), t + .2, .3 * g, -.2)), 'joelho': lambda t, g: (PI('clunk_1', t, .7 * g, -.2, .7), PI('soco_3', t, .4 * g, -.2, .7))}
    if mais: R1.update(mais(X, S, PI, choque))
    falta = {e[1] for e in J['eventos']} - set(R1) - {'vento'}; assert not falta, falta
    for t, n, g, c in J['eventos']:
        if n != 'vento': R1[n](t, g)
    for a, b in respira: por(X, ambiente('respira_1', b - a, 0, .2, .3), a, .28, -.1)   # ofegante por dentro da máscara
    return rev(X, SALA, .10)
def chegada_(): T.SONS = SONS; return T.chegada()
def mixar(musica, efeitos, pre='luta'):
    T.SONS = SONS
    if _mod == 'musica' or not os.path.exists(f'{D}/{pre}_musica.wav'): sf.write(f'{D}/{pre}_musica.wav', musica().astype(np.float32), SR, subtype='FLOAT')
    if _mod == 'musica': sys.exit()
    m = sf.read(f'{D}/{pre}_musica.wav')[0]; e = efeitos(); en = np.abs(e).max(1); j = int(.03 * SR); en = np.maximum.reduceat(en, np.arange(0, N, j)); en = np.repeat(np.convolve(en, np.ones(5) / 5, 'same'), j)[:N]; duck = (1 / (1 + .75 * np.clip(en, 0, 1.2)))[:, None]   # os golpes abrem espaço na música
    x = m * .74 * duck + e * .62; x = filt(x, 'high', 26); t = np.arange(N) / SR; x *= np.clip((TOT - t) / .06, 0, 1)[:, None]
    p = np.abs(x).max(1); w = int(.004 * SR); q = np.maximum.reduceat(p, np.arange(0, N, w)); q = np.maximum(np.maximum(q, np.roll(q, -1)), np.roll(q, 1)); g = np.minimum(1, .86 / (q + 1e-9))
    for i in range(1, len(g)): g[i] = min(g[i], g[i - 1] + .010)
    g = np.interp(np.arange(N), np.arange(len(g)) * w + w / 2, g); x = np.clip(x * g[:, None], -.9, .9)
    for n_, y_ in (('s_mus', m * .74 * duck), ('s_efe', e * .62)): sf.write(f'{D}/{pre}_{n_}.wav', y_.astype(np.float32), SR, subtype='FLOAT')
    sf.write(f'{D}/{pre}_mix.wav', x[: int(TOT * SR)].astype(np.float32), SR); print('mix', round(TOT, 2), 's · limitou', round(float((g < .9).mean() * 100), 1), '% · menor ganho', round(float(g.min()), 2))
if __name__ == '__main__': mixar(musica, efeitos)
