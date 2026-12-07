"""v2: SAM masks for shirt and cap, fabric shading borrowed from the black stripes,
pinstripes only between blue and black stripes, cap recolored keeping its own light."""
import cv2, numpy as np, json, sys, os
from scipy.ndimage import median_filter, gaussian_filter1d

S, OUT = sys.argv[1], sys.argv[2]
only = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
os.makedirs(OUT, exist_ok=True)
N = 834

BLUE = np.array([150, 62, 34], np.float32)      # jersey royal blue (BGR) at full light
crest_full = cv2.imread(f'{S}/crest_full.png', cv2.IMREAD_UNCHANGED)
mlogo = cv2.imread(f'{S}/mlogo.png', cv2.IMREAD_UNCHANGED)
t2 = json.load(open(f'{S}/work/track2.json'))
cap = json.load(open(f'{S}/work/cap.json'))


def smooth(track, thr, cols):
    a = np.array(track, float); good = a[:, 0] >= thr; idx = np.arange(len(a)); out = a.copy()
    for c in cols:
        out[:, c] = np.interp(idx, idx[good], a[good, c])
        out[:, c] = median_filter(out[:, c], 5, mode='nearest')
        out[3:, c] = gaussian_filter1d(out[3:, c], 1.2, mode='nearest')
    return out


SH = smooth(t2['shield'], 0.6, [1, 2, 3])
RB = smooth(t2['reebok'], 0.6, [1, 2, 3, 4])
CP = smooth(cap, 0.5, [1, 2, 3, 4, 5])


def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def load_mask(i):
    i = min(max(i, 1), N)
    return cv2.imread(f'{S}/sam/m{i:04d}.png').astype(np.float32) / 255.0


def masks(i):
    # light temporal smoothing of SAM probabilities to kill flicker
    m = 0.2 * load_mask(i - 1) + 0.6 * load_mask(i) + 0.2 * load_mask(i + 1)
    return m[..., 0], m[..., 1]


def soft_edge(p, W, H, sigma=4.0):
    """supersampled blur-then-threshold: smooth anti-aliased contour from a probability map"""
    k = cv2.resize(p, (W * 4, H * 4), interpolation=cv2.INTER_LINEAR)
    k = cv2.GaussianBlur(k, (0, 0), sigma)
    return cv2.resize(smoothstep(0.4, 0.6, k), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32)


def overlay(dst, src, cx, cy, h, ang=0, sy=1.0, vis=None, gain=0.95):
    sh, sw = src.shape[:2]; s = h / sh
    M = cv2.getRotationMatrix2D((sw / 2, sh / 2), ang, 1.0)
    M = np.array([[s, 0, 0], [0, s * sy, 0]]) @ np.vstack([M, [0, 0, 1]])
    c = M[:, :2] @ np.array([sw / 2, sh / 2]) + M[:, 2]
    M[:, 2] += np.array([cx, cy]) - c
    H, W = dst.shape[:2]; k = 4
    big = cv2.warpAffine(src, M * k, (W * k, H * k), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)).astype(np.float32)
    big[..., :3] *= big[..., 3:] / 255.0
    small = cv2.GaussianBlur(cv2.resize(big, (W, H), interpolation=cv2.INTER_AREA), (0, 0), 0.5)
    a = small[..., 3:] / 255.0; col = small[..., :3]
    if vis is not None:
        a = a * vis[..., None]; col = col * vis[..., None]
    return dst * (1 - a) + col * gain


def stripe_fill(img, mask):
    out = img.copy(); H = img.shape[0]
    ys, xs = np.where(mask)
    for x in np.unique(xs):
        col = np.where(mask[:, x])[0]; top, bot = col.min(), col.max()
        a = img[max(0, top - 3):top, x].mean(0) if top >= 1 else None
        b = img[bot + 1:min(H, bot + 4), x].mean(0) if bot < H - 2 else None
        if a is None and b is None: continue
        if a is None: a = b
        if b is None: b = a
        t = ((col - top) / max(1, bot - top))[:, None]
        out[col, x] = a * (1 - t) + b * t
    return out


def norm_fill(val, w, sigma):
    """normalized convolution: spread values known where w>0 into the gaps"""
    num = cv2.GaussianBlur(val * w, (0, 0), sigma); den = cv2.GaussianBlur(w, (0, 0), sigma)
    return num / np.maximum(den, 1e-4), den


