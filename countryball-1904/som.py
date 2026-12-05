"""Trilha do countryball 1904: sons do myinstants.com (baixados em material/externo/sons/, fora do git).

  python3 som.py  →  out/trilha.wav (48 kHz estéreo, 15 s)

Cada som é posto pelo seu ataque (primeiro trecho acima de 5% do pico), não pelo início do arquivo,
então o golpe cai exatamente no tempo do timeline.json (os mesmos do index.html).
"""
import json, os, subprocess
import numpy as np

DIR = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(os.path.join(DIR, 'timeline.json')))
SONS = os.path.join(DIR, 'material', 'externo', 'sons')
SR = 48000
N = int(TL['dur'] * SR)
mix = np.zeros((N, 2))
_cache = {}


def som(nome):
    if nome not in _cache:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(SONS, nome + '.mp3'), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'],
                             capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(float)
        a = np.abs(x).max(1)
        _cache[nome] = (x, int(np.argmax(a > a.max() * .05)))
    return _cache[nome]


def poe(nome, t, ganho=1.0, ate=None, fade=.25, desde=0.0, ataque=True, pan=0.0):
    """coloca o som com o ataque em t; corta em `ate` (s, tempo do vídeo) com fade"""
    x, on = som(nome)
    x = x[int(desde * SR):] if desde else x[on if ataque else 0:]
    i0 = int(t * SR)
    if ate is not None:
        n = max(0, int((ate - t) * SR)); x = x[:n].copy(); nf = min(len(x), int(fade * SR))
        if nf: x[-nf:] *= np.linspace(1, 0, nf)[:, None]
    if i0 < 0: x, i0 = x[-i0:], 0
    n = min(len(x), N - i0)
    l, r = np.cos((pan + 1) * np.pi / 4) * np.sqrt(2), np.sin((pan + 1) * np.pi / 4) * np.sqrt(2)
    mix[i0:i0 + n] += x[:n] * ganho * np.array([l, r])


T = TL
# Poucos sons, só nas reações que importam; o resto é música baixinha e silêncio pra piada respirar.
poe('trepak', 0.05, .55, ate=T['noite'] + .1, fade=.5)                  # a Rússia, toda confiante
poe('vine-boom', T['ahe'], .7)                                         # Japão: "Ah, é?"
poe('sneaky', T['noite'] + .1, 1.1, ate=T['surpresa'] - .05, fade=.3)  # chegando no escuro
poe('surpresa', T['surpresa'], .9)
poe('explosao', T['impacto'], .8)
poe('blyat', T['raiva'], .7, ate=T['chega'] + .05, fade=.25)            # fica vermelho de raiva
poe('tokyo-drum', T['chega'] + .25, .32, ate=T['baltico'], fade=.3)     # óculos escuros
poe('vhs-rapido', T['viagem'], 1.6, ate=12.5, fade=.1, ataque=False)   # fita avançando: 7 meses
poe('explosao', T['tsushima'] + .1, .7)
poe('emotional-damage', T['damage'], .85)
poe('violino-triste', T['choro'], .5, ate=T['dur'], fade=.6, ataque=False)

# limitador suave + normalização
pk = np.abs(mix).max()
y = np.tanh(mix / pk * 1.4) / np.tanh(1.4) * .93
y[-int(.3 * SR):] *= np.linspace(1, 0, int(.3 * SR))[:, None] ** 2
os.makedirs(os.path.join(DIR, 'out'), exist_ok=True)
from scipy.io import wavfile
wavfile.write(os.path.join(DIR, 'out', 'trilha.wav'), SR, (y * 32767).astype(np.int16))
print('ok', 'pico bruto', round(pk, 2))
