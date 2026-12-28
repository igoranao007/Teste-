"""MÚSICA DO CORSA × METALIS (v2): composição própria. Do clima que o diretor pediu vêm só as MEDIDAS, não a melodia: 73 batidas por minuto, balanço em três, poucas batidas e enormes, tudo escuro (energia entre 200 e 800 Hz), parede de cordas e coro que não para, fá menor com o mi natural raspando.
industrial(M, som, m): escreve no canal de música M. m = marcas da cena q13b (PEG, CALA, RAI)."""
import numpy as np
from somcena import SR, tm, st, por, rev, filt, vari, borda, grave, SALAO
R = np.random.default_rng(73); hz = lambda n: 440 * 2 ** ((n - 69) / 12); B = 60 / 73; T3 = 1 / 3
def nrm(x): return x / (np.abs(x).max() + 1e-9)
def cordas(ns, d, hi=1100, sujo=1.6, ent=.8, sai=.5):     # naipe grave: seis arcos por nota, cada um andando sozinho
    t = tm(d); L = []
    for c in (0, 1):
        x = 0
        for i, n in enumerate(ns):
            for k in range(6): a = R.random() * 6; f = hz(n) * (1 + .0045 * (R.random() - .5) * 2 + .0022 * np.sin(2 * np.pi * (4.2 + R.random()) * t + a) + .002 * np.sin(2 * np.pi * .3 * t + a)); p = np.cumsum(f) / SR + R.random(); x = x + (2 * (p % 1) - 1) / (1 + .12 * i)
        x = nrm(x); L.append(filt(np.tanh(sujo * x), 'low', hi, 2) * (1 + .10 * np.sin(2 * np.pi * .27 * t + c * 2)))
    return borda(nrm(filt(np.stack(L, 1), 'high', 60, 2)), ent, sai)
def coro(n, d, ent=.5, sai=.6, vog=(560, 920, 2300)):     # vozes graves de homem, vogal fechada
    t = tm(d); L = []
    for c in (0, 1):
        x = 0
        for k in range(7): a = R.random() * 6; f = hz(n) * (1 + .007 * (R.random() - .5) * 2 + .005 * np.sin(2 * np.pi * (4.6 + .8 * R.random()) * t + a) * np.minimum(1, t / .8)); p = np.cumsum(f) / SR + R.random(); x = x + (2 * (p % 1) - 1)
        x = x + .10 * R.normal(size=len(t)) * np.abs(x).max() / 3; L.append(sum(g * filt(x, 'band', [q * .84, q * 1.18], 1) for q, g in zip(vog, (1, .7, .12))))
    return borda(nrm(np.stack(L, 1)), ent, sai)
def iguala(x):                                            # a balança medida na referência: 22 % de grave, 65 % de miolo (150 a 800 Hz), 13 % acima, quase nada de brilho
    a = filt(x, 'low', 130, 1); c = filt(x, 'high', 850, 1); b = x - a - c; y = .23 * a + 2.05 * b + 2.6 * c; return filt(filt(filt(y, 'low', 4200, 2), 'high', 34, 2), 'high', 110, 1)
