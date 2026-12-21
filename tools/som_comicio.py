# Som do comício: áudio original do meme até 6,5 s + final sintetizado (silêncio com grilo, vaia, tomates, passos, câmera lenta, estouro na lente)
# uso: python3 tools/som_comicio.py <áudio original> <tempos.json> → audio/130-comicio.wav
import numpy as np, json, subprocess, sys
from scipy.signal import butter, sosfilt, sosfiltfilt, resample
SR = 48000; J = json.load(open(sys.argv[2])); T = J['T']; N = int(J['dur'] * SR); R = np.random.default_rng(7)
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
fil = lambda x, lo, hi, o=2: sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
low = lambda x, f, o=2: sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def mundo_video(w):                                   # relógio do mundo → tempo do vídeo (câmera lenta)
    d = (T['M1'] - T['M0']) * T['KM']; return w if w < T['M0'] else T['M0'] + (w - T['M0']) / T['KM'] if w < T['M0'] + d else w - T['M0'] - d + T['M1']
fim = np.zeros(N)
def poe(x, t, g=1.):
    i = int(t * SR); 
    if i < 0: x = x[-i:]; i = 0
    x = x[:max(0, N - i)]; fim[i:i + len(x)] += x * g
def env(n, at, de): t = np.arange(n) / SR; return np.minimum(1, t / at) * np.exp(-np.maximum(0, t - at) / de)
# vaia: 90 vozes "uuu" (dente de serra com formantes de U), cada uma com altura, vibrato e fôlego próprios
def vaia(dur, n=90):
    L = int(dur * SR); t = np.arange(L) / SR; out = np.zeros(L)
    for k in range(n):
        f0 = R.choice([R.uniform(95, 165), R.uniform(170, 290)]); at = R.uniform(0, .35); per = R.uniform(1.1, 1.9); fz = R.uniform(0, 1)
        f = f0 * (1 + .012 * np.sin(2 * np.pi * R.uniform(4, 6.5) * t + R.uniform(0, 6)) - .16 * (((t - at) / per + 0) % 1)) ; ph = np.cumsum(f) / SR + fz
        s = 2 * (ph % 1) - 1; u = np.clip((t - at) / per, 0, None) % 1; e = np.clip(u / .08, 0, 1) * np.clip((1 - u) / .22, 0, 1) * (t > at); F1 = R.uniform(290, 370)
        out += (fil(s, F1 * .75, F1 * 1.3) + .85 * fil(s, 650, 1050) + .55 * fil(s, 2000, 3000)) * e * R.uniform(.4, 1)
    out += 1.6 * fil(R.normal(size=L), 700, 4500) * np.abs(out).mean(); return out / np.abs(out).max()
v0 = T['T_E2']; dv = T['T_LENTE'] + .05 - v0; V = vaia(dv)
tt = np.arange(len(V)) / SR + v0                       # na câmera lenta a vaia afunda (fita desacelerando) e volta
vel = 1 - .5 * np.clip((tt - T['M0']) / .18, 0, 1) * np.clip((T['M1'] + .1 - tt) / .25, 0, 1); pos = np.cumsum(vel); V = np.interp(pos, np.arange(len(V)), V)
V *= np.clip((tt - v0) / .10, 0, 1); poe(V, v0, .62)
# silêncio: grilo + uma tosse longe + vento de sala
sil = [6.5, T['T_E2']]; L = int((sil[1] - sil[0]) * SR); poe(fil(R.normal(size=L), 120, 700) * .010, sil[0])
for t0 in (6.78, 7.42, 8.02):
    for j in range(3): n = int(.045 * SR); t = np.arange(n) / SR; poe(np.sin(2 * np.pi * 4300 * t) * np.sin(np.pi * t / .045) * (.6 + .4 * np.sin(2 * np.pi * 95 * t)), t0 + j * .062, .16)
for t0, g in ((7.22, .20), (7.36, .13)): n = int(.13 * SR); poe(fil(R.normal(size=n), 350, 1700) * env(n, .006, .035), t0, g)
# tomates: estouro (baque + polpa) em cada impacto e assobio nos que passam rente
def splat(g=1, k=1.): n = int(.30 * SR); t = np.arange(n) / SR; x = np.sin(2 * np.pi * (150 * k * np.exp(-t * 22) + 55) * t) * env(n, .002, .04) * 1.0; q = fil(R.normal(size=n), 350 * k, 2600 * k) * env(n, .003, .035); s = fil(R.normal(size=n), 700, 3800) * (R.random(n) > .985) * env(n, .02, .10) * 5; return (x * .8 + q * .8 + s * .5) * g
for m in J['tm']:
    tv = mundo_video(m['w'])
    if tv < T['T_LENTE'] and T['T_E3'] - .1 < tv: lento = T['M0'] < tv < T['M1']; poe(splat(k=.55 if lento else R.uniform(.8, 1.25)), tv, R.uniform(.20, .42))
