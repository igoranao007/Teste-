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


def stripe_tilt(i, cx, cy, sc):
    """dominant tilt (deg) of the vertical stripes around the chest crest, from the structure tensor"""
    g = cv2.imread(f'{S}/frames/f{i:04d}.png', 0).astype(np.float32)
    sp = cv2.imread(f'{S}/sam/m{i:04d}.png')[..., 1].astype(np.float32) / 255
    H, W = g.shape
    x0, x1 = int(max(0, cx - 75 * sc)), int(min(W, cx + 75 * sc))
    y0, y1 = int(max(0, cy - 70 * sc)), int(min(H, cy + 50 * sc))
    gx = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3)[y0:y1, x0:x1]; gy = cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)[y0:y1, x0:x1]
    m = (sp[y0:y1, x0:x1] > 0.7).astype(np.float32)
    # ignore the old logo itself
    yy, xx = np.mgrid[y0:y1, x0:x1]
    m[((xx - cx) / (40 * sc)) ** 2 + ((yy - cy) / (46 * sc)) ** 2 < 1] = 0
    jxx, jyy, jxy = (gx * gx * m).sum(), (gy * gy * m).sum(), (gx * gy * m).sum()
    if jxx + jyy < 1e-3: return 0.0, 0.0
    th = 0.5 * np.degrees(np.arctan2(2 * jxy, jxx - jyy))   # gradient direction vs x axis
    coh = np.sqrt((jxx - jyy) ** 2 + 4 * jxy ** 2) / (jxx + jyy)
    return float(th), float(coh)


_tilt = np.array([stripe_tilt(k, SH[k - 1][1], SH[k - 1][2], SH[k - 1][3]) for k in range(1, N + 1)])
_good = _tilt[:, 1] > 0.35
_idx = np.arange(N)
TILT = np.interp(_idx, _idx[_good], np.clip(_tilt[_good, 0], -18, 18)) if _good.any() else np.zeros(N)
TILT = gaussian_filter1d(median_filter(TILT, 9, mode='nearest'), 3, mode='nearest')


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


def overlay(dst, src, cx, cy, h, ang=0, sy=1.0, vis=None, gain=0.95, light=None, blur=0.5):
    sh, sw = src.shape[:2]; s = h / sh
    M = cv2.getRotationMatrix2D((sw / 2, sh / 2), ang, 1.0)
    M = np.array([[s, 0, 0], [0, s * sy, 0]]) @ np.vstack([M, [0, 0, 1]])
    c = M[:, :2] @ np.array([sw / 2, sh / 2]) + M[:, 2]
    M[:, 2] += np.array([cx, cy]) - c
    H, W = dst.shape[:2]; k = 4
    big = cv2.warpAffine(src, M * k, (W * k, H * k), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)).astype(np.float32)
    big[..., :3] *= big[..., 3:] / 255.0
    small = cv2.GaussianBlur(cv2.resize(big, (W, H), interpolation=cv2.INTER_AREA), (0, 0), blur)
    a = small[..., 3:] / 255.0; col = small[..., :3]
    if light is not None:
        col = col * light[..., None]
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


def face_box(i):
    sg = cv2.imread(f'{S}/seg/s{i:04d}.png')
    fy, fx = np.where(sg[..., 1] > 127)
    if len(fx) < 50: return None
    return np.percentile(fx, 2), np.percentile(fx, 98), np.percentile(fy, 2), np.percentile(fy, 98)


def sleeve_mask(i, shirt, W, H):
    """raglan seams: a line from each side of the collar down and out to the armpit"""
    fb = face_box(i)
    if fb is None: return np.zeros((H, W), np.float32)
    fx0, fx1, fy0, fy1 = fb; fw = fx1 - fx0
    ys = np.arange(H, dtype=np.float32)[:, None]; xs = np.arange(W, dtype=np.float32)[None, :]
    cy = fy1 - 0.05 * (fy1 - fy0)               # collar height
    # seam x at height y (left and right), slope outwards as it goes down
    t = np.clip((ys - cy) / max(1.0, H - cy), 0, 1)
    xl = (fx0 - 0.04 * fw) - t * 0.85 * fw
    xr = (fx1 + 0.04 * fw) + t * 0.85 * fw
    left = np.clip((xl - xs) / 2.0 + 0.5, 0, 1); right = np.clip((xs - xr) / 2.0 + 0.5, 0, 1)
    return np.maximum(left, right).astype(np.float32) * (shirt > 0.3)


