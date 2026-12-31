"""TERRA 6161: memes do celular (Openclipart) viram cabeça recortada, com a linha da boca marcada pra ela falar.
uso: python3 tools/terra6161_memes.py <pasta com g<id>.png em cinza, já no tamanho do desenho>   (sai em recorte/, fora do git: a trollface tem dono)"""
import sys, json, numpy as np
from PIL import Image
from scipy import ndimage as N
S = sys.argv[1] + '/'; O = 'material/producao/cenario/terra6161/recorte/'
# id do Openclipart, caixa (fração), linha da boca x0,y0,x1,y1
C = {'troll': ('146953', (0, 0, 1, 1), (.12, .655, .85, .44)), 'ok': ('130081', (0, 0, 1, .955), (0, .715, 1, .715)), 'yuno': ('130411', (.215, 0, 1, .775), (.0, .585, 1, .585)), 'claro': ('162547', (0, 0, .74, 1), (0, .70, 1, .70)), 'so': ('166561', (0, 0, 1, .775), (.25, .40, .72, .245)), 'poker': ('178436', (0, 0, 1, .685), (.15, .405, .92, .32)), 'terror': ('220391', (.17, 0, .92, .84), (0, .625, 1, .625))}
M = {}; P = 12
for n, (i, (a, b, c, d), (x0, y0, x1, y1)) in C.items():
    im = Image.open(S + f'g{i}.png'); W, H = im.size; g = np.asarray(im.crop((int(a * W), int(b * H), int(c * W), int(d * H)))).astype(np.float32).copy(); p = 0
    if n == 'claro': al = np.full(g.shape, 255, np.float32)
    else:
        q = g.copy(); q[-3:] = 0; p = P; g = np.pad(g, P, constant_values=255); q = np.pad(q, P, constant_values=255); l, _ = N.label(q > 120); fora = l == l[0, 0]; de = ~fora; de = N.binary_opening(de, iterations=2) | (g < 90) & ~fora; e = N.binary_dilation(de, iterations=7); g[e & fora] = 255; r, _ = N.label(e); e &= r == 1 + np.argmax(N.sum(e, r, range(1, r.max() + 1))); al = N.gaussian_filter(np.where(e, 255, 0).astype(np.float32), .8)
    h, w = g.shape; k = 420 / h; F = lambda X, Y: (((X - a) * W + p) / w, ((Y - b) * H + p) / h); A, B = F(x0 or a, y0), F(x1 if x1 < 1 else c, y1); m = (B[1] - A[1]) / (B[0] - A[0]); M[n] = [round(A[1] - m * A[0], 4), round(A[1] + m * (1 - A[0]), 4)]
    Image.fromarray(np.dstack([g, g, g, al]).clip(0, 255).astype(np.uint8)).resize((int(w * k), 420), Image.LANCZOS).save(O + f'meme_{n}.png', optimize=True)
json.dump(M, open(O + 'memes.json', 'w')); print(M)
