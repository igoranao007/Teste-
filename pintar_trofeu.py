import cv2, numpy as np, sys
src = cv2.imread(sys.argv[1])
h, w = src.shape[:2]
S = 3
img = cv2.resize(src, (w*S, h*S), interpolation=cv2.INTER_CUBIC)

# --- recorte do fundo branco (flood fill a partir das bordas) ---
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
bg = ((gray > 228) & (hsv[...,1] < 30)).astype(np.uint8)
ff = bg.copy()
mask = np.zeros((ff.shape[0]+2, ff.shape[1]+2), np.uint8)
H, W = ff.shape
for x in range(0, W, 5):
    for y in (0, H-1):
        if ff[y, x] == 1: cv2.floodFill(ff, mask, (x, y), 2)
for y in range(0, H, 5):
    for x in (0, W-1):
        if ff[y, x] == 1: cv2.floodFill(ff, mask, (x, y), 2)
n, cc, st, _ = cv2.connectedComponentsWithStats((ff == 1).astype(np.uint8))
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] > 1500: ff[cc == i] = 2
alpha = (ff != 2).astype(np.uint8) * 255
alpha = cv2.morphologyEx(alpha, cv2.MORPH_OPEN, np.ones((5,5), np.uint8))
alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, np.ones((9,9), np.uint8))
# borda "pintada": irregular, como pincel
noise = cv2.GaussianBlur(np.random.rand(H, W).astype(np.float32), (0,0), 4)
noise = (noise - noise.min()) / (noise.max() - noise.min())
ab = cv2.GaussianBlur(alpha.astype(np.float32)/255, (0,0), 3)
alpha = ((ab + (noise-0.5)*0.35) > 0.5).astype(np.uint8) * 255

# --- pinceladas: suaviza mantendo bordas ---
p = img.copy()
for _ in range(4):
    p = cv2.bilateralFilter(p, 9, 60, 9)
p = cv2.pyrMeanShiftFiltering(p, 10, 28)
# leve "arrasto" de pincel vertical (o 2º tem pinceladas verticais)
k = np.zeros((9, 9), np.float32); k[:, 4] = 1; k /= k.sum()
p = cv2.addWeighted(cv2.filter2D(p, -1, k), 0.5, p, 0.5, 0)

# --- paleta reduzida (posterização tipo tinta) ---
fg = alpha > 0
Z = p[fg].reshape(-1, 3).astype(np.float32)
K = int(sys.argv[3]) if len(sys.argv) > 3 else 14
crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5)
_, lab, cen = cv2.kmeans(Z, K, None, crit, 3, cv2.KMEANS_PP_CENTERS)
q = p.copy(); q[fg] = cen[lab.flatten()].astype(np.uint8)
# limpa "manchas" pequenas -> blocos de cor como no original
q = cv2.medianBlur(q, 5)
q = cv2.medianBlur(q, 5)

# --- tom: mais saturado e quente, como a ilustração ---
hs = cv2.cvtColor(q, cv2.COLOR_BGR2HSV).astype(np.float32)
gold = hs[...,1] > 70
hs[...,1] = np.where(gold, np.clip(hs[...,1]*1.45, 0, 255), hs[...,1]*0.55)
hs[...,2] = np.clip((hs[...,2]-128)*1.08+128, 0, 255)
q = cv2.cvtColor(hs.astype(np.uint8), cv2.COLOR_HSV2BGR)
warm = np.full_like(q, (40, 120, 190))  # BGR quente
cool = np.full_like(q, (150, 135, 120))
q = np.where(gold[...,None], cv2.addWeighted(q, 0.9, warm, 0.1, 0), cv2.addWeighted(q, 0.9, cool, 0.1, 0))

alpha = cv2.erode(alpha, np.ones((7,7), np.uint8))
ys, xs = np.where(alpha > 0)
y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
pad = 20
rgba = np.zeros((y1-y0+2*pad, x1-x0+2*pad, 4), np.uint8)
rgba[pad:-pad, pad:-pad, :3] = q[y0:y1, x0:x1]
rgba[pad:-pad, pad:-pad, 3] = alpha[y0:y1, x0:x1]
cv2.imwrite(sys.argv[2], rgba)
