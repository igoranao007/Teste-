"""PEDRO: textura PS1 (256 px) + trocas de rosto (olhos: a=aberto e=esquerda d=direita f=fechado · boca: 0=fechada 1='o' original 2=aberta), como nos jogos de PS1.
uso: python pedro_texturas.py <KirbyTexture.png 2048> <pasta de saída>"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
src = Image.open(sys.argv[1]).convert('RGB'); a = np.array(src); out = sys.argv[2]
# fundo preto → cor da ilha mais próxima (senão a emenda fica preta em 256 px); só o preto LIGADO à borda das ilhas, não o olho nem a boca
pre = a.max(2) < 12; lab, n = nd.label(pre); olho = {lab[700, 660], lab[700, 1370], lab[1690, 1030]}; fundo = pre & ~np.isin(lab, list(olho))
fundo = nd.binary_dilation(fundo, iterations=5) & ~np.isin(lab, list(olho)); i = nd.distance_transform_edt(fundo, return_distances=False, return_indices=True); a = a[i[0], i[1]]
ROSA = tuple(int(x) for x in np.median(a[250:330, 1000:1010].reshape(-1, 3), 0)); base = Image.fromarray(a)
print('rosa', ROSA)
OLHOS = [(662, 685), (1370, 685)]; RX, RY = 222, 512; BOCA = (1030, 1690)
def tela(o, b):
    im = base.copy(); d = ImageDraw.Draw(im)
    if o != 'a':
        for cx, cy in OLHOS:
            cx0 = cx; cx_ = (cx - RX, cy - RY, cx + RX, cy + RY); cut = base.crop(cx_); m = Image.new('L', cut.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * RX - 1, 2 * RY - 1), fill=255)
            d.ellipse((cx - RX - 6, cy - RY - 6, cx + RX + 6, cy + RY + 6), fill=ROSA)
            if o in 'ed': im.paste(cut, (cx - RX + (62 if o == 'd' else -62), cy - RY), m)
            else: d.arc((cx - 200, cy - 60, cx + 200, cy + 260), 15, 165, fill=(24, 8, 40), width=46)
    x, y = BOCA
    if b != '1':
        d.ellipse((x - 120, y - 155, x + 120, y + 155), fill=ROSA)
        if b == '0': d.arc((x - 130, y - 170, x + 130, y + 40), 25, 155, fill=(40, 6, 24), width=30)
        else:
            d.ellipse((x - 175, y - 140, x + 175, y + 150), fill=(48, 4, 22)); m = Image.new('L', im.size, 0); ImageDraw.Draw(m).ellipse((x - 175, y - 140, x + 175, y + 150), fill=255)
            l = Image.new('L', im.size, 0); ImageDraw.Draw(l).ellipse((x - 120, y + 30, x + 120, y + 230), fill=255); im.paste((214, 52, 70), mask=Image.fromarray(np.minimum(np.array(m), np.array(l))))
    return im.resize((256, 256), Image.BOX).quantize(48, dither=Image.Dither.NONE)
for o in 'aedf':
    for b in '012': tela(o, b).save(f'{out}/pedro_{o}{b}.png', optimize=True)
