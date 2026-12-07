import sys, cv2, numpy as np, json, os
sys.path.insert(0, sys.argv[2]); from sam import SAM
S = sys.argv[1]; sam = SAM(f'{S}/models/sam2s')
cap = json.load(open(f'{S}/work/cap.json')); t2 = json.load(open(f'{S}/work/track2.json'))
def sm(track, thr, cols):
    a = np.array(track, float); g = a[:, 0] >= thr; idx = np.arange(len(a))
    for c in cols: a[:, c] = np.interp(idx, idx[g], a[g, c])
    return a
CP = sm(cap, 0.5, [1, 2, 3]); SH = sm(t2['shield'], 0.6, [1, 2]); RB = sm(t2['reebok'], 0.6, [1, 2])
sig = lambda x: 1 / (1 + np.exp(-x))
for i in range(1, 835):
    out = f'{S}/sam/m{i:04d}.png'
    if os.path.exists(out): continue
    f = cv2.imread(f'{S}/frames/f{i:04d}.png'); sam.set_image(f)
    seg = cv2.imread(f'{S}/seg/s{i:04d}.png'); fy, fx = np.where(seg[..., 1] > 127)
    fcx, fcy = fx.mean(), fy.mean()
    fx0, fx1, fy0, fy1 = np.percentile(fx, 2), np.percentile(fx, 98), np.percentile(fy, 2), np.percentile(fy, 98)
    fw = fx1 - fx0; c = CP[i - 1]; sh = SH[i - 1]; rb = RB[i - 1]
    capbox = [fx0 - 0.3 * fw, max(0, c[2] - 30 * c[3]), fx1 + 0.3 * fw, fy0 + 0.22 * (fy1 - fy0)]
    capm, _ = sam.predict(pos=[(c[1], c[2] + 12)], neg=[(fcx, fcy)], box=capbox)
    shirt, _ = sam.predict(pos=[(sh[1], sh[2] - 35), (rb[1], rb[2])], neg=[(fcx, fcy)], box=[0, fy0 + 0.6 * (fy1 - fy0), 372, 360])
    # B = cap prob, G = shirt prob
    m = np.dstack([sig(capm), sig(shirt), np.zeros_like(capm)])
    cv2.imwrite(out, np.clip(m * 255, 0, 255).astype(np.uint8))
    if i % 50 == 0: print('frame', i, flush=True)
print('sam done', flush=True)
