"""EP2 — relógio de uma cena: junta as falas do roteiro (tools/falas_ep2_p1.py) com os áudios escolhidos e grava material/ep2/<cena>.json
(início e duração de cada fala + volume da voz por quadro, pra boca e corpo). Sem áudio ainda = duração estimada (dá pra montar a imagem antes).
uso: python3 tools/ep2_tempos_cena.py c02 <pasta das falas escolhidas>        (as pausas de cada cena ficam em PAUSAS)"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); from falas_ep2_p1 import falas, R; from falas_v2 import V2
# {cena: (segundos antes da 1ª fala, segundos depois da última, {id: pausa ANTES dela})}  pausa padrão .38 s
# v2: que falas entram em cada cena, na ordem (as novas moram em falas_v2.py). Cena fora daqui = falas do roteiro 1 na ordem de sempre
_n = lambda c, *a: [f'{c}_{i:02d}' for i in a]
ORDEM = {'c04v3': _n('c04', 10, 11, 1, 12, 13, 14, 2), 'c5b': _n('c5b', 1, 2, 3), 'c8b': _n('c8b', 1, 2, 3), 'c0b': _n('c0b', 1, 2), 'c10': _n('c10', *range(1, 36), 60, 61, 62, 63), 'c11': _n('c11', 1, 2, 3, 40, 41, 42, 43, 44, 45, 6, 7, 8, 9, 10),
         'c12a': _n('c12a', 1, 2, 3), 'c12': _n('c12', 3, 4, 5, 6, 7, 8, 9, 10),
         'c13a': _n('c13', 40, 41, 60, 61, 62, 63, 64, 65, 66, 67), 'c13': _n('c13', 42, 43, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 44, 45, 46, 47, 48, 49, 50), 'c13b': _n('c13', 68, 74, 51, 69, 70, 71, 72, 73, 52, 53, 54, 55), 'c14a': _n('c14', 10, 11), 'c14c': _n('c14', 12, 13, 14, 15), 'c14d': _n('c14', 1, 2, 3, 16, 17, 4, 5, 6, 7, 8), 'c14f': _n('c14', *range(18, 29)), 'c14': _n('c14', *range(1, 9)), 'c15a': _n('c15', 19, 45, *range(20, 32)), 'c15d': _n('c15', 7, 8, 9, 10, 11, 32, 33, 12, 13, 14, 15, 34, 16, 17, *range(35, 45)), 'c15': _n('c15', *range(1, 18))}
def lista(c):
    T = {f[0]: f for f in falas()}; T.update({v[0]: (v[0], v[1], v[2]) for v in V2}); return [T[i] for i in ORDEM[c]] if c in ORDEM else [f for f in falas() if f[0].startswith(c)]
PAUSAS = {'c04v3': (5.6, 7.6, {'c04_11': 5.6, 'c04_01': 10.4, 'c04_12': 11.6, 'c04_13': .8, 'c04_14': .9, 'c04_02': 12.4}),
          'c8b': (7.6, 7.0, {'c8b_02': .9, 'c8b_03': .9}),
          'c0b': (7.0, 9.0, {'c0b_02': 1.6}),
          'c5b': (2.4, 11.4, {'c5b_02': 3.6, 'c5b_03': 17.4}),
          'c01': (2.6, 6.0, {'c01_02': 3.1, 'c01_03': 3.8, 'c01_04': 5.7, 'c01_05': 3.0}),
          'c02': (6.2, 6.5, {'c02_02': .55, 'c02_03': .7, 'c02_04': 1.5, 'c02_05': 8.2, 'c02_06': .7, 'c02_08': .8, 'c02_09': .55, 'c02_10': .55, 'c02_11': 2.3, 'c02_12': 1.100, 'c02_13': .9, 'c02_14': 2.6, 'c02_15': .6, 'c02_16': 3.2, 'c02_17': .8,
                         'c02_18': 2.080, 'c02_19': .9, 'c02_20': 3.4, 'c02_21': .8, 'c02_22': .9, 'c02_23': .5, 'c02_24': .6, 'c02_25': 2.2}),
          'c03': (6.4, 12.0, {'c03_02': .6, 'c03_03': .7, 'c03_04': .8, 'c03_05': 3.6}),
          'c04': (3.4, 5.6, {'c04_02': 9.0}),
          'c05': (5.6, 7.5, {'c05_02': .6, 'c05_03': .5, 'c05_04': .5, 'c05_05': 5.2, 'c05_06': .6, 'c05_08': .3, 'c05_09': .25, 'c05_10': 7.0, 'c05_11': .8, 'c05_12': .7, 'c05_13': 1.4, 'c05_14': .25, 'c05_15': 3.8, 'c05_16': 1.0, 'c05_17': 2.8, 'c05_18': .9, 'c05_19': .6, 'c05_20': .5, 'c05_21': 2.6, 'c05_22': .6, 'c05_23': 5.0}),
          'c06': (4.6, 9.0, {'c06_02': .3, 'c06_03': .35, 'c06_04': .4, 'c06_05': .5, 'c06_06': 1.0, 'c06_07': 3.4, 'c06_08': 1.0, 'c06_09': .5, 'c06_10': .6, 'c06_11': .5, 'c06_12': 5.2}),
          'c07': (8.0, 5.6, {}),
          'c08': (7.0, 11.5, {'c08_02': .8, 'c08_03': .6, 'c08_04': 3.6, 'c08_05': .7, 'c08_06': 2.4, 'c08_07': 2.0, 'c08_08': 2.2, 'c08_09': .5, 'c08_10': 1.4, 'c08_11': 3.6, 'c08_12': 2.6, 'c08_13': 4.0, 'c08_14': 1.2, 'c08_15': 1.8}),
          'c09': (17.0, 5.0, {'c09_02': 15.5}),
          'c10': (8.5, 3.4, {'c10_60': 4.6, 'c10_61': 2.6, 'c10_62': 13.4, 'c10_63': 2.4, 'c10_02': .8, 'c10_03': 2.0, 'c10_04': .8, 'c10_05': .4, 'c10_06': .2, 'c10_07': .25, 'c10_08': .8, 'c10_09': 2.6, 'c10_10': .7, 'c10_11': 1.0, 'c10_12': 4.0, 'c10_13': .3, 'c10_14': .3, 'c10_15': 4.0, 'c10_16': .6, 'c10_17': 1.0, 'c10_18': .5, 'c10_19': 4.6, 'c10_20': 2.0, 'c10_21': 3.2, 'c10_22': 1.6, 'c10_23': .8, 'c10_24': 1.6, 'c10_25': .7, 'c10_26': .5, 'c10_27': 1.2, 'c10_28': .5, 'c10_29': .7, 'c10_30': 3.2, 'c10_31': .8, 'c10_32': .4, 'c10_33': 6.0, 'c10_34': 1.0, 'c10_35': 2.2, 'c10_36': 9.0, 'c10_37': 9.0, 'c10_38': 3.0}),
          'c11': (5.8, 6.5, {'c11_02': .8, 'c11_03': .7, 'c11_40': .5, 'c11_41': .25, 'c11_42': .45, 'c11_43': 1.9, 'c11_44': 2.3, 'c11_45': 2.0, 'c11_06': 1.4, 'c11_07': 1.2, 'c11_08': 2.4, 'c11_09': 1.4, 'c11_10': 3.4}),
          'c12a': (13.4, 7.4, {'c12a_02': .5, 'c12a_03': 3.6}),
          'c12': (1.7, 9.5, {'c12_04': 3.0, 'c12_05': .5, 'c12_06': 2.0, 'c12_07': .15, 'c12_08': .35, 'c12_09': .15, 'c12_10': 6.5}),
          'c13a': (5.2, 6.4, {'c13_41': .2, 'c13_60': 5.4, 'c13_61': 1.0, 'c13_62': 9.4, 'c13_63': .5, 'c13_64': .8, 'c13_65': 1.1, 'c13_66': 8.2, 'c13_67': 13.6}),
          'c13': (5.6, 9.0, {'c13_43': 1.9, 'c13_01': 6.2, 'c13_02': .9, 'c13_03': .8, 'c13_04': 7.4, 'c13_05': .8, 'c13_06': .6, 'c13_07': .7, 'c13_08': .35, 'c13_09': 6.6, 'c13_10': 1.4, 'c13_44': 7.6, 'c13_45': 1.7, 'c13_46': 1.1, 'c13_47': 8.6, 'c13_48': .7, 'c13_49': .7, 'c13_50': 1.1}),
          'c13b': (3.6, 27.0, {'c13_74': 2.9, 'c13_51': 13.2, 'c13_69': 18.6, 'c13_70': 1.1, 'c13_71': 1.0, 'c13_72': 1.0, 'c13_73': 5.6, 'c13_52': 8.2, 'c13_53': 5.2, 'c13_54': 10.1, 'c13_55': 4.4}),
          'c14f': (3.5, 9.5, {'c14_19': .9, 'c14_20': 1.2, 'c14_21': .8, 'c14_22': 36.0, 'c14_23': 3.0, 'c14_24': 22.0, 'c14_25': 14.0, 'c14_26': 1.8, 'c14_27': 7.5, 'c14_28': 4.4}),
          'c14d': (2.2, 10.5, {'c14_02': 24.4, 'c14_03': .5, 'c14_16': 8.0, 'c14_17': 1.8, 'c14_04': 5.0, 'c14_05': 6.0, 'c14_06': 1.4, 'c14_07': 4.6, 'c14_08': 1.8}),
          'c14c': (10.6, 11.5, {'c14_13': 6.0, 'c14_14': 38.0, 'c14_15': 3.4}),
          'c14a': (24.0, 41.0, {'c14_11': 11.2}),
          'c14': (13.0, 5.9, {'c14_02': 26.0, 'c14_03': .5, 'c14_04': 5.4, 'c14_05': 2.2, 'c14_06': 1.2, 'c14_07': 4.0, 'c14_08': 1.6}),
          'c15a': (30.0, 11.0, {'c15_45': 5.4, 'c15_20': 15.5, 'c15_21': 1.6, 'c15_22': 4.0, 'c15_23': .5, 'c15_24': 13.5, 'c15_25': 14.0, 'c15_26': 1.4, 'c15_27': 19.0, 'c15_28': .7, 'c15_29': 5.0, 'c15_30': 19.0, 'c15_31': 2.6}),
          'c15d': (16.0, 15.0, {'c15_08': 1.0, 'c15_09': 1.8, 'c15_10': 2.2, 'c15_11': 2.6, 'c15_32': 1.8, 'c15_33': 4.2, 'c15_12': 2.0, 'c15_13': .9, 'c15_14': 1.6, 'c15_15': 2.0, 'c15_34': 2.6, 'c15_16': 1.6, 'c15_17': 1.6, 'c15_35': 14.0, 'c15_36': 5.0, 'c15_37': .9, 'c15_38': 6.5, 'c15_39': 1.2, 'c15_40': 1.6, 'c15_41': 25.0, 'c15_42': 11.0, 'c15_43': 17.0, 'c15_44': 3.4}),
          'c15': (4.5, 15.7, {'c15_02': .5, 'c15_03': .4, 'c15_04': 10.5, 'c15_05': .4, 'c15_06': .3, 'c15_07': 13.5, 'c15_08': .7, 'c15_09': 1.4, 'c15_10': 1.8, 'c15_11': 2.6, 'c15_12': 1.0, 'c15_13': .8, 'c15_14': .9, 'c15_15': 1.0, 'c15_16': 9.5, 'c15_17': 1.0})}
FPS = 30
# quando a tomada escolhida muda uma palavrinha do roteiro, a legenda acompanha o que foi dito
DITO = {'c5b_02': '...Gaul? Tu tá aí?', 'c06_09': 'Conta pro Dom, hoje! Se ele souber por outra pessoa, ele não vai te perdoar. E eu vou dar razão pra ele.', 'c10_03': 'Quem... quem te contou?', 'c10_06': 'Tu falou de dominó, Igor!', 'c10_10': 'Aposto que tu nem sabe o nome deles.', 'c10_13': 'Eu só soube das fábricas ontem de noite! E tu? Tu andou do lado dele três meses! Eu vi vocês apertando a mão!', 'c10_14': 'Eu fui lá implorar pra ele!', 'c10_17': 'E as pessoas que tavam lá dentro?', 'c10_38': 'Nem pra isso tu veio, Igor? Tu sempre escapa! Sempre!', 'c05_11': 'E tu falou o quê pra ela?', 'c05_16': 'É, deve ter sido sorte.', 'c05_17': 'Eu te vi com o Mobos hoje no corredor. Vocês tavam bem, hein? Apertando a mão.', 'c05_20': 'Não. Tu vai ficar bravo comigo. Joga aí.', 'c05_22': 'Fala, ué.', 'c11_08': 'Eles vão sair. Eu vou pedir direito.'}
def volume(x, sr):
    n = int(sr / FPS); k = len(x) // n; r = np.sqrt((x[:k * n].reshape(k, n) ** 2).mean(1)); r = r / (np.percentile(r, 95) + 1e-9); return [round(float(v), 2) for v in np.clip((r - .06) * 1.12, 0, 1)]
def cena(c, pasta=None):
    a, z, P = PAUSAS[c]; t = a; F = {}; V = {}
    for i, (id, q, tx) in enumerate(lista(c)):
        if i: t += P.get(id, .38)
        w = f'{pasta}/{id}.wav' if pasta else ''
        if os.path.exists(w): import soundfile as sf; x, sr = sf.read(w); x = x if x.ndim == 1 else x.mean(1); d = len(x) / sr; V[id] = volume(x, sr)
        else: d = len(tx.split()) / 2.7 + .3; V[id] = [round(max(0, .55 + .45 * np.sin(k * .9) * np.sin(k * .37 + i)), 2) for k in range(int(d * FPS))]
        F[id] = {'q': q, 't': round(t, 3), 'd': round(d, 3), 'tx': DITO.get(id, tx)}; t += d
    return {'dur': round(t + z, 2), 'falas': F, 'voz': V}
if __name__ == '__main__':
    J = cena(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None); os.makedirs(f'{R}/material/ep2', exist_ok=True); json.dump(J, open(f'{R}/material/ep2/{sys.argv[1]}.json', 'w'), ensure_ascii=False)
    print('dur', J['dur']); [print(k, v['q'], v['t'], v['d']) for k, v in J['falas'].items()]
