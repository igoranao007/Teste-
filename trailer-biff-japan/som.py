"""Trilha do trailer BIFF — NEW ERA: JAPAN, toda sintetizada (nada de áudio de terceiros).

  python3 som.py  →  out/trilha.wav  (48 kHz, estéreo, 30 s)

Melodia: "Kimigayo" (Hayashi/Oku, harmonização Eckert, 1880 — domínio público), compassos 1–6,
transcrita da partitura LilyPond da Wikipédia. O resto (efeito do apagão do tempo, relógio, sino,
guerra, taikos) é desenho de som original. Os tempos vêm de timeline.json (mesmos do index.html).
"""
import json, os
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

DIR = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(os.path.join(DIR, 'timeline.json')))
SR = 48000
N = int(TL['dur'] * SR)
mix = {k: np.zeros((N, 2)) for k in ('musica', 'sfx', 'amb', 'kc', 'ext')}
R = np.random.default_rng(1902)


def t_(d):
    return np.arange(int(d * SR)) / SR


def put(bus, t0, sig, gain=1.0, pan=0.0):
    """soma sig (mono ou estéreo) no barramento a partir de t0 s"""
    if sig.ndim == 1:
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        sig = np.stack([sig * l, sig * r], 1) * np.sqrt(2)
    i0 = int(t0 * SR)
    if i0 < 0:
        sig, i0 = sig[-i0:], 0
    n = min(len(sig), N - i0)
    if n > 0:
        mix[bus][i0:i0 + n] += sig[:n] * gain


def filt(x, kind, f, order=2):
    sos = butter(order, f, btype=kind, fs=SR, output='sos')
    return sosfilt(sos, x, axis=0)


def noise(d):
    return R.standard_normal(int(d * SR))


def env(d, a=.01, r=.1, curve=1.0):
    n = int(d * SR)
    e = np.ones(n)
    na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na) ** curve
    e[-nr:] *= np.linspace(1, 0, nr) ** 1.5
    return e


def expdec(d, tau):
    return np.exp(-t_(d) / tau)


def hz(nota):
    nomes = {'C': -9, 'D': -7, 'E': -5, 'F': -4, 'G': -2, 'A': 0, 'B': 2}
    s = nomes[nota[0]] + (1 if '#' in nota else 0) - (1 if nota[1] == 'b' and len(nota) > 2 else 0)
    oit = int(nota[-1])
    return 440 * 2 ** ((s + (oit - 4) * 12) / 12)


# ---------- instrumentos ----------
def metal(f, d, brilho=8.0, vib=.004, voices=3, det=4, a=.05, r=.18, nh=18):
    """naipe de metais: soma aditiva, mais harmônicos no ataque (abre como um trombone)"""
    t = t_(d)
    e = env(d, a, r)
    b = brilho * (.55 + .45 * np.minimum(1, t / max(a * 2.5, 1e-3)))
    out = np.zeros_like(t)
    for v in range(voices):
        c = (v - (voices - 1) / 2) * det
        fv = f * 2 ** (c / 1200)
        ph = 2 * np.pi * np.cumsum(fv * (1 + vib * np.sin(2 * np.pi * 5.2 * t + v) * np.minimum(1, t / .35))) / SR
        for n in range(1, nh + 1):
            if fv * n > 12000:
                break
            out += np.sin(n * ph + v * n) * np.exp(-n / b) / n ** .6
    return out * e / voices * .35


def cordas(f, d, a=.25, r=.5, voices=5, det=9, nh=14):
    t = t_(d)
    out = np.zeros_like(t)
    for v in range(voices):
        c = (v - (voices - 1) / 2) * det / ((voices - 1) / 2)
        fv = f * 2 ** (c / 1200)
        ph = 2 * np.pi * np.cumsum(fv * (1 + .003 * np.sin(2 * np.pi * 5.6 * t + v * 1.3))) / SR
        for n in range(1, nh + 1):
            if fv * n > 10000:
                break
            out += np.sin(n * ph + R.uniform(0, 6)) / n * np.exp(-n / 7)
    return filt(out * env(d, a, r) / voices * .3, 'low', 5000)


def taiko(d=1.6, f0=72, f1=46, grande=1.0):
    t = t_(d)
    f = f1 + (f0 - f1) * np.exp(-t / .06)
    corpo = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (.35 * grande))
    pele = np.sin(2 * np.pi * np.cumsum(f * 2.3) / SR) * np.exp(-t / .12) * .35
    tapa = filt(noise(d), 'band', [250, 1800]) * np.exp(-t / .02) * .5
    return np.tanh((corpo + pele + tapa) * 1.4) * .9


