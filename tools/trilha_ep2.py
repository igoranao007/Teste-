"""TRAILER DO EP2 — trilha ORIGINAL + efeitos + vozes. uso: python tools/trilha_ep2.py <pasta de trabalho> <MuseScore_General.sf2> <pasta de sons> [musica|mix]
A música é composição nossa em ré menor, no MODELO dos trailers de super-herói (notas soltas de piano com silêncio → ostinato de cordas → metais graves → corte seco →
tema cheio); NÃO cita melodia de ninguém. Orquestra: MuseScore_General (licença MIT). Graves, risers e a vinheta da fita: síntese aqui mesmo."""
import sys, os, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, resample_poly
sys.path.insert(0, os.path.dirname(__file__)); from ep2_tempos import *
D, SF2, SONS = sys.argv[1:4]; MODO = sys.argv[4] if len(sys.argv) > 4 else 'mix'; SR = 44100; N = int((TOTAL + 1) * SR); R = np.random.default_rng(7)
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
# ───────── instrumentos: notas (t, dur, tom, força) → áudio pelo SoundFont ─────────
import tinysoundfont
_sy = tinysoundfont.Synth(samplerate=SR, gain=-6); _id = _sy.sfload(SF2)
def tocar(prog, notas, banco=0, solta=2.5):
    if not notas: return np.zeros((N, 2)), 0
    _sy.program_select(0, _id, banco, prog); ev = []
    for t, d, n, v in notas: ev += [(t, 1, n, int(np.clip(v, 1, 127))), (t + d, 0, n, 0)]
    ev.sort(key=lambda e: (e[0], e[1])); ini = max(0, ev[0][0] - .05); out = []; c = 0
    for t, on, n, v in ev:
        k = int((t - ini) * SR) - c
        if k > 0: out.append(np.frombuffer(bytes(_sy.generate(k)), np.float32).reshape(-1, 2).copy()); c += k
        _sy.noteon(0, n, v) if on else _sy.noteoff(0, n)
    out.append(np.frombuffer(bytes(_sy.generate(int(solta * SR))), np.float32).reshape(-1, 2).copy()); _sy.sounds_off(0) if hasattr(_sy, 'sounds_off') else None; _sy.generate(2000)
    return np.concatenate(out), ini
# ───────── síntese ─────────
def braam(f=36.7, d=3.2, sujo=2.6): t = tm(d); x = sum(np.sin(2 * np.pi * f * k * t * (1 + .0016 * np.sin(2 * np.pi * (4 + k * .3) * t)) + k) / k ** .8 for k in range(1, 15)); y = np.tanh(x * sujo * np.exp(-t * .7)) * np.minimum(1, t * 14) * np.exp(-t * 1.25); return filt(y, 'low', 1500, 1) * .7
def grave(d=2.6, f0=92, f1=30, dec=1.7): t = tm(d); f = f1 + (f0 - f1) * np.exp(-t * 7); return np.tanh(1.7 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * dec) * np.minimum(1, t * 500)
def impacto(d=3): x = grave(d); r = filt(R.normal(size=len(x)), 'low', 900) * np.exp(-tm(d) * 9) * 2.2; e = filt(R.normal(size=len(x)), 'high', 1800) * np.exp(-tm(d) * 26) * .22; return x + r + e
def riser(d=3.0, f=(180, 5200), tom=True):
    t = tm(d); u = t / d; x = R.normal(size=len(t)); y = np.zeros(len(t)); B = 2048
    for i in range(0, len(t), B): c = f[0] * (f[1] / f[0]) ** u[i]; y[i:i + B] = filt(np.concatenate([x[max(0, i - B):i], x[i:i + B]]), 'band', [c * .7, min(c * 1.4, 20000)])[-len(x[i:i + B]):]
    if tom: y += .28 * np.sin(2 * np.pi * np.cumsum(73.4 * 2 ** (u * 2)) / SR) * (.5 + .5 * np.sin(2 * np.pi * np.cumsum(4 + 14 * u ** 2) / SR))
    return y * u ** 2.4 * .8
