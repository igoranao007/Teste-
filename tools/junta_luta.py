"""LUTA COMPLETA: emenda as duas metades da trilha (cada uma guarda 1 s de cauda) numa mix só, com UM limitador pro filme inteiro.
uso: python tools/junta_luta.py <pasta de trabalho> <saida.wav>   (lê lutac1_s_mus/s_efe e lutac2_s_mus/s_efe)"""
import sys, os, json
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
D, OUT = sys.argv[1:3]; m = os.path.join(os.path.dirname(__file__), '../material/'); d1, d2 = (json.load(open(m + f'luta-completa-p{k}.json'))['dur'] for k in (1, 2)); SR = sf.info(f'{D}/lutac1_s_mus.wav').samplerate; TOT = d1 + d2; N = int(TOT * SR); y = np.zeros((N, 2))
for k, a in ((1, 0), (2, d1)):
    for s in ('s_mus', 's_efe'):
        x = sf.read(f'{D}/lutac{k}_{s}.wav')[0]; t = np.arange(len(x)) / SR
        if k == 1: x = x * np.clip((d1 + .95 - t) / .9, 0, 1)[:, None]
        if k == 2 and s == 's_mus' and os.environ.get('ANEL'): x = x * (1 - .45 * np.clip((t - 2.3) / .4, 0, 1) * np.clip((9.7 - t) / .5, 0, 1))[:, None]     # a música abre espaço pro som do anel
        i = int(round(a * SR)); n = min(len(x), N - i); y[i: i + n] += x[:n]
y = sosfiltfilt(butter(2, 26, 'high', fs=SR, output='sos'), y, axis=0); y *= np.clip((TOT - np.arange(N) / SR) / .06, 0, 1)[:, None]
p = np.abs(y).max(1); w = int(.004 * SR); q = np.maximum.reduceat(p, np.arange(0, N, w)); q = np.maximum(np.maximum(q, np.roll(q, -1)), np.roll(q, 1)); g = np.minimum(1, .86 / (q + 1e-9))
for i in range(1, len(g)): g[i] = min(g[i], g[i - 1] + .010)
y = np.clip(y * np.interp(np.arange(N), np.arange(len(g)) * w + w / 2, g)[:, None], -.9, .9); sf.write(OUT, y.astype(np.float32), SR); print('mix', round(TOT, 2), 's · limitou', round(float((g < .9).mean() * 100), 1), '%')
