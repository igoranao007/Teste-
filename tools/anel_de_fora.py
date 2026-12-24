"""Encaixa um efeito curto trazido pelo diretor na cena do anel (o arquivo NÃO vai pro repositório). Saída no tempo da cena, pra usar com ANEL=<wav> em trilha_luta_c2.py e em junta_luta.py.
uso: python tools/anel_de_fora.py <efeito.wav 44,1 kHz> <segundo em que o brilho começa no efeito> <saida.wav>"""
import sys, os, json
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt, fftconvolve
F, INI, OUT = sys.argv[1], float(sys.argv[2]), sys.argv[3]; x, SR = sf.read(F, always_2d=True); x = np.repeat(x, 2, 1) if x.shape[1] == 1 else x
C = json.load(open(os.path.join(os.path.dirname(__file__), '../material/luta-completa-p2.json')))['cenas'][0]; G = [g[1] for g in C['gomos']]; l0 = C['gomos'][0][0]; FE = 8.35
x = x[int((INI - .03) * SR):]; x = sosfiltfilt(butter(2, 420, 'high', fs=SR, output='sos'), x, axis=0); n = len(x); t = np.arange(n) / SR; x *= (np.clip(t / .015, 0, 1) * np.clip((n / SR - t) / .22, 0, 1))[:, None]; x /= np.abs(x).max()
r = np.random.default_rng(4); k = int(2.6 * SR); ir = r.normal(size=(k, 2)) * np.exp(-6.2 * np.arange(k) / k)[:, None]; ir = sosfiltfilt(butter(2, [500, 7000], 'band', fs=SR, output='sos'), ir, axis=0); ir /= np.sqrt((ir ** 2).sum(0))
def eco(y, m): y = np.concatenate([y, np.zeros((k, 2))]); w = np.stack([fftconvolve(y[:, c], ir[:, c])[: len(y)] for c in (0, 1)], 1); return y + w * m     # cauda: o efeito é curto e não pode acabar seco
M = np.zeros((int(13 * SR), 2))
for a, g, m in ((l0, .34, .35), (G[0], .50, .25), (G[4], .56, .25), (G[8], .62, .25), (FE, .92, .55)): y = eco(x, m) * g; i = int((a - .03) * SR); j = min(len(y), len(M) - i); M[i: i + j] += y[:j]     # acorda · um toque a cada quatro gomos · fecha
M *= np.clip((12.5 - np.arange(len(M)) / SR) / 1.5, 0, 1)[:, None]; sf.write(OUT, M.astype(np.float32), SR); print('pico', round(float(np.abs(M).max()), 2), [round(a, 2) for a in (l0, G[0], G[4], G[8], FE)], 'dura', round(n / SR, 2))