def drone(d, notas=(38, 45), brilho=420): t = tm(d); x = sum(sum(((t * 440 * 2 ** ((n - 69) / 12) * (1 + dt)) % 1 - .5) for dt in (-.003, 0, .0041)) for n in notas); return filt(x, 'low', brilho, 2) * (.8 + .2 * np.sin(2 * np.pi * .13 * t)) * np.minimum(1, np.minimum(t / 2, (d - t) / 1.2)) * .22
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
    M = np.zeros((N, 2)); por(M, vinheta(), 0, 1.25); I = {k: [] for k in 'piano pianoG vlo ctb vla vln trem coro trompa tromb tuba taiko timp harpa pizz cel'.split()}
    B = 60 / 100                                          # 100 bpm
    # ── B · laboratório: notas soltas de piano no agudo, com silêncio entre elas; uma cama grave quase parada
    b = em('162', .6); por(M, drone(14.5, (38, 45)), b + .1, .5)
    for t, n, v in [(.9, 81, 62), (1.5, 82, 50), (3.5, 77, 58), (4.1, 76, 48), (6.3, 81, 64), (6.9, 86, 52), (7.5, 85, 46), (10.9, 74, 40), (12.0, 73, 44)]: I['piano'].append((b + t, 2.6, n, v)); I['pianoG'].append((b + t, 3.4, n - 24, v * .5)) if n in (81, 77) else 0
    I['trem'] += [(b + 5.6, 3.0, 62, 30), (b + 5.6, 3.0, 65, 26), (b + 11.0, 2.4, 61, 34), (b + 11.0, 2.4, 64, 30)]; por(M, impacto(3.5), b, .30)
    # ── C · a porta e os mísseis: relógio + ostinato de violoncelo; a cada 2 compassos entra mais alguém
    c = em('163', 0); fimC = em('165', 6.3); OST = [38, 38, 41, 38, 40, 38, 37, 38]; HARM = [0, 0, -4, -4, -5, -5, 1, 1]      # Dm · Bb · A · Eb (nota de base)
    n8 = int((fimC - c) / (B / 2)); cid = em('164', .2)
    for k in range(n8):
        t = c + k * B / 2; u = k / n8; bar = int(k // 8); h = HARM[bar % 8]; n = OST[k % 8] + (h if h in (0, 1) else h); v = 42 + 46 * u + (12 if k % 4 == 0 else 0)
        I['vlo'].append((t, B * .42, n + 12, v)); I['pizz'].append((t, .3, n + 24, 30 + 30 * u)) if k % 2 == 0 else 0
        if t >= cid - .01:
            I['ctb'].append((t, B * .42, n, v)); I['vla'].append((t, B * .4, n + 24, v - 6)); I['vla'].append((t + B / 4, B * .2, n + 24, v - 20))
            if k % 4 == 0: I['taiko'].append((t, 1, 41, 74 + 34 * u)); I['timp'].append((t, 1, 38, 60 + 40 * u))
            if k % 8 in (3, 6, 7): I['taiko'].append((t, 1, 45, 56 + 34 * u))
    por(M, grave(3), c, .45); por(M, braam(36.7), em('163', 2.55), .38)
    for k, (t, ns) in enumerate([(cid, (50, 57)), (cid + 2.4, (46, 53)), (cid + 4.8, (45, 52)), (em('165', 0), (50, 57, 62)), (em('165', 2.4), (51, 58, 63)), (em('165', 4.6), (52, 57, 61))]):
        I['trompa'] += [(t, 2.3, n + 0, 70 + k * 7) for n in ns]; I['tromb'] += [(t, 2.2, ns[0] - 12, 72 + k * 7)]; I['vln'] += [(t, 2.3, ns[-1] + 24, 46 + k * 8), (t, 2.3, ns[-1] + 12, 46 + k * 8)]
        I['coro'] += [(t, 2.3, n + 12, 50 + k * 8) for n in ns]
    for t in (cid, em('164', 3.7), em('165', 0)): por(M, impacto(), t, .5); por(M, braam(36.7), t, .36)
    por(M, riser(3.6), em('165', 6.3) - 3.6, .30); por(M, impacto(4), em('165', 6.3), .72)                                  # o CLARÃO: tudo para num golpe
    # ── D · Pedro: só tambores e um pulso (as pancadas caem com o bastão), crescendo pro Dom
    p = em('166', 0); q = p - .0
    for k in range(25):
        t = q + k * B / 2; u = k / 25
        if t > em('167', 0) - .1: break
        I['taiko'] += [(t, 1, 41 if k % 4 == 0 else 45, (92 if k % 4 == 0 else 52 if k % 2 else 64) + 18 * u)]; I['vlo'].append((t, B * .4, 38 + (12 if k % 2 else 0), 50 + 34 * u)); I['ctb'].append((t, B * .4, 26 + 12, 50 + 30 * u)) if k % 2 == 0 else 0
    I['trem'] += [(p + 2.4, 5.0, 69, 40), (p + 2.4, 5.0, 70, 36)]; por(M, riser(2.6), em('167', 0) - 2.6, .30); por(M, grave(2), em('166', 5.02), .4); por(M, grave(2), em('166', 4.2), .35)
    # ── E · DOM: metais graves e coro; o tema (nosso): ré – fá – mi – sib | lá – dó# – ré
    d = em('167', 0); por(M, impacto(4), d, .72); por(M, braam(36.7, 4), d, .52); fimE = em('167', 11.4)
    TEMA = [(0, 1.5, 62), (1.5, .5, 65), (2, 1.5, 64), (3.5, .5, 58), (4, 1.5, 57), (5.5, .5, 61), (6, 2, 62)]
    for rep, oit in ((0, 0), (1, 0)):
        for a, l, n in TEMA:
            t = d + (rep * 8 + a) * B * 1.0
            if t < fimE - .2: I['trompa'].append((t, l * B * .98, n - 0, 92 + rep * 14)); I['tromb'].append((t, l * B * .98, n - 12, 88 + rep * 16)); (I['vln'].extend([(t, l * B, n + 24, 84 + 10 * rep), (t, l * B, n + 12, 80)]) if rep else 0)
    for k in range(int((fimE - d) / (B / 2))):
        t = d + k * B / 2; bar = k // 8; h = [0, -4, -5, 0, 1][bar % 5]; n = OST[k % 8] + h; I['vlo'].append((t, B * .42, n + 12, 86)); I['ctb'].append((t, B * .42, n, 88)); I['vla'] += [(t, B * .2, n + 24, 74), (t + B / 4, B * .2, n + 24, 60)]
        if k % 8 == 0: I['coro'] += [(t, B * 3.9, n2 + h, 92) for n2 in (50, 57, 62, 65)]; I['tuba'].append((t, B * 3.8, 38 + h, 96)); por(M, grave(2.4), t, .42)
        if k % 4 == 0 or k % 8 in (3, 6): I['taiko'].append((t, 1, 41, 104)); I['timp'].append((t, 1, 38 + (h if h > -5 else 7 + h - 7), 92))
    for t in (em('167', 5.3), em('167', 9.0)): por(M, braam(34.6 if t < em('167', 8) else 36.7, 3.4), t, .5); por(M, impacto(3), t, .5)
    por(M, riser(2.3, (200, 7000)), fimE - 2.3, .42); por(M, impacto(5), fimE, .95); por(M, grave(4, 60, 24, .9), fimE, .6)
    por(M, drone(2.6, (26, 33), 260), em('167', 11.5), .55); por(M, riser(1.5, (120, 1500), False), em('167', 14.0) - 1.5, .28)                          # depois da explosão: quase nada, só o fundo — o grito dele fica SOZINHO
    por(M, braam(32.7, 3.5), em('167', 14.0) + VD1 + .12, .62); por(M, impacto(3), em('167', 14.0) + VD1 + .12, .6)                                          # …e o corte seco
    # ── F · terraço: piano e violoncelo sozinhos (o tema, devagar), cordas por baixo
    f = em('168', 0); por(M, drone(12, (38, 45), 300), f + .3, .38); L = 60 / 66
    for a, l, n in [(0, 1.5, 62), (1.5, .5, 65), (2, 2, 64), (4, 1, 58)]: I['cel'].append((f + .4 + a * L, l * L * 1.05, n - 12, 82)); I['piano'].append((f + .4 + a * L, l * L * 1.3, n + 12, 56)); I['pianoG'].append((f + .4 + a * L, l * L * 1.3, n - 12, 40)) if a in (0, 2, 4) else 0
    g = em('168', 9.0); por(M, impacto(3.5), g, .52)                                                                             # depois do grito: as cordas abrem
    for k, ac in enumerate([(50, 57, 65, 69), (46, 58, 62, 65)]): t = g + k * 1.35; I['trem'] += [(t, 1.4, n + 12, 80) for n in ac[1:]]; I['vln'] += [(t, 1.4, ac[-1] + 12, 88)]; I['coro'] += [(t, 1.4, n, 84) for n in ac]; I['vlo'].append((t, 1.4, ac[0] - 0, 92)); I['ctb'].append((t, 1.4, ac[0] - 12, 90))
    for s_, n in ((11.3, 36.7), (13.5, 34.6)): por(M, braam(n, 3.2), em('168', s_), .46); por(M, impacto(3), em('168', s_), .55)                       # LUAN · OLIVEIRA
    por(M, drone(11, (38, 39), 240), em('168', 13), .50)
    for k in range(8): I['timp'].append((em('168', 15.8) + k * B * 1.0, .8, 38, 44 if k % 2 else 58))
    # a máscara: o ostinato volta baixinho e cresce até encaixar → SILÊNCIO → a frase
    ms, me = em('168', 21.3), em('168', 27.3); nk = int((me - ms) / (B / 2))
    for k in range(nk): t = ms + k * B / 2; u = k / nk; n = OST[k % 8] + (0 if k < 8 else -4 if k < 16 else -5); I['vlo'].append((t, B * .42, n + 12, 36 + 60 * u)); (I['vla'].append((t, B * .4, n + 24, 30 + 60 * u)) if u > .35 else 0); (I['taiko'].append((t, 1, 41, 50 + 60 * u)) if k % 4 == 0 and u > .3 else 0)
    I['coro'] += [(ms + 2.4, 3.5, n, 62) for n in (50, 57, 62)] + [(ms + 3.6, 2.4, 65, 70)]; I['trompa'] += [(ms + 3.6, 2.3, 57, 78), (ms + 3.6, 2.3, 50, 78)]; por(M, riser(2.6), me - 2.6, .34); por(M, impacto(3.5), me, .75)
    por(M, drone(6.4, (26, 38), 200), me + .4, .42)
    # tutti: assim que ele termina a frase, o tema cheio até o corte
    z = em('168', 28.3) + VQ2 + .15; fz = em('169', .3); por(M, impacto(4), z, .95); por(M, braam(36.7, 3.6), z, .55); LL = (fz - z) / 8.0
    for a, l, n in TEMA:
        t = z + a * LL; I['trompa'] += [(t, l * LL, n, 118), (t, l * LL, n - 12, 112)]; I['tromb'].append((t, l * LL, n - 12, 116)); I['vln'] += [(t, l * LL, n + 24, 108), (t, l * LL, n + 12, 104)]; I['coro'] += [(t, l * LL, n, 112), (t, l * LL, n - 5 if n != 61 else 57, 104)]
    for k in range(16): t = z + k * LL / 2; n = OST[k % 8]; I['vlo'].append((t, LL * .42, n + 12, 104)); I['ctb'].append((t, LL * .42, n, 108)); I['vla'] += [(t, LL * .22, n + 24, 92), (t + LL / 4, LL * .2, n + 24, 80)]; I['taiko'].append((t, 1, 41 if k % 2 == 0 else 45, 118 if k % 4 == 0 else 92)); (I['timp'].append((t, 1, 38, 112)) if k % 2 == 0 else 0); (I['tuba'].append((t, LL * 1.9, [38, 34, 33, 33][k // 4], 114)) if k % 4 == 0 else 0)
    por(M, riser(1.6, (300, 8000)), fz + .25 - 1.6, .4)
    # ── cartão: golpe no logo, o tema sozinho no piano, golpe no ANO e o fundo morrendo
    lg = em('169', .55); por(M, impacto(5), lg, 1.0); por(M, braam(36.7, 4.5), lg, .62); I['coro'] += [(lg, 3.4, n, 96) for n in (38, 50, 57, 62, 65)]; I['tuba'].append((lg, 3.4, 26 + 12, 110)); I['trompa'] += [(lg, 3.2, n, 104) for n in (50, 57, 62)]
    for a, n in [(3.2, 74), (3.75, 77), (4.3, 76), (5.2, 70)]: I['piano'].append((lg + a, 2.6, n, 60))
    an = em('169', 6.75); por(M, impacto(5), an, 1.0); por(M, braam(36.7, 4.2), an, .5); I['tuba'].append((an, 3, 38, 104)); I['coro'] += [(an, 2.8, n, 72) for n in (50, 57)]
    PR = dict(piano=(0, .34, 0, .6), pianoG=(0, .26, -.1, .5), vlo=(48, .42, .25, .2), ctb=(48, .40, .3, .12), vla=(48, .26, .1, .2), vln=(48, .34, -.3, .35), trem=(44, .22, -.2, .45), coro=(52, .34, 0, .6), trompa=(60, .46, -.25, .4), tromb=(57, .38, .25, .3), tuba=(58, .34, .1, .25), taiko=(116, .74, 0, .3), timp=(47, .46, .1, .35), harpa=(46, .3, -.3, .4), pizz=(45, .22, .2, .3), cel=(42, .40, .15, .5))
    for k, ns in I.items():
        prog, g_, pan, rv = PR[k]
        if not ns: continue
        x, t0 = tocar(prog, ns); y = np.zeros((N, 2)); por(y, x, t0, 1, pan); y = rev(y, SALAO, rv); a = np.abs(y).max(1); r = np.percentile(a[a > a.max() * .06], 97) + 1e-9; print(f'{k:7} notas {len(ns):4} pico {a.max():.2f} nível {r:.3f}', flush=True); M += y / r * g_ * .5     # nivela: cada naipe entra pelo papel dele, não pelo volume do SoundFont
    # cortes secos (silêncio de verdade, como nos trailers): depois do clarão, na explosão e quando a máscara encaixa
    t = np.arange(N) / SR; k = np.ones(N)
    for a, b_, piso in [(em('165', 6.3) + 1.7, em('166', 0), .12), (em('167', 11.4) + 1.5, em('167', 14.0) + VD1 + .1, .16), (em('167', 18.6), em('168', .2), .0), (em('168', 6.0), em('168', 9.0), .14), (em('168', 27.3) + .9, em('168', 28.3) + VQ2 + .13, .20)]:
        k = np.minimum(k, 1 - (1 - piso) * np.clip((t - a) / .22, 0, 1) * np.clip((b_ - t) / .02 + 1, 0, 1))
    return M * k[:, None]
dur = lambda f: sf.info(f).duration
VD1, VQ2 = dur(f'{D}/falas/d1.wav'), dur(f'{D}/falas/q2.wav')
def ler(f, ganho=1.0):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32).reshape(-1, 2).astype(float); return x / (np.abs(x).max() + 1e-9) * ganho
def som(n, a=0, d=None, ent=.01, sai=.2): x = ler(f'{SONS}/{n}.mp3'); x = x[int(a * SR):][: int(d * SR) if d else None].copy(); i, o = int(ent * SR), int(min(sai, len(x) / SR * .8) * SR); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]; return x
def ambiente(n, d, a=0, ent=.6, sai=.6): x = ler(f'{SONS}/{n}.mp3')[int(a * SR):]; x = np.tile(x, (int(np.ceil(d * SR / len(x))), 1))[: int(d * SR)].copy(); i, o = int(ent * SR), int(sai * SR); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]; return x
def efeitos():
    X = np.zeros((N, 2)); P = lambda n, pag, s_, g, pan=0, fx=None, **k: por(X, (fx or (lambda y: y))(som(n, **k)), em(pag, s_), g, pan); A = lambda n, pag, s_, d, g, fx=None, **k: por(X, (fx or (lambda y: y))(ambiente(n, d, **k)), em(pag, s_), g); lp = lambda f: (lambda y: filt(y, 'low', f, 2)); far = lambda y: rev(filt(y, 'low', 900), SALAO, .9)
    # fita
    P('vhs_in_3', '161', -.0, .75, d=2.6); A('vcr_2', '161', .8, 12.4, .16); A('estatica_1', '161', .25, 1.4, .16, ent=.05); por(X, filt(R.normal(size=(int(11.6 * SR), 2)), 'high', 2500) * .010, em('161', 1.2)); P('estatica_2', '161', 12.45, .16, d=.8); por(X, grave(.5, 220, 60, 9), em('161', 13.2), .22)
    # laboratório
    A('servidor_1', '162', .5, 13.3, .22); A('teclado_1', '162', .8, 8.4, .20, sai=.1); P('porta_2', '162', 6.3, .5, d=2.4, fx=lambda y: rev(y, SALAO, .5)); P('passos_2', '162', 7.0, .34, d=3.2, fx=lambda y: rev(y, SALA, .6))
    # porta e sangue
    A('servidor_3', '163', 0, 8, .28); P('passos_2', '163', 0, .30, d=2.3, fx=lambda y: rev(y, SALA, .6)); P('pano_1', '163', 2.9, .35, d=1.0); P('respira_2', '163', 4.2, .30, d=3.4); P('coracao_1', '163', 4.8, .75, d=3.4)
    for k in range(3): por(X, filt(np.sin(2 * np.pi * np.cumsum(np.where(tm(1.0) % 1 < .5, 540, 430)) / SR), 'low', 1400) * np.minimum(1, (1.0 - tm(1.0)) * 20), em('163', k * 1.21), .035)
    # mísseis
    A('sirene_3', '164', .2, 14.6, .15, fx=far, sai=2); A('multidao_1', '164', 3.6, 3.0, .22, fx=lp(3000)); A('fogo_2', '164', .2, 6.4, .25)
    P('foguete_1', '164', .2, .42, d=2.4, a=1.5); P('missil_3', '164', 2.6, .45, d=2.6)
    for s_, n, g in [(.9, 'expl_l_3', .7), (1.75, 'expl_g_2', .6), (2.3, 'expl_l_2', .55), (2.75, 'expl_l_3', .5), (4.35, 'expl_g_2', .85), (5.35, 'expl_m_1', .7), (5.35, 'desabe_1', .5), (6.1, 'expl_g_2', .6)]: P(n, '164', s_, g, d=5 if s_ < 5 else 2, sai=1.2)
    # sala de TVs
    A('estatica_2', '165', 0, 6.3, .10, sai=.02); A('multidao_1', '165', 0, 6.3, .10, a=8, fx=lambda y: filt(y, 'band', [500, 3200]), sai=.02)
    for s_ in (.8, 2.2, 3.4, 4.6, 5.4): P('expl_l_3', '165', s_, .22, d=2.2, fx=lambda y: filt(y, 'band', [250, 2600]))
    P('respira_3', '165', 2.9, .32, d=3.2); P('expl_g_2', '165', 6.3, .75, sai=2); por(X, impacto(4), em('165', 6.3), .7); A('zumbido_2', '165', 6.4, 2.4, .10, sai=.1); P('vidro_1', '165', 6.5, .3)
    # Pedro
    for s_, n in [(.25, 'bastao_3'), (.75, 'bastao_2'), (1.2, 'bastao_3'), (1.7, 'bastao_2'), (2.15, 'bastao_3'), (2.7, 'bastao_2'), (3.2, 'bastao_3'), (3.7, 'bastao_3'), (4.02, 'whoosh_1'), (4.8, 'bastao_3')]: P(n, '166', s_, .55, d=.9, fx=lambda y: rev(y, SALA, .7), pan=.3 * (-1) ** int(s_ * 10))
    P('corpo_3', '166', 4.32, .5, d=1); P('corpo_2', '166', 5.0, .9, d=.9); P('expl_m_1', '166', 5.0, .35, d=1.2)
    # Dom
    A('servidor_3', '167', 0, 11.3, .30, sai=.05); P('passos_2', '167', .2, .42, d=2.6, fx=lambda y: rev(filt(y, 'low', 1800), SALAO, .8)); P('passos_2', '167', 7.2, .36, d=1.8, fx=lambda y: rev(filt(y, 'low', 1500), SALAO, .9)); P('faisca_3', '167', 9.9, .25, d=1.4); P('zap_1', '167', 10.85, .7); P('faisca_2', '167', 10.9, .5, d=.7)
    P('expl_g_2', '167', 11.4, .95, sai=2); P('expl_m_3', '167', 11.4, .9); P('vidro_2', '167', 11.45, .7); P('vidro_1', '167', 11.75, .4); P('corpo_3', '167', 12.05, .75); A('zumbido_2', '167', 11.7, 2.4, .13, sai=.6); A('fogo_1', '167', 11.5, 7.7, .34); P('faisca_1', '167', 12.6, .22); P('faisca_3', '167', 17.6, .2, d=1.4); P('passos_2', '167', 12.9, .35, d=1.1, fx=lambda y: rev(filt(y, 'low', 1500), SALAO, .6))
    # preto: coração
    P('coracao_1', '167', 18.2, 1.0, d=3.0, sai=.8)
    # terraço
    A('vento_2', '168', 0, 36.5, .26, ent=1.5, sai=.05); A('fogo_2', '168', 0, 36.5, .22, ent=1.5, sai=.05); A('sirene_3', '168', 0, 27, .085, a=10, fx=far, sai=3)
    for s_, n, g in [(1.0, 'expl_l_3', .55), (1.7, 'expl_g_2', .5), (2.4, 'expl_l_2', .6), (3.0, 'expl_l_3', .5), (4.1, 'expl_l_3', .42), (8.0, 'expl_l_2', .28), (9.35, 'expl_g_2', .85), (9.95, 'expl_m_1', .7), (10.4, 'expl_g_2', .7), (10.7, 'expl_l_3', .7), (14.4, 'expl_l_3', .3), (17.5, 'expl_l_2', .16), (21.5, 'expl_l_3', .35), (25.2, 'expl_l_2', .35)]: P(n, '168', s_, g, d=5, sai=2)
    for s_, n, g in [(32.75, 'expl_l_3', .3), (33.5, 'expl_l_2', .4), (34.05, 'expl_g_2', .8), (34.5, 'expl_g_2', .85), (34.9, 'expl_m_1', .7), (35.3, 'expl_g_2', 1.0)]: P(n, '168', s_, g, d=max(.5, 36.7 - s_), sai=.3)
    P('foguete_1', '168', .1, .28, d=2.4, a=1.5); P('missil_3', '168', 7.9, .4, d=1.5); P('respira_3', '168', 3.6, .55, d=2.6); P('passos_1', '168', 11.2, .45, d=2.2); P('metal_3', '168', 13.4, .75); P('metal_3', '168', 14.2, .75); P('metal_3', '168', 15.0, .7); P('respira_2', '168', 18.0, .3, d=2.4)
    P('pano_1', '168', 21.6, .5, d=1.6); P('pano_2', '168', 23.4, .35); P('pano_1', '168', 25.9, .45, d=1.5); P('mascara_2', '168', 26.6, .5, d=1.6); P('metal_1', '168', 27.3, .35, d=.5); P('respira_1', '168', 27.45, .45, d=1.0, ent=.05)
    # fim: a fita para e é ejetada (fecha com o começo)
    P('vhs_in_1', '169', 9.6, .4, a=0, d=1.7); return X
def vozes():
    V = np.zeros((N, 2)); J = {}
    for id, (pag, s_) in FALAS.items():
        x = ler(f'{D}/falas/{id}.wav', .9)[:, 0]; a = np.array([np.sqrt((x[i:i + SR // 30] ** 2).mean()) for i in range(0, len(x), SR // 30)]); J[id] = [round(float(min(1, v)), 2) for v in np.clip((a / (np.percentile(a, 92) + 1e-9) - .12) / .88, 0, 1.0)]
        r = np.sqrt((x[np.abs(x) > .02] ** 2).mean()); alvo = {'d1': .23, 'q1': .23, 'q2': .19}.get(id, .17); y = np.stack([x, x], 1) * alvo / r; y = np.tanh(y * 1.25) / 1.25 * 1.05
        cauda = np.concatenate([y, np.zeros((int(1.6 * SR), 2))]); k = {'d1': (SALAO, .40), 'q1': (SALAO, .32), 'i2': (SALA, .20), 'i3a': (SALA, .20), 'i3b': (SALA, .20), 'i1': (SALA, .22), 'q2': (SALA, .10), 'o1': (SALAO, .12)}[id]; por(V, rev(cauda, *k), em(pag, s_), 1.0)
    json.dump(J, open(os.path.join(os.path.dirname(__file__), '..', 'material', 'voz-ep2-trailer.json'), 'w')); return V
if __name__ == '__main__':
    if MODO == 'voz': vozes(); print('voz-ep2-trailer.json ok'); sys.exit()
    if MODO == 'musica' or not os.path.exists(f'{D}/musica.wav'): m = musica(); sf.write(f'{D}/musica.wav', m.astype(np.float32), SR, subtype='FLOAT')
    m = sf.read(f'{D}/musica.wav')[0]; v = vozes(); e = efeitos()
    # a voz manda: música e efeitos abaixam quando alguém fala
    en = np.abs(v).max(1); j = int(.05 * SR); en = np.maximum.reduceat(en, np.arange(0, N, j)); en = np.repeat(np.convolve(np.maximum(np.maximum(en, np.roll(en, -2)), np.roll(en, 3)), np.ones(5) / 5, 'same'), j)[:N]; duck = 1 / (1 + 5.0 * np.clip(en, 0, .35)); duck = duck[:, None]
    GM, GE = .82, .50; x = m * GM * duck ** 1.15 + e * GE * duck ** .9 + v; x = filt(x, 'high', 26); t = np.arange(N) / SR; x *= np.clip((TOTAL - t) / .5, 0, 1)[:, None]
    # limitador simples com olhada à frente
    p = np.abs(x).max(1); w = int(.004 * SR); q = np.maximum.reduceat(p, np.arange(0, N, w)); q = np.maximum(np.maximum(q, np.roll(q, -1)), np.roll(q, 1)); g = np.minimum(1, .89 / (q + 1e-9))
    for i in range(1, len(g)): g[i] = min(g[i], g[i - 1] + .012)
    g = np.interp(np.arange(N), np.arange(len(g)) * w + w / 2, g); x = np.clip(x * g[:, None], -.93, .93)
    sf.write(f'{D}/mix.wav', x[: int(TOTAL * SR)].astype(np.float32), SR); print('mix', round(TOTAL, 2), 's · pico', round(np.abs(x).max(), 2), '· limitou', round(float((g < .9).mean() * 100), 1), '% do tempo · menor ganho', round(float(g.min()), 2))