def estouro(d=2.5, grave=45, dist=0.0):
    """canhão: sopro de graves + estalo; dist 0..1 deixa abafado"""
    t = t_(d)
    sub = np.sin(2 * np.pi * np.cumsum(grave + 40 * np.exp(-t / .05)) / SR) * np.exp(-t / .5)
    ruido = filt(noise(d), 'low', 900 - 650 * dist) * np.exp(-t / (.35 + .4 * dist))
    estalo = filt(noise(d), 'high', 1500) * np.exp(-t / .015) * (1 - dist)
    return np.tanh((sub * 1.2 + ruido * 1.5 + estalo * .6) * 1.3)


def sino(f=98, d=7.0):
    """sino de templo: parciais inarmônicas com batimento"""
    t = t_(d)
    out = np.zeros_like(t)
    for rto, amp, tau in [(.5, .7, 6), (1, 1, 4.5), (1.19, .5, 3), (1.56, .45, 2.4), (2.0, .4, 2.2), (2.51, .3, 1.6), (2.66, .25, 1.4), (3.01, .2, 1.1), (4.1, .15, .8), (5.4, .1, .5)]:
        out += amp * np.sin(2 * np.pi * f * rto * t + R.uniform(0, 6)) * np.exp(-t / tau) * (1 + .15 * np.sin(2 * np.pi * (.7 + rto * .3) * t))
    golpe = filt(noise(d), 'band', [300, 3000]) * np.exp(-t / .01) * .6
    return (out / 3 + golpe) * np.minimum(1, t / .002)


def tique(f=1900, d=.09):
    t = t_(d)
    clique = filt(noise(d), 'band', [2000, 7000]) * np.exp(-t / .002)
    res = np.sin(2 * np.pi * f * t) * np.exp(-t / .018) + .5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / .008)
    return clique * .7 + res * .5


def whoosh(d, f0, f1, q=.6):
    """ruído com banda passante varrendo de f0 a f1"""
    n = int(d * SR)
    x = noise(d)
    out = np.zeros(n)
    blk = 1024
    for i in range(0, n, blk):
        k = i / n
        fc = f0 * (f1 / f0) ** k
        lo, hi = max(30, fc * (1 - q / 2)), min(SR / 2 - 100, fc * (1 + q / 2))
        out[i:i + blk] = filt(x[max(0, i - 2048):i + blk], 'band', [lo, hi])[-len(x[i:i + blk]):]
    return out


def reverso(x):
    return x[::-1].copy()


def reverb_ir(d=3.0, tau=.9, seed=3):
    rr = np.random.default_rng(seed)
    t = t_(d)
    ir = np.stack([rr.standard_normal(len(t)), rr.standard_normal(len(t))], 1) * np.exp(-t / tau)[:, None]
    ir = filt(ir, 'low', 6000)
    ir[:int(.012 * SR)] = 0
    return ir / np.sqrt((ir ** 2).sum(0))


def reverb(x, ir, mixw=.3):
    w = np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in range(2)], 1)
    return x * (1 - mixw) + w * mixw * 3


# ============ 0 – 4.2: logo ============
land = TL['logoLand']
put('sfx', land - .55, whoosh(.6, 200, 3000) * np.linspace(0, 1, int(.6 * SR)) ** 2 * .25)
put('sfx', land, estouro(3.0, 38, .2), .9)
put('sfx', land, taiko(2.5, 60, 38, 2.0), .7)
dr = t_(TL['kcStart'] - land)
drone = (np.sin(2 * np.pi * hz('D2') * dr) + .6 * np.sin(2 * np.pi * hz('A2') * dr) + .3 * np.sin(2 * np.pi * hz('D3') * dr * 1.002)) * np.minimum(1, dr / 1.2) * .12
put('musica', land, drone)
for nota in ['D3', 'F3', 'A3', 'D4']:
    put('musica', land + .1, cordas(hz(nota), TL['kcStart'] - land - .1, a=1.0, r=.02), .45)
put('sfx', 1.5, whoosh(1.1, 3000, 9000, .3) * np.hanning(int(1.1 * SR)) * .06, pan=.3)

