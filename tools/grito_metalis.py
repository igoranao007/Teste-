# O GRITO do Metalis (diretor, 28/12: "gritar como se tivesse sido torturado, e depois rir"). Gritos de ator, CC0 do freesound:
#   556976 "Male Screams [1]" · 171819 "Torture screams and moans" · 876075 "Man in excruciating pain" · 542128 "Male increasing scream" · 612699 "Infected zombie man dying growl" · 233152 "Pig - Scream 2" · 813270 "Creature's Last Breath"
# Começa GENTE (dor limpa), entra bicho no meio, termina monstro (oitava abaixo, distorção). Corta SECO; no silêncio só a respiração.
#   python grito_metalis.py <pasta dos mp3> <saida.wav>   (o tempo 0 do arquivo = ERGUE)
import subprocess, sys, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
D, SAI = sys.argv[1], sys.argv[2]; SR = 44100; M = json.load(open('/home/user/Teste-/material/ep2/marcas_q13b.json')); E = M['ERGUE']; T = {k: M[k] - E for k in ('ACE', 'CRESCE', 'MUDO', 'ABRE', 'SOBE', 'APG', 'SUS', 'SUSF', 'RI')}
def le(i, a, d, r=1.0, tempo=1.0, ent=.012, sai=.06, r2=None):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{D}/{i}.mp3', '-ac', '1', '-af', f'atrim={a}:{a + d},asetpts=N/SR/TB,atempo={tempo},aresample={SR}', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, stdin=subprocess.DEVNULL).stdout, dtype=np.float32).astype(float)
    v = np.linspace(r, r2 or r, len(x)); p = np.cumsum(v); p = p[p < len(x) - 1]
    if r < 1 or (r2 or r) < 1: n = int(len(x) / np.mean(v)); v = np.interp(np.linspace(0, 1, n), [0, 1], [r, r2 or r]); p = np.cumsum(v); p = p[p < len(x) - 1]
    y = np.interp(p, np.arange(len(x)), x); y /= abs(y).max() + 1e-9; a, b = int(ent * SR), int(sai * SR); y[:a] *= np.linspace(0, 1, a); y[-b:] *= np.linspace(1, 0, b); return y
f = lambda x, t, q: sosfiltfilt(butter(2, q, t, fs=SR, output='sos'), x); suja = lambda x, k: np.tanh(x * k) / np.tanh(k)
def trem(x, hz, k): n = np.arange(len(x)) / SR; return x * (1 - k * (.5 + .5 * np.sin(2 * np.pi * hz * n)))
Y = np.zeros(int((T['RI'] + 1) * SR))
def poe(x, t, g): a = int(t * SR); x = x[:max(0, len(Y) - a)]; Y[a:a + len(x)] += x * g
def corta(x, d, s=.05): x = x[:int(d * SR)].copy(); k = int(s * SR); x[-k:] *= np.linspace(1, 0, k); return x
# caído: ar curto; o primeiro osso arranca um grunhido
poe(f(le('876075', 0, .9, .92), 'low', 3500), .75, .30); poe(le('876075', 1.62, .45, .95), 1.62, .60)
# 1º grito: humano, limpo
poe(suja(corta(le('556976', .55, 2.4, .97, 1.0), 1.36, .10), 1.4), 2.10, .95)
# de quatro: geme, arranha, grita entre dente
poe(le('876075', 2.5, .65, .9), 3.45, .50); poe(le('876075', 4.0, 1.9, .92), 4.02, .55)
# 2º grito: agarrado na cabeça, batendo na árvore; o porco entra por baixo
x = suja(corta(le('171819', 4.85, 4.6, .92, 1.0, r2=.98), 1.92, .06), 1.8); poe(x, 5.56, 1.0); poe(f(corta(le('233152', .3, 1.7, .62), 1.9, .3), 'high', 250), 5.62, .26)
# o olho enche de preto: choraminga, sem ar
poe(f(le('575674', 14.0, .65, .9), 'low', 4200), T['ACE'] + .10, .34)
# 3º grito: a boca rasga. Gente → bicho → monstro, três camadas que afinam pra baixo até cortar SECO
a = T['ACE'] + .66; d = T['MUDO'] - a; n = lambda x: np.arange(len(x)) / len(x)
x = le('171819', 14.85, 4.4, .98, 1.0, r2=.62); poe(suja(trem(corta(x, d, .012), 23, .30), 2.6), a, .95)
x = le('171819', 25.65, 3.1, .50, .62); x = corta(x, d - 1.2, .012); poe(f(suja(x * np.minimum(1, 2 * n(x)), 2.5), 'low', 2600), a + 1.2, .75)
x = le('612699', 3.6, 9.0, .80, 1.5); x = corta(x, d - 1.4, .012); poe(x * np.minimum(1, 1.6 * n(x)), a + 1.4, .55)
x = le('233152', .3, 1.7, .55, .7); poe(corta(x, d - 2.1, .012), a + 2.1, .34); x = le('542128', 8.6, 2.6, .55); poe(corta(x, d - 1.9, .012), a + 1.9, .40)
Y[int(T['MUDO'] * SR):] = 0
# silêncio. Uma respiração grossa, molhada. Outra, mais perto. E prende
for t, i, g, r in ((T['MUDO'] + .95, .10, .20, .62), (T['ABRE'] + .55, 2.2, .26, .58), (T['SOBE'] + .75, 5.4, .36, .54)): poe(f(le('813270', i, .85, r, .8, .15, .3), 'low', 2400), t, g)
# a cabeça chacoalha no escuro: garganta batendo, cresce e APAGA
n_ = int(.62 * SR); a = int((T['APG'] - .55) * SR); x = f(le('612699', 5.0, 1.2, .55), 'low', 1800)[:n_]; w = np.arange(len(x)) / SR; Y[a:a + len(x)] += x * (.15 + .5 * w / w[-1]) * (np.sin(2 * np.pi * 15 * w) > 0) * .8; Y[int(T['APG'] * SR):int(T['SUS'] * SR)] = 0
# O SUSTO: tudo de uma vez, corta no meio
d = T['SUSF'] - T['SUS']; a = T['SUS']
for i, q, dur, rr, g in (('171819', 14.95, 1.2, 1.12, .9), ('171819', 25.7, 1.6, .60, .8), ('233152', .35, 1.0, .80, .8), ('542128', 9.2, 1.2, .72, .6), ('612699', 4.2, 1.6, .70, .7)): poe(corta(suja(le(i, q, dur, rr, ent=.002), 3.2), d, .006), a, g)
Y[int(T['SUSF'] * SR):] = 0
Y = np.tanh(Y * 1.25) * .92; sf.write(SAI, Y, SR); print('grito', round(len(Y) / SR, 2), 'pico', round(abs(Y).max(), 2))
