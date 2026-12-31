"""TERRA 6161: junta as imagens da criatura (tools/blender/terra6161_criatura.py) em recorte/. uso: python3 tools/terra6161_criatura.py <pasta>"""
import sys, glob, os, numpy as np
from PIL import Image
S = sys.argv[1]; O = 'material/producao/cenario/terra6161/recorte/'; F = [f'{S}/cav_{i}.png' for i in range(10)]; I = [Image.open(f).convert('RGBA') for f in F if os.path.exists(f)]
def grade(i, c=1.36): a = np.asarray(i).astype(np.float32); l = a[..., :3].mean(2, keepdims=True); v = np.clip((a[..., :1] - a[..., 1:2] - 26) / 40, 0, 1); a[..., :3] = np.clip(((l + (a[..., :3] - l) * (.50 + .5 * v)) / 255) ** 1.12 * 255 * c * np.array([1, 1, .97]) - 5, 0, 255); return Image.fromarray(a.astype(np.uint8))
b = [i.getchannel('A').point(lambda v: 255 if v > 30 else 0).getbbox() for i in I]; c = (min(x[0] for x in b), min(x[1] for x in b), max(x[2] for x in b), max(x[3] for x in b))
for k in range(10): i = grade(I[min(k, len(I) - 1)].crop(c)); i.thumbnail((420, 1000)); i.save(O + f'cav_{k}.png', optimize=True)
print('caveira', i.size)
for f in sorted(glob.glob(S + '/mord_*.png') + glob.glob(S + '/dentro_*.png')): grade(Image.open(f).convert('RGBA')).save(O + os.path.basename(f), optimize=True)
