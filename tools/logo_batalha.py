# Logo "TOCA DO ANÃO: The Day of the Legendary Battle" em tela de jogo de luta 16 bits (480x270 ampliado 4x).
# uso: python3 tools/logo_batalha.py material/producao/props/logo_batalha/fundo.png lib/fonts entrega/divulgacao/legendary_battle
# fundo = quadro de videos/346-logo-batalha (o terraço da cidade destruída do EP2, sem personagem). Fontes: Bungee e Press Start 2P (OFL).
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
FUNDO, FT, SAI = sys.argv[1:4]; W, H = 480, 270; BUN, PSP = os.path.join(FT, 'Bungee-Regular.ttf'), os.path.join(FT, 'PressStart2P-Regular.ttf')
BAY = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - .47
bay = np.tile(BAY, (H // 4 + 1, W // 4 + 1))[:H, :W]

cor = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float)
def desloca(m, dx, dy): o = np.zeros_like(m); y0, y1, x0, x1 = max(0, dy), min(H, H + dy), max(0, dx), min(W, W + dx); o[y0:y1, x0:x1] = m[y0 - dy:y1 - dy, x0 - dx:x1 - dx]; return o
def engorda(m, r): o = m.copy(); [np.logical_or(o, desloca(m, x, y), out=o) for x in range(-r, r + 1) for y in range(-r, r + 1) if x * x + y * y <= r * r + 1]; return o
class Tela:
    def __init__(s, base=None): s.c = np.zeros((H, W, 3)) if base is None else base.astype(float); s.a = np.zeros((H, W), bool) if base is None else np.ones((H, W), bool)
    def pinta(s, m, c): c = cor(c) if isinstance(c, str) else c; s.c[m] = c[m] if c.ndim == 3 else c; s.a |= m
    def salva(s, n, k=4): Image.fromarray(np.dstack([s.c.clip(0, 255), s.a * 255]).astype(np.uint8), 'RGBA').resize((W * k, H * k), 0).save(n)
def degrade(cores, y0, y1, passos=14):            # faixas + pontilhado, como na paleta de 16 bits
    P = np.array([cor(c) for c in cores]); u = np.clip((np.arange(H)[:, None] - y0) / (y1 - y0), 0, .999) * np.ones((1, W)); u = np.clip((np.floor(u * passos + bay + .5)) / passos, 0, 1) * (len(P) - 1); i = np.minimum(u.astype(int), len(P) - 2); f = (u - i)[..., None]; return P[i] * (1 - f) + P[i + 1] * f
def letreiro(txt, fonte, x0, x1, topo, base, esp=0):  # texto esticado entre x0 e x1; topo(u) e base(u) = curva de cima e de baixo (u de -1 a 1)
    F = ImageFont.truetype(fonte, 200); L = F.getlength(txt) + esp * len(txt); im = Image.new('L', (int(L) + 40, 620)); d = ImageDraw.Draw(im); x = 20
    for ch in txt: d.text((x, 260), ch, font=F, fill=255); x += F.getlength(ch) + esp
    b = im.getbbox(); cap = ImageDraw.Draw(Image.new('L', (9, 9))).textbbox((0, 260), 'D', font=F); A = np.asarray(im)[:, b[0]:b[2]] / 255; Q = 6; m = np.zeros((H, W)); ys, xs = np.mgrid[0:H * Q, x0 * Q:x1 * Q]; ys = (ys + .5) / Q; xs = (xs + .5) / Q
    u = (xs - x0) / (x1 - x0); t, e = topo(2 * u - 1), base(2 * u - 1); v = cap[1] + (ys - t) / (e - t) * (cap[3] - cap[1]); ok = (v > 0) & (v < 619); R = np.where(ok, A[np.clip(v, 0, 619).astype(int), np.clip(u * A.shape[1], 0, A.shape[1] - 1).astype(int)], 0)
    m[:, x0:x1] = R.reshape(H, Q, x1 - x0, Q).mean((1, 3)); return m > .5
def pixel(t, txt, x, y, c, sombra='#1a0408', k=1, al='e', grad=None, cont=True):   # letra 8x8
    F = ImageFont.truetype(PSP, 8); im = Image.new('1', (len(txt) * 8 + 2, 14)); ImageDraw.Draw(im).text((0, 4), txt, font=F, fill=1); A = np.asarray(im).repeat(k, 0).repeat(k, 1); w = (len(txt) * 8 - 1) * k; x = x - w if al == 'd' else x - w // 2 if al == 'c' else x; m = np.zeros((H, W), bool); h_, w_ = A.shape; y -= 4 * k; m[y:y + h_, x:x + w_] = A[:H - y, :W - x]
    if cont: t.pinta(engorda(m, 1) | desloca(engorda(m, 1), 1, 1), sombra)
    t.pinta(m, c if grad is None else degrade(grad, y + 4 * k, y + 12 * k, 8)); return m

# ── fundo: clareia e esquenta o céu, fecha numa paleta pequena com pontilhado
b = np.asarray(Image.open(FUNDO).convert('RGB')).astype(float) / 255; yy, xx = np.mgrid[0:H, 0:W]; lum = b.max(2, keepdims=True)
b = np.clip(b * 1.75, 0, 1) ** 1.12; ceu = np.clip(1 - (yy / 205), 0, 1)[..., None]; red = ((b[..., 0] - b[..., 2]) > .10)[..., None]; b = b * (1 + .45 * red) * np.array([1.05, .96, .92]); brilho = np.exp(-(((xx - 240) / 190) ** 2 + ((yy - 128) / 62) ** 2))[..., None]; b = b + brilho * np.array([.20, .06, .02]) * (lum < .5); n = 13; b = np.clip(np.floor(np.clip(b, 0, 1) * n + .5 + bay[..., None] * .9) / n, 0, 1); T = Tela(b * 255)

# ── a logo (vai também sozinha, com fundo transparente)
def logo(t):
    cx = 240; M = letreiro('TOCA DO ANAO', BUN, 72, 408, lambda u: 92 + 9 * (1 - u * u), lambda u: 146 - 3 * (1 - u * u), 4)
    lin = (xx - cx) * .17 + 122; TIL = (abs(xx - 358.5) < 13.5) & (abs(yy - 85 - 2.6 * np.sin((xx - 358.5) / 13.5 * 3.0)) < 3.4 - 1.2 * (abs(xx - 358.5) / 13.5) ** 4)   # o til à mão: o da fonte vira um tijolo quando a letra estica
    S = letreiro('LEGENDARY BATTLE', BUN, 100, 380, lambda u: 167 + 0 * u, lambda u: 188 + 2.5 * (1 - u * u), 6)
    # a lâmina atravessa por trás do nome
    u = (xx - cx) / 222; esp = 2.6 * (1 - u * u).clip(0) ** .6; t.pinta((abs(u) < 1) & (abs(yy - lin) <= esp + 1.6), '#12050a'); t.pinta((abs(u) < 1) & (abs(yy - lin) <= esp + .6), '#ff7a1a'); t.pinta((abs(u) < 1) & (abs(yy - lin) <= esp - .6), '#fff8dc')
    for m, r, e in ((TIL, 2, 4), (M, 3, 6), (S, 2, 4)):
        g = engorda(m, r)
        for k in range(e, 0, -1): t.pinta(desloca(g, 0, k), '#12050a')
        t.pinta(engorda(m, r), '#12050a')
    for m, e, y0, y1 in ((TIL, 2, 78, 100), (M, 4, 92, 147)):
        for k in range(e, 0, -1): t.pinta(desloca(engorda(m, 1), 0, k), '#0c4a24' if k > 2 else '#137034')
        t.pinta(engorda(m, 1), '#f4ffd0'); t.pinta(m, degrade(['#f6ff9a', '#b8f53c', '#4fd03a', '#15993c', '#0a5c3a'], y0, y1, 16)); hl = m & ~desloca(m, 0, 1); t.pinta(hl, '#ffffff'); t.pinta(m & ~desloca(m, 0, -1), '#06402c')
    for k in range(2, 0, -1): t.pinta(desloca(S, 0, k), '#7a1408')
    t.pinta(S, degrade(['#fff6b0', '#ffd23a', '#ff8a1c', '#e0340e'], 167, 191, 10)); t.pinta(S & ~desloca(S, 0, 1), '#fffbe0')
    for x, y, r in ((cx + 203, None, 5), (cx - 200, None, 4)):
        y = (x - cx) * .17 + 122; d = np.minimum(abs(xx - x) * 4 + abs(yy - y), abs(xx - x) + abs(yy - y) * 4); t.pinta(d < r * 2.2, '#ffe070'); t.pinta(d < r * 1.3, '#ffffff')
    pixel(t, 'THE DAY OF THE', cx, 155, '#ffffff', al='c')
L = Tela(); logo(L); logo(T)
pixel(T, 'EM BREVE 2027', 240, 221, '#fff', k=2, al='c', grad=['#ffffff', '#ffe27a', '#ffae2a'])

# ── placar: barras de vida
def caixa(x0, y0, x1, y1): return (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
def barra(lado, vida, dano, cheio):               # encostada no meio, ponta de fora cortada na diagonal
    x = xx if lado < 0 else W - 1 - xx; inc = (yy - 17) ; dentro = lambda m: (x >= 24 + inc + m) & (x < 224 - m) & (yy >= 17 + m) & (yy < 33 - m); T.pinta(dentro(-2) | desloca(dentro(-2), 0, 2), '#12050a'); T.pinta(dentro(0), '#f4f0e0'); T.pinta(dentro(1), '#a8a090'); T.pinta(dentro(2), '#3a0a10')
    u = (x - 26) / 196; q = 1 - u; T.pinta(dentro(2) & (q < dano), '#e8f0ff'); T.pinta(dentro(2) & (q < dano) & (q >= vida), degrade(['#ffd0a0', '#e85a20', '#a02010'], 18, 32, 6)); T.pinta(dentro(2) & (q < vida), degrade(cheio, 18, 32, 8))
barra(-1, .80, .93, ['#f0ffb0', '#8cf03c', '#2fb838', '#0e6a34']); barra(1, .74, .88, ['#ffd8b0', '#ff6a3a', '#dc2018', '#7a0c14'])
d = abs(xx - 239.5) + abs(yy - 26)                                            # VS no losango
for r, c in ((25, '#12050a'), (23.5, '#f4f0e0'), (22, '#12050a'), (21, '#a01414')): T.pinta(d <= r, c)
T.pinta((d <= 21), degrade(['#ffcf3a', '#ff7a1c', '#b01a14'], 8, 46, 9)); pixel(T, 'VS', 240, 19, '#ffffff', k=2, al='c')
pixel(T, 'IGOR', 30, 39, '', k=2, grad=['#ffffff', '#d8ff8a', '#5fd83a']); pixel(T, 'PHANTOM', 450, 39, '', k=2, al='d', grad=['#ffffff', '#ffc08a', '#ff4a2a'])
pixel(T, '1P 006161', 26, 5, '#ffe27a'); pixel(T, '002027 2P', 454, 5, '#ffe27a', al='d'); pixel(T, '27', 240, 53, '', k=2, al='c', grad=['#ffffff', '#ffe27a', '#ff9a2a'])
T.salva(os.path.join(SAI, 'toca_do_anao_legendary_battle.png')); L.salva(os.path.join(SAI, 'toca_do_anao_logo_transparente.png'))
