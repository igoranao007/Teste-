"""Tira a roupa original e veste a camisa: tronco com a estampa, manga curta seguindo o braço,
resto do braço vira pele, sobra de manga/jaqueta vira fundo."""
import sys, os, json, cv2, numpy as np
from scipy.ndimage import median_filter, gaussian_filter1d
from scenes import SCENES, W, scene_of

OUT = sys.argv[1]
only = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
os.makedirs(OUT, exist_ok=True)
SEL = {int(k): np.array(v) for k, v in json.load(open(f'{W}/sel.json')).items()}

# ---------- camisas: pontos em milésimos da largura da imagem
# ombro dir. (lado esq. da imagem), ombro esq., quadril dir., quadril esq., punho manga esq.img, punho manga dir.img
T1 = dict(t=[(220, 170), (740, 160), (300, 900), (800, 830)], c=[(85, 350), (890, 380)])
KP = {1: T1, 2: T1, 3: T1, 6: T1, 7: T1, 8: T1,
      4: dict(t=[(230, 200), (770, 200), (240, 870), (770, 870)], c=[(50, 260), (955, 260)]),
      5: dict(t=[(250, 150), (750, 150), (260, 880), (740, 880)], c=[(90, 380), (895, 380)])}
JER = {}
for j in range(1, 9):
    im = cv2.imread(f'{W}/j/j{j}.png', cv2.IMREAD_UNCHANGED)
    S0 = im.shape[0]; sc = 700 / S0
    im = cv2.resize(im, (700, 700), interpolation=cv2.INTER_AREA).astype(np.float32)
    a = im[..., 3] / 255.0
    if j == 5: a[int(0.925 * 700):] = 0
    col = im[..., :3]
    core = cv2.erode((a > 0.95).astype(np.uint8), np.ones((7, 7), np.uint8))
    _, lab = cv2.distanceTransformWithLabels(1 - core, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    ys, xs = np.where(core > 0); lut = np.zeros((lab.max() + 1, 3), np.float32); lut[lab[ys, xs]] = col[ys, xs]
    ext = cv2.GaussianBlur(lut[lab], (0, 0), 6)
    full = col * a[..., None] + ext * (1 - a[..., None])          # tecido sem buracos
    k = KP[j]
    JER[j] = dict(img=full, t=np.array(k['t'], np.float32) * 0.7, c=np.array(k['c'], np.float32) * 0.7)

ORDER = [1, 2, 3, 4, 5, 6, 7, 8]
SCENE_J = {}; n = 0
for a, b, anc, mode in SCENES:
    if mode == 'shirt': SCENE_J[a] = ORDER[n % 8]; n += 1


def jersey_for(i):
    a, b, anc, mode = scene_of(i)
    if mode == 'skip': return None
    if mode == 'spin': return ORDER[((i - a) // 2) % 8]
    return SCENE_J[a]


# ---------- pose suavizada por cena (ombros, cotovelos, pulsos, quadris)
IDX = [12, 11, 14, 13, 16, 15, 24, 23]
POSE = {}
for a, b, anc, mode in SCENES:
    if mode == 'skip': continue
    fr = [i for i in range(a, b + 1) if i in SEL]
    q = np.array([SEL[i][IDX, :2] for i in fr]); full = np.arange(a, b + 1)
    Q = np.zeros((len(full), len(IDX), 2))
    for p in range(len(IDX)):
        for c in range(2):
            v = np.interp(full, fr, q[:, p, c])
            if len(v) >= 5: v = median_filter(v, 5, mode='nearest')
            Q[:, p, c] = gaussian_filter1d(v, 1.2, mode='nearest')
    for k_, i in enumerate(full): POSE[i] = Q[k_]


def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1); return t * t * (3 - 2 * t)


def norm_blur(val, w, s):
    return cv2.GaussianBlur(val * w, (0, 0), s) / np.maximum(cv2.GaussianBlur(w, (0, 0), s), 1e-4)


def load_sam(i, c):
    a, b = scene_of(c)[:2]; i = min(max(i, a), b)
    if not os.path.exists(f'{W}/sam/m{i:04d}.png'): i = c
    return cv2.imread(f'{W}/sam/m{i:04d}.png', 0).astype(np.float32) / 255.0


def capsule(shape, p, q, r):
    m = np.zeros(shape, np.uint8)
    cv2.line(m, tuple(np.int32(p)), tuple(np.int32(q)), 255, max(1, int(2 * r)), cv2.LINE_AA)
    return m.astype(np.float32) / 255.0


def geometry(P):
    RS, LS, RE, LE, RW, LW, RH, LH = P
    Sm, Hm = (RS + LS) / 2, (RH + LH) / 2
    L = max(np.linalg.norm(Sm - Hm), 20.0)
    ax = (Sm - Hm) / L; perp = np.array([-ax[1], ax[0]])
    def widen(A, B, m, f):
        v = B - A; w = np.linalg.norm(v); d = v / w if w > 1e-3 else perp
        c = (A + B) / 2; w = max(w, m * L) * f
        return c - d * w / 2, c + d * w / 2
    tRS, tLS = widen(RS, LS, 0.62, 1.12)
    tRH, tLH = widen(RH, LH, 0.5, 1.1)
    return dict(quad=np.array([tRS, tLS, tRH, tLH], np.float32), L=L, sw=np.linalg.norm(tLS - tRS),
                arms=[(RS, RE, RW, tRS), (LS, LE, LW, tLS)])


def process(i):
    f = cv2.imread(f'{W}/frames/f{i:04d}.png'); Hd, Wd = f.shape[:2]
    j = jersey_for(i)
    if j is None or i not in POSE:
        cv2.imwrite(f'{OUT}/f{i:04d}.png', f); return
    fo = f.astype(np.float32)
    sg = cv2.imread(f'{W}/seg/s{i:04d}.png').astype(np.float32) / 255.0
    skinp = cv2.GaussianBlur(np.max(sg, axis=2), (0, 0), 1.0)
    p = 0.25 * load_sam(i - 1, i) + 0.5 * load_sam(i, i) + 0.25 * load_sam(i + 1, i)
    big = cv2.GaussianBlur(cv2.resize(p, (Wd * 3, Hd * 3)), (0, 0), 2.5)
    G = cv2.resize(smoothstep(0.42, 0.58, big), (Wd, Hd), interpolation=cv2.INTER_AREA)
    G = G * (1 - smoothstep(0.45, 0.75, skinp))
    if (G > 0.5).sum() < 30:
        cv2.imwrite(f'{OUT}/f{i:04d}.png', f); return
    geo = geometry(POSE[i]); L, sw = geo['L'], geo['sw']
    if scene_of(i)[0] in (354,):          # pose não confiável: camisa encaixada na própria roupa, sem braços
        ys, xs = np.where(G > 0.5); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
        geo['quad'] = np.float32([[x0, y0], [x1, y0], [x0, y1], [x1, y1]]); geo['arms'] = []
    shp = (Hd, Wd)

    # ---------- braços: manga curta, pele, e o que sobrar da manga larga vira fundo
    sleeve = np.zeros(shp, np.float32); armskin = np.zeros(shp, np.float32); armzone = np.zeros(shp, np.float32)
    r_up, r_lo = 0.1 * L + 0.06 * sw, 0.08 * L + 0.045 * sw
    sleeve_geo = []
    for S, E, Wr, tS in geo['arms']:
        u = E - S; lu = np.linalg.norm(u)
        if lu < 3: continue
        end = S + u * 0.48
        sl = capsule(shp, tS - u * 0.05, end, r_up * 1.25)
        sleeve = np.maximum(sleeve, sl); sleeve_geo.append((tS, end))
        arm = np.maximum(capsule(shp, S, E, r_up), capsule(shp, E, Wr, r_lo))
        armskin = np.maximum(armskin, arm)
        armzone = np.maximum(armzone, np.maximum(capsule(shp, S + u * 0.3, E, r_up * 1.8), capsule(shp, E, Wr, r_lo * 2.0)))
    torso_poly = np.zeros(shp, np.uint8)
    q = geo['quad']; cv2.fillPoly(torso_poly, [np.int32(q[[0, 1, 3, 2]])], 255)
    torso_poly = cv2.GaussianBlur(torso_poly.astype(np.float32) / 255, (0, 0), 2)
    out_arm = np.clip(armzone - torso_poly, 0, 1)           # zona do braço fora do tronco
    skin_px = G * np.clip(armskin * out_arm * (1 - sleeve) * 1.0, 0, 1)
    bg_px = G * np.clip(out_arm - armskin, 0, 1) * (1 - sleeve)
    torso_px = np.clip(G - skin_px - bg_px, 0, 1)

    # ---------- luz
    Lum = cv2.GaussianBlur(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0, (0, 0), 0.7)
    inside = (G > 0.6).astype(np.float32)
    base = float(np.median(Lum[inside > 0]))
    lowr = np.clip(norm_blur(Lum, inside, 14.0) / max(base, 0.03), 0.55, 1.6) ** 0.55
    detail = np.clip(Lum / np.maximum(norm_blur(Lum, inside, 3.0), 0.02), 0.7, 1.35) ** 0.85
    face = sg[..., 1] > 0.5
    lvl = float(np.clip(np.median(Lum[face]) / 0.52, 0.35, 1.25)) if face.sum() > 80 else float(np.clip(Lum.mean() / 0.45, 0.4, 1.2))
    tint = fo.reshape(-1, 3).mean(0) / max(1.0, fo.mean()); tint = 1 + 0.35 * (np.clip(tint, 0.75, 1.3) - 1)
    shade = (lvl * lowr * detail)[..., None] * tint[None, None]

    J = JER[j]
    # tronco
    M = cv2.getPerspectiveTransform(J['t'], q)
    tex = cv2.warpPerspective(J['img'], M, (Wd, Hd), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    # mangas: punho da camisa vai para o fim da manga, ombro no ombro
    stex = np.zeros_like(tex); sw_ = np.zeros(shp, np.float32)
    for (tS, end), js, jc in zip(sleeve_geo, J['t'][:2], J['c']):
        src = np.float32([js, jc, jc + np.array([-(jc - js)[1], (jc - js)[0]]) * 0.6])
        d = end - tS
        dst = np.float32([tS, end, end + np.array([-d[1], d[0]]) * 0.6])
        A = cv2.getAffineTransform(src, dst)
        stex += cv2.warpAffine(J['img'], A, (Wd, Hd), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        sw_ += 1
    # cada pixel da manga usa a textura da manga mais próxima
    if sleeve_geo:
        cs = []
        for (tS, end), js, jc in zip(sleeve_geo, J['t'][:2], J['c']):
            src = np.float32([js, jc, jc + np.array([-(jc - js)[1], (jc - js)[0]]) * 0.6])
            d = (end - tS) * 1.15; e2 = tS + d; dst = np.float32([tS, e2, e2 + np.array([-d[1], d[0]]) * 0.6])
            cs.append(cv2.warpAffine(J['img'], cv2.getAffineTransform(src, dst), (Wd, Hd), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
        if len(cs) == 2:
            yy, xx = np.mgrid[0:Hd, 0:Wd].astype(np.float32)
            dist = [np.hypot(xx - (g[0][0] + g[1][0]) / 2, yy - (g[0][1] + g[1][1]) / 2) for g in sleeve_geo]
            stex = np.where((dist[0] < dist[1])[..., None], cs[0], cs[1])
        else:
            stex = cs[0]
    # manga só onde havia braço/roupa (não sai no ar)
    sleeve_px = sleeve * np.clip(G + armskin, 0, 1) * (1 - torso_poly * 0.0)
    sleeve_px = np.clip(sleeve_px * np.clip(armzone + torso_poly + G, 0, 1), 0, 1)

    # ---------- pele do braço
    if face.sum() > 80:
        skin = np.median(fo[face], axis=0)
    elif (sg[..., 2] > 0.5).sum() > 50:
        skin = np.median(fo[sg[..., 2] > 0.5], axis=0)
    else:
        skin = np.array([120, 150, 200], np.float32) * lvl
    am = (skin_px > 0.3).astype(np.float32)
    amed = float(np.median(Lum[am > 0])) if am.sum() > 20 else base
    arel = np.clip(Lum / max(amed, 0.03), 0.6, 1.4) ** 0.5
    armcol = cv2.GaussianBlur(skin[None, None] * arel[..., None], (0, 0), 1.2)

    # ---------- fundo onde sobrou manga larga
    holes = ((bg_px > 0.25)).astype(np.uint8) * 255
    out = fo.copy()
    if holes.any():
        filled = cv2.inpaint(f, cv2.dilate(holes, np.ones((3, 3), np.uint8)), 7, cv2.INPAINT_TELEA).astype(np.float32)
        out = out * (1 - bg_px[..., None]) + filled * bg_px[..., None]

    jt = np.clip(tex * shade, 0, 255); js_ = np.clip(stex * shade, 0, 255)
    knee = 205.0
    jt = np.where(jt > knee, knee + (jt - knee) * 0.45, jt); js_ = np.where(js_ > knee, knee + (js_ - knee) * 0.45, js_)
    out = out * (1 - skin_px[..., None]) + armcol * skin_px[..., None]
    out = out * (1 - torso_px[..., None]) + cv2.GaussianBlur(jt, (0, 0), 0.55) * torso_px[..., None]
    out = out * (1 - sleeve_px[..., None]) + cv2.GaussianBlur(js_, (0, 0), 0.55) * sleeve_px[..., None]
    # nunca cobrir mãos/rosto
    hand = smoothstep(0.5, 0.8, skinp) * (1 - G)
    out = out * (1 - hand[..., None]) + fo * hand[..., None]
    cv2.imwrite(f'{OUT}/f{i:04d}.png', np.clip(out, 0, 255).astype(np.uint8))


for i in (only or range(1, 465)):
    process(i)
print('done')
