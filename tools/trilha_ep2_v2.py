"""TRAILER DO EP2 — trilha ORIGINAL + efeitos + vozes. uso: python tools/trilha_ep2_v2.py <pasta de trabalho> <pasta do vsco-2-ce> <pasta de sons> [musica|mix]
A música é composição nossa em ré menor, no MODELO dos trailers de super-herói (notas soltas de piano com silêncio → ostinato de cordas → metais graves → corte seco →
tema cheio); NÃO cita melodia de ninguém. Orquestra: gravações reais do VSCO 2 CE (CC0), nota por nota. Só a vinheta da fita (de propósito) é sintetizada."""
import sys, os, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, resample_poly
sys.path.insert(0, os.path.dirname(__file__)); from ep2_tempos2 import *
D, VSCO, SONS = sys.argv[1:4]; MODO = sys.argv[4] if len(sys.argv) > 4 else 'mix'; SR = 44100; N = int((TOTAL + 1) * SR); R = np.random.default_rng(7)
filt = lambda x, tipo, f, o=2: sosfilt(butter(o, f, tipo, fs=SR, output='sos'), x, axis=0)
tm = lambda d: np.arange(int(d * SR)) / SR
def por(m, x, t, g=1.0, pan=0.0):                       # soma x (mono ou estéreo) no mix em t
    x = np.asarray(x, float); x = np.stack([x, x], 1) if x.ndim == 1 else x; i = int(t * SR)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(m) - i)
    if n > 0: m[i:i + n] += x[:n] * g * np.array([min(1, 1 - pan), min(1, 1 + pan)])
