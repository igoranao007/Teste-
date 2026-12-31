"""Linha do tempo: junta as falas (duração real) com as marcas de cada cena → linha.json (a página e a trilha leem o mesmo arquivo).
uso: python3 videos/344-terra-6161/linha.py <pasta das vozes escolhidas: id.wav>"""
import sys, os, json, wave, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); from falas import FALAS
V = sys.argv[1]; TX = {i: (q, x) for i, q, x, _ in FALAS}; T = 0.; L = dict(falas={}, cenas=[], marcas={})
def cena(n): 
    global T
    if L['cenas']: L['cenas'][-1]['f'] = round(T, 3)
    L['cenas'].append(dict(n=n, i=round(T, 3)))
def m(n, d=0.):      # marca agora; depois anda d
    global T; L['marcas'][n] = round(T, 3); T += d
def env(id):
    f = f'{V}/{id}.wav'
    if not os.path.exists(f): d = .35 + len(TX[id][1]) * .062; return d, [round(.5 + .5 * abs(np.sin(i * .9)), 2) for i in range(int(d * 30))]
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '24000', '-f', 's16le', '-'], capture_output=True, stdin=subprocess.DEVNULL).stdout, np.int16).astype(np.float32) / 32768; e = np.array([np.sqrt((a[i:i + 800] ** 2).mean()) for i in range(0, len(a), 800)]); e /= np.percentile(e, 95) + 1e-6; return len(a) / 24000, [round(float(min(1, v)), 2) for v in e]
def fala(id, antes=.15, depois=.15):
    global T; T += antes; d, e = env(id); L['falas'][id] = dict(i=round(T, 3), f=round(T + d, 3), q=TX[id][0], x=TX[id][1], e=e); T += d + depois

# código morse: a mensagem que o diretor mandou, sem tradução na tela
MO = dict(A='.-', B='-...', C='-.-.', D='-..', E='.', F='..-.', G='--.', H='....', I='..', J='.---', K='-.-', L='.-..', M='--', N='-.', O='---', P='.--.', Q='--.-', R='.-.', S='...', T='-', U='..-', V='...-', W='.--', X='-..-', Y='-.--', Z='--..')
MSG, UN = 'DOM JA VISITOU O LUGAR E TIROU ALGUEM DESSE UNIVERSO', .0265
def morse():
    global T; t = T; tons, pal = [], []
    for w in MSG.split():
        ini = t; ls = []
        for c in w:
            si = []
            for x in MO[c]: d = UN * (3 if x == '-' else 1); tons.append([round(t, 4), round(d, 4)]); si.append([x, round(t, 3)]); t += d + UN
            ls.append(si); t += 2 * UN
        t += 4 * UN; pal.append(dict(i=round(ini, 3), f=round(t, 3), l=ls))
    L['morse'] = dict(tons=tons, pal=pal, i=round(T, 3), f=round(t, 3)); T = t

cena('titulo'); m('titulo', 2.5)
cena('quarto'); m('acorda', .8); fala('q01', 0, .05); m('pega', .6); fala('q02', 0, .05); m('sai', .8)
cena('corredor'); m('olha1', .8); m('olha2', .8); m('ve', .3); fala('q03', .1, .2); fala('n01', .1, .25); fala('q30', 0, .2); m('apaga1', .4); m('acende1', .9); m('racha', 5.0); m('apaga2', .35); m('acende2', .3); fala('q04', 0, 0); m('corre', .2); fala('q05', 0, .1); m('entra', .9)
cena('escuro'); m('porta', .6); fala('q06', 0, .15); m('passa', 3.1); fala('q07', 0, .15); m('cama', 1.3); fala('q08', 0, .35)
cena('carrega1'); m('carrega1', .8)
cena('estacao'); m('chega', .3); fala('q10', 0, .15); m('fraca', .9); fala('q12', 0, .1); fala('q15', 0, .1)
m('igor', .35); fala('i01', 0, .15); fala('q31', 0, .15); fala('i02', 0, .3)
m('gusta', .35); fala('g01', 0, .3)
m('afton', .3); m('menu1', 1.3); fala('a01', 0, .2); fala('a02', 0, .2); fala('q16', 0, .1)
m('sinal', 1.1); fala('q17', 0, .15); m('mifi', .35); fala('m01', 0, .15); m('lucas', .35); fala('l01', 0, .25)
m('ermac', .4); fala('e01', 0, .25); m('ittu', .4); fala('it1', 0, .2); m('cartaz', 1.5); fala('q32', 0, .1); m('capta', .3); morse(); m('fimsinal', .5); fala('q33', 0, .35); m('blecaute', .45); m('surge', .25); fala('q19', 0, .1); m('foge', 1.1)
cena('beco'); m('beco', 1.5); fala('o01', 0, .2); fala('q20', 0, .2); m('olho', .4); fala('o02', 0, .15); m('itens', 2.0); fala('o03', 0, .1); m('mao', .6); fala('q21', 0, .1); m('vira', 1.0); m('hit', .8); fala('q22', 0, .1); m('corre2', 2.6)
cena('buraco'); m('sala', .4); fala('q23', 0, .1); m('olhatras', 1.3); m('pula', 1.1)
cena('carrega2'); m('carrega2', .8)
cena('casa'); m('levanta', .6); fala('q24', 0, .2); m('luz', .4); fala('q25', 0, .1); m('anda', .2); fala('q26', 0, .1); m('abre', 1.1)
cena('fora'); m('fora', 1.2); fala('q27', 0, .3); m('placa', .5); fala('q28', 0, .4); fala('q29', .1, .3); m('morre', 1.4); m('gira', 1.5); fala('n02', 0, .3); m('clique1', 1.1); m('clique2', 1.0)
cena('fim'); m('fim', 1.8); L['cenas'][-1]['f'] = round(T, 3); L['dur'] = round(T, 2)
json.dump(L, open(os.path.join(os.path.dirname(__file__), 'linha.json'), 'w'), ensure_ascii=False); print('dura', L['dur'], 'morse', L['morse']['f'] - L['morse']['i']); print(*(f"{c['n']} {c['i']}" for c in L['cenas']), sep=' · '); print({k: v for k, v in L['marcas'].items()})
