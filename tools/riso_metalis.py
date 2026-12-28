# A RISADA MACABRA do Metalis (diretor, 28/12: "não é macabro, pode pegar na net"). Risadas reais CC0 do freesound:
#   659757 "Laughing Vampire Boss" (corpo), 786076 "Brooding Sinister Laughter" (começo grave), 221520 "mocking demon laugh growl" (garganta no fim)
# corpo mais grave + a mesma risada uma oitava embaixo + tremor de velocista (23 Hz) + cresce até ser cortada seca
import subprocess, sys, json, numpy as np, soundfile as sf
D, SAI = sys.argv[1], sys.argv[2]; SR = 44100; M = json.load(open('/home/user/Teste-/material/ep2/marcas_q13b.json')); T = M['CALA'] - M['RI']; PRE = .95
def le(i, a, d, r=1.0, tempo=1.0, fx=''):
    f = f'atrim={a}:{a + d},asetpts=N/SR/TB,aresample={SR},asetrate={int(SR * r)},aresample={SR},atempo={tempo}' + (',' + fx if fx else '')
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{D}/{i}.mp3', '-ac', '1', '-af', f, '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, stdin=subprocess.DEVNULL).stdout, dtype=np.float32).astype(float); x = x / (abs(x).max() + 1e-9); k = int(.008 * SR); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); return x
Y = np.zeros(int((PRE + T + .4) * SR))
def poe(x, t, g): a = int(t * SR); x = x[:max(0, len(Y) - a)]; Y[a:a + len(x)] += x * g
poe(le('786076', .30, 2.2, .80), 0, .34)
corpo = [(.74, 4.24, .76), (2.62, 2.36, .84)]; t = PRE
for a, d, r in corpo:
    poe(le('659757', a, d, r), t, .95); poe(le('659757', a, d, r * .5, 2.0, 'lowpass=f=1500'), t + .012, .62); poe(le('659757', a, d, r * 1.02, 1.0, 'highpass=f=900'), t + .031, .22); t += d / r
poe(le('221520', .2, 6.0, .72, 1.0, 'lowpass=f=2600'), PRE + 2.6, .34)
n = np.arange(len(Y)) / SR; tr = np.interp(n, [0, PRE, PRE + T], [0, .10, .42]); Y *= 1 - tr * (.5 + .5 * np.sin(2 * np.pi * 23 * n)); Y *= np.interp(n, [0, PRE, PRE + 2, PRE + T], [.6, .8, .95, 1.15]); Y = np.tanh(Y * 2.4) * .86; c = int((PRE + T) * SR); k = int(.018 * SR); Y[c - k:c] *= np.linspace(1, 0, k); Y = Y[:c]; sf.write(SAI, Y, SR); print('risada', round(len(Y) / SR, 2), 'corpo ate', round(t - PRE, 2), 'precisa', round(T, 2))