# ============ 4.2 – 6.6: o tempo é apagado ============
k0, kc, k1 = TL['kcStart'], TL['kcCollapse'], TL['kcEnd']
# golpe de vidro + queda de graves no congelamento
d = 2.2
tt = t_(d)
vidro = sum(np.sin(2 * np.pi * f * tt + i) * np.exp(-tt / (.4 + i * .15)) for i, f in enumerate([2093, 2637, 3322, 4186, 5274, 1567]))
put('kc', k0, vidro * .06 + filt(noise(d), 'high', 3000) * np.exp(-tt / .05) * .3)
queda = np.sin(2 * np.pi * np.cumsum(30 + 130 * np.exp(-tt / .35)) / SR) * np.exp(-tt / .9)
put('kc', k0, np.tanh(queda * 1.8) * .8)
# nuvem dissonante descendo (o mundo "pulando")
d = kc - k0 + .2
tt = t_(d)
nuvem = np.zeros_like(tt)
for i, f in enumerate([311, 330, 466, 493, 622, 659, 880, 932]):
    fi = f * 2 ** (-tt * .35)
    nuvem += np.sin(2 * np.pi * np.cumsum(fi) / SR + i) * (.5 + .5 * np.sin(2 * np.pi * (3 + i * 1.7) * tt))
nuvem = nuvem * np.sin(2 * np.pi * 55 * tt) * .5 + nuvem * .5
put('kc', k0 + .25, nuvem * env(d, .3, .3) * .05, pan=-.2)
put('kc', k0 + .25, filt(nuvem, 'low', 900) * env(d, .3, .3) * .06, pan=.2)
put('kc', k0 + .3, whoosh(1.4, 120, 2400, .8) * env(1.4, .2, .4) * .35, pan=-.4)
put('kc', k0 + .7, reverso(whoosh(1.0, 300, 6000, .5) * expdec(1.0, .3)) * .3, pan=.4)
# sucção do colapso + baque
dcol = k1 - kc - .2
put('kc', kc, reverso(filt(noise(dcol), 'high', 500) * expdec(dcol, .25)) * .35)
put('kc', kc, whoosh(dcol, 200, 7000, .6) * np.linspace(0, 1, int(dcol * SR)) ** 2 * .4)
put('kc', k1 - .25, estouro(1.6, 40, .1), .8)

# ============ 6.6 – 12.2: relógio voltando de 1954 a 1902 ============
c0, c1, nt = TL['cdStart'], TL['cdEnd'], TL['ticks']
ticks = [c0 + (c1 - c0) * (.2 * (k / nt) + .8 * (k / nt) ** 4) for k in range(1, nt + 1)]
for k, tk in enumerate(ticks):
    gap = ticks[k] - (ticks[k - 1] if k else c0)
    g = .35 + .65 * min(1, gap / .3)
    put('sfx', tk, tique(1900 if k % 2 else 1350), 1.5 * g, pan=.25 if k % 2 else -.25)
# rebobinar: fita arrastando enquanto os anos correm
d = 3.2
tt = t_(d)
fita = filt(noise(d), 'band', [400, 2500]) * (.5 + .5 * np.sin(2 * np.pi * np.cumsum(40 * np.exp(-tt / 1.4) + 6) / SR)) * np.exp(-tt / 1.3)
put('sfx', c0, fita * .3)
# tensão: cluster grave crescendo
d = c1 - c0 + .1
for nota, g in [('D2', 1), ('Eb2', .6), ('A2', .8), ('D3', .5)]:
    put('musica', c0, cordas(hz(nota), d, a=d * .9, r=.02, voices=4), .7 * g)
put('sfx', c1 - 1.2, reverso(estouro(1.2, 50, .3)) * .5)
# 1902: sino + impacto
put('sfx', c1, sino(98, 7.5), .55)
put('sfx', c1, estouro(3.0, 36, .1), .9)
put('sfx', c1, taiko(3.0, 58, 36, 2.5), .7)

# ============ 12.3 – 21: guerra ao fundo ============
w0, w1 = TL['warReveal'], TL['words'][0] + .6
d = w1 - w0
rumor = filt(noise(d), 'low', 140) * 1.6 + filt(noise(d), 'band', [300, 900]) * .15
rumor *= np.minimum(1, t_(d) / 1.0) * np.minimum(1, (d - t_(d)) / .6)
put('amb', w0, rumor * .22)
for i, c in enumerate(TL['cannons']):
    put('amb', c, estouro(2.8, 42, .45 if i % 2 else .2), .55 if i == 0 else .4, pan=(-.5, .6, -.2, .4, .7, -.6, .1)[i % 7])
rr = np.random.default_rng(7)
for k in range(60):   # fuzilaria: só na batalha
    tk = rr.uniform(TL['battleStart'] + .1, TL['words'][0] - .15)
    s = filt(noise(.25), 'band', [800, 4000]) * expdec(.25, .012)
    put('amb', tk, s, .22 * rr.uniform(.4, 1), pan=rr.uniform(-.8, .8))