def ir(d, corte, sem): r = np.random.default_rng(sem); x = r.normal(size=(int(d * SR), 2)) * np.exp(-6.2 * tm(d) / d)[:, None]; x = filt(filt(x, 'low', corte, 1), 'high', 180, 1); x[:int(.012 * SR)] *= .2; return x / np.sqrt((x ** 2).sum(0))
SALA, SALAO = ir(1.1, 5200, 1), ir(3.6, 4600, 2)
rev = lambda x, i, k: x + k * np.stack([fftconvolve(x[:, c], i[:, c])[:len(x)] for c in (0, 1)], 1)
# ───────── orquestra gravada nota a nota (tools/orquestra.py) ─────────
from orquestra import Orquestra
O = Orquestra(VSCO); rms = lambda x: np.sqrt((np.abs(x) ** 2).mean()) + 1e-9; norm = lambda x: x / (np.abs(x).max() + 1e-9)
def vari(x, r):                                          # muda a afinação ao longo do som: r = razão (número ou curva)
    x = np.stack([x, x], 1) if x.ndim == 1 else x; r = np.interp(np.linspace(0, 1, len(x) * 3), np.linspace(0, 1, len(np.atleast_1d(r))), np.atleast_1d(r)); i = np.cumsum(r); i = i[i < len(x) - 1]; return np.stack([np.interp(i, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
def pico_em(m, x, t, g, pan=0): x = norm(x); a = np.abs(x).max(1); k = np.argmax(np.convolve(a[::64], np.ones(24) / 24, 'same')) * 64; por(m, x, t - k / SR, g, pan)      # põe o PICO do som em t (crescendos que chegam no corte)
def grave(d=2.6, f0=92, f1=30, dec=1.7): t = tm(d); f = f1 + (f0 - f1) * np.exp(-t * 7); return np.tanh(1.7 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * dec) * np.minimum(1, t * 500)   # só o peso do subgrave, sempre POR BAIXO de um golpe gravado
_k = [0]
def bumbo(v=7): _k[0] += 1; return norm(O.solto(f'Percussion/BDrumNewhit_v{v}_rr{1 + _k[0] % 2}_Sum'))
def taiko(v, agudo=0): _k[0] += 1; x = norm(ler(f'{SONS}/tambor_1.mp3')); x = vari(x, (1.18 if agudo else .86) * (1 + .02 * ((_k[0] * 7) % 5 - 2))); return x * .75 + por_(bumbo(3 + int(4 * min(1, v / 118))), len(x)) * (.35 if agudo else .7)
def por_(x, n): y = np.zeros((n, 2)); k = min(n, len(x)); y[:k] = x[:k]; return y
def golpe(d=4.0, gongo='gongHit_f', k=1.0): n = int(d * SR); x = por_(bumbo(7), n) + .55 * por_(norm(O.solto('Percussion/' + gongo)), n) * k + .5 * por_(np.stack([grave(d, 80, 32, 2.0)] * 2, 1), n) + .45 * por_(vari(norm(ler(f'{SONS}/tambor_1.mp3')), .7), n); x[-6000:] *= np.linspace(1, 0, 6000)[:, None]; return x * .72
def metais(n=38, d=3.2, sujo=1.9):                       # o "BRAAM": trombones, tuba, trompas e contrabaixos de verdade, empilhados e empurrados até rasgar
    N_ = int((d + 1) * SR); m = np.zeros((N_, 2))
    for nome, no, g in [('tromb', n, 1), ('tromb', n - 12, 1.2), ('tromb', n + 7, .5), ('tuba', n - 12, 1.2), ('tuba', n, .7), ('trompa', n + 12, .7), ('trompa', n, .8), ('baixo', n - 12 if n > 35 else n, .8), ('cello', n, .6)]:
        for a in (-.07, .06): por(m, vari(O.naipe(nome, [(0, d * .8, no, 118)], N_, 0), 1 + a / 17), 0, g)
    t = np.arange(N_) / SR; y = np.tanh(m / rms(m) * .55 * sujo) * (np.minimum(1, t * 22) * np.exp(-t * .85))[:, None]; return norm(filt(y, 'low', 3600, 1))
def cresc(d, k=1.0):                                     # subida orquestral: prato em crescendo + rufo de tímpano + violinos em trêmulo subindo; o pico cai no FIM de d
    n = int((d + .02) * SR); m = np.zeros((n, 2)); u = np.arange(n) / n; pr = 'Short' if d < 2.4 else 'Median' if d < 4.5 else 'Long'; pico_em(m, O.solto(f'Percussion/susCymb1-cresc-{pr}_v1'), d - .03, .55); r = norm(O.solto('Percussion/Timpani/Rolls/Timpani3_Roll_v5_rr1_Sum')); por(m, vari(np.tile(r, (3, 1)), 1.03)[:n] * (u ** 2.2)[: len(r) * 3, None][:n], 0, .5)
    st = max(3, int(d / .3)); ev = [(i_ * d / st, d / st * 1.25, 74 + i_, 60 + 55 * i_ / st) for i_ in range(st)]; ev += [(a, b, c_ - 11, e) for a, b, c_, e in ev]; v = O.naipe('violT', ev, n); m += v / rms(v) * .11 * (u ** 1.6)[:, None]; m[-200:] *= np.linspace(1, 0, 200)[:, None]; return m * k
def cama(d, notas=(38, 45), v=34, arco=True):            # fundo: contrabaixo e violoncelo segurando quase sem som, e o arco no prato
    n = int(d * SR); m = O.naipe('baixo', [(0, d - .6, notas[0], v)], n) + O.naipe('cello', [(.4, d - 1.2, x, v) for x in notas[1:]], n) * .7; m = filt(m / rms(m) * .062, 'low', 900, 1); t = np.arange(n) / SR
    if arco: por(m, norm(O.solto('Percussion/susCymb1-bow-2')), d * .3, .06, -.3); por(m, norm(O.solto('Percussion/bassdrum_rub2_v1')), d * .55, .16, .2)
    return m * np.minimum(1, np.minimum(t / 1.4, (d - t) / 1.2))[:, None]
# ───────── síntese ─────────
hz = lambda n: 440 * 2 ** ((n - 69) / 12)
def vinheta():                                           # a "musiquinha gostosa" da fita: piano elétrico FM + sinos + cama morna em ré maior, passada na fita
    m = np.zeros((int(13.8 * SR), 2)); ep = lambda n, d, v=1: (lambda t: np.sin(2 * np.pi * hz(n) * t + 1.5 * np.exp(-t * 3) * np.sin(2 * np.pi * hz(n) * t) + .35 * np.exp(-t * 9) * np.sin(2 * np.pi * hz(n) * 7 * t)) * np.exp(-t * 1.0) * np.minimum(1, t * 300) * np.minimum(1, (d - t) * 6) * v)(tm(d))
    sino = lambda n, d, v=1: (lambda t: (np.sin(2 * np.pi * hz(n) * t + 2.2 * np.exp(-t * 2) * np.sin(2 * np.pi * hz(n) * 3.5 * t))) * np.exp(-t * 1.7) * v)(tm(d)); cama = lambda n, d: (lambda t: filt(sum(((t * hz(n) * (1 + q)) % 1 - .5) for q in (-.004, .004, .0007)), 'low', 1100) * np.minimum(1, np.minimum(t / 1.1, (d - t) / 1.4)))(tm(d))
    for t, ac in [(3.1, (50, 57, 61, 66)), (5.1, (55, 59, 62, 66)), (6.9, (52, 57, 59, 64)), (8.3, (50, 57, 62, 66, 69))]:
        d = 2.6 if t < 8 else 5.2
        for k, n in enumerate(ac): por(m, cama(n, d), t, .085, (-1) ** k * .3); por(m, ep(n + 12, d), t + k * .045, .11, (-1) ** k * .25)
        por(m, cama(ac[0] - 12, d), t, .12)
    for t, n in [(4.0, 74), (4.3, 78), (4.6, 81), (5.6, 83), (6.2, 81), (6.9, 76), (7.3, 78), (7.7, 81), (8.3, 86), (8.75, 85), (9.2, 86), (9.65, 90)]: por(m, sino(n, 2.6), t, .10, .25); por(m, sino(n, 2.6), t + .33, .035, -.4)
    m = rev(m, SALAO, .35); t = np.arange(len(m)) / SR; at = (.0011 * np.sin(2 * np.pi * .55 * t) + .00016 * np.sin(2 * np.pi * 7.3 * t)) * SR; ix = np.arange(len(m)) + at + 60           # uau e tremido da fita
    m = np.stack([np.interp(ix, np.arange(len(m)), m[:, c]) for c in (0, 1)], 1); m = filt(filt(np.tanh(m * 1.5) / 1.3, 'low', 6200, 1), 'high', 70, 1); m *= np.clip((13.0 - t) / 1.1, 0, 1)[:, None]; return m
def musica():
    M = np.zeros((N, 2)); por(M, vinheta(), 0, 1.25); I = {k: [] for k in 'pianoA pianoG celloS baixoS violaS violS cello cel viol violT celloT trompa tromb tuba'.split()}; B = 60 / 100
    TK = lambda t, v, ag=0: por(M, taiko(v, ag), t, (.16 + .84 * (v / 118) ** 1.7) * .42, -.12 if ag else .08)
    BR = lambda t, n=38, d=3.2, g=.5: por(M, metais(n, d), t - .03, g); GO = lambda t, g, d=4.0, go='gongHit_f', k=1.0: por(M, golpe(d, go, k), t, g); CR = lambda t, d, g: por(M, cresc(d), t - d, g)
    OST = [38, 38, 41, 38, 40, 38, 37, 38]; TEMA = [(0, 1.5, 62), (1.5, .5, 65), (2, 1.5, 64), (3.5, .5, 58), (4, 1.5, 57), (5.5, .5, 61), (6, 2, 62)]
    # ── laboratório: piano sozinho, com silêncio entre as notas; o contrabaixo segura embaixo
    b = em('172', 0); por(M, cama(14.2, (38, 45)), b + .6, 1.0); por(M, golpe(3.5, 'gongHit_mf'), b + .6, .22)
    for t, n, v in [(1.5, 81, 70), (2.1, 82, 56), (4.1, 77, 66), (4.7, 76, 54), (6.75, 81, 74), (7.35, 86, 60), (7.95, 85, 54), (11.3, 74, 50), (12.3, 73, 56)]: I['pianoA'].append((b + t, 3.0, n, v)); I['pianoG'].append((b + t, 3.6, n - 24, v * .8)) if n in (81, 77) else 0
    I['violT'] += [(b + 6.4, 2.6, 74, 40), (b + 6.4, 2.6, 77, 36), (b + 11.2, 2.4, 73, 46), (b + 11.2, 2.4, 76, 42)]
    # ── corredor → cidade → TVs: o relógio das cordas; a cada trecho entra mais gente
    c = em('173', 0); fimC = em('175', 6.3); cid = em('164', .2); HARM = [0, 0, -4, -4, -5, -5, 1, 1]; n8 = int((fimC - c) / (B / 2)); ini = fimC - n8 * B / 2                       # contado de trás pra frente: o clarão cai no tempo forte
    por(M, golpe(3, 'gongHit_mf', .7), c, .34)
    for k in range(n8):
        t = ini + k * B / 2; u = k / n8; kk = k - n8 % 8; h = HARM[(kk // 8) % 8]; n = OST[kk % 8] + h; v = 48 + 58 * u + (14 if kk % 4 == 0 else 0); I['celloS'].append((t, B * .42, n + 12, v))
        if t < cid - .01: I['baixoS'].append((t, B * .5, n, 62)) if kk % 8 == 0 else 0
        else:
            I['baixoS'].append((t, B * .42, n, v)); I['violaS'] += [(t, B * .4, n + 24, v - 4), (t + B / 4, B * .2, n + 24, v - 22)]; I['violS'].append((t, B * .3, n + 36, v - 14)) if t > em('175', 0) else 0
            if kk % 4 == 0: TK(t, 78 + 36 * u)
            if kk % 8 in (3, 6, 7): TK(t, 60 + 34 * u, 1)
    por(M, vari(norm(O.solto('Percussion/bassdrum_rub1_v1')), .8), em('173', 3.7), .30); BR(em('173', 3.95), 38, 2.6, .22)                                                     # a poça aparece
    I['violT'] += [(em('173', 5.5), 3.5, 81, 56), (em('173', 5.5), 3.5, 82, 52)]                                                                                               # as mãos: segunda menor, unha no vidro
    for k, (t, ns) in enumerate([(cid, (50, 57)), (cid + 2.4, (46, 53)), (cid + 4.8, (45, 52)), (em('175', 0), (50, 57, 62)), (em('175', 2.4), (51, 58, 63)), (em('175', 4.6), (52, 57, 61))]):
        I['trompa'] += [(t, 2.2, n, 78 + k * 7) for n in ns]; I['tromb'] += [(t, 2.1, ns[0], 72 + k * 8), (t, 2.1, ns[0] - 12, 76 + k * 8)]; I['tuba'].append((t, 2.1, ns[0] - 12, 70 + k * 8)); I['viol'] += [(t, 2.3, ns[-1] + 24, 56 + k * 10), (t, 2.3, ns[-1] + 12, 56 + k * 10)]; I['cello'].append((t, 2.3, ns[0], 80 + k * 6))
    CR(cid, 2.0, .34)
    for t, n in ((cid, 38), (em('164', 3.7), 34), (em('175', 0), 38)): GO(t, .5); BR(t, n, 3, .34)
    CR(fimC, 4.2, .62); GO(fimC, .85, 5, 'gongHit_fff')
    # ── Pedro: só tambor e cordas graves, no ritmo do corpo dele (queda em 4.34, estocada em 5.34)
    p = em('176', 0); pb = em('176', 4.34); k0 = -int(4.3 / (B / 2))
    for k in range(k0, 11):
        t = pb + k * B / 2; u = (k - k0) / (11 - k0)
        if t > em('177', 0) - .12: break
        TK(t, (96 if k % 4 == 0 else 58 if k % 2 else 72) + 18 * u, k % 4 != 0); I['celloS'].append((t, B * .4, 38 + (12 if k % 2 else 0), 58 + 40 * u)); I['baixoS'].append((t, B * .4, 38, 60 + 34 * u)) if k % 2 == 0 else 0
    I['violT'] += [(p + 2.4, 4.9, 81, 48), (p + 2.4, 4.9, 82, 44)]; GO(pb, .34, 2.5); GO(em('176', 5.34), .42, 2.5); CR(em('177', 0), 2.4, .30)
    # ── DOM: primeiro quase nada. As luzes morrem uma a uma e cada uma leva um golpe surdo; silêncio; e então ELE
    d = em('177', 0); por(M, golpe(4, 'gongHit_mf', .6), d, .34); por(M, cama(5.6, (38, 45), 40), d, .9)
    for i_, x in enumerate((.95, 1.45, 1.95, 2.45, 3.0)): por(M, vari(bumbo(5), .8 - .03 * i_), d + x, .30 + .05 * i_)
    I['violT'] += [(d + 3.0, 2.0, 86, 40), (d + 3.0, 2.0, 87, 38)]
    r = em('177', 5.95); GO(r, 1.0, 5, 'gongHit_fff'); BR(r, 38, 4.2, .74); fimE = em('177', 15.1); L = (fimE - r) / 16.0                                                         # o tema cheio até o grito dele
    for rep in (0, 1):
        for a, l, n in TEMA:
            t = r + (rep * 8 + a) * L; l = l * L * .97; I['trompa'] += [(t, l, n, 104 + rep * 12), (t, l, n - 12, 96)]; I['tromb'] += [(t, l, n - 12, 100 + rep * 14)]
            if rep: I['viol'] += [(t, l, n + 24, 104), (t, l, n + 12, 98)]
    for k in range(32):
        t = r + k * L / 2; h = [0, -4, -5, 0][k // 8]; n = OST[k % 8] + h; u = k / 32; I['celloS'].append((t, L * .42, n + 12, 86 + 20 * u)); I['baixoS'].append((t, L * .42, n, 92)); I['violaS'] += [(t, L * .2, n + 24, 76 + 24 * u), (t + L / 4, L * .2, n + 24, 62 + 26 * u)]; I['violS'].append((t, L * .2, n + 36, 60 + 36 * u)) if k >= 16 else 0
        if k % 8 == 0: I['tuba'].append((t, L * 3.8, 38 + h, 104)); I['cello'].append((t, L * 3.9, 50 + h, 96)); (GO(t, .40, 3) if k else 0)
        if k % 4 == 0 or k % 8 in (3, 6): TK(t, 92 + 20 * u, k % 4 != 0)
    I['violT'] += [(em('177', 8.15), 6.9, 81, 66), (em('177', 8.15), 6.9, 86, 62), (em('177', 11.5), 3.6, 87, 80), (em('177', 11.5), 3.6, 93, 76)]; BR(em('177', 8.15), 34, 3, .36); CR(fimE, 4.3, .50); GO(fimE, .55, 3, 'gongHit_f')
    por(M, cama(4.2, (38, 39), 50, False), fimE + .1, .8); GO(em('177', 17.66), .60, 3); BR(em('177', 17.66), 33, 2.2, .52); CR(em('177', 19.47), 1.5, .70)                          # o cajado no chão; o punho; corta
    # ── terraço: violoncelo e piano sozinhos, o tema devagar
    f = em('178', 0); por(M, cama(11.6, (38, 45), 40), f + .3, 1.0); LL = 60 / 66
    for a, l, n in [(0, 1.5, 62), (1.5, .5, 65), (2, 1.9, 64), (4, 1, 58), (5, .9, 57)]: I['cel'] += [(f + .3 + a * LL, l * LL * 1.1, n - 12, 84)]; I['pianoA'].append((f + .3 + a * LL, l * LL * 1.4, n + 12, 60)); I['pianoG'].append((f + .3 + a * LL, l * LL * 1.4, n - 12, 56)) if a in (0, 2, 4) else 0
    g = em('178', 8.75); GO(g, .5); CR(g, 1.6, .22)                                                                                                                              # depois do grito as cordas abrem
    for k, ac in enumerate([(50, 57, 65, 69), (46, 58, 62, 65)]): t = g + k * 1.3; I['violT'] += [(t, 1.35, n + 12, 84) for n in ac[1:]]; I['viol'].append((t, 1.35, ac[-1] + 12, 92)); I['cello'] += [(t, 1.35, ac[0], 100), (t, 1.35, ac[1], 90)]; I['trompa'] += [(t, 1.3, ac[1], 78), (t, 1.3, ac[2], 74)]
    # ── LUAN (corte em 2.75) e OLIVEIRA (o ar chama em 4.75, ele surge em 6.55)
    h = em('179', 0); por(M, cama(4.9, (38, 45), 42), h, .9); I['cello'] += [(h + .1, 2.6, 50, 60)]; I['violT'] += [(h + .5, 2.2, 74, 44), (h + .5, 2.2, 75, 40)]; GO(em('179', 2.75), .46, 3.4); BR(em('179', 2.75), 38, 2.8, .36)
    CR(em('179', 6.55), 1.75, .36); GO(em('179', 6.55), .95, 5, 'gongHit_fff'); BR(em('179', 6.55), 34, 3.6, .66); por(M, cama(8.6, (34, 41), 52), em('179', 6.7), 1.1)
    for k in range(9): por(M, vari(bumbo(3), .85), em('179', 8.4) + k * B * 1.0, .16 if k % 2 else .24)
    # ── a máscara: o relógio volta baixinho e cresce até ENCAIXAR (7.0) → silêncio → olhos vermelhos → a frase
    ms, me = em('180', .4), em('180', 7.0); nk = int((me - ms) / (B / 2)); q0 = me - nk * B / 2
    for k in range(nk):
        t = q0 + k * B / 2; u = k / nk; n = OST[(k - nk % 8) % 8] + (0 if k < nk - 16 else -4 if k < nk - 8 else -5); I['celloS'].append((t, B * .42, n + 12, 40 + 66 * u))
        if u > .35: I['violaS'].append((t, B * .4, n + 24, 34 + 66 * u))
        if u > .55: I['violS'].append((t, B * .3, n + 36, 30 + 70 * u)); I['baixoS'].append((t, B * .42, n, 60 + 50 * u))
        if (nk - k) % 4 == 0 and u > .25: TK(t, 58 + 58 * u)
    I['trompa'] += [(me - 3.6, 1.75, 50, 74), (me - 3.6, 1.75, 57, 74), (me - 1.8, 1.75, 57, 96), (me - 1.8, 1.75, 61, 96)]; I['viol'] += [(me - 2.4, 2.3, 81, 80), (me - 2.4, 2.3, 85, 80)]; CR(me, 3.0, .50); GO(me, .70, 3.6)
    por(M, cama(7.0, (38, 45), 48), me + .3, 1.0); BR(em('180', 8.45), 38, 2.2, .40); por(M, bumbo(7), em('180', 8.45), .4)
    # ── tudo: assim que ele termina a frase, o tema cheio; o último tempo cai no salto e CORTA
    z = em('180', 13.95); fz = em('180', 19.55); q = (fz - z) / 8.0; CR(z, 1.3, .30); GO(z, 1.0, 5, 'gongHit_fff'); BR(z, 38, 3.4, .62)
    for a, l, n in TEMA:
        t = z + a * q; l = l * q; I['trompa'] += [(t, l, n, 118), (t, l, n - 12, 114)]; I['tromb'] += [(t, l, n - 12, 118), (t, l, n, 100)]; I['viol'] += [(t, l, n + 24, 116), (t, l, n + 12, 110)]; I['cello'].append((t, l, n - 12, 110))
    for k in range(16):
        t = z + k * q / 2; n = OST[k % 8]; I['celloS'].append((t, q * .42, n + 12, 112)); I['baixoS'].append((t, q * .42, n, 112)); I['violaS'] += [(t, q * .22, n + 24, 104), (t + q / 4, q * .2, n + 24, 90)]; I['violS'] += [(t, q * .22, n + 36, 96), (t + q / 4, q * .2, n + 36, 80)]; TK(t, 118 if k % 4 == 0 else 96, k % 2)
        if k % 4 == 0: I['tuba'].append((t, q * 1.9, [38, 34, 33, 33][k // 4], 116)); GO(t, .34, 2.4) if k else 0
    CR(fz, 1.7, .60)
    # ── cartão: golpe no logo, o tema sozinho no piano, golpe no ANO e o fundo morrendo
    lg = em('169', .55); GO(lg, 1.05, 6, 'gongHit_fff'); BR(lg, 38, 4.6, .70); I['trompa'] += [(lg, 3.2, n, 112) for n in (50, 57, 62)]; I['viol'] += [(lg, 3.2, n, 84) for n in (74, 81)]; I['cello'] += [(lg, 3.6, 38, 100), (lg, 3.6, 45, 96)]
    for a, n in [(3.2, 74), (3.75, 77), (4.3, 76), (5.2, 70)]: I['pianoA'].append((lg + a, 3.0, n, 66))
    an = em('169', 6.75); GO(an, 1.0, 5, 'gongHit_f'); BR(an, 38, 3.8, .52); I['cello'] += [(an, 3, 38, 90), (an, 3, 50, 80)]
    PR = dict(pianoA=('piano', .46, 0, .75), pianoG=('piano', .30, -.1, .6), celloS=('celloS', .50, .25, .22), baixoS=('baixoS', .40, .3, .15), violaS=('violaS', .30, .1, .25), violS=('violS', .24, -.3, .3), cello=('cello', .34, .2, .4), cel=('cello', .46, .1, .6), viol=('viol', .34, -.3, .45), violT=('violT', .20, -.2, .5), celloT=('celloT', .2, .2, .4), trompa=('trompa', .50, -.25, .5), tromb=('tromb', .42, .25, .35), tuba=('tuba', .34, .1, .3))
    for k, ns in I.items():
        if not ns: continue
        nome, g_, pan, rv = PR[k]; y = np.zeros((N, 2)); por(y, O.naipe(nome, ns, N), 0, 1, pan); y = rev(y, SALAO, rv); a = np.abs(y).max(1); r = np.percentile(a[a > a.max() * .06], 97) + 1e-9; print(f'{k:7} notas {len(ns):4} nível {r:.3f}', flush=True); M += y / r * g_ * .5
    t = np.arange(N) / SR; k = np.ones(N)                 # cortes secos, como nos trailers: silêncio de verdade
    for a, b_, piso in [(em('175', 6.3) + 1.7, em('176', 0), .10), (em('177', 4.6), em('177', 5.9), .10), (em('177', 15.25), em('177', 17.6), .22), (em('177', 19.47), em('178', .25), .0), (em('178', 5.3), em('178', 7.4), .12), (em('179', 4.9), em('179', 6.5), .55), (em('180', 7.9), em('180', 8.4), .25), (em('180', 9.4), em('180', 13.0), .55), (em('180', 19.55), em('169', .52), .0)]:
        k = np.minimum(k, 1 - (1 - piso) * np.clip((t - a) / .22, 0, 1) * np.clip((b_ - t) / .02 + 1, 0, 1))
    return M * k[:, None]
dur = lambda f: sf.info(f).duration
VD1, VQ2 = dur(f'{D}/falas/d1.wav'), dur(f'{D}/falas/q2.wav')
def ler(f, ganho=1.0):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32).reshape(-1, 2).astype(float); return x / (np.abs(x).max() + 1e-9) * ganho
arq = lambda n: f'{SONS}/{n}.mp3' if os.path.exists(f'{SONS}/{n}.mp3') else f'{SONS}2/{n}.mp3'
def som(n, a=0, d=None, ent=.01, sai=.2): x = ler(arq(n)); x = x[int(a * SR):][: int(d * SR) if d else None].copy(); i, o = int(ent * SR), int(min(sai, len(x) / SR * .8) * SR); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]; return x
def ambiente(n, d, a=0, ent=.6, sai=.6): x = ler(arq(n))[int(a * SR):]; x = np.tile(x, (int(np.ceil(d * SR / len(x))), 1))[: int(d * SR)].copy(); i, o = int(ent * SR), int(sai * SR); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]; return x
def chegada():                                            # OLIVEIRA: som nosso, feito de gravações — o ar vibra e sobe, uma "buzina" grave de metal responde, tudo é sugado… e estoura. (6 s; o estouro cai em 1.80)
    n = int(6 * SR); m = np.zeros((n, 2)); c = vari(som('teleporte_2', .2, 4.0), np.linspace(.55, 1.9, 40)); k = int(1.80 * SR); c = c[-k:] if len(c) > k else c; c = c[:k] * (np.linspace(0, 1, min(k, len(c))) ** 1.7)[:, None]; por(m, norm(c), 1.80 - len(c) / SR, .75)
    v = vari(som('vibra_1', 3, 2.2, .3, .02), np.linspace(.7, 1.5, 20)); t = np.arange(len(v)) / SR; v = v * (.45 + .55 * np.sign(np.sin(2 * np.pi * np.cumsum(5 + 9 * t) / SR)))[:, None]; por(m, norm(filt(v, 'low', 2600, 1))[: k] * (np.linspace(0, 1, len(v[:k])) ** 1.2)[:, None], 0, .42)
    b = vari(metais(33, 2.6, 2.4), np.concatenate([np.linspace(.80, 1.02, 10), np.linspace(1.02, .90, 30)])); por(m, b, .42, .85); por(m, b * .5, .42 + .31, .5, .4)                                     # a buzina, com eco
    e = norm(O.solto('Percussion/gongHit_f'))[: int(1.3 * SR)][::-1]; por(m, e, 1.80 - len(e) / SR, .55)                                                                                            # sucção: gongo ao contrário
    m[k:] *= np.exp(-np.arange(n - k) / SR * 2.2)[:, None]; por(m, norm(ler(f'{SONS}2/sonico_2.mp3')), 1.80, 1.0); por(m, som('expl_g_2', 0, 3.5, sai=1.5), 1.82, .55); por(m, som('zap_1'), 1.80, .5); por(m, vari(som('teleporte_1'), .6), 1.62, .5); return rev(m, SALAO, .35)
def efeitos():
    X = np.zeros((N, 2)); P = lambda n, pag, s_, g, pan=0, fx=None, **k: por(X, (fx or (lambda y: y))(som(n, **k)), em(pag, s_), g, pan); A = lambda n, pag, s_, d, g, fx=None, **k: por(X, (fx or (lambda y: y))(ambiente(n, d, **k)), em(pag, s_), g); lp = lambda f: (lambda y: filt(y, 'low', f, 2)); far = lambda y: rev(filt(y, 'low', 900), SALAO, .9); eco = lambda k=.6, f=None, i=SALAO: (lambda y: rev(np.concatenate([filt(y, 'low', f) if f else y, np.zeros((SR, 2))]), i, k)); af = lambda r, q=None: (lambda y: (q or (lambda z: z))(vari(y, r)))
    passo = lambda pag, ts, g, fx=None, r=(1, .94, 1.05, .97): [P('passos_2', pag, t, g * (1 + .12 * (-1) ** i), .12 * (-1) ** i, fx=af(r[i % 4], fx), a=[.0, .62, 1.22, 1.85][i % 4], d=.42, sai=.2) for i, t in enumerate(ts)]
    # fita (igual à v1: o diretor gostou)
    P('vhs_in_3', '161', -.0, .75, d=2.6); A('vcr_2', '161', .8, 12.4, .16); A('estatica_1', '161', .25, 1.4, .16, ent=.05); por(X, filt(R.normal(size=(int(11.6 * SR), 2)), 'high', 2500) * .010, em('161', 1.2)); P('estatica_2', '161', 12.45, .16, d=.8); por(X, grave(.5, 220, 60, 9), em('161', 13.2), .22)
    # laboratório: servidores, vibração das armas, teclado até ele parar, porta e passos
    A('servidor_1', '172', .6, 13.2, .20); A('vibra_1', '172', .6, 13.2, .05); A('teclado_1', '172', .8, 8.5, .20, sai=.1); P('porta_2', '172', 6.35, .5, d=2.4, fx=eco(.5)); passo('172', [7.25, 7.85, 8.4], .30, eco(.5, 2600, SALA)); P('pano_1', '172', 9.5, .16, d=.8); P('pano_2', '172', 12.0, .22)
    # corredor: lâmpada falhando, passos que param, tecido, os dedos no sangue, a respiração
    A('servidor_3', '173', 0, 9.1, .26); A('vidro_luz_2', '173', 0, 9.0, .10); passo('173', [.25, .82, 1.4, 1.98, 2.55], .32, eco(.6, 3200, SALA)); P('respira_3', '173', 2.8, .30, d=1.4); P('pano_1', '173', 4.0, .28, d=.8); P('gosma_2', '173', 4.68, .42, d=.8, fx=eco(.3, None, SALA)); P('gosma_3', '173', 7.0, .16, d=1.0); P('respira_2', '173', 6.5, .36, d=2.5); P('coracao_1', '173', 6.3, .85, d=2.7)
    # mísseis
    A('sirene_3', '164', .2, 14.6, .12, fx=far, sai=2); A('multidao_1', '164', 3.6, 3.0, .22, fx=lp(3000)); A('fogo_2', '164', .2, 6.4, .25); P('foguete_1', '164', .2, .42, d=2.4, a=1.5); P('missil_3', '164', 2.6, .45, d=2.6)
    for s_, n, g in [(.9, 'expl_l_3', .7), (1.75, 'expl_g_2', .6), (2.3, 'expl_l_2', .55), (2.75, 'expl_l_3', .5), (4.35, 'expl_g_2', .85), (5.35, 'expl_m_1', .7), (5.35, 'desabe_1', .5), (6.1, 'expl_g_2', .6)]: P(n, '164', s_, g, d=5 if s_ < 5 else 2, sai=1.2)
    # sala de TVs
    A('estatica_2', '175', 0, 6.3, .09, sai=.02); A('multidao_1', '175', 0, 6.3, .10, a=8, fx=lambda y: filt(y, 'band', [500, 3200]), sai=.02)
    for s_ in (.8, 2.2, 3.4, 4.6, 5.4): P('expl_l_3', '175', s_, .22, d=2.2, fx=lambda y: filt(y, 'band', [250, 2600]))
    P('tosse_2', '175', 4.15, .30); P('expl_g_2', '175', 6.3, .85, sai=2); P('sonico_2', '175', 6.32, .6, d=2.2, sai=1); A('zumbido_2', '175', 6.4, 2.4, .08, sai=.1); P('vidro_1', '175', 6.5, .3)
    # Pedro: bastão cortando o ar, pés, queda, a estocada no saco
    for i, s_ in enumerate((.3, .8, 1.3, 1.85, 2.35, 2.85, 3.3)): P(['bastao_3', 'bastao_2', 'bastao_1'][i % 3], '176', s_, .50, .3 * (-1) ** i, d=.9, fx=af([1, .92, 1.07][i % 3], eco(.45, None, SALA)))
    P('pano_2', '176', 3.55, .3); P('whoosh_1', '176', 3.75, .42, d=1.0, fx=af(1.2)); P('corpo_3', '176', 4.32, .6, d=1); P('tosse_3', '176', 4.36, .30, fx=af(.95)); P('bastao_2', '176', 5.12, .6); P('lona_1', '176', 5.33, .9, fx=eco(.35, None, SALA)); P('corpo_2', '176', 5.34, .7, d=.9); P('metal_1', '176', 5.6, .16, d=1.2, fx=af(.8)); P('respira_2', '176', 6.0, .30, d=1.35)
    # DOM: as luzes caem uma a uma; passos param; a respiração dele falha; corpo erguido; duas faíscas mínimas; cajado; punho
    A('servidor_3', '177', 0, 3.0, .30, sai=.15); A('vibra_1', '177', 0, 3.0, .06, sai=.05); passo('177', [.35, .95, 1.55], .28, eco(.7, 2600))
    for i, s_ in enumerate((.95, 1.45, 1.95, 2.45, 3.0)): P('clunk_2', '177', s_ - .24, .42 + .09 * i, .35 - .17 * i, d=1.8, fx=af(.92 - .03 * i, eco(.8)))
    P('respira_2', '177', 3.35, .42, d=2.4, sai=.3); P('pano_2', '177', 4.95, .30); P('tosse_3', '177', 6.0, .34)
    P('teleporte_2', '177', 7.7, .30, a=.5, d=3.5, ent=.5, sai=1.5, fx=af(.55)); A('vibra_1', '177', 8.15, 11.2, .10, ent=.6, sai=.05, fx=af(.6)); P('pano_1', '177', 8.2, .36, d=1.4); P('engasga_3', '177', 8.5, .30, a=.1, d=3.2, sai=.4); P('engasga_1', '177', 11.9, .24, a=.05, d=.7); P('engasga_1', '177', 13.0, .22, a=.85, d=1.4); P('engasga_2', '177', 16.9, .12, d=1.6)
    P('curto_3', '177', 13.93, .15); P('curto_3', '177', 14.2, .10, fx=af(1.25)); P('metal_3', '177', 17.66, .75, fx=af(.7, eco(.8))); P('corpo_2', '177', 17.66, .8, fx=af(.7)); P('faisca_3', '177', 17.7, .14, d=1.0); P('whoosh_1', '177', 18.62, .75, d=.85, sai=.02, fx=af(.8)); P('peito_1', '177', 19.75, .85, d=1.6, sai=.5)
    # ── terraço ──
    AM = [('178', 0, 11.3), ('179', 0, 14.9), ('180', 0, 19.55)]
    por(X, ambiente('vento_2', 45.7, ent=1.5, sai=.05), em('178', 0), .24); por(X, ambiente('fogo_2', 45.7, ent=1.5, sai=.05), em('178', 0), .20); por(X, far(ambiente('sirene_3', 34, 10, 1.5, 3)), em('178', 0), .065)
    EX = [('178', s_, n, g) for s_, n, g in [(1.0, 'expl_l_3', .55), (1.7, 'expl_g_2', .5), (2.4, 'expl_l_2', .6), (3.0, 'expl_l_3', .5), (4.1, 'expl_l_3', .42), (7.6, 'expl_l_2', .28), (9.25, 'expl_g_2', .85), (9.85, 'expl_m_1', .7), (10.3, 'expl_g_2', .7), (10.6, 'expl_l_3', .7), (11.0, 'expl_l_2', .6)]] + [('179', .3, 'expl_l_3', .35), ('179', 2.8, 'expl_l_2', .35), ('179', 9.4, 'expl_l_3', .20), ('179', 12.5, 'expl_l_2', .20), ('180', 2.6, 'expl_l_3', .28)] + [('180', s_, n, g) for s_, n, g in [(16.75, 'expl_g_2', .9), (17.15, 'expl_m_1', .7), (17.6, 'expl_g_2', .85), (18.1, 'expl_l_3', .7), (18.5, 'expl_g_2', .95), (18.9, 'expl_m_3', .9)]]
    for pag, s_, n, g in EX: P(n, pag, s_, g, .25 if int(s_ * 10) % 2 else -.25, d=5 if pag != '180' or s_ < 14 else max(.3, 19.55 - s_), sai=2 if s_ < 14 else .04, fx=af(.94 + .03 * (int(s_ * 10) % 4)))
    P('foguete_1', '178', .1, .28, d=2.4, a=1.5); P('missil_3', '178', 7.9, .4, d=1.5); P('respira_3', '178', 2.9, .5, d=2.4); P('gosma_1', '178', 3.35, .14); P('gosma_1', '178', 4.05, .11, fx=af(.85)); P('pano_1', '178', 3.6, .22, d=.8); P('respira_1', '178', 5.2, .40, d=.62, sai=.1); P('respira_2', '178', 8.5, .36, d=2.4)
    P('respira_2', '179', .2, .30, d=2.3); P('pano_2', '179', 3.0, .20); P('pano_2', '179', 7.2, .28); passo('179', [7.5, 8.05], .24)
    por(X, chegada(), em('179', 4.75), 1.05); A('vibra_1', '179', 6.9, 8.0, .13, ent=.8, sai=.3, fx=af(.75)); P('faisca_2', '179', 6.7, .22, d=.7); P('rosnado_2', '179', 13.3, .22, d=1.5, fx=af(.8)); P('pano_1', '179', 11.2, .30, d=.9)
    # máscara: puxa pela crista, levanta, segura com as duas mãos, enfia, acerta — e respira lá dentro
    P('mascara_2', '180', .75, .34, d=.7); P('pano_1', '180', 1.6, .46, d=1.6); passo('180', [2.3, 3.0, 3.6], .30); P('mascara_2', '180', 4.15, .30, a=1.6, d=.8); P('pano_2', '180', 5.65, .36); P('mascara_2', '180', 6.35, .55, d=1.2); P('corpo_3', '180', 6.98, .35, d=.5); P('mascara_2', '180', 7.05, .40, a=2.6, d=.5)
    P('respira_1', '180', 7.35, .55, d=1.0, ent=.05, fx=lambda y: filt(y, 'low', 1500)); P('teleporte_1', '180', 8.05, .22, fx=af(.5))
    for s_, g, pan in ((14.4, 1.0, .25), (15.5, 1.1, -.25)): P('servo_1', '180', s_ - .12, .35, pan); P('lamina_3', '180', s_, .85 * g, pan, d=2.6, fx=eco(.35, None, SALA)); P('pena_2', '180', s_ - .02, .6 * g, pan); P('lamina_1', '180', s_ + .02, .4 * g, pan)
    P('pano_2', '180', 16.2, .4); P('corpo_3', '180', 16.4, .5, d=.8); P('whoosh_1', '180', 18.5, .8, d=1.0, sai=.03, fx=af(1.1)); P('pena_3', '180', 18.9, .7, d=.62, sai=.02)
    P('vhs_in_1', '169', 9.6, .4, a=0, d=1.7); return X          # a fita é ejetada (fecha com o começo)
def vozes():
    V = np.zeros((N, 2)); J = {}
    for id, (pag, s_) in FALAS.items():
        x = ler(f'{D}/falas/{id}.wav', .9)[:, 0]; a = np.array([np.sqrt((x[i:i + SR // 30] ** 2).mean()) for i in range(0, len(x), SR // 30)]); J[id] = [round(float(min(1, v)), 2) for v in np.clip((a / (np.percentile(a, 92) + 1e-9) - .12) / .88, 0, 1.0)]
        r = np.sqrt((x[np.abs(x) > .02] ** 2).mean()); alvo = {'d1': .24, 'q1': .23, 'q2': .19, 'i2': .23, 'i3': .24, 'i4': .20, 'i5': .19, 'i1': .18, 'o1': .19}.get(id, .17); y = np.stack([x, x], 1) * alvo / r; y = np.tanh(y * 1.25) / 1.25 * 1.05
        cauda = np.concatenate([y, np.zeros((int(1.6 * SR), 2))]); k = {'d1': (SALAO, .40), 'q1': (SALAO, .32), 'i2': (SALA, .12), 'i3': (SALA, .12), 'i4': (SALA, .12), 'i5': (SALA, .12), 'i1': (SALA, .20), 'q2': (SALA, .10), 'o1': (SALAO, .12)}[id]; por(V, rev(cauda, *k), em(pag, s_), 1.0)
    json.dump(J, open(os.path.join(os.path.dirname(__file__), '..', 'material', 'voz-ep2-trailer2.json'), 'w')); return V
if __name__ == '__main__':
    if MODO == 'voz': vozes(); print('voz-ep2-trailer2.json ok'); sys.exit()
    if MODO == 'musica' or not os.path.exists(f'{D}/musica.wav'): m = musica(); sf.write(f'{D}/musica.wav', m.astype(np.float32), SR, subtype='FLOAT')
    m = sf.read(f'{D}/musica.wav')[0]; v = vozes(); e = efeitos()
    # a voz manda: música e efeitos abaixam quando alguém fala
    en = np.abs(v).max(1); j = int(.05 * SR); en = np.maximum.reduceat(en, np.arange(0, N, j)); en = np.repeat(np.convolve(np.maximum(np.maximum(en, np.roll(en, -2)), np.roll(en, 3)), np.ones(5) / 5, 'same'), j)[:N]; duck = 1 / (1 + 7.5 * np.clip(en, 0, .35)); duck = duck[:, None]
    GM, GE = .82, .50; x = m * GM * duck ** 1.15 + e * GE * duck ** .9 + v; x = filt(x, 'high', 26); t = np.arange(N) / SR; x *= np.clip((TOTAL - t) / .5, 0, 1)[:, None]
    # limitador simples com olhada à frente
    p = np.abs(x).max(1); w = int(.004 * SR); q = np.maximum.reduceat(p, np.arange(0, N, w)); q = np.maximum(np.maximum(q, np.roll(q, -1)), np.roll(q, 1)); g = np.minimum(1, .89 / (q + 1e-9))
    for i in range(1, len(g)): g[i] = min(g[i], g[i - 1] + .012)
    g = np.interp(np.arange(N), np.arange(len(g)) * w + w / 2, g); x = np.clip(x * g[:, None], -.93, .93)
    for n_, y_ in (('s_mus', m * GM * duck ** 1.15), ('s_efe', e * GE * duck ** .9), ('s_voz', v)): sf.write(f'{D}/{n_}.wav', y_.astype(np.float32), SR, subtype='FLOAT')          # pistas separadas, pra conferir
    sf.write(f'{D}/mix.wav', x[: int(TOTAL * SR)].astype(np.float32), SR); print('mix', round(TOTAL, 2), 's · pico', round(np.abs(x).max(), 2), '· limitou', round(float((g < .9).mean() * 100), 1), '% do tempo · menor ganho', round(float(g.min()), 2))
