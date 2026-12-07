import cv2, numpy as np, json, sys, os
from scipy.ndimage import median_filter, gaussian_filter1d

S = sys.argv[1]
OUT = sys.argv[2]
only = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
capfile = sys.argv[4] if len(sys.argv) > 4 else f'{S}/work/cap.json'
os.makedirs(OUT, exist_ok=True)

BLUE = np.array([140, 58, 34], np.float32)   # BGR, lit royal blue of the jersey
CAPBLUE = np.array([104, 42, 25], np.float32)  # cap in shade
crest_full = cv2.imread(f'{S}/crest_full.png', cv2.IMREAD_UNCHANGED)
crest_oval = cv2.imread(f'{S}/crest_oval.png', cv2.IMREAD_UNCHANGED)
mlogo = cv2.imread(f'{S}/mlogo.png', cv2.IMREAD_UNCHANGED)

t2 = json.load(open(f'{S}/work/track2.json'))
cap = json.load(open(capfile))
if len(cap[0]) == 5:  # old format without squash
    cap = [c + [1.0] for c in cap]


def smooth(track, thr, cols):
    a = np.array(track, float)
    good = a[:, 0] >= thr
    idx = np.arange(len(a))
    out = a.copy()
    for c in cols:
        out[:, c] = np.interp(idx, idx[good], a[good, c])
        out[:, c] = median_filter(out[:, c], 5, mode='nearest')
        out[3:, c] = gaussian_filter1d(out[3:, c], 1.2, mode='nearest')  # keep the zoom-in of frames 1-3
    return out


SH = smooth(t2['shield'], 0.6, [1, 2, 3])
RB = smooth(t2['reebok'], 0.6, [1, 2, 3, 4])
CP = smooth(cap, 0.5, [1, 2, 3, 4, 5])