def process(i):
    f = cv2.imread(f'{S}/frames/f{i:04d}.png'); H, W = f.shape[:2]
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV).astype(np.float32)
    sat, val = hsv[..., 1], hsv[..., 2]
    capP, shirtP = masks(i)
    shirt = soft_edge(shirtP, W, H, 3.0)
    capm = soft_edge(capP, W, H, 5.0)
    img = f.copy()
    sh, rb, cp = SH[i - 1], RB[i - 1], CP[i - 1]

    # ---------- erase the old logos
    scx, scy, ssc = sh[1], sh[2], sh[3]
    m = np.zeros((H, W), np.uint8)
    hw, hh = 34 * ssc, 40 * ssc
    cv2.ellipse(m, (int(scx), int(scy)), (int(hw), int(hh)), 0, 0, 360, 255, -1)
    cv2.rectangle(m, (int(scx - hw), int(scy - hh)), (int(scx + hw), int(scy)), 255, -1)
    img = np.where((m > 0)[..., None] & (shirt > 0.5)[..., None], stripe_fill(img, m > 0), img)

    rcx, rcy, rsc, rang = rb[1], rb[2], rb[3], rb[4]
    m2 = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m2, [cv2.boxPoints(((rcx, rcy), (66 * rsc, 32 * rsc), -rang)).astype(np.int32)], 255)
    px = cv2.dilate(((m2 > 0) & (val > 95) & (sat < 80) & (shirt > 0.5)).astype(np.uint8), np.ones((3, 3), np.uint8))
    img = cv2.inpaint(img, px * 255, 4, cv2.INPAINT_TELEA)

    capin = cv2.erode((capm > 0.5).astype(np.uint8), np.ones((3, 3), np.uint8))
    px = cv2.dilate((capin.astype(bool) & (val > 55) & (sat < 110)).astype(np.uint8), np.ones((3, 3), np.uint8)) & (capm > 0.3)
    img = cv2.inpaint(img, px.astype(np.uint8) * 255, 6, cv2.INPAINT_TELEA)

    out = img.astype(np.float32)
    lum = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0

    # ---------- shirt: white stripes -> blue
    K = 4
    up = cv2.GaussianBlur(cv2.resize(img, (W * K, H * K), interpolation=cv2.INTER_CUBIC), (0, 0), 2.6)
    hk = cv2.cvtColor(up, cv2.COLOR_BGR2HSV).astype(np.float32)
    wk = smoothstep(62, 42, hk[..., 1]) * smoothstep(100, 135, hk[..., 2])
    shk = cv2.resize(shirt, (W * K, H * K), interpolation=cv2.INTER_LINEAR)
    Bk = ((wk > 0.5) & (shk > 0.5)).astype(np.uint8)
    blackk = ((wk < 0.5) & (cv2.erode((shk > 0.5).astype(np.uint8), np.ones((3, 15), np.uint8)) > 0)).astype(np.uint8)
    # pinstripe = border of a blue stripe that touches a black stripe (never the outer silhouette)
    edgek = (Bk & ~cv2.erode(Bk, np.ones((1, 7), np.uint8)).astype(bool) & (cv2.dilate(blackk, np.ones((1, 5), np.uint8)) > 0)).astype(np.float32)
    w = cv2.resize(wk * (shk > 0.5), (W, H), interpolation=cv2.INTER_AREA) * shirt
    edge = cv2.resize(edgek, (W, H), interpolation=cv2.INTER_AREA) * shirt

    # light on the fabric: the black stripes keep the folds; spread their relative brightness across the blue stripes
    blackm = ((w < 0.2) & (shirt > 0.7)).astype(np.float32)
    bl = cv2.GaussianBlur(lum, (0, 0), 0.8)
    ref = float(np.median(bl[blackm > 0])) if blackm.sum() > 50 else 0.18
    fold, den = norm_fill(bl / max(ref, 0.05), blackm, 5.0)
    broad, _ = norm_fill(bl / max(ref, 0.05), blackm, 18.0)
    fold = np.where(den > 0.02, fold, broad)
    light = np.clip(0.55 * fold + 0.45 * broad, 0.45, 1.6) ** 0.85
    # where the white stripe itself still has detail (not clipped), keep it
    local = np.clip(lum / 0.92, 0.5, 1.0) ** 0.8
    shade = np.clip(light * 0.82 * local, 0.3, 1.25)
    blue = BLUE[None, None] * shade[..., None]
    blue = cv2.GaussianBlur(blue, (0, 0), 0.6)
    out = out * (1 - w[..., None]) + blue * w[..., None]
    pin = np.array([228, 228, 232], np.float32)[None, None] * np.clip(shade * 1.1, 0.5, 1.0)[..., None]
    out = out * (1 - edge[..., None] * 0.9) + pin * edge[..., None] * 0.9

    # ---------- cap: black -> blue, keeping its own light (crown highlight, seams, dark brim underside)
    if capm.max() > 0.3:
        cl = cv2.GaussianBlur(lum, (0, 0), 1.6)
        inside = capm > 0.6
        med = float(np.median(cl[inside])) if inside.sum() > 30 else 0.12
        rel = np.clip(cl / max(med, 0.03), 0.3, 2.5)
        # volume: a dome is brighter in the middle and falls off towards its outline
        dist = cv2.distanceTransform((capm > 0.5).astype(np.uint8), cv2.DIST_L2, 5)
        dome = np.clip(dist / max(1.0, float(dist.max()) * 0.6), 0, 1) ** 0.6
        capshade = np.clip(0.42 * rel ** 0.55 * (0.62 + 0.38 * dome), 0.08, 0.8)
        capblue = BLUE * 0.85 + np.float32(BLUE.mean()) * 0.15   # a touch less saturated than the shirt
        capcol = capblue[None, None] * capshade[..., None]
        out = out * (1 - capm[..., None]) + capcol * capm[..., None]

    # ---------- crest + sponsor logo, only where the shirt is visible (hand passes in front)
    vis = cv2.GaussianBlur(cv2.dilate((shirt > 0.5).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 1.0)
    out = overlay(out, crest_full, scx, scy - 10 * ssc, 98 * ssc, vis=vis)
    out = overlay(out, mlogo, rcx, rcy + 1, 27 * rsc, ang=rang, vis=vis, gain=0.97)

    # everything outside shirt/cap is the untouched original
    keep = np.clip(1 - np.maximum(cv2.dilate(shirt, np.ones((3, 3), np.uint8)), capm), 0, 1)
    out = out * (1 - keep[..., None]) + f.astype(np.float32) * keep[..., None]
    cv2.imwrite(f'{OUT}/f{i:04d}.png', np.clip(out, 0, 255).astype(np.uint8))


for i in (only or range(1, N + 1)):
    process(i)
print('done')
