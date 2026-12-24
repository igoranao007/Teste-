"""EP2 — relógio de uma cena: junta as falas do roteiro (tools/falas_ep2_p1.py) com os áudios escolhidos e grava material/ep2/<cena>.json
(início e duração de cada fala + volume da voz por quadro, pra boca e corpo). Sem áudio ainda = duração estimada (dá pra montar a imagem antes).
uso: python3 tools/ep2_tempos_cena.py c02 <pasta das falas escolhidas>        (as pausas de cada cena ficam em PAUSAS)"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); from falas_ep2_p1 import falas, R
# {cena: (segundos antes da 1ª fala, segundos depois da última, {id: pausa ANTES dela})}  pausa padrão .38 s
PAUSAS = {'c02': (6.2, 6.5, {'c02_02': .55, 'c02_03': .7, 'c02_04': 1.5, 'c02_05': 8.2, 'c02_06': .7, 'c02_08': .8, 'c02_09': .55, 'c02_10': .55, 'c02_11': 2.0, 'c02_12': .6, 'c02_13': .9, 'c02_14': 2.6, 'c02_15': .6, 'c02_16': 3.2, 'c02_17': .6,
                         'c02_18': 1.8, 'c02_19': .9, 'c02_20': 3.4, 'c02_21': .8, 'c02_22': .9, 'c02_23': .5, 'c02_24': .6, 'c02_25': 2.2})}
FPS = 30
def volume(x, sr):
    n = int(sr / FPS); k = len(x) // n; r = np.sqrt((x[:k * n].reshape(k, n) ** 2).mean(1)); r = r / (np.percentile(r, 95) + 1e-9); return [round(float(v), 2) for v in np.clip((r - .06) * 1.12, 0, 1)]
def cena(c, pasta=None):
    a, z, P = PAUSAS[c]; t = a; F = {}; V = {}
    for i, (id, q, tx) in enumerate(f for f in falas() if f[0].startswith(c)):
        if i: t += P.get(id, .38)
        w = f'{pasta}/{id}.wav' if pasta else ''
        if os.path.exists(w): import soundfile as sf; x, sr = sf.read(w); x = x if x.ndim == 1 else x.mean(1); d = len(x) / sr; V[id] = volume(x, sr)
        else: d = len(tx.split()) / 2.7 + .3; V[id] = [round(max(0, .55 + .45 * np.sin(k * .9) * np.sin(k * .37 + i)), 2) for k in range(int(d * FPS))]
        F[id] = {'q': q, 't': round(t, 3), 'd': round(d, 3), 'tx': tx}; t += d
    return {'dur': round(t + z, 2), 'falas': F, 'voz': V}
if __name__ == '__main__':
    J = cena(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None); os.makedirs(f'{R}/material/ep2', exist_ok=True); json.dump(J, open(f'{R}/material/ep2/{sys.argv[1]}.json', 'w'), ensure_ascii=False)
    print('dur', J['dur']); [print(k, v['q'], v['t'], v['d']) for k, v in J['falas'].items()]
