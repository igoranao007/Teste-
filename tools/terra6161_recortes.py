"""TERRA 6161: recorta foto e retrato, estica, incha olho e separa a boca. Bonecos de papel em partes, montados em lib/terra6161.js.
foto/ = só foto em domínio público (vai pro git) · recorte/ = pedaço do elenco (fora do git)   uso: python3 tools/terra6161_recortes.py <pasta rf> <pasta ti>"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as N
RF, TI = sys.argv[1], sys.argv[2]; O = 'material/producao/cenario/terra6161/'
L = lambda f: np.asarray(Image.open(f).convert('RGB')).astype(np.float32)
def comp(m, k=1, tapa=True):
    l, n = N.label(m); 
    if n == 0: return m
    a = N.sum(m, l, range(1, n + 1)); m = np.isin(l, 1 + np.argsort(-a)[:k]); return N.binary_fill_holes(m) if tapa else m
def rgba(im, m, borda=1):
    m = N.binary_erosion(m, iterations=borda) if borda else m; a = N.gaussian_filter(m.astype(np.float32), .7); r = np.dstack([im, a * 255]).clip(0, 255).astype(np.uint8); return Image.fromarray(r)
def corta(i, f=0): b = i.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox(); return i.crop((b[0] - f, b[1] - f, b[2] + f, b[3] + f))
def liso(im, thr=13, peso=(.45, 1.6), k=1, borda=1, faixa=14):      # fundo de estúdio: ajusta um plano curvo de cor pelas bordas e tira
    h, w, _ = im.shape; Y, X = np.mgrid[0:h, 0:w]; x, y = X / w - .5, Y / h - .5; A = np.stack([np.ones_like(x), x, y, x * x, y * y, x * y], -1)
    bd = np.zeros((h, w), bool); bd[:faixa] = bd[:, :faixa] = bd[:, -faixa:] = True; F = np.stack([A[bd] @ np.linalg.lstsq(A[bd], im[..., c][bd], rcond=None)[0] * 0 + 0 for c in range(3)], 0) if False else None
    M = np.dstack([A @ np.linalg.lstsq(A[bd], im[..., c][bd], rcond=None)[0] for c in range(3)]); d = im - M; l = d.mean(2); cr = np.sqrt(((d - l[..., None]) ** 2).sum(2)); s = np.abs(l) * peso[0] + cr * peso[1]
    return rgba(im, comp(N.binary_opening(N.gaussian_filter(s, 1.2) > thr, iterations=2), k), borda)
def magenta(f, q):          # retrato em fundo magenta; q = quadro (n, col) da folha
    im = L(f); m = ~((im[..., 0] > 200) & (im[..., 1] < 70) & (im[..., 2] > 200)); m = comp(m, 1, False); return corta(rgba(im, m, 0))
def bolha(i, cx, cy, r, f):  # incha (f>0) ou murcha em volta de (cx,cy), em fração da imagem
    a = np.asarray(i).astype(np.float32); h, w = a.shape[:2]; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); R = r * w; dx, dy = X - cx * w, Y - cy * h; d = np.sqrt(dx * dx + dy * dy) / R; k = np.where(d < 1, 1 - f * (1 - d * d) ** 1.5, 1)
    return Image.fromarray(np.dstack([N.map_coordinates(a[..., c], [cy * h + dy * k, cx * w + dx * k], order=1, mode='constant') for c in range(4)]).clip(0, 255).astype(np.uint8))
def onda(i, amp, ciclos, fase=0):   # entorta na horizontal
    a = np.asarray(i); h = a.shape[0]; p = int(abs(amp)) + 2; a = np.pad(a, ((0, 0), (p, p), (0, 0))); return corta(Image.fromarray(np.stack([np.roll(a[y], int(amp * np.sin(fase + 2 * np.pi * ciclos * y / h)), 0) for y in range(h)])))
def tinta(i, m, g=(0, 0, 0), sat=1): a = np.asarray(i).astype(np.float32); l = a[..., :3].mean(2, keepdims=True); a[..., :3] = (l + (a[..., :3] - l) * sat) * np.array(m) + np.array(g); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def papel(i, e=2, cor=(238, 236, 228)):   # beirada branca de tesoura, torta
    i = corta(i, e + 3) if False else Image.fromarray(np.pad(np.asarray(i), ((e + 3,) * 2, (e + 3,) * 2, (0, 0)))); a = np.asarray(i.getchannel('A')) > 100; b = N.binary_dilation(a, iterations=e); f = Image.fromarray(np.dstack([np.full(a.shape, c, np.uint8) for c in cor] + [(b * 255).astype(np.uint8)])); f.alpha_composite(i); return f
def parte(i, y0, y1): w, h = i.size; m = Image.new('RGBA', i.size); m.paste(i.crop((0, int(y0 * h), w, int(y1 * h))), (0, int(y0 * h))); return m
def esc(i, w, h=None): return i.resize((w, h or round(i.size[1] * w / i.size[0])), Image.LANCZOS)
def salva(i, n): i.save(O + n + '.png', optimize=True); print(n, i.size)
def folha(n, k): return f'{TI}/v_{n}/m_{k}.png'


G = f'{RF}/gr/'; PH = f'{RF}/ph/'; TX = O + 'tex/'
def pega(id, cx, cy, w, h, giro=0, luz=1.25, duro=.80):    # recorte oval de um retrato antigo (Met, domínio público): olho, nariz, boca
    im = Image.open(f'{G}r_{id}.jpg'); W, H = im.size; b = (int((cx - w / 2) * W), int((cy - h / 2) * W * 1 + (cy * (H - W))), int((cx + w / 2) * W), int((cy + h / 2) * W + cy * (H - W))); q = im.crop(b).convert('RGBA'); a = np.asarray(q).astype(np.float32).copy()
    Y, X = np.mgrid[0:a.shape[0], 0:a.shape[1]]; d = ((X / a.shape[1] - .5) * 2) ** 4 + ((Y / a.shape[0] - .5) * 2) ** 4; a[..., 3] = np.clip((1 - d) / (1 - duro), 0, 1) * 255; m = np.percentile(a[..., :3].mean(2), 92); a[..., :3] = np.clip(a[..., :3] * min(3, 205 / max(m, 40)) * luz / 1.1, 0, 255)
    if id == '437843': a[..., :3] = np.clip((a[..., :3] * .62 + a[..., :3].mean(2, keepdims=True) * .38) * np.array([1.04, .97, .92]), 0, 255)
    return Image.fromarray(a.astype(np.uint8)).rotate(giro, Image.BICUBIC, True)
def cola(b, q, x, y, w, h=None): q = esc(q, int(w), int(h) if h else None); b.alpha_composite(q, (int(x - q.width / 2), int(y - q.height / 2))); return b
NET = f'{TI}/../t6/net/'
def boca_net(i, w): q = Image.open(f'{NET}oc/G{i}.png').convert('RGBA'); return q.resize((w, round(q.height * w / q.width)), Image.LANCZOS)      # boca pronta do Openclipart
def dentes(w, h, n=8, torto=3, cor=(236, 228, 198), sem=0):       # sorriso de recorte
    i = Image.new('RGBA', (w * 2, h * 2)); d = ImageDraw.Draw(i); d.ellipse((0, 0, w * 2 - 1, h * 2 - 1), fill=(150, 52, 58, 255)); d.ellipse((8, h * .22, w * 2 - 9, h * 1.78), fill=(28, 4, 8, 255)); m = Image.new('L', i.size); ImageDraw.Draw(m).ellipse((8, h * .22, w * 2 - 9, h * 1.78), fill=255); t = Image.new('RGBA', i.size); D = ImageDraw.Draw(t); R = np.random.RandomState(n * 7 + w); L_ = w * 2 / n
    for k in range(n):
        if sem and k == sem: continue
        c = tuple(int(v * R.uniform(.82, 1.05)) for v in cor); D.rounded_rectangle((k * L_ + 1, h * .1, (k + 1) * L_ - 2, h * (.98 + R.uniform(-torto, torto) * .05)), 5, fill=(*[min(255, v) for v in c], 255)); D.rounded_rectangle((k * L_ + L_ * .3, h * (1.12 + R.uniform(-torto, torto) * .04), (k + 1.3) * L_ - 3, h * 1.95), 5, fill=(*[min(255, int(v * .9)) for v in c], 255))
    i.paste(t, (0, 0), Image.fromarray(np.minimum(np.asarray(m), np.asarray(t.getchannel('A'))))); return i.resize((w, h), Image.LANCZOS)
def separa(cab, y, n):       # corta a cabeça na boca: metade de cima e queixo (cada um vira um PNG do mesmo tamanho)
    a = np.asarray(cab).copy(); c, q = a.copy(), a.copy(); c[int(y * a.shape[0]):, :, 3] = 0; q[:int(y * a.shape[0]), :, 3] = 0; salva(Image.fromarray(c), n + '_cabeca'); salva(Image.fromarray(q), n + '_queixo')
def corpo(k, corte, larg, alt, ombro=1.0):    # corpo do nosso modelo sem a cabeça, esticado
    im = magenta(folha('el1', k), 0); w, h = im.size; b = corta(im.crop((0, int(h * corte), w, h))); b = esc(b, larg, alt); a = np.asarray(b); H, W = a.shape[:2]; o = np.zeros((H, int(W * 1.3), 4), np.uint8)
    for y in range(H): f = 1 + (ombro - 1) * max(0, 1 - abs(y / H - .16) / .30); w2 = int(W * f); r = np.asarray(Image.fromarray(a[y:y + 1]).resize((w2, 1), Image.BILINEAR))[0]; x = (o.shape[1] - w2) // 2; o[y, max(0, x):max(0, x) + min(w2, o.shape[1])] = r[:o.shape[1]]
    return corta(Image.fromarray(o))
def cabeca(k, caixa): im = np.asarray(Image.open(folha('el1', k)).convert('RGB').resize((960, 540), Image.NEAREST)).astype(np.float32); m = ~((im[..., 0] > 200) & (im[..., 1] < 70) & (im[..., 2] > 200)); return rgba(im, m, 0).crop(caixa)

def pele(w, h, tom=(1, .97, .94)):      # perna/braço: pele de foto num tubo que afina
    im = np.asarray(Image.open(G + 'm1.jpg').convert('RGB').crop((40, 760, 240, 960)).resize((200, 200))).astype(np.float32); det = im - np.dstack([N.gaussian_filter(im[..., c], 9) for c in range(3)]); md = im.reshape(-1, 3).mean(0); a = np.tile(np.vstack([det, det[::-1]]), (h // 400 + 1, w // 200 + 1, 1))[:h, :w] * 1.6 + md * np.array([.94, .95, .98]); o = np.zeros((h, w, 4), np.float32)
    for y in range(h): t = y / h; r = w / 2 * (.62 + .30 * np.sin(np.pi * min(1, t * 2.1)) * (t < .48) + .26 * np.exp(-((t - .60) / .11) ** 2) - .24 * t); c = w / 2 + 5 * np.sin(t * 5); x = np.arange(w); u = (x - c) / r; s = np.clip(1 - u * u, 0, 1) ** .5; o[y, :, :3] = a[y] * np.array(tom) * (.42 + .66 * s[:, None]); o[y, :, 3] = (np.abs(u) < 1) * 255
    return Image.fromarray(o.clip(0, 255).astype(np.uint8))
def pol(sz, P, k=4): m = Image.new('L', (sz[0], sz[1])); ImageDraw.Draw(m).polygon(P, fill=255); return N.gaussian_filter(np.asarray(m).astype(np.float32), k) > 127
def maos():
    im = L(G + 'm1.jpg'); r, g, b = im[..., 0], im[..., 1], im[..., 2]; m = pol((1800, 1200), [(-30, 1230), (-30, 640), (60, 585), (180, 478), (245, 458), (330, 492), (425, 505), (447, 538), (434, 578), (392, 612), (330, 626), (285, 640), (268, 690), (285, 800), (330, 930), (420, 1080), (470, 1230)]) & N.binary_closing(N.gaussian_filter(((r > g * 1.10) & (r > 60)).astype(np.float32), 2) > .5, iterations=14)
    i = corta(rgba(im, comp(m), 2)); i = Image.fromarray(np.pad(np.asarray(i), ((0, 0), (0, 0), (0, 0)))); i = corta(i.rotate(24, Image.BICUBIC, True)); salva(esc(i, 330), 'foto/mao_polegar')
    q = Image.open(G + 'm3.jpg').convert('RGB'); q.thumbnail((900, 600)); im = np.asarray(q).astype(np.float32); M = pol(q.size, [(148, 85), (165, 70), (205, 100), (233, 145), (258, 222), (340, 198), (400, 148), (470, 90), (570, 24), (600, 18), (612, 34), (650, 17), (668, 38), (662, 64), (678, 72), (682, 95), (640, 150), (590, 212), (556, 250), (610, 215), (655, 176), (684, 173), (690, 200), (640, 260), (556, 322), (535, 365), (480, 425), (402, 492), (378, 610), (148, 610), (200, 500), (240, 402), (240, 385), (220, 320), (190, 270), (185, 200), (165, 130)], 2)
    Y, X = np.mgrid[0:im.shape[0], 0:im.shape[1]]; B = ((X - 480) ** 2 + (Y - 312) ** 2 < 84 ** 2) | pol(q.size, [(448, 190), (520, 95), (545, 100), (492, 250), (455, 255)], 2) | pol(q.size, [(500, 168), (560, 160), (625, 235), (600, 280), (548, 268), (495, 215)], 2) | (im[..., 2] > im[..., 0] - 4); B &= M; F = M & ~B; o = im.copy(); s = N.binary_erosion(F, iterations=2)
    for k in (60, 25, 10, 4): w = N.gaussian_filter(s.astype(np.float32), k); v = np.dstack([N.gaussian_filter(im[..., c] * s, k) / np.maximum(w, 1e-4) for c in range(3)]); u = (w > .02)[..., None] & B[..., None]; o = np.where(u, v, o)
    R = np.random.RandomState(3); o += B[..., None] * N.gaussian_filter(R.normal(0, 14, M.shape), .8)[..., None]; i = corta(rgba(np.clip(o * 1.25, 0, 255), M, 1)); salva(esc(i, 420), 'foto/mao_aberta')

# ── A MENINA: boneca de madeira do Met 11.60.323 (domínio público) inteira; pescoço da 11.60.322; tudo da foto, só esticado
def menina():
    im = Image.open(G + 'met_17769.jpg').convert('RGB'); im = im.resize((940, round(im.height * 940 / im.width)), Image.LANCZOS); k = 2.; a = np.asarray(im).astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]; l = a.mean(2); Y, X = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    m = (N.gaussian_filter(r - b, 1.5) > 9) | ((N.gaussian_filter(l, 1.5) < 92) & (Y < 320)); m[1850:] = 0; m = comp(N.binary_closing(N.binary_opening(m, iterations=2), iterations=5), 1); q = lambda P, e=3: pol(im.size, [(x * k, y * k) for x, y in P], e)
    cab = q([(121, 70), (124, 44), (138, 24), (160, 12), (190, 8), (218, 13), (238, 26), (251, 46), (258, 80), (256, 108), (250, 128), (236, 148), (216, 164), (190, 172), (164, 168), (142, 156), (128, 140), (122, 110)], 2)
    bl = q([(38, 372), (96, 390), (108, 430), (100, 520), (96, 562), (78, 592), (50, 590), (46, 545), (44, 480), (46, 425)]); br_ = q([(312, 384), (364, 380), (360, 424), (345, 480), (330, 532), (310, 580), (282, 574), (270, 530), (283, 470), (292, 418), (305, 400)]); salva(esc(corta(rgba(a, m & bl, 2)), 120, 560), 'foto/menina_braco')
    pe = corta(rgba(a, m & q([(146, 858), (196, 858), (196, 925), (146, 925)]), 1)); jo = corta(rgba(a, m & q([(318, 384), (362, 384), (362, 420), (318, 420)]), 1)); co = corta(rgba(a, m & q([(50, 432), (106, 432), (100, 515), (52, 515)]), 1)); L_ = Image.new('RGBA', (120, 760)); L_.alpha_composite(esc(co, 74, 330), (22, 0)); L_.alpha_composite(esc(co, 62, 330), (28, 350)); L_.alpha_composite(esc(jo, 78, 66), (21, 312)); L_.alpha_composite(esc(pe, 96, 110), (12, 648)); salva(L_, 'foto/menina_perna')
    # vestido: a saia vira uma peça só (o pano do meio da foto cobre o lugar dos braços), com sombra de dobra
    saia = q([(112, 392), (92, 470), (74, 570), (58, 700), (57, 746), (120, 752), (240, 762), (330, 742), (418, 704), (372, 590), (330, 480), (292, 392)], 2); livre = N.binary_erosion(m & ~bl & ~br_ & ~cab, iterations=3); lim = q([(118, 400), (284, 400), (284, 740), (118, 740)], 0); o = a.copy(); falta = saia & ~livre; px = np.abs(((X - 250) % 560) - 280) + 256; py = np.clip(Y, 830, 1430); py = 830 + np.abs(((Y - 830) % 1180) - 590); o[falta] = a[py, px][falta]; w_ = N.gaussian_filter(falta.astype(np.float32), 5)[..., None]; o2 = a[py, px]; o = np.where(saia[..., None], o * (1 - w_) + o2 * w_, o)
    esq = 224 - (Y - 784) * .155; dir_ = 584 + np.clip(Y - 784, 0, 640) * .40; u = np.clip((X - esq) / np.maximum(dir_ - esq, 1), 0, 1); som = .70 + .36 * np.sin(np.pi * np.clip(u, .02, .98)) ** .55 + .05 * np.sin(u * 23 + Y / 260) + .03 * np.sin(u * 47 - Y / 190); o = np.where(saia[..., None], o * som[..., None], o)
    c = ((livre & ((Y < 790) | (Y > 1486))) | saia) & ~cab & ~((bl | br_) & ~saia); c[1780:] = 0; c &= ~((Y > 1500) & (l < 128)); c = comp(N.binary_opening(N.binary_closing(c, iterations=4), iterations=4), 1); z = corta(rgba(o, c, 1)); z = esc(z, 560); salva(z, 'foto/menina_corpo')
    h = np.asarray(z); H, W = h.shape[:2]; R = np.random.RandomState(4); mc = sum(N.gaussian_filter(R.normal(0, 1, (H, W)), s_) * s_ * f for s_, f in ((40, 1), (14, .7), (5, .5))); mc /= mc.std(); y = np.linspace(0, 1, H)[:, None]; mc = np.clip(mc * .5 + (y - .42) * 2.6, 0, 1) * .80; e = np.zeros((H, W), np.float32)
    for _ in range(11):      # escorrido da boca: fino, torto, gota na ponta
        x0, y0 = R.randint(180, 350), R.randint(20, 90); n = R.randint(120, 520); x = float(x0); w0 = R.uniform(2.5, 6)
        for q in range(n): x += R.normal(0, .35); w1 = w0 * (1 - .55 * q / n) + (4.5 * np.exp(-((q - n + 7) / 6.) ** 2)); e[min(H - 1, y0 + q), max(0, int(x - w1)):int(x + w1) + 1] = .9 * (.55 + .45 * q / n)
    mc = np.maximum(mc, N.gaussian_filter(e, 1.5)) * (h[..., 3] / 255.); salva(Image.fromarray(np.dstack([np.full((H, W), 30), np.full((H, W), 8), np.full((H, W), 6), mc * 255]).astype(np.uint8)), 'foto/menina_sujo')
    i2 = Image.open(G + 'met_17768.jpg').convert('RGB'); k2 = i2.width / 470; n = i2.crop((int(212 * k2), int(150 * k2), int(266 * k2), int(186 * k2))).resize((92, 70), Image.LANCZOS); ne = np.vstack([np.asarray(n) if j % 2 == 0 else np.asarray(n)[::-1] for j in range(6)]).astype(np.float32); x = (np.arange(92) - 45.5) / 46; ne *= (.40 + .66 * np.sqrt(np.clip(1 - x * x, 0, 1)))[None, :, None]; yy = np.arange(ne.shape[0]); ne *= (1 - .45 * np.exp(-((yy % 52 - 26) / 3.) ** 2))[:, None, None]; salva(Image.fromarray(np.dstack([ne, np.full(ne.shape[:2], 255)]).clip(0, 255).astype(np.uint8)), 'foto/menina_pescoco')
    # cabeça: a mesma foto duas vezes: rosto liso de boneca nova (rachadura tapada, olho e boca repintados por cima do lugar deles) e a rachada de verdade
    H_ = esc(corta(rgba(a, m & cab, 1)), 400); salva(H_, 'foto/menina_racha'); f = np.asarray(H_).astype(np.float32); al = f[..., 3:] / 255; rgb = f[..., :3]; med = np.dstack([N.median_filter(rgb[..., c], 23) for c in range(3)]); med = np.dstack([N.gaussian_filter(med[..., c], 5) for c in range(3)]); hh, ww = f.shape[:2]; YY, XX = np.mgrid[0:hh, 0:ww]; lm = N.gaussian_filter(rgb.mean(2), 4); cara = N.gaussian_filter((((XX - ww * .50) / (ww * .43)) ** 2 + ((YY - hh * .70) / (hh * .36)) ** 2 < 1).astype(np.float32) * (lm > 118), 5)[..., None]; pl = np.array([244, 226, 202.]); dd = np.sqrt(((XX - ww * .5) / (ww * .5)) ** 2 + ((YY - hh * .66) / (hh * .5)) ** 2); base = pl * np.clip(1.06 - .30 * dd ** 2.4, 0, 1.1)[..., None]
    for cx in (.20, .80): bo = np.exp(-(((XX - ww * cx) / (ww * .12)) ** 2 + ((YY - hh * .775) / (hh * .085)) ** 2))[..., None]; base = base * (1 - bo * .62) + np.array([226, 92, 84.]) * bo * .62
    out = rgb * (1 - cara) + (base * .78 + med * .22) * cara; salva(Image.fromarray(np.dstack([out, f[..., 3]]).clip(0, 255).astype(np.uint8)), 'foto/menina_lisa')
    salva(esc(susto((226, 196, 176), (70, 120, 190), semente=31, vermelho=.25, abre=.92), 200), 'foto/menina_olho'); q = susto((150, 120, 104), (150, 12, 8), semente=33, vermelho=2.2, abre=1.12, pup=1.5, cil=.5); salva(esc(q, 260), 'foto/menina_olho2')
# ── O ZELADOR: máscara de gás antiga, capa de chuva amarela, galocha
def zelador():
    q = Image.open(PH + 'old_gas_mask.png').convert('RGBA'); b = np.asarray(q.getchannel('A')) > 90; ys = np.where(b.any(1))[0]; q = corta(q.crop((0, int(ys[0]), q.width, int(ys[0] + (ys[-1] - ys[0]) * .315)))); q = tinta(esc(q, 220, 262), (1.9, 1.9, 1.75), (10, 10, 8)); q = bolha(bolha(q, .27, .42, .30, .42), .74, .42, .30, .42)
    lz = Image.new('RGBA', q.size); d = ImageDraw.Draw(lz)
    for x, rr in ((.505, 24), (.80, 20)): X, Y0 = q.width * x, q.height * .395; d.ellipse((X - rr, Y0 - rr, X + rr, Y0 + rr), fill=(255, 214, 92, 235)); d.ellipse((X - 7, Y0 - 7, X + 7, Y0 + 7), fill=(20, 12, 4, 255)); d.arc((X - rr + 5, Y0 - rr + 5, X + rr - 5, Y0 + rr - 5), 190, 270, fill=(255, 255, 230, 255), width=4)
    q.alpha_composite(lz); salva(q, 'foto/zelador_cabeca')
    def pano(sz, P, base, lados=130.): t = Image.open(TX + 'leafy_grass.jpg').convert('L').resize((160, 160)); f = np.tile(np.asarray(t), (sz[1] // 160 + 1, sz[0] // 160 + 1))[:sz[1], :sz[0]] / 255.; m = Image.new('L', sz); ImageDraw.Draw(m).polygon(P, fill=255); Y, X = np.mgrid[0:sz[1], 0:sz[0]]; s_ = (.50 + .52 * np.cos((X - sz[0] * .44) / lados)) * (1 + .10 * np.sin(X / 17. + Y / 60.) + .07 * np.sin(X / 7. - Y / 90.)) * (.88 + .22 * f); return Image.fromarray(np.dstack([s_ * c for c in base] + [np.asarray(m)]).clip(0, 255).astype(np.uint8))
    cv = Image.new('RGBA', (420, 560)); d = ImageDraw.Draw(cv)
    for x in (142, 238): d.rounded_rectangle((x, 380, x + 50, 480), 6, fill=(38, 40, 46, 255))
    bt = Image.open(PH + 'rubber_boots.png').convert('RGBA'); a = np.asarray(bt.getchannel('A')) > 90; l, n = N.label(a); s = N.sum(a, l, range(1, n + 1)); z = esc(corta(Image.fromarray(np.where((l == int(np.argmax(s)) + 1)[..., None], np.asarray(bt), 0).astype(np.uint8))), 98, 150)
    for x, f in ((116, 1), (222, 0)): cv.alpha_composite(z.transpose(Image.FLIP_LEFT_RIGHT) if f else z, (x, 408))
    cv.alpha_composite(pano(cv.size, [(150, 14), (270, 14), (318, 60), (326, 180), (356, 420), (300, 436), (210, 440), (120, 436), (64, 420), (94, 180), (102, 60)], (246, 190, 22))); d = ImageDraw.Draw(cv); d.line((214, 40, 218, 438), fill=(120, 84, 6, 255), width=5); [d.ellipse((228, y, 242, y + 14), fill=(60, 44, 10, 255)) for y in (90, 160, 230, 300, 370)]; d.polygon([(150, 14), (270, 14), (256, 60), (212, 74), (164, 60)], fill=(176, 126, 8, 255)); [d.rounded_rectangle((x, 300, x + 64, 360), 6, outline=(120, 84, 6, 255), width=5) for x in (112, 250)]; salva(cv, 'foto/zelador_corpo')
    cv = Image.new('RGBA', (110, 270)); cv.alpha_composite(pano(cv.size, [(30, 4), (88, 10), (92, 200), (26, 200)], (226, 172, 18), 60.)); d = ImageDraw.Draw(cv); d.rounded_rectangle((30, 194, 88, 262), 22, fill=(30, 32, 34, 255)); d.rounded_rectangle((16, 200, 40, 240), 10, fill=(30, 32, 34, 255)); salva(cv, 'foto/zelador_braco')

# ── ELENCO: retrato do nosso modelo cortado em peças; olho/nariz/boca de pintura antiga no tom da pele de cada um
EL = f'{TI}/../t6/el_'
def tom(q, pele_, f=.75): a = np.asarray(q).astype(np.float32).copy(); w = a[..., 3] > 128; mu = np.percentile(a[w][:, :3], 70, axis=0); a[..., :3] = np.clip(a[..., :3] * (1 - f + f * np.array(pele_) / np.maximum(mu, 20)), 0, 255); return Image.fromarray(a.astype(np.uint8))
def peca(q, e=2): return papel(q, e, (232, 228, 214))
OLHO = dict(a=('437843', .385, .348, .075, .040), b=('437843', .50, .345, .085, .046), c=('435581', .27, .41, .105, .055), d=('435581', .475, .41, .115, .062), e=('436630', .43, .285, .070, .038), f=('436630', .515, .288, .070, .038), g=('436749', .42, .388, .10, .05), h=('436749', .54, .390, .10, .05), i=('437954', .455, .305, .046, .026), j=('437954', .515, .305, .046, .026), k=('437387', .46, .355, .062, .036), l=('437387', .545, .348, .062, .036))
NARIZ = dict(a=('437843', .43, .405, .075, .062), c=('435581', .325, .515, .085, .09), e=('436630', .455, .335, .05, .045), g=('436749', .465, .465, .075, .07)); BOCA = dict(a=('437843', .45, .462, .10, .035), c=('435581', .36, .592, .16, .055), i=('437954', .485, .36, .05, .024), g=('436749', .48, .525, .10, .042), k=('437387', .52, .432, .062, .03))
_IR = _PL = None
def susto(t, cor=(120, 70, 30), px=0., py=0., semente=1, abre=1., pup=1., cil=1., vermelho=1.):   # olho arregalado: íris de foto macro (pixnio CC0) pequena no meio do branco, pálpebra com a pele da máscara de plástico (pixnio CC0)
    global _IR, _PL
    if _IR is None: q = Image.open(G + 'iris.jpg').convert('RGB'); w = q.width; _IR = q.crop((int(w * .08), int(w * .085), int(w * .92), int(w * .925))).resize((400, 400), Image.LANCZOS); q = Image.open(G + 'olho_masc.jpg').convert('RGB').resize((1800, 1200)); _PL = q.crop((1140, 660, 1500, 860)).resize((760, 640), Image.LANCZOS)
    W, H = 760, 640; R = np.random.RandomState(semente); Y, X = np.mgrid[0:H, 0:W].astype(np.float32); u = (X - 380) / 268; v = (Y - 330)
    cima = 172 * abre * np.clip(1 - np.abs(u) ** 2.5, 0, 1) ** .72; baixo = 138 * abre * np.clip(1 - np.abs(u - .04) ** 2.3, 0, 1) ** .80; d = np.where(v < 0, cima + v, baixo - v); d = np.where(np.abs(u) < 1, d, -60 * (np.abs(u) - 1) * 4 - np.abs(v) * .5); dentro = d > 0
    pl = np.asarray(_PL).astype(np.float32); pl = pl / pl.reshape(-1, 3).mean(0); g = N.gaussian_filter(R.normal(0, 1, (H, W)), 2.2); pele = np.array(t) * (pl * .55 + .45) * (1 + g[..., None] * .10); fo = -d
    for a_, b_, k_ in ((44, 7, .34), (72, 9, .22), (100, 12, .13)): on = fo + 9 * np.sin(u * 5 + a_); pele *= (1 - k_ * np.exp(-((on - a_) / b_) ** 2) * (v < 30))[..., None]; pele *= (1 + k_ * .5 * np.exp(-((on - a_ - b_ * 1.5) / b_) ** 2) * (v < 30))[..., None]
    for a_, b_, k_ in ((40, 8, .30), (66, 13, .24)): pele *= (1 - k_ * np.exp(-((fo - a_) / b_) ** 2) * (v > 0) )[..., None]
    pele *= (1 - .42 * np.exp(-np.clip(fo, 0, 999) / 16))[..., None] * np.array([1.0, .93, .92]); ver = np.exp(-np.clip(fo, 0, 999) / 34)[..., None] * .35 * vermelho; pele = pele * (1 - ver) + np.array([170, 62, 58.]) * ver
    e = np.array([238, 232, 226.]) * np.ones((H, W, 1)); rr = np.sqrt((u * .93) ** 2 + (v / 185) ** 2); e *= (1.05 - .34 * np.clip(rr, 0, 1.3) ** 3)[..., None]; e *= (1 - .55 * np.exp(-np.clip(np.where(v < 0, d, 999), 0, 999) / 26))[..., None]
    vm = Image.new('L', (W, H)); D = ImageDraw.Draw(vm)
    for _ in range(int(30 * vermelho)):
        an = R.uniform(-.75, .75) + (np.pi if R.rand() < .5 else 0); x, y = 380 + np.cos(an) * 262, 330 + np.sin(an) * 150; pa = [(x, y)]
        for j in range(R.randint(7, 15)): an2 = np.arctan2(330 + py * 40 - y, 380 + px * 70 - x) + R.normal(0, .75); x += np.cos(an2) * 13; y += np.sin(an2) * 10; pa.append((x, y))
        D.line(pa, fill=int(R.uniform(110, 230)), width=R.choice([2, 2, 3, 4])); j = R.randint(2, len(pa) - 2); x, y = pa[j]; D.line([(x, y), (x + R.normal(0, 26), y + R.normal(0, 26))], fill=120, width=2)
    vm = N.gaussian_filter(np.asarray(vm).astype(np.float32) / 255, 1.3)[..., None] * .75; e = e * (1 - vm) + np.array([188, 34, 30.]) * vm; pk = np.clip((np.abs(u) - .62) / .38, 0, 1)[..., None] * .5 * vermelho; e = e * (1 - pk) + np.array([214, 118, 108.]) * pk
    ri = 82; cx, cy = 380 + px * 92, 322 + py * 60; dx, dy = (X - cx) / ri, (Y - cy) / ri; ra = np.sqrt(dx * dx + dy * dy); ir = np.asarray(_IR).astype(np.float32); an = ra * np.clip(1 + (pup - 1) * (1 - ra), .3, 2); f = np.where(ra > 1e-3, an / np.maximum(ra, 1e-3), 1); I = np.dstack([N.map_coordinates(ir[..., c], [np.clip(200 + dy * f * 200, 0, 399), np.clip(200 + dx * f * 200, 0, 399)], order=1) for c in range(3)]); lu = I.mean(2) / 105; I = np.array(cor)[None, None] * lu[..., None] ** 1.25 * 1.35; I *= (1 - .75 * np.clip((ra - .80) / .20, 0, 1))[..., None]; I[ra < .33 / max(pup, .3) * (1 if pup >= 1 else 1)] *= .25; mi = np.clip((1 - ra) * 26, 0, 1)[..., None]; e = e * (1 - mi) + I * mi
    lz = np.clip(1.5 - np.maximum(np.abs(X - cx + 28) / 20, np.abs(Y - cy + 34) / 24), 0, 1) ** .5; lz = np.maximum(N.gaussian_filter(lz, 2), .55 * np.exp(-(((X - cx - 30) / 9) ** 2 + ((Y - cy - 34) / 7) ** 2))); e = e * (1 - lz[..., None]) + 252 * lz[..., None]
    o = np.where(dentro[..., None], e, pele); ag = np.exp(-((d + 7) / 7) ** 2)[..., None] * .85; o = o * (1 - ag) + np.array([206, 104, 98.]) * ag; ln = np.exp(-((d - 1) / 3.2) ** 2)[..., None] * .8 * (v < 40)[..., None]; o = o * (1 - ln) + np.array([26, 12, 10.]) * ln
    im = Image.fromarray(o.clip(0, 255).astype(np.uint8)).convert('RGBA'); ci = Image.new('RGBA', im.size); D = ImageDraw.Draw(ci)
    for j in range(int(46 * cil)):
        q = -0.93 + 1.86 * j / max(1, 46 * cil - 1) + R.normal(0, .012); y0 = 330 - 172 * abre * (1 - abs(q) ** 2.5) ** .72 - 8; x0 = 380 + q * 268; L_ = R.uniform(26, 46); x1 = x0 + q * 34 + R.normal(0, 5); y1 = y0 - L_; D.line([(x0, y0 + 6), ((x0 + x1) / 2 + q * 2, (y0 + y1) / 2 + 5), (x1, y1)], fill=(20, 12, 10, 235), width=4)
    for j in range(int(26 * cil)):
        q = -0.85 + 1.7 * j / max(1, 26 * cil - 1) + R.normal(0, .015); y0 = 330 + 138 * abre * (1 - abs(q - .04) ** 2.3) ** .8 + 9; x0 = 380 + q * 268; D.line([(x0, y0), (x0 + q * 16, y0 + R.uniform(12, 24))], fill=(30, 18, 14, 200), width=3)
    im.alpha_composite(ci); pts = []; n = 26      # tesoura: contorno torto
    for j in range(n): q = 2 * np.pi * j / n; rj = R.uniform(.955, 1.02); pts.append((380 + np.cos(q) * 352 * rj, 326 + np.sin(q) * (262 if np.sin(q) < 0 else 226) * rj * (.55 + .45 * abre)))
    m = Image.new('L', im.size); ImageDraw.Draw(m).polygon(pts, fill=255); im.putalpha(m); return corta(im)
def olhos(c, t, esq, dir_, **k):      # (x, y, largura, giro) de cada olho
    for j, (x, y, w, gi) in enumerate((esq, dir_)): q = susto(t, semente=k.get('semente', 1) + j * 7, **{a: b for a, b in k.items() if a != 'semente'}); q = esc(q, w).rotate(gi, Image.BICUBIC, True); q = papel(q, 2, (244, 242, 234)); c.alpha_composite(q, (int(x - q.width / 2), int(y - q.height / 2)))
def cola2(c, spec, x, y, w, h, t, giro=0, e=2, f=.8): q = tom(pega(*spec, giro), t, f) if t is not None else pega(*spec, giro); q = peca(esc(q, int(w), int(h)), e); c.alpha_composite(q, (int(x - q.width / 2), int(y - q.height / 2)))
def cabecao(n, x0, x1, y1, w, h): i = Image.open(f'{EL}{n}.png').convert('RGBA'); return esc(corta(i.crop((x0, 0, x1, y1))), w, h)
def corpao(n, corte, cx, meia, larg, alt, ombro=1., apaga=True):     # corpo sem cabeça: tira só o miolo de cima (cabeça), guarda ombro
    i = Image.open(f'{EL}{n}.png').convert('RGBA'); a = np.asarray(i).copy(); 
    if corte: a[:corte, max(0, cx - meia):cx + meia, 3] = 0; a[:max(0, corte - 26), :, 3] = 0
    b = corta(Image.fromarray(a)); b = esc(b, larg, alt); a = np.asarray(b); H, W = a.shape[:2]; o = np.zeros((H, int(W * 1.4), 4), np.uint8)
    for y in range(H): f = 1 + (ombro - 1) * np.exp(-((y / H - .15) / .16) ** 2); w2 = int(W * f); r = np.asarray(Image.fromarray(a[y:y + 1]).resize((w2, 1), Image.BILINEAR))[0]; x = (o.shape[1] - w2) // 2; o[y, x:x + w2] = r
    return corta(Image.fromarray(o))
META = {}
def guarda(n, c, corte, corpo_, neck, larg, boca_l): separa(c, corte, 'recorte/' + n); salva(corpo_, 'recorte/' + n + '_corpo'); META[n] = dict(yb=corte, larg=larg, neck=neck, lb=boca_l)
def elenco():
    import json
    # IGOR: a foto do caracal, um olho inchado, dentadura de gente
    im = Image.open('material/floppa.jpg').convert('RGB'); a = np.asarray(im).astype(np.float32); m = pol(im.size, [(114, 40), (124, 40), (150, 68), (186, 122), (240, 114), (282, 120), (290, 95), (330, 55), (378, 34), (360, 90), (340, 150), (332, 170), (350, 215), (376, 280), (378, 335), (340, 354), (260, 352), (190, 335), (120, 305), (102, 275), (108, 225), (130, 190), (138, 150), (128, 110)], 1.2)
    c = corta(rgba(a, m, 1)); c = esc(c, 400, 460); c = bolha(c, .70, .455, .20, .55); c = tinta(c, (1.08, 1.05, 1.0)); W, H = c.size; q = peca(boca_net(154771, 160), 2); c.alpha_composite(q, (int(W * .50 - q.width / 2), int(H * .80 - q.height / 2))); guarda('igor', c, .800, corpao('igor_corpo', 0, 0, 0, 330, 720, 1.05), 30, 300, .20)
    # GUSTA: cabeça fatiada em três tiras fora do lugar
    t = (188, 140, 108); c = cabecao('gusta_rosto', 105, 222, 150, 290, 400); olhos(c, t, (88, 186, 128, 4), (202, 180, 156, -6), cor=(96, 58, 26), semente=3); cola2(c, NARIZ['g'], 146, 238, 66, 78, t); cola2(c, BOCA['g'], 148, 296, 120, 48, t); a = np.asarray(c); o = np.zeros((a.shape[0], a.shape[1] + 60, 4), np.uint8)
    for y0, y1, dx in ((0, 128, 44), (128, 216, 8), (216, 400, 34)): o[y0:y1, dx:dx + a.shape[1]] = a[y0:y1]; o[y1 - 2:y1] = np.where(o[y1 - 2:y1, :, 3:] > 0, np.array([232, 228, 214, 255]), 0)
    guarda('gusta', Image.fromarray(o), .745, corpao('gusta_rosto', 132, 163, 60, 330, 720, 1.0), 26, 250, .17)
    # AFTON: sorriso de campanha, um olho querendo votar
    t = (222, 176, 144); c = cabecao('afton', 88, 226, 158, 290, 372); olhos(c, t, (92, 162, 126, 6), (200, 152, 162, -8), cor=(60, 120, 170), semente=5, px=.25); cola2(c, NARIZ['a'], 142, 216, 64, 70, t); q = peca(boca_net(322766, 176), 2); c.alpha_composite(q, (145 - q.width // 2, 276 - q.height // 2)); guarda('afton', onda(c, 7, .8), .742, corpao('afton', 146, 157, 56, 330, 740, 1.1), 24, 230, .30)
    # MIFI: craque; ombro largo, cara fina, olho de tédio
    t = (238, 212, 188); c = cabecao('mifi', 62, 226, 176, 330, 410); olhos(c, t, (112, 256, 118, 0), (218, 256, 118, 0), cor=(40, 150, 150), semente=9, py=-.2, vermelho=.7); cola2(c, NARIZ['c'], 166, 304, 46, 62, t); cola2(c, BOCA['c'], 164, 354, 104, 36, t, -5); guarda('mifi', c, .865, corpao('mifi', 158, 144, 66, 380, 700, 1.3), 30, 270, .15)
    # LUCAS: olhão de torcedor
    t = (240, 226, 216); c = cabecao('lucas', 40, 226, 134, 420, 330); olhos(c, t, (150, 156, 150, 5), (280, 152, 176, -5), cor=(50, 160, 130), semente=11, py=-.25); cola2(c, NARIZ['e'], 212, 206, 44, 48, t); cola2(c, BOCA['i'], 212, 252, 74, 34, t); guarda('lucas', c, .765, corpao('lucas', 126, 134, 34, 330, 700, 1.0), 26, 320, .09)
    # PHANTOM: máscara com olho de gente atrás; não fala
    c = cabecao('phantom', 128, 256, 140, 250, 330); olhos(c, (196, 52, 48), (74, 124, 104, 10), (178, 118, 122, -10), cor=(110, 74, 40), semente=13, px=-.3, cil=0); salva(c, 'recorte/phantom_cabeca'); salva(corpao('phantom', 128, 191, 58, 360, 740, 1.1), 'recorte/phantom_corpo')
    # LUAN: óculos com olho de peixe
    t = (214, 176, 150); c = cabecao('luan_rosto', 98, 236, 158, 300, 340); olhos(c, t, (88, 162, 116, 4), (206, 160, 134, -4), cor=(70, 44, 22), semente=15, px=.3); salva(c, 'recorte/luan_cabeca'); salva(corpao('luan_rosto', 150, 167, 62, 400, 700, 1.1), 'recorte/luan_corpo')
    # ITTU: três olhos · ROREIMA: cabeção · ERMAC: rosto repetido · NICOLAS: olhos trocados de altura · QUAZIN: galo do jeito que é, pescoçudo
    t = (236, 226, 226); c = cabecao('ittu', 72, 222, 130, 320, 300); olhos(c, t, (110, 178, 112, 4), (222, 178, 112, -4), cor=(190, 28, 40), semente=17); olhos(c, t, (166, 98, 112, 0), (166, 98, 112, 0), cor=(190, 28, 40), semente=19); salva(c, 'recorte/ittu_cabeca'); salva(corpao('ittu', 122, 147, 44, 330, 740, 1.0), 'recorte/ittu_corpo')
    c = cabecao('roraima', 108, 300, 192, 380, 380); cola2(c, BOCA['g'], 192, 316, 130, 46, (150, 160, 40)); salva(c, 'recorte/roraima_cabeca'); salva(corpao('roraima', 184, 201, 78, 330, 640, 1.0), 'recorte/roraima_corpo')
    t = (240, 226, 214); c = cabecao('ermac', 72, 202, 122, 300, 300); olhos(c, t, (100, 148, 104, 3), (206, 148, 104, -3), cor=(80, 70, 170), semente=21); olhos(c, t, (108, 212, 92, 3), (198, 212, 92, -3), cor=(80, 70, 170), semente=23); cola2(c, BOCA['i'], 152, 262, 66, 30, t); salva(c, 'recorte/ermac_cabeca'); salva(corpao('ermac', 114, 137, 44, 320, 740, 1.0), 'recorte/ermac_corpo')
    t = (190, 130, 92); c = cabecao('nicolas_rosto', 80, 214, 142, 290, 330); olhos(c, t, (86, 134, 112, 0), (200, 176, 132, 0), cor=(96, 60, 28), semente=25, px=-.2); cola2(c, BOCA['c'], 146, 254, 118, 42, t, 180); salva(c, 'recorte/nicolas_cabeca'); salva(corpao('nicolas_rosto', 124, 146, 34, 330, 700, 1.0), 'recorte/nicolas_corpo')
    i = Image.open(f'{EL}quazin_galo.png').convert('RGBA'); a = np.asarray(i.crop((30, 0, 268, 226))).copy(); Y, X = np.mgrid[0:226, 0:238]; a[(Y > 150) & ((np.abs(X - 122) > 96 - (Y - 150) * .55)), 3] = 0; salva(esc(corta(Image.fromarray(a)), 380, 440), 'recorte/quazin_cabeca'); salva(corpao('quazin_galo', 150, 146, 96, 360, 740, 1.0), 'recorte/quazin_corpo')
    # OLIVEIRA: capuz e cabeça de bicho, dois olhos amarelos (um gigante), sorriso de gente
    i = Image.open(f'{EL}oliveira.png').convert('RGBA'); a = np.asarray(i.crop((226, 0, 366, 214))).copy(); Y, X = np.mgrid[0:a.shape[0], 0:a.shape[1]]; a[((X - 66) / 44.) ** 2 + ((Y - 96) / 92.) ** 2 > 1, 3] = 0; a[(a[..., 0].astype(int) > a[..., 2].astype(int) + 60) & (Y > 26), 3] = 0; ye = (a[..., 0] > 150) & (a[..., 2] < 100) & (Y < 26); a[ye, 3] = 0; c = tinta(esc(corta(Image.fromarray(a)), 270, 500), (1.6, 1.6, 1.75))
    og = Image.open(O + 'foto/olho_gato.png').convert('RGBA'); [c.alpha_composite(q, (x - q.width // 2, y - q.height // 2)) for q, x, y in ((esc(og, 62), 84, 98), (esc(og, 92).transpose(Image.FLIP_LEFT_RIGHT), 182, 92))]      # olho de gato de verdade
    b = Image.open(f'{EL}oliveira.png').convert('RGBA'); m = Image.new('L', b.size); ImageDraw.Draw(m).polygon([(x / .672, y / .672) for x, y in [(150, 118), (108, 118), (75, 165), (92, 300), (110, 345), (115, 430), (95, 470), (90, 560), (110, 605), (165, 605), (190, 560), (215, 605), (275, 605), (292, 560), (292, 470), (275, 430), (275, 340), (290, 310), (305, 165), (285, 118), (235, 118), (225, 132), (160, 132)]], fill=255); b.putalpha(Image.fromarray(np.minimum(np.asarray(m), np.asarray(b.getchannel('A'))))); b = corta(b); salva(esc(b, 420, 760), 'recorte/oliveira_corpo')
    separa(c, .47, 'recorte/oliveira'); META['oliveira'] = dict(yb=.47, larg=230, neck=0, lb=.28)
    im = Image.open(G + 'met_86892.jpg').convert('RGB').resize((1146, 1456), Image.LANCZOS); a = np.asarray(im).astype(np.float32); m = (a[..., 0] > a[..., 1] + 26); m = comp(N.binary_closing(m, iterations=4), 1); q = corta(rgba(a, m, 2)); w, h = q.size; q = q.crop((int(w * .24), int(h * .20), w, h)); q = tinta(esc(q, 300, 640), (.42, .40, .62), (4, 4, 10), .2); C_ = Image.new('RGBA', (600, 800)); C_.alpha_composite(q, (292, 160)); C_.alpha_composite(q.transpose(Image.FLIP_LEFT_RIGHT), (8, 160)); d = ImageDraw.Draw(C_); d.polygon([(300, 210), (262, 800), (338, 800)], fill=(7, 6, 11, 255)); q2 = np.asarray(q.convert('RGB').crop((90, 330, 190, 560)).resize((360, 400), Image.LANCZOS)).astype(np.float32); Y, X = np.mgrid[0:400, 0:360]; rr = np.sqrt(((X - 180) / 172.) ** 2 + ((Y - 200) / 196.) ** 2); q2 = q2 * (.65 + 1.0 * np.sin(np.pi * np.clip((rr - .70) / .30, 0, 1)))[..., None] * (1.15 - .35 * Y[..., None] / 400); C_.alpha_composite(Image.fromarray(np.dstack([q2, (rr < 1) * 255.]).clip(0, 255).astype(np.uint8)), (120, 4)); d.ellipse((168, 58, 432, 400), fill=(6, 5, 9, 255)); salva(C_, 'foto/capa')
    json.dump(META, open(O + 'recorte/meta.json', 'w'))
def mostra():
    import json; J = json.load(open(O + 'recorte/meta.json')); F = lambda n: Image.open(O + n + '.png').convert('RGBA'); W = Image.new('RGBA', (2000, 2020)); g = Image.open(TX + 'yellow_plaster.jpg').convert('RGB').resize((400, 400)); [W.paste(g, (x, y)) for x in range(0, 2000, 400) for y in range(0, 2020, 400)]; W.alpha_composite(Image.new('RGBA', W.size, (12, 30, 16, 130)))
    def monta(n, larg=0, neck=0, corpo_=None):
        t = Image.new('RGBA', (900, 1400)); b = F(corpo_ or f'recorte/{n}_corpo'); t.alpha_composite(b, (450 - b.width // 2, 540)); c = F(f'recorte/{n}_cabeca'); c.alpha_composite(F(f'recorte/{n}_queixo')) if n in J else None; c = esc(c, larg or J[n]['larg']); t.alpha_composite(c, (450 - c.width // 2, 540 + (neck or J.get(n, {}).get('neck', 0)) - c.height)); return corta(t)
    X = [monta('igor'), monta('gusta'), monta('afton'), monta('mifi'), monta('lucas'), monta('phantom', 200, 40), monta('oliveira', 200, 40), monta('luan', 240, 40), monta('ittu', 260, 34), monta('roraima', 330, 40), monta('ermac', 250, 34), monta('nicolas', 240, 40), monta('quazin', 330, 120)]
    t = Image.new('RGBA', (560, 1000)); c = F('foto/zelador_cabeca'); br = F('foto/zelador_braco'); t.alpha_composite(br.rotate(8, Image.BICUBIC, True).transpose(Image.FLIP_LEFT_RIGHT), (356, 330)); t.alpha_composite(F('foto/zelador_corpo'), (80, 290)); t.alpha_composite(br.rotate(-8, Image.BICUBIC, True), (96, 330)); t.alpha_composite(c, (128, 72)); X.append(corta(t))
    for k, q in enumerate(X): x, y = 143 + k % 7 * 285, 990 + k // 7 * 1000; q = q.resize((round(q.width * 860 / q.height), 860), Image.LANCZOS) if k != 13 else q.resize((round(q.width * 660 / q.height), 660), Image.LANCZOS); W.alpha_composite(q, (max(0, x - q.width // 2), y - q.height))
    W.convert('RGB').save(f'{RF}/elenco.png')
for f in (sys.argv[3].split(',') if len(sys.argv) > 3 else ('menina', 'maos', 'zelador', 'elenco')): globals()[f]()
