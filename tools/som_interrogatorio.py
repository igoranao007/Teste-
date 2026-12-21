# Som do interrogatório: voz original do meme (intacta) + sala (zumbido da lâmpada, caneta no papel, soco na mesa, objetos pulando)
# uso: python3 tools/som_interrogatorio.py <vídeo original> → audio/140-interrogatorio.wav
import numpy as np, json, subprocess, sys, wave
from scipy.signal import butter, sosfilt
SR = 48000; DUR = 28.5; N = int(SR * DUR); R = np.random.default_rng(3); POU = 24.84
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
fil = lambda x, lo, hi: sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x); t = np.arange(N) / SR; s = np.zeros(N)
def poe(x, t0, g): i = int(t0 * SR); x = x[:N - i]; s[i:i + len(x)] += x * g
def env(n, at, de): u = np.arange(n) / SR; return np.minimum(1, u / at) * np.exp(-u / de)
s += (np.sin(2 * np.pi * 120 * t) * .5 + np.sin(2 * np.pi * 240 * t) * .3 + np.sin(2 * np.pi * 360 * t) * .12) * .006 + fil(R.normal(size=N), 80, 500) * .006
for a0, b0, tx in json.load(open('material/producao/interrogatorio/linhas.json')):                                     # caneta: um risco por traço
    u = a0
    while u < b0 - .05: d = R.uniform(.05, .11); n = int(d * SR); poe(fil(R.normal(size=n), 2200, 7000) * np.sin(np.pi * np.arange(n) / n) ** 1.5, u, R.uniform(.03, .06) * (2.2 if 'FICAR' in tx else 1)); u += d + R.uniform(.02, .07)
for u in (2.52, 2.86): n = int(.06 * SR); poe(np.sin(2 * np.pi * 210 * np.arange(n) / SR) * env(n, .001, .012) + fil(R.normal(size=n), 900, 3000) * env(n, .001, .006), u, .16)   # dedo na mesa
n = int(.5 * SR); u = np.arange(n) / SR; poe(np.sin(2 * np.pi * (58 + 90 * np.exp(-u * 35)) * u) * env(n, .001, .09) + .7 * fil(R.normal(size=n), 150, 1800) * env(n, .001, .03) + .25 * np.sin(2 * np.pi * 412 * u) * env(n, .001, .12), POU, .5)   # soco no tampo de metal
for k, (d, f) in enumerate(((.12, 2350), (.155, 2100), (.19, 2480), (.215, 1900), (.26, 2300))): n = int(.09 * SR); u = np.arange(n) / SR; poe((np.sin(2 * np.pi * f * u) + .5 * np.sin(2 * np.pi * f * 1.71 * u)) * env(n, .001, .018), POU + d, .16 * .8 ** k)   # caneca tilintando
n = int(.35 * SR); u = np.arange(n) / SR; poe(fil(np.sign(np.sin(2 * np.pi * np.cumsum(150 + 60 * u / .35) / SR)) * R.random(n), 400, 2200) * np.sin(np.pi * u / .35), POU + .10, .10)     # cadeira
m = min(N, len(a)); s[:m] += a[:m]; pk = np.abs(s).max(); s = np.where(np.abs(s) < .8, s, np.sign(s) * (.8 + .15 * np.tanh((np.abs(s) - .8) / .15))); s[-int(.3 * SR):] *= np.linspace(1, 0, int(.3 * SR))
w = wave.open('audio/140-interrogatorio.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.repeat(s[:, None], 2, 1) * 32767).astype('<i2').tobytes()); w.close(); print('ok pico', round(pk, 2), 'voz pico', round(np.abs(a).max(), 2))