def industrial(M, som, m):
    D0 = m['RAI'] + 1.0; T0 = m['CALA'] - 16 * B; X = np.zeros_like(M); BT = np.zeros_like(M); s = lambda n, r=1.0, d=3.0: borda(vari(som(n), r)[: int(d * SR)], .001, .25)
    # três pancadas: o TAMBOR (oco, enorme), a CHAPA (porta de ferro, abafada) e a CORRENTE
    def molda(x, n): return np.pad(x[:n], ((0, max(0, n - len(x))), (0, 0)))
    n = int(1.5 * SR); TAM = nrm(np.tanh(1.8 * (st(grave(1.5, 92, 40, 3.0)) * 1.0 + .8 * filt(molda(s('soco_1', .55, .9), n), 'low', 1400, 2) + .55 * filt(molda(s('corpo_1', .6, 1.2), n), 'low', 1100, 2) + .35 * st(filt(R.normal(size=n), 'band', [140, 620], 1) * np.exp(-tm(1.5) * 9)) / 2)))
    CHA = nrm(np.tanh(1.5 * (.9 * filt(molda(s('lataria_2', .58, 1.4), n), 'low', 1900, 2) + .7 * filt(molda(s('porta_2', .6, 1.2), n), 'low', 1700, 2) + .35 * st(filt(R.normal(size=n), 'band', [260, 1500], 1) * np.exp(-tm(1.5) * 11)) / 2))); COR = nrm(filt(s('metal_1', .42, 2.6), 'low', 1500, 2))
    tam = lambda t, g=1.0, p=0: por(BT, rev(TAM, SALAO, .38, 1.4), t, .62 * g, p); cha = lambda t, g=1.0, p=.1: por(BT, rev(CHA, SALAO, .55, 1.8), t, .46 * g, p); cor = lambda t, g=1.0, p=-.25: por(BT, rev(COR, SALAO, .6, 2.0), t, .20 * g, p)
    def pulso(a, b, g0, g1, nn=29):                       # coração em três, quase só sentido
        for i in range(int(round((b - a) * 3))): t = a + i * T3; y = np.sin(2 * np.pi * hz(nn) * tm(.24)) * np.exp(-tm(.24) * 11); y = np.tanh(2.6 * y) + .22 * filt(np.sign(np.sin(2 * np.pi * hz(nn + 12) * tm(.24))) * np.exp(-tm(.24) * 16), 'low', 900, 2); por(X, borda(st(y), .004, .04), T0 + t * B, (g0 + (g1 - g0) * i / ((b - a) * 3)) * (1.0 if i % 3 == 0 else .55))
    AC = ((29, 36, 41, 44, 48), (28, 36, 41, 44, 48), (26, 38, 41, 44, 48), (24, 36, 40, 43, 48))   # fá menor · mi no baixo · ré · dó: desce e não resolve
    # ── INTRODUÇÃO, 16 batidas: parede baixinha → tambor sozinho → chapa → coro → tudo, e some
    por(X, cordas((29, 36), T0 - m['PEG'] + .3, 420, 1.6, .7, .3), m['PEG'], .18)
    for i, g in enumerate((.26, .34, .44, .56)): por(X, cordas(AC[i], 4 * B + .5, (560, 760, 950, 1250)[i], 1.6 + .3 * i, .5, .5), T0 + 4 * i * B, g)
    pulso(0, 16, .10, .34)
    for k, g in ((0, .8), (4, .9), (6 + 2 * T3, .35), (7, .75), (8, 1.0), (10 + 2 * T3, .42), (11, .8), (12, 1.05), (13 + 2 * T3, .5), (14, .9), (14 + 2 * T3, .55), (15, .9), (15 + T3, .7), (15 + 2 * T3, .85)): tam(T0 + k * B, g, .1 * (-1) ** int(k))
    for k, g in ((6, .45), (10, .7), (13, .8), (15, .9)): cha(T0 + k * B, g)
    for k in (2, 9, 12): cor(T0 + k * B, .9, .3 * (-1) ** k)
    for k, nn, d, g in ((6, 53, 2.2, .16), (8, 55, 2.1, .22), (10, 56, 2.2, .26), (12, 52, 2.1, .32), (14, 55, 2.05, .38)): por(X, rev(coro(nn, d * B), SALAO, .5, 1.8), T0 + k * B, g)
    por(X, rev(coro(41, 4 * B), SALAO, .4, 1.6), T0 + 12 * B, .26)
    c = nrm(cordas((64, 65), 4 * B, 1500, 1.4, 4 * B * .95, .01)); por(X, c * np.linspace(.2, 1, len(c))[:, None], T0 + 12 * B, .20)        # mi contra fá, subindo
    a, b = int(m['CALA'] * SR), int((m['CALA'] + .06) * SR); w = np.linspace(1, 0, b - a)[:, None]
    for Z in (X, BT): Z[b:int(D0 * SR)] = 0; Z[a:b] *= w
    # ── O NOME, 8 batidas certas: a parede inteira. Morre seco
    for i, q in enumerate((0, 3)): por(X, cordas(tuple(AC[q]) + (53 if q == 0 else 52,), 4 * B + .3, 1500, 2.2, .015 if i == 0 else .2, .3), D0 + 4 * i * B, .60)
    for k, nn, d in ((0, 60, 2.1), (2, 56, 1.1), (3, 55, 1.1), (4, 52, 2.1), (6, 55, 1.1), (7, 53, 1.1)): por(X, rev(coro(nn, d * B, .06 if k == 0 else .16, .3), SALAO, .5, 1.8), D0 + k * B, .40, -.1); por(X, coro(nn - 12, d * B, .06, .3), D0 + k * B, .30, .15)
    T0 = D0; pulso(0, 8, .34, .34)
    for k, g in ((0, 1.25), (1 + 2 * T3, .6), (2, .95), (3 + 2 * T3, .6), (4, 1.2), (5 + 2 * T3, .6), (6, .95), (7 + T3, .7), (7 + 2 * T3, .85)): tam(D0 + k * B, g, .1 * (-1) ** int(k))
    for k, g in ((1, .8), (3, 1.0), (5, .8), (7, 1.0)): cha(D0 + k * B, g)
    for k in (0, 4): cor(D0 + k * B, 1.3)
    fimm = D0 + 8 * B; Y = iguala(X * .92 + np.tanh(1.25 * BT) * .80); c = int(fimm * SR); Y[c:] = 0; Y[c - 120:c] *= np.linspace(1, 0, 120)[:, None]; M += np.tanh(1.25 * Y) * .80
    return fimm
if __name__ == '__main__':
    import sys, json, os, wave; from somcena import ler; m = json.load(open('material/ep2/marcas_q13b.json')); P = sys.argv[2:]; som = lambda n: next(st(ler(f'{d}/{n}.mp3')) for d in P if os.path.exists(f'{d}/{n}.mp3')); M = np.zeros((int(m['FIM'] * SR), 2)); f = industrial(M, som, m); print('acaba', round(f, 2), 'pico', np.abs(M).max())
    for nm, a, b in (('intro', m['PEG'] + 4, m['CALA']), ('nome', m['RAI'] + 1, f)): x = M[int(a * SR):int(b * SR)].mean(1); X = np.abs(np.fft.rfft(x)) ** 2; q = np.fft.rfftfreq(len(x), 1 / SR); T = X[(q > 20)].sum(); print(nm, 'centro (amplitude) Hz', round((np.sqrt(X) * q)[q < 8000].sum() / np.sqrt(X)[q < 8000].sum()), 'faixas %', {f'{l}-{h}': round(100 * X[(q >= l) & (q < h)].sum() / T, 1) for l, h in ((20, 150), (150, 800), (800, 4000), (4000, 16000))}, 'rms dB', round(20 * np.log10(np.sqrt((x ** 2).mean())), 1))
    w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(M, -1, 1) * 32000).astype('<i2').tobytes())
