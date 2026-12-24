"""Texturas da mata (EP2 cena 7) a partir do ambientCG (CC0): casca, chão com folha seca, lama e cachos de folha com recorte.
uso: python3 tools/texturas_mata.py <pasta com Bark007/ Bark012/ Ground037/ Ground054/ LeafSet005/ LeafSet016/> <saida>"""
import sys, glob, random, math
from PIL import Image, ImageEnhance, ImageChops
A, O = sys.argv[1], sys.argv[2]; random.seed(7)
cor = lambda d: Image.open(glob.glob(f'{A}/{d}/*_Color.jpg')[0]).convert('RGB')
def tom(i, m, sat=1.0): i = ImageEnhance.Color(i).enhance(sat); return ImageChops.multiply(i, Image.new('RGB', i.size, m))
def folhas(d):                                                       # cada folha da prancha, separada pelo recorte
    import numpy as np; from scipy import ndimage as nd
    c = cor(d); a = Image.open(glob.glob(f'{A}/{d}/*_Opacity.jpg')[0]).convert('L'); m = np.asarray(a) > 128; L, n = nd.label(m); R = []
    for k, s in enumerate(nd.find_objects(L)):
        if (L[s] == k + 1).sum() < 6000: continue
        b = (s[1].start, s[0].start, s[1].stop, s[0].stop); f = c.crop(b).convert('RGBA'); f.putalpha(Image.fromarray(((L[s] == k + 1) * 255).astype('uint8'))); R.append(f)
    return R
tom(cor('Bark012').resize((96, 96), 1), (165, 160, 150), .55).save(f'{O}/casca1.png'); tom(cor('Bark007').resize((96, 96), 1), (150, 158, 140), .8).save(f'{O}/casca2.png')
ch = tom(cor('Ground037').resize((256, 256), 1), (140, 128, 112), .55); la = tom(cor('Ground054').resize((128, 128), 1), (120, 98, 78), .9)
F1, F2 = folhas('LeafSet005'), folhas('LeafSet016')
def espalha(img, F, n, tam, tons, dobra=True):
    W, H = img.size
    for _ in range(n):
        f = random.choice(F); t = random.uniform(*tam); f = f.resize((max(2, int(f.width * t / f.height)), max(2, int(t))), 1).rotate(random.uniform(0, 360), expand=True); r = tom(f.convert('RGB'), random.choice(tons)); r = r.convert('RGBA'); r.putalpha(f.split()[3]); x, y = random.randrange(W), random.randrange(H)
        for dx in (0, -W) if dobra else (0,):
            for dy in (0, -H) if dobra else (0,): img.paste(r, (x + dx, y + dy), r)
espalha(ch, F2, 210, (10, 20), [(190, 120, 60), (150, 90, 50), (120, 84, 54), (110, 110, 60)]); ch.save(f'{O}/chao.png'); espalha(la, F2, 9, (8, 12), [(150, 90, 50), (110, 80, 50)]); la.save(f'{O}/lama.png')
def cacho(n, tons, tam, nome, W=160, galhos=7):                      # galhos saindo do centro de baixo, folha nas pontas
    im = Image.new('RGBA', (W, W), (0, 0, 0, 0)); L = []
    for g in range(galhos):
        a = math.radians(-90 + (g - (galhos - 1) / 2) * 150 / galhos + random.uniform(-9, 9)); C = W * random.uniform(.55, .82)
        for k in range(n): u = (.25 + .75 * k / n); L.append((u, W / 2 + math.cos(a) * C * u + random.uniform(-7, 7), W * .93 + math.sin(a) * C * u + random.uniform(-7, 7), math.degrees(-a) - 90 + random.choice([-50, 50]) + random.uniform(-25, 25)))
    for u, x, y, g in sorted(L, key=lambda q: random.random()):
        f = random.choice(F1); t = random.uniform(*tam); f = f.resize((max(2, int(f.width * t / f.height)), int(t)), 1).rotate(g, expand=True); m = random.choice(tons); m = tuple(int(v * (.62 + .38 * u)) for v in m); r = tom(f.convert('RGB'), m, .8).convert('RGBA'); r.putalpha(f.split()[3].point(lambda v: 255 if v > 110 else 0)); im.alpha_composite(r, (max(0, min(W - r.width, int(x - r.width / 2))), max(0, min(W - r.height, int(y - r.height / 2)))))
    im.save(f'{O}/{nome}.png')
cacho(9, [(120, 150, 110), (90, 125, 90), (140, 160, 110), (80, 105, 80)], (26, 42), 'copa'); cacho(8, [(150, 175, 120), (110, 150, 100), (90, 120, 85)], (30, 52), 'moita', galhos=8)