def overlay(dst, src, cx, cy, h, ang=0, sy=1.0, keep=None, gain=0.95):
    """alpha-composite RGBA src into dst (float BGR) centered at cx,cy with height h"""
    sh, sw = src.shape[:2]
    s = h / sh
    M = cv2.getRotationMatrix2D((sw / 2, sh / 2), ang, 1.0)
    M = np.array([[s, 0, 0], [0, s * sy, 0]]) @ np.vstack([M, [0, 0, 1]])
    c = M[:, :2] @ np.array([sw / 2, sh / 2]) + M[:, 2]
    M[:, 2] += np.array([cx, cy]) - c
    # supersample for clean edges
    k = 4
    Mk = M * k
    H, W = dst.shape[:2]
    big = cv2.warpAffine(src, Mk, (W * k, H * k), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR,
                         borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    big = big.astype(np.float32)
    big[..., :3] *= big[..., 3:] / 255.0  # premultiply
    small = cv2.resize(big, (W, H), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (0, 0), 0.45)  # match the soft source footage
    a = small[..., 3:] / 255.0
    if keep is not None:
        a = a * (1 - keep[..., None])
        col = small[..., :3] * (1 - keep[..., None])
    else:
        col = small[..., :3]
    return dst * (1 - a) + col * gain


def column_fill(img, mask, src_rows=4):
    """fill masked pixels per column with the pixels just above the mask (stripes are vertical)."""
    out = img.copy()
    ys, xs = np.where(mask)
    if len(xs) == 0:
        return out
    for x in np.unique(xs):
        col = np.where(mask[:, x])[0]
        top = col.min()
        if top < 1:
            continue
        ref = img[max(0, top - src_rows):top, x].mean(0)
        out[col, x] = ref
    return out


def stripe_fill(img, mask):
    """like column_fill but samples from above AND below and blends, for holes inside the shirt"""
    out = img.copy()
    H = img.shape[0]
    ys, xs = np.where(mask)
    for x in np.unique(xs):
        col = np.where(mask[:, x])[0]
        top, bot = col.min(), col.max()
        a = img[max(0, top - 3):top, x].mean(0) if top >= 1 else None
        b = img[bot + 1:min(H, bot + 4), x].mean(0) if bot < H - 2 else None
        if a is None and b is None:
            continue
        if a is None: a = b
        if b is None: b = a
        t = ((col - top) / max(1, bot - top))[:, None]
        out[col, x] = a * (1 - t) + b * t
    return out


def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def load_seg(i):
    i = min(max(i, 1), 834)
    return cv2.imread(f'{S}/seg/s{i:04d}.png').astype(np.float32) / 255.0


def cap_mask(i, H, W, ccx, ccy, hue, sat, skin):
    seg = 0.25 * load_seg(i - 1) + 0.5 * load_seg(i) + 0.25 * load_seg(i + 1)
    hair, face = seg[..., 0], seg[..., 1]
    fy, fx = np.where(face > 0.5)
    if len(fx) < 50:
        return np.zeros((H, W), np.float32)
    fx0, fx1 = np.percentile(fx, 2), np.percentile(fx, 98)
    fy0, fy1 = np.percentile(fy, 2), np.percentile(fy, 98)
    fw = fx1 - fx0
    geo = np.zeros((H, W), np.uint8)
    fcx = (fx0 + fx1) / 2
    # head ellipse: the cap lives in the upper part of it
    cv2.ellipse(geo, (int(fcx), int(fy0 + 0.35 * fw)), (int(0.8 * fw), int(0.95 * fw)), 0, 0, 360, 1, -1)
    geo[int(fy0 + 0.25 * (fy1 - fy0)):] = 0
    m = (hair > 0.5).astype(np.uint8) * geo
    n, l, st, _ = cv2.connectedComponentsWithStats(m)
    if n <= 1:
        return np.zeros((H, W), np.float32)
    # keep the component under the cap logo (or the largest)
    lx, ly = int(np.clip(ccx, 0, W - 1)), int(np.clip(ccy + 8, 0, H - 1))
    k = l[ly, lx] if l[ly, lx] > 0 else 1 + np.argmax(st[1:, 4])
    keepc = cv2.dilate((l == k).astype(np.uint8), np.ones((5, 5), np.uint8))
    hb = cv2.GaussianBlur(hair, (0, 0), 2.2)
    geo_s = np.clip(cv2.GaussianBlur(geo.astype(np.float32), (0, 0), 3) * 1.6, 0, 1)
    soft = np.clip((hb - 0.42) / 0.16, 0, 1) * keepc * geo_s
    orange = ((hue < 25) & (sat > 110)).astype(np.float32)   # on-screen 'TU' graphic
    soft = soft * (1 - orange) * (1 - skin)
    return cv2.GaussianBlur(soft.astype(np.float32), (0, 0), 0.6)


def process(i):
    f = cv2.imread(f'{S}/frames/f{i:04d}.png')
    H, W = f.shape[:2]
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV).astype(np.float32)
    hue, sat, val = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    # skin (face, neck, hands) -> always kept from the original
    skin = ((hue < 25) | (hue > 165)) & (sat > 45) & (val > 70)
    skin = cv2.morphologyEx(skin.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    skin = cv2.GaussianBlur(cv2.dilate(skin, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.0)
    skin = np.clip(skin * 1.5, 0, 1)
    sg = load_seg(i)
    # fast-moving hand (motion blur is almost colourless): moving + slightly warm pixels
    g0 = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32)
    ga = cv2.imread(f'{S}/frames/f{max(1, i - 3):04d}.png', 0).astype(np.float32)
    gb = cv2.imread(f'{S}/frames/f{min(834, i + 3):04d}.png', 0).astype(np.float32)
    mot = np.minimum(np.abs(g0 - ga), np.abs(g0 - gb)) if 3 < i < 832 else np.zeros_like(g0)
    mot = cv2.GaussianBlur(mot, (0, 0), 2)
    warm = ((hue < 28) | (hue > 172)) & (sat > 14) & (val > 100)
    occl = ((mot > 28) & warm).astype(np.uint8)
    occl = cv2.morphologyEx(occl, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    n_, l_, st_, _ = cv2.connectedComponentsWithStats(occl)
    for j in range(1, n_):
        if st_[j, 4] < 150: occl[l_ == j] = 0
    occl = cv2.GaussianBlur(cv2.dilate(occl, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 2)
    person_skin = cv2.dilate(np.clip(sg[..., 1] + sg[..., 2], 0, 1), np.ones((5, 5), np.uint8))
    skin = skin * np.clip((cv2.GaussianBlur(person_skin, (0, 0), 1.5) - 0.2) / 0.3, 0, 1)

    img = f.copy()
    sh = SH[i - 1]; rb = RB[i - 1]; cp = CP[i - 1]

    # ---- 1. erase chest shield
    scx, scy, ssc = sh[1], sh[2], sh[3]
    # hand-motion occluder only on the torso, outside the old logos, big blobs only
    fyy = np.where(sg[..., 1] > 0.5)[0]
    chin = int(np.percentile(fyy, 98)) if len(fyy) > 50 else 0
    excl = np.zeros((H, W), np.uint8)
    cv2.ellipse(excl, (int(sh[1]), int(sh[2])), (int(40 * ssc), int(46 * ssc)), 0, 0, 360, 1, -1)
    cv2.fillPoly(excl, [cv2.boxPoints(((rb[1], rb[2]), (74 * rb[3], 40 * rb[3]), -rb[4])).astype(np.int32)], 1)
    oc = (occl > 0.5).astype(np.uint8); oc[:chin] = 0; oc[excl > 0] = 0
    n_, l_, st_, _ = cv2.connectedComponentsWithStats(oc)
    for j in range(1, n_):
        if st_[j, 4] < 250: oc[l_ == j] = 0
    oc = cv2.GaussianBlur(cv2.dilate(oc, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 2)
    skin = np.maximum(skin, np.clip(oc * 1.3, 0, 1))
    m = np.zeros((H, W), np.uint8)
    hw, hh = 34 * ssc, 40 * ssc
    cv2.ellipse(m, (int(scx), int(scy)), (int(hw), int(hh)), 0, 0, 360, 255, -1)
    cv2.rectangle(m, (int(scx - hw), int(scy - hh)), (int(scx + hw), int(scy)), 255, -1)
    img = stripe_fill(img, m > 0)

    # ---- 2. erase brand logo (sits on the black stripe)
    rcx, rcy, rsc, rang = rb[1], rb[2], rb[3], rb[4]
    m2 = np.zeros((H, W), np.uint8)
    box = ((rcx, rcy), (66 * rsc, 32 * rsc), -rang)
    cv2.fillPoly(m2, [cv2.boxPoints(box).astype(np.int32)], 255)
    logo_px = (m2 > 0) & (val > 95) & (sat < 80)
    logo_px = cv2.dilate(logo_px.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    img = cv2.inpaint(img, logo_px.astype(np.uint8) * 255, 4, cv2.INPAINT_TELEA)

    # ---- 3. erase cap logo (bright pixels inside the segmented cap)
    ccx, ccy, csc, cang, csy = cp[1], cp[2], cp[3], cp[4], cp[5]
    cm = cap_mask(i, H, W, ccx, ccy, hue, sat, skin)
    capzone = cv2.dilate((cm > 0.15).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
    m3 = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m3, [cv2.boxPoints(((ccx, ccy), (66 * csc, 50 * csc * csy + 8), -cang)).astype(np.int32)], 1)
    capzone = capzone | (m3 > 0)
    cap_px = capzone & (val > 50) & (sat < 110) & (skin < 0.5)
    cap_px = cv2.dilate(cap_px.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    img = cv2.inpaint(img, cap_px.astype(np.uint8) * 255, 5, cv2.INPAINT_TELEA)

    # ---- 4. recolor white stripes -> blue with white pinstripes
    hsv2 = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)
    s2, v2 = hsv2[..., 1], hsv2[..., 2]
    w = smoothstep(75, 30, s2) * smoothstep(85, 150, v2)
    region = np.zeros((H, W), np.float32)
    region[int(max(0, ccy + 55)):] = 1   # only below the cap
    region = cv2.GaussianBlur(region, (0, 0), 3)
    w = w * region * (1 - skin)
    body = np.clip((cv2.GaussianBlur(sg[..., 2], (0, 0), 1.5) - 0.25) / 0.25, 0, 1)
    w = w * (1 - body)
    w = cv2.GaussianBlur(w, (0, 0), 0.7)
    lum = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
    shade = np.clip(lum / 0.95, 0, 1.05) ** 1.25
    shade = shade * (1 + np.random.default_rng(i).normal(0, 0.025, shade.shape).astype(np.float32))
    blue = BLUE[None, None, :] * shade[..., None]
    out = img.astype(np.float32)
    out = out * (1 - w[..., None]) + blue * w[..., None]
    # pinstripes along the left/right borders of every (former) white stripe
    B = (w > 0.45).astype(np.uint8)
    er = cv2.erode(B, np.ones((1, 5), np.uint8))
    edge = (B - er).astype(np.float32)
    edge = cv2.GaussianBlur(edge, (0, 0), 0.5) * 0.9 * w
    white = np.clip(np.array([235, 235, 238], np.float32)[None, None] * np.clip(shade, 0.55, 1.0)[..., None], 0, 255)
    out = out * (1 - edge[..., None]) + white * edge[..., None]

    # ---- 4b. cap -> blue
    if cm.max() > 0:
        clum = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 1.2)
        med = max(8.0, float(np.median(clum[cm > 0.5])) if (cm > 0.5).any() else 30.0)
        rel = np.clip(clum / med, 0.3, 2.6) ** 0.95
        capblue = CAPBLUE[None, None, :] * rel[..., None]
        out = out * (1 - cm[..., None]) + capblue * cm[..., None]

    # ---- 5. new crest, sponsor logo, cap crest
    out = overlay(out, crest_full, scx, scy - 10 * ssc, 98 * ssc, keep=skin)
    out = overlay(out, mlogo, rcx, rcy + 1, 27 * rsc, ang=rang, keep=skin, gain=0.97)
    if False:  # no crest on the cap (user request)
        out = overlay(out, crest_oval, ccx, ccy + 5 * csc * csy, 43 * csc, ang=cang, sy=csy, keep=skin, gain=0.92)

    # ---- 6. anything that is skin (hand in front, face) comes back from the original
    out = out * (1 - skin[..., None]) + f.astype(np.float32) * skin[..., None]
    cv2.imwrite(f'{OUT}/f{i:04d}.png', np.clip(out, 0, 255).astype(np.uint8))


frames = only or range(1, 835)
for i in frames:
    process(i)
print('done', len(list(frames)))