def sleeve_lines(shirt, sleeve, W, H):
    """three thin stripes that run parallel to the top outline of each shoulder"""
    K = 4
    mk = cv2.resize(shirt, (W * K, H * K), interpolation=cv2.INTER_LINEAR) > 0.5
    has = mk.any(0)
    top = np.where(has, mk.argmax(0), H * K).astype(np.float32)
    # smooth the shoulder line and ignore spikes (hand, head)
    top = median_filter(top, 31, mode='nearest')
    top = gaussian_filter1d(top, 8, mode='nearest') / K
    yy = (np.arange(H * K, dtype=np.float32)[:, None] + 0.5) / K
    d = yy - top[None, :]
    lines = np.zeros_like(d)
    for c in (3.0, 5.6, 8.2):
        lines = np.maximum(lines, np.clip(1 - np.abs(d - c) / 0.7, 0, 1))
    lines = cv2.resize(lines.astype(np.float32), (W, H), interpolation=cv2.INTER_AREA)
    return np.clip(lines * 0.8, 0, 1) * sleeve * (shirt > 0.5)


def film_match(out, f, region, i):
    """give the painted areas the same grain and compression look as the source"""
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32)
    hp = g - cv2.GaussianBlur(g, (0, 0), 1.2)
    sigma = float(np.clip(np.std(hp[(g > 20) & (g < 200)]) * 0.9, 1.0, 5.0))
    rng = np.random.default_rng(1000 + i)
    n = cv2.GaussianBlur(rng.normal(0, sigma, out.shape[:2]).astype(np.float32), (0, 0), 0.6) * 0.6
    o = out + n[..., None] * region[..., None]
    enc = cv2.imdecode(cv2.imencode('.jpg', np.clip(o, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 78])[1], 1).astype(np.float32)
    return o * (1 - region[..., None]) + enc * region[..., None]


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
    hsvi = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)   # after the old logos are gone
    hue, sati, vali = hsvi[..., 0], hsvi[..., 1], hsvi[..., 2]
    handp = (((hue < 26) | (hue > 172)) & (sati > 40) & (vali > 85)).astype(np.uint8)
    handp = cv2.morphologyEx(handp, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    hand = np.clip(cv2.GaussianBlur(cv2.dilate(handp, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 1.2) * 1.4, 0, 1)
    shirt = shirt * (1 - hand)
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
    sleeve = sleeve_mask(i, shirt, W, H)
    # inside the sleeves the stripes turn black (same fabric light), outside they turn blue
    blackcol = np.array([30, 28, 30], np.float32)[None, None] * np.clip(shade * 1.1, 0.4, 1.4)[..., None]
    target = blue * (1 - sleeve[..., None]) + blackcol * sleeve[..., None]
    out = out * (1 - w[..., None]) + target * w[..., None]
    edge = edge * (1 - sleeve)
    pin = np.array([228, 228, 232], np.float32)[None, None] * np.clip(shade * 1.1, 0.5, 1.0)[..., None]
    out = out * (1 - edge[..., None] * 0.9) + pin * edge[..., None] * 0.9
    sl = sleeve_lines(shirt, sleeve, W, H)
    out = out * (1 - sl[..., None]) + pin * sl[..., None]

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
    lightn = np.clip(cv2.GaussianBlur(light, (0, 0), 3) / max(1e-3, float(np.median(light[shirt > 0.6]))), 0.7, 1.18) ** 0.4
    out = overlay(out, crest_full, scx, scy - 10 * ssc, 98 * ssc, ang=-TILT[i - 1], vis=vis, light=lightn, gain=0.97, blur=0.7)
    out = overlay(out, mlogo, rcx, rcy + 1, 27 * rsc, ang=rang, vis=vis, light=lightn, gain=0.95, blur=0.7)

    # everything outside shirt/cap is the untouched original
    painted = np.clip(np.maximum(cv2.dilate(shirt, np.ones((3, 3), np.uint8)), capm), 0, 1)
    out = film_match(out, f, painted, i)
    keep = 1 - painted
    out = out * (1 - keep[..., None]) + f.astype(np.float32) * keep[..., None]
    cv2.imwrite(f'{OUT}/f{i:04d}.png', np.clip(out, 0, 255).astype(np.uint8))


for i in (only or range(1, N + 1)):
    process(i)
print('done')
