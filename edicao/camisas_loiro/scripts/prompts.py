import json, numpy as np
from scenes import W
SEL = {int(k): np.array(v) for k, v in json.load(open(f'{W}/sel.json')).items()}
MANUAL = {}
for i in range(305, 322):
    MANUAL[i] = ([np.array(q, float) for q in ((485, 420), (505, 330), (470, 515), (130, 375))],
                 [np.array(q, float) for q in ((250, 425), (330, 490), (85, 470), (300, 300), (200, 500))], [60, 270, 539, 539])
for i in range(354, 370):
    t = (i - 354) / 15; lerp = lambda a, b: np.array(a, float) * (1 - t) + np.array(b, float) * t
    MANUAL[i] = ([lerp((480, 60), (500, 60)), lerp((510, 170), (515, 210)), lerp((380, 90), (470, 130))],
                 [lerp((420, 300), (420, 260)), lerp((250, 130), (330, 170)), lerp((190, 30), (260, 40))], [240, 0, 539, 330])
def prompts(i, Wd=540, Hd=540):
    if i in MANUAL: return MANUAL[i]
    p = SEL[i]; RS, LS, RH, LH = p[12, :2], p[11, :2], p[24, :2], p[23, :2]
    Sm, Hm = (RS + LS) / 2, (RH + LH) / 2
    L = np.linalg.norm(Sm - Hm); dn = (Hm - Sm) / max(L, 1)
    cand = [RS * 0.7 + LS * 0.3 + dn * 0.18 * L, RS * 0.3 + LS * 0.7 + dn * 0.18 * L, Sm * 0.65 + Hm * 0.35, Sm * 0.35 + Hm * 0.65]
    ins = lambda q, m=4: m <= q[0] < Wd - m and m <= q[1] < Hd - m
    pos = [q for q in cand if ins(q)] or [np.array([np.clip(Sm[0], 10, Wd - 10), Hd - 12])]
    neg = [p[0, :2]] if ins(p[0, :2]) else []
    for w in (15, 16):
        if p[w, 2] > 0.5 and ins(p[w, :2]) and np.linalg.norm(p[w, :2] - Sm) > 0.5 * L: neg.append(p[w, :2])
    pts = p[[11, 12, 13, 14, 23, 24], :2]
    x0, y0 = pts.min(0); x1, y1 = pts.max(0); mx, my = (x1 - x0) * 0.15 + 10, (y1 - y0) * 0.15 + 10
    return pos, neg, [max(0, x0 - mx), max(0, y0 - my), min(Wd - 1, x1 + mx), min(Hd - 1, y1 + my)]