for k in range(3):   # salvas (vários fuzis juntos)
    tk = TL['battleStart'] + .4 + k * 1.05
    for j in range(7):
        put('amb', tk + rr.uniform(0, .07), filt(noise(.3), 'band', [600, 3500]) * expdec(.3, .02), .2, pan=rr.uniform(-.6, .6))

put('sfx', TL['mapStart'] - .25, whoosh(.35, 400, 6000, .6) * np.hanning(int(.35 * SR)) * .35)   # corte pro mapa

# mapa: virada da data (1902 → 1904), ataques a Porto Artur e Chemulpo, choque no Yalu
fl = TL['mapFlip']
put('sfx', fl - .2, whoosh(.3, 800, 5000, .6) * np.hanning(int(.3 * SR)) * .3)
put('sfx', fl + .08, taiko(.9, 120, 80, .5), .35)
put('sfx', fl + .08, filt(noise(.15), 'band', [1500, 5000]) * expdec(.15, .02), .25)
for tb_, pn in ((TL['boomPortoArtur'], -.4), (TL['boomChemulpo'], .3)):
    put('sfx', tb_ - .5, reverso(whoosh(.5, 300, 3000, .7) * expdec(.5, .2)) * .3, pan=pn)
    put('sfx', tb_, estouro(2.6, 40, .1), .85, pan=pn)
for k in range(8):   # tambor de marcha enquanto o exército sobe a Coreia
    put('sfx', TL['mapFlip'] + .55 + k * 30 / TL['bpm'], taiko(.35, 180, 140, .25), .12 + .02 * k)
ya = TL['yalu']
put('sfx', ya, sino(420, 1.2) * expdec(1.2, .25), .3, pan=.2)
put('sfx', ya + .04, sino(560, 1.0) * expdec(1.0, .2), .25, pan=-.2)

# ============ 13 – 30: Kimigayo (compassos 1–6) ============
m0, b = TL['musicStart'], 60 / TL['bpm']
MEL = [('D4', 1), ('C4', 1), ('D4', 1), ('E4', 1), ('G4', 1), ('E4', 1), ('D4', 2),
       ('E4', 1), ('G4', 1), ('A4', 1), ('G4', .5), ('A4', .5), ('D5', 1), ('B4', 1), ('A4', 1), ('G4', 1),
       ('E4', 1), ('G4', 1), ('A4', 2), ('D5', 1), ('C5', 1), ('D5', None)]
pos = 0.0
fim = TL['dur'] - .05
for i, (nota, dur) in enumerate(MEL):
    t0 = m0 + pos * b
    dd = (fim - t0) if dur is None else dur * b * .97
    f = hz(nota)
    leg = .03 if dur and dur < 1 else .06
    final = dur is None
    put('musica', t0, metal(f, dd, brilho=10 if final else 7.5, a=leg, r=1.2 if final else .12), .85 if final else .7, pan=-.1)
    put('musica', t0, metal(f / 2, dd, brilho=5, a=leg * 1.5, r=1.2 if final else .14, voices=2), .45, pan=.15)
    if pos >= 8:   # do 3º compasso em diante, cordas uma oitava acima
        put('musica', t0, cordas(f * 2, dd + .1, a=.06, r=1.2 if final else .2), .5, pan=.3)
    else:
        put('musica', t0, cordas(f / 2, dd + .1, a=.1, r=.25), .55, pan=-.3)
    if dur is not None:
        pos += dur
# harmonia (cifras da partitura) a partir do compasso 3
CH = [(8, 2, ['C3', 'E3', 'G3'], 'C2'), (10, 2, ['F3', 'A3', 'C4'], 'F2'),
      (12, 2, ['G3', 'B3', 'D4'], 'G2'), (14, 1, ['B2', 'D#3', 'F#3', 'A3'], 'B1'), (15, 1, ['E3', 'G3', 'B3'], 'E2'),
      (16, 2, ['C3', 'E3', 'G3'], 'C2'), (18, 2, ['F3', 'A3', 'C4'], 'F2'),
      (20, 2, ['D3', 'F3', 'A3'], 'D2')]
for bt, du, notas, baixo in CH:
    t0 = m0 + bt * b
    for n_ in notas:
        put('musica', t0, cordas(hz(n_), du * b + .15, a=.08, r=.25), .32)
    put('musica', t0, metal(hz(baixo), du * b * .95, brilho=4, voices=2, r=.1), .55)
