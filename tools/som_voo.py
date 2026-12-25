"""O som do planador segue o voo de verdade: lê material/ep2/voo_<cena>.json (tools/voo_tab.mjs) e faz o motor acelerar, afinar quando vem, engrossar quando passa (doppler) e sumir na distância, do ponto de vista da câmera de cada plano.
uso: from som_voo import motor;  motor(C, R_, 'c15d', falas=True)"""
import json, numpy as np; from somcena import *
def laco(x, m=.6):                                                                              # emenda o fim no começo
    n = int(m * SR); k = np.linspace(0, 1, n)[:, None]; y = x[n:].copy(); y[-n:] = x[-n:] * np.sqrt(1 - k) + x[:n] * np.sqrt(k); return y
def motor(C, R, cena, g=1.0, calmo=(), desde=-9, ate=1e9):
    T = np.array(json.load(open(f'{R}/material/ep2/voo_{cena}.json'))); n = len(C.X); t = np.arange(n) / SR; tq, vel, gas, af, dist, lado, pl = T.T
    ip = lambda y: np.interp(t, tq, y); d = np.clip(dist, 0, 160); fora = np.interp(t, tq, (dist < 900) * 1.0); fora[np.interp(t, tq, np.arange(len(tq))) % 1 > 1] = 0
    vr = np.gradient(d, tq); corte = np.r_[False, np.diff(pl) != 0]; vr[corte] = 0; vr[np.r_[corte[1:], False]] = 0; vr = np.convolve(np.clip(vr, -45, 45), np.ones(3) / 3, 'same'); dop = np.clip(1 / (1 + vr / 150), .72, 1.42)     # doppler um pouco exagerado, de cinema
    buraco = np.ones(n); G = np.where(np.diff(tq) > 1)[0]
    for i in G: buraco[int((tq[i] - .8) * SR):int((tq[i + 1] + .1) * SR)] = 0
    buraco = np.convolve(buraco, np.ones(4800) / 4800, 'same'); v = ip(vel); D = ip(d); f = ip(np.clip(af, -40, 40)); perto = 1 / (1 + (D / 7.5) ** 1.25); ga = ip(gas)
    def camada(nome, r, a):
        x = laco(st(ler(C.arq(nome)))); i = np.cumsum(r) % (len(x) - 1); j = i.astype(int); q = (i - j)[:, None]; return (x[j] * (1 - q) + x[np.minimum(j + 1, len(x) - 1)] * q) * a[:, None]
    dp = ip(dop); vn = np.clip(v / 30, 0, 1.2); ab = fora * buraco * np.clip((t - desde) / .8, 0, 1) * np.clip((ate - t) / .8, 0, 1)
    ronco = camada('jato_1', (.60 + .50 * vn) * dp, (.13 + .55 * vn ** .8 + .10 * np.clip(f / 30, 0, 1)) * perto * ab); fino = camada('jato_2', (.72 + .62 * vn + .10 * np.clip(f / 25, -1, 1)) * dp, (.05 + .36 * vn) * perto * ab); ar = camada('ventania_1', .8 + .7 * vn, .75 * vn ** 2 * perto * ab)
    m = ronco + fino + ar; w = np.clip((D - 6) / 45, 0, 1)[:, None]; m = m * (1 - w) + filt(m, 'low', 900, 2) * 1.5 * w                                      # longe = abafado
    p = ip(np.clip(lado, -1, 1)) * np.clip(D / 4, 0, .8); m *= np.stack([np.sqrt((1 - p) / 2), np.sqrt((1 + p) / 2)], 1) * 1.35
    duck = np.ones(n)
    for a, b in calmo: duck *= 1 - .50 * (np.clip((t - a + .25) / .25, 0, 1) * np.clip((b + .3 - t) / .3, 0, 1))
    C.X += m * g * duck[:, None]
    # rasantes: onde a distância cai num mínimo com ele rápido e a câmera parada
    jan = lambda k: [d[j] for j in range(max(0, k - 8), min(len(tq), k + 9)) if pl[j] == pl[k]]
    rs = []
    for k in range(2, len(tq) - 2):
        if desde < tq[k] < ate and d[k] < 11 and vel[k] > 13 and d[k] == min(jan(k)) and max(jan(k)) > d[k] + 7 and (not rs or tq[k] - tq[rs[-1]] > .7): rs.append(k)
    for k in rs: s_ = float(np.clip(lado[k], -1, 1)) * .4; h = float(np.clip(1.2 - d[k] / 14, .3, 1)); C.P('whoosh_2', tq[k] - .38, .58 * h, s_, d=1.2, ent=.3, sai=.6, fx=lambda y: vari(y, .85)); C.P('ventania_2', tq[k] - .05, .34 * h, -s_, d=2.0, ent=.10, sai=1.4); por(C.X, grave(1.3, 78, 36, 2.2), tq[k] - .05, .42 * h)
    return [round(float(tq[k]), 2) for k in rs]
