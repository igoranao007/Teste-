"""TERRA 6161: placas, cartazes e pichações dos cenários (desenho nosso)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random
O = 'material/producao/cenario/terra6161/tex/'; F = lambda s, b=1: ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf' % ('Bold' if b else 'Regular'), s); random.seed(6161)
def base(w, h, c): return Image.new('RGB', (w, h), c)
def t(i, xy, s, f, c, **k): ImageDraw.Draw(i).text(xy, s, font=f, fill=c, anchor='mm', align='center', **k)
def velho(i, n): # sujeira
    a = i.load(); w, h = i.size
    for _ in range(int(w * h * .10)): x, y = random.randrange(w), random.randrange(h); k = random.uniform(.72, 1.05); a[x, y] = tuple(min(255, int(v * k)) for v in a[x, y][:3])
    i.save(O + n + '.png')
i = base(128, 128, '#e6e2c8'); ImageDraw.Draw(i).rectangle((4, 4, 123, 123), outline='#2b4f3e', width=4); t(i, (64, 42), 'QUARTO', F(20), '#2b4f3e'); t(i, (64, 82), '6161', F(46), '#1c1c1c'); velho(i, 'p_6161')
i = base(140, 200, '#dfe3d2'); d = ImageDraw.Draw(i); d.ellipse((30, 22, 110, 118), fill='#d8b79a', outline='#333'); d.rectangle((62, 60, 78, 150), fill='#c79c7c', outline='#333'); d.line((46, 58, 58, 58), fill='#111', width=6); d.line((82, 58, 94, 58), fill='#111', width=6); t(i, (70, 172), 'SILÊNCIO', F(24), '#a01c1c'); velho(i, 'p_silencio')
i = base(140, 200, '#e8d86a'); d = ImageDraw.Draw(i); d.ellipse((25, 20, 115, 110), fill='#f4b51c', outline='#222', width=3); d.ellipse((45, 46, 57, 64), fill='#111'); d.ellipse((83, 46, 95, 64), fill='#111'); d.arc((42, 48, 98, 98), 10, 170, fill='#111', width=5); t(i, (70, 135), 'O SOL', F(26), '#7a1010'); t(i, (70, 168), 'VOLTA JÁ', F(22), '#7a1010'); velho(i, 'p_sorria')
i = base(300, 64, '#1f5e49'); t(i, (110, 32), 'ALA C', F(34), '#f0f0dc'); t(i, (235, 32), 'SAÍDA ›', F(26), '#f0f0dc'); velho(i, 'p_ala')
i = base(200, 56, '#101010'); t(i, (100, 28), '‹ BECO', F(34), '#ffd23c'); velho(i, 'p_beco')
i = base(256, 176, '#f1efe2'); d = ImageDraw.Draw(i); t(i, (128, 18), 'METRÔ DE BARLOTH', F(18), '#222')
for c, P in (('#c0392b', [(20, 60), (90, 60), (130, 110), (236, 110)]), ('#1e6fb8', [(30, 150), (90, 100), (170, 60), (230, 60)]), ('#2e8b57', [(128, 40), (128, 165)])): d.line(P, fill=c, width=6); [d.ellipse((x - 6, y - 6, x + 6, y + 6), fill='#fff', outline='#222', width=2) for x, y in P]
t(i, (128, 140), 'tu tá aqui', F(13), '#c0392b'); velho(i, 'p_mapa')
i = base(132, 192, '#33207a'); d = ImageDraw.Draw(i); t(i, (66, 24), 'VOTE', F(30), '#fff'); d.ellipse((36, 46, 96, 118), fill='#e4b48e'); d.pieslice((33, 40, 99, 100), 180, 360, fill='#6b3a1c'); d.rectangle((40, 88, 92, 118), fill='#6b3a1c'); d.rectangle((50, 96, 82, 104), fill='#fff'); d.ellipse((48, 76, 58, 86), fill='#111'); d.ellipse((74, 76, 84, 86), fill='#111'); t(i, (66, 142), 'AFTON', F(32), '#ffd23c'); t(i, (66, 172), 'o sol é promessa', F(13), '#fff'); velho(i, 'p_voto')
i = base(132, 192, '#0c0c0c'); d = ImageDraw.Draw(i); [d.rectangle((x, 0, x + 13, 120), fill='#e8e8e8') for x in range(4, 132, 26)]; t(i, (66, 142), 'CENTRAL', F(26), '#fff'); t(i, (66, 170), 'sobe em 6161', F(17), '#ffd23c'); velho(i, 'p_central')
i = base(256, 44, '#1d2a44'); t(i, (128, 22), 'BILHETES · FECHADO', F(23), '#e8e8e8'); velho(i, 'p_bilhete')
i = base(240, 144, '#e9e6d6'); d = ImageDraw.Draw(i); d.rectangle((5, 5, 234, 138), outline='#1c5b34', width=5); t(i, (120, 42), 'TERRA 6161', F(36), '#14351f'); t(i, (120, 82), 'dias sem sol:', F(20), '#222'); t(i, (120, 114), 'TODOS', F(32), '#b01818'); velho(i, 'p_terra')
i = base(140, 105, '#5a4630'); d = ImageDraw.Draw(i); d.rectangle((8, 8, 131, 96), fill='#c8b48a')
for k, x in enumerate((36, 62, 88, 110)): h = (34, 30, 40, 24)[k]; d.ellipse((x - 9, 82 - h - 18, x + 9, 82 - h), fill='#d9b594'); d.rectangle((x - 11, 82 - h, x + 11, 92), fill=('#39465e', '#7a2f2f', '#2f2f2f', '#66772f')[k])
d.ellipse((79, 24, 97, 42), fill='#050505'); velho(i, 'p_familia')
for n, s, c in (('p_pixo', 'NÃO TEM\nSOL', (214, 214, 206)), ('p_pixo2', 'ELA NÃO\nCORRE.\nELA CHEGA.', (190, 26, 20))):
    b = Image.open(O + 'brick_wall_001.jpg').convert('RGB').resize((256, 156)) if n == 'p_pixo' else Image.open(O + 'brick_wall_001.jpg').convert('RGB').resize((256, 156)); m = Image.new('L', b.size, 0); ImageDraw.Draw(m).text((128, 78), s, font=F(46 if n == 'p_pixo' else 34), fill=235, anchor='mm', align='center', stroke_width=2); d = ImageDraw.Draw(m)
    for _ in range(14): x = random.randrange(30, 226); y = random.randrange(60, 120); d.line((x, y, x, y + random.randrange(10, 36)), fill=200, width=2) if m.getpixel((x, y)) > 100 else None
    b.paste(Image.new('RGB', b.size, c), (0, 0), m.filter(ImageFilter.GaussianBlur(1.1))); b.save(O + n + '.png')
