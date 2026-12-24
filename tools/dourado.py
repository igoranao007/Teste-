"""O SOM DOURADO do anel do Oliveira se remontando — original, sintetizado do zero (sino de vidro + harpa + brilho + coro morno). Inspirado na sensação de "vida nascendo em ouro"; nenhum áudio de anime foi usado.
dourado(gomos, fecha) → estéreo começando em t=0 da cena. gomos = [[acorda, encaixa], …]"""
import numpy as np
from trilha_ep2_v2 import SR, SALAO, rev, filt, norm, por
F = lambda n: 440 * 2 ** ((n - 69) / 12)
def sino(n, d=3.2, brilho=1.0):                           # vidro: parciais quase harmônicos, cada um morrendo no seu tempo, batendo de leve entre os dois ouvidos
    t = np.arange(int(d * SR)) / SR; y = np.zeros((len(t), 2)); f = F(n)
    for r, a, q in ((1, 1, 1.5), (2.0, .55, 1.1), (3.01, .30 * brilho, .75), (4.17, .20 * brilho, .45), (5.43, .13 * brilho, .28), (8.2, .06 * brilho, .12)):
        if f * r > 17000: continue
        e = a * np.exp(-t / q)
        for c in (0, 1): y[:, c] += e * np.sin(2 * np.pi * f * r * (1 + (c - .5) * .0011) * t + c * .6)
    return y * np.minimum(1, t / .003)[:, None]
def harpa(n, d=2.6):                                      # corda dedilhada (Karplus-Strong), macia
    p = SR / F(n); m = int(p); r = np.random.default_rng(n); b = r.normal(size=m); b = np.convolve(np.r_[b, b], np.ones(5) / 5, 'same')[:m]; N = int(d * SR); y = np.zeros(N + m + 1); y[:m] = b - b.mean()
    for k in range(m, N, m - 1): j = min(m - 1, len(y) - k); y[k: k + j] = .9965 * .5 * (y[k - m: k - m + j] + y[k - m + 1: k - m + 1 + j])
    return norm(y[:N] * np.minimum(1, np.arange(N) / 90) * np.clip((N - np.arange(N)) / 4000, 0, 1))
def coro(notas, d, ent, sai):                             # cama quente: vozes desafinadas de leve, abafadas, com formante de "a"
    t = np.arange(int(d * SR)) / SR; y = np.zeros((len(t), 2)); r = np.random.default_rng(7)
    for n in notas:
        for v in range(4):
            f = F(n) * 2 ** (r.normal(0, 5) / 1200); vib = .0045 * np.sin(2 * np.pi * (4.6 + r.random()) * t + r.random() * 6) * np.clip(t / 1.2, 0, 1); ph = 2 * np.pi * np.cumsum(f * (1 + vib)) / SR + r.random() * 6; x = sum(np.sin(h * ph) * (1 / h) * (1 + 1.4 * np.exp(-((h * f - 800) / 260) ** 2) + .8 * np.exp(-((h * f - 1200) / 260) ** 2)) for h in range(1, 9)); p = r.random(); y[:, 0] += x * (1 - .7 * p); y[:, 1] += x * (.3 + .7 * p)
    return norm(filt(y, 'low', 2600, 1)) * (np.clip(t / ent, 0, 1) ** 1.3 * np.clip((d - t) / sai, 0, 1))[:, None]
NOTAS = [70, 74, 77, 81, 79, 84, 88, 91, 90, 93, 98, 102]; ACORDES = [(46, 58, 62, 65, 69), (48, 60, 64, 67, 74), (50, 57, 62, 66, 69, 78)]   # si♭ maior com sétima → dó → RÉ MAIOR (abre no fechamento)
def dourado(gomos, fecha):
    M = np.zeros((int((fecha + 7) * SR), 2)); r = np.random.default_rng(3); g0 = gomos[0][0]; a1, a2 = gomos[4][1], gomos[8][1]
    # coro: um acorde por grupo de quatro gomos
    for ac, a, b, g in ((ACORDES[0], g0 - .1, a1 + .5, .30), (ACORDES[1], a1 - .35, a2 + .5, .36), (ACORDES[2], a2 - .35, fecha + 2.6, .46)): por(M, coro(ac, b - a, 1.3 if a < a1 - .5 else .5, .9 if b < fecha else 2.2), a, g)
    # acordando: um harmônico sozinho pra cada pedaço que sai do chão, subindo de volume (sino ao contrário)
    for i, (l, k) in enumerate(gomos): x = sino(NOTAS[i], 1.3)[::-1]; por(M, norm(x) * (np.linspace(0, 1, len(x)) ** .7)[:, None], l - .1, .20, (-1) ** i * .5)
    # pó de luz: grãos agudos cada vez mais juntos
    t = g0
    while t < fecha + 1.6:
        u = np.clip((t - g0) / (fecha - g0), 0, 1); ac = ACORDES[0 if t < a1 else 1 if t < a2 else 2]; n = int(r.choice(ac[1:])) + int(r.choice([36, 36, 48])); n = min(n, 110); por(M, sino(n, .9, .5), t, (.020 + .034 * u) * (1 if t < fecha else np.exp(-(t - fecha) * 1.3)), r.uniform(-.8, .8)); t += (.17 - .11 * u) * r.uniform(.6, 1.4)
    # cada encaixe: sino + harpa uma oitava abaixo + dois ecos dourados
    for i, (l, k) in enumerate(gomos):
        n = NOTAS[i]; p = .45 * np.sin(i * 2.1); v = .30 + .012 * i; por(M, sino(n), k, v, p); por(M, harpa(n - 12), k, .24, -p); por(M, harpa(n - 24), k, .13, p)
        for e, (dt, gg) in enumerate(((.24, .10), (.48, .05))): por(M, sino(n + 12 if n < 92 else n, 1.6, .6), k + dt, gg, -p * (1.4 if e else -1.4))
    # fechou: corrida de harpa pra cima e o ré maior inteiro florescendo
    for j, n in enumerate((62, 66, 69, 74, 78, 81, 86, 90, 93, 98)): por(M, harpa(n), fecha - .30 + j * .034, .16, -.6 + .13 * j)
    for n, g in ((50, .30), (62, .34), (69, .28), (74, .30), (78, .28), (86, .22), (90, .16), (98, .10)): por(M, sino(n, 5.5), fecha, g, (n % 5 - 2) * .2)
    tt = np.arange(int(3.2 * SR)) / SR; por(M, np.stack([np.sin(2 * np.pi * F(38) * tt) * np.exp(-tt / 1.1) * np.minimum(1, tt / .02)] * 2, 1), fecha, .42)
    return norm(rev(M, SALAO, .55))