def assobio(d, f0, f1):
    n = int(d * SR); x = R.normal(size=n); X = np.zeros(n); m = 16; w = np.hanning(2 * n // m + 2)
    for k in range(m + 1): c = k * n // m; h = n // m; i0, i1 = max(0, c - h), min(n, c + h); f = f0 * (f1 / f0) ** (k / m); y = fil(x, f * .75, f * 1.3); X[i0:i1] += y[i0:i1] * w[i0 - (c - h):i0 - (c - h) + i1 - i0]
    u = np.arange(n) / n; X *= np.sin(np.pi * u) ** 2; return X / (np.abs(X).max() + 1e-9)
E3 = T['T_E3']
for u in (.20, .30, .60, .97, 1.22, 1.32, 1.42, 2.44, 2.52, 2.72): poe(assobio(.26, 1900, 600), mundo_video(E3 + u) - .13, .26)
for u in (1.80, 1.88, 1.97): poe(assobio(.75, 520, 170), mundo_video(E3 + u) - .37, .55)      # Matrix
n = int(.5 * SR); poe(low(np.sin(2 * np.pi * np.cumsum(np.linspace(190, 38, n)) / SR), 400) * env(n, .01, .2), T['M0'], .6)
# passos: ciclo de .46 s = 2 pés; tábua oca; para no ar, baque na chegada
def passo(g=1): n = int(.12 * SR); t = np.arange(n) / SR; return (np.sin(2 * np.pi * (95 + 60 * np.exp(-t * 60)) * t) * env(n, .001, .03) + .45 * fil(R.normal(size=n), 500, 2400) * env(n, .001, .010)) * g
u = .06
while u < 3.3:
    if not T['R_SALTO'] + .25 < u < T['R_POUSO'] - .02: poe(passo(), T['T_E4'] + u, .38)
    u += .23
n = int(.62 * SR); f = 420 + 900 * np.sin(np.pi * np.arange(n) / n * .95) ; poe(np.sin(2 * np.pi * np.cumsum(f * (1 + .01 * np.sin(np.arange(n) / SR * 40))) / SR) * np.sin(np.pi * np.arange(n) / n) ** .6, T['T_E4'] + T['R_SALTO'] + .30, .13)   # apito de êmbolo no salto
poe(passo(2.2), T['T_E4'] + T['R_SALTO'] + .95, .5); poe(assobio(.35, 400, 1800), T['T_LENTE'] - .33, .5); 
# tom de disco velho (igual ao filtro do original) + estalos; na lente o som é cortado e sobra o respingo
fim = fil(fim, 130, 4200) * 1.25
c = int(T['T_LENTE'] * SR); fim[c:] *= np.exp(-np.arange(N - c) / SR / .03)
s = np.concatenate([splat(1.5, .6), np.zeros(SR)]); x = np.zeros(N); x[c:c + len(s)] += s[:N - c]
for d in (.42, .66, .80): k = c + int(d * SR); n = int(.05 * SR); t = np.arange(n) / SR; x[k:k + n] += np.sin(2 * np.pi * (700 + 900 * t / .05) * t) * env(n, .004, .012) * .16
fim += fil(x, 60, 5000) * .8
g0 = int(6.5 * SR); mz = np.zeros(N); m = min(len(a), g0); o = a[:m].copy(); fd = int(.025 * SR); o[-fd:] *= np.linspace(1, 0, fd); mz[:m] = o
rms = lambda x: np.sqrt((x ** 2).mean()); alvo = rms(a[int(.5 * SR):int(5.4 * SR)]); k = alvo * .85 / rms(fim[int(v0 * SR):c]); fim *= k; print('rms original %.3f, ganho do final %.2f' % (alvo, k))
fim[:g0] = 0; est = (R.random(N) > .99993) * R.normal(size=N) * .35; est[:g0] = 0; est[int((T['T_LENTE'] + .9) * SR):] = 0; mz += fim + fil(est, 500, 5000)
mz = np.tanh(mz * 1.1) / 1.1; mz *= min(1, .93 / np.abs(mz).max()); mz[-int(.03 * SR):] *= np.linspace(1, 0, int(.03 * SR))
import wave; w = wave.open('audio/130-comicio.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.repeat(mz[:, None], 2, 1) * 32767).astype('<i2').tobytes()); w.close(); print('ok', len(mz) / SR)
