"""Orquestra de GRAVAÇÕES de verdade (VSCO 2 Community Edition, CC0): cada nota é um músico gravado, com repetição alternada, força e pequenas imprecisões humanas.
uso: O = Orquestra('<pasta do vsco-2-ce>'); O.naipe('celloS', [(t, dur, tom, força)], N) → áudio estéreo de N amostras"""
import glob, re, os, numpy as np, soundfile as sf
SR = 44100; _N = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
# nome: (pasta, desvio de oitava do nome do arquivo, dura = sustenta?, soltura em s)
PASTAS = dict(celloS=('Strings/Cello Section/spic', 12, 0, .12), cello=('Strings/Cello Section/susvib', 12, 1, .35), celloT=('Strings/Cello Section/trem', 12, 1, .35), violaS=('Strings/Viola Section/spic', 12, 0, .10),
              violS=('Strings/Violin Section/Spic', 12, 0, .10), viol=('Strings/Violin Section/susVib', 12, 1, .35), violT=('Strings/Violin Section/Trem', 12, 1, .35), baixoS=('Strings/Solo Contrabass/Spic', 12, 0, .14), baixo=('Strings/Solo Contrabass/SusVib', 12, 1, .35),
              trompa=('Brass/F Horn/sus', 12, 1, .30), trompaS=('Brass/F Horn/stac', 12, 0, .15), tromb=('Brass/Tenor Trombone/sus', 12, 1, .28), tuba=('Brass/Tuba/sus', 12, 1, .30), piano=('Keys/Upright Nr1', 0, 0, .8))
def ler(f):
    x, sr = sf.read(f); x = np.stack([x, x], 1) if x.ndim == 1 else x[:, :2]
    if sr != SR: n = int(len(x) * SR / sr); i = np.arange(n) * sr / SR; x = np.stack([np.interp(i, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
    a = np.abs(x).max(1); k = np.argmax(a > a.max() * .03); return x[max(0, k - int(.006 * SR)):]
class Orquestra:
    def __init__(s, raiz): s.r = raiz; s.c = {}; s.idx = {}; s.g = np.random.default_rng(11)
    def notas(s, n):
        if n not in s.idx:
            p, d, *_ = PASTAS[n]; D = {}
            for f in sorted(glob.glob(glob.escape(f'{s.r}/{p}') + '/*.wav')):
                g = re.search(r'_([A-G])(#?)(\d)(?=[_.])', os.path.basename(f)); v = re.search(r'_(v\d|pp|mf|f)_', os.path.basename(f))
                if g: D.setdefault(_N[g[1]] + (g[2] == '#') + 12 * (int(g[3]) + 1) + d, {}).setdefault({'pp': 1, 'mf': 2, 'f': 3}.get(v[1], None) or int(v[1][1:]) if v else 1, []).append(f)
            assert D, p; s.idx[n] = D
        return s.idx[n]
    def amostra(s, f):
        if f not in s.c: s.c[f] = ler(f)
        return s.c[f]
    def naipe(s, nome, ev, N, humano=.010):
        D = s.notas(nome); sus, rel = PASTAS[nome][2:4]; M = np.zeros((N, 2)); rr = {}
        for t, d, m, v in sorted(ev):
            b = min(D, key=lambda q: abs(q - m)); cam = sorted(D[b]); u = min(1, v / 118); fs = D[b][cam[min(len(cam) - 1, int(u ** 1.3 * len(cam)))]]; rr[b] = rr.get(b, -1) + 1; x = s.amostra(fs[rr[b] % len(fs)])
            x = x / (np.sqrt((x[: SR] ** 2).mean()) * 6 + 1e-9); k = 2 ** ((m - b) / 12); q = int((d + rel * 4) * SR); i = np.arange(q) * k
            if sus and i[-1] > len(x) - 2:                                          # nota mais longa que a gravação: vai e volta no miolo, sem emenda
                a, z = len(x) * .35, len(x) * .75; j = i - a; per = 2 * (z - a); j = np.where(i > a, a + (z - a) - np.abs((j % per) - (z - a)), i); i = j
            i = i[i < len(x) - 2]; j = i.astype(int); w = (i - j)[:, None]; y = x[j] * (1 - w) + x[j + 1] * w; tt = np.arange(len(y)) / SR; y = y * np.exp(-np.clip(tt - d, 0, None) / rel * 2.2)[:, None]
            y[-300:] *= np.linspace(1, 0, min(300, len(y)))[:, None]; g = (.18 + .82 * u ** 1.6) * (1 + s.g.normal() * .07); p = max(0, int((t + s.g.normal() * humano * .6) * SR)); n = min(len(y), N - p)
            if n > 0: M[p:p + n] += y[:n] * g
        return M
    def solto(s, f): return ler(f'{s.r}/{f}.wav')