# acorde final aberto em Ré (sem terça) no "2027"
sl = TL['slam']
dfin = TL['dur'] - sl
for n_, g in [('D2', 1), ('A2', .9), ('D3', .8), ('A3', .7), ('D4', .6), ('A4', .4)]:
    put('musica', sl, metal(hz(n_), dfin, brilho=6, a=.03, r=1.6), .42 * g)
    put('musica', sl, cordas(hz(n_) * 2, dfin, a=.05, r=1.6), .3 * g)
# percussão
put('musica', m0, taiko(2.4, 62, 40, 1.6), .55)
for bar in range(2, 4):   # compassos 2–3: taiko solene nos tempos 1 e 3
    for bt in (0, 2):
        put('musica', m0 + (bar * 4 + bt - 4) * b, taiko(1.8, 70, 46), .5 if bt else .6)
rufo = TL['words'][0] - .9   # rufar antes das palavras
for k in range(12):
    put('musica', rufo + k * .07, taiko(.4, 140, 110, .3), .08 + .025 * k)
for w in TL['words']:
    put('sfx', w - .32, whoosh(.34, 400, 6000, .7) * np.linspace(0, 1, int(.34 * SR)) ** 2 * .35)
    put('musica', w, taiko(2.0, 66, 40, 1.8), .85)
    put('musica', w, estouro(1.4, 50, .4), .35)
    put('musica', w + b, taiko(.8, 95, 70, .6), .3)   # contratempo
    put('sfx', w, filt(noise(1.2), 'high', 4000) * expdec(1.2, .35), .12)   # prato
put('musica', TL['breve'], taiko(2.0, 60, 40, 1.5), .45)
put('sfx', sl - .6, reverso(filt(noise(.6), 'high', 2500) * expdec(.6, .18)) * .45)
put('musica', sl, taiko(3.5, 56, 34, 3.0), 1.0)
put('sfx', sl, estouro(3.5, 34, .1), .9)
put('sfx', sl, sino(73.4, 2.4), .35)   # gongo grave
put('sfx', sl, filt(noise(2.4), 'high', 3000) * expdec(2.4, .9), .1)

# ============ áudios externos (opcionais) ============
# Coloque em material/externo/ (pasta fora do git):
#   king-crimson-sfx.(mp3|wav|m4a|ogg)  → toca em kcStart (+ kcSfxOffset); o efeito sintetizado fica bem baixinho por baixo
#   king-crimson-voz.(mp3|wav|m4a|ogg)  → toca em kcVoice (padrão 3.3 s, logo antes do tempo parar)
import glob, subprocess


def carregar(nome):
    achados = sorted(glob.glob(os.path.join(DIR, 'material', 'externo', nome + '.*')))
    if not achados:
        return None
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', achados[0], '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    print('usando', os.path.relpath(achados[0], DIR))
    x = np.frombuffer(raw, dtype='<f4').reshape(-1, 2).astype(float)
    return x / max(1e-6, np.abs(x).max())


kc_sfx, kc_voz = carregar('king-crimson-sfx'), carregar('king-crimson-voz')
if kc_sfx is not None:
    put('ext', TL['kcStart'] + TL.get('kcSfxOffset', 0), kc_sfx, TL.get('kcSfxGanho', .9))
if kc_voz is not None:
    put('ext', TL.get('kcVoice', 3.3), kc_voz, TL.get('kcVozGanho', .9))
kc_ganho = .2 if kc_sfx is not None else 1.0

# ============ mixagem ============
ir_long, ir_mid = reverb_ir(4.0, 1.3, 3), reverb_ir(2.5, .7, 5)
musica = reverb(mix['musica'], ir_long, .32)
sfx = reverb(mix['sfx'] + mix['kc'] * kc_ganho, ir_mid, .25)
amb = reverb(mix['amb'], ir_long, .4)
total = musica * 1.0 + sfx * .9 + amb * .8 + mix['ext'] * 2.2
total = filt(total, 'high', 25)
pico = np.abs(total).max()
total = np.tanh(total / pico * 1.3) / np.tanh(1.3) * .93
fade = np.ones(N)
nf = int(.5 * SR)
fade[-nf:] = np.linspace(1, 0, nf) ** 2
total *= fade[:, None]
os.makedirs(os.path.join(DIR, 'out'), exist_ok=True)
pcm = (total * 32767).astype('<i2')
import wave
with wave.open(os.path.join(DIR, 'out', 'trilha.wav'), 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(pcm.tobytes())
print('ok → out/trilha.wav', f'{N / SR:.1f} s, pico antes do limitador {pico:.2f}')
