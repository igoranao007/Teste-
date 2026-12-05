"""Fundo do countryball: recolore o relevo do trailer (../trailer-biff-japan/material/mapa) no estilo
'terra verde + mar grafite' dos vídeos de countryball. Mesma projeção (Web Mercator z7, origem tile 104,42).
  python3 tools/mapa-verde.py  → material/mapa-verde.jpg (3072×2816)"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage as nd

DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(DIR, '..', 'trailer-biff-japan', 'material', 'mapa')
rel = np.asarray(Image.open(os.path.join(SRC, 'relevo.jpg')).convert('RGB')).astype(float) / 255
L = rel.mean(2)
terra = nd.binary_opening(L > .2, iterations=2)
terra = nd.binary_fill_holes(terra)
# luz do relevo (o original é papel × (0.38 + 0.78·hs))
hs = np.clip((L / .71 - .38) / .78, 0, 1)
hs = nd.gaussian_filter(hs, .6)
escuro, claro = np.array([22, 104, 38]) / 255, np.array([88, 196, 72]) / 255
verde = escuro + (claro - escuro) * (hs ** 1.15)[..., None]
# mar grafite-esverdeado, mais claro perto da costa (como na referência)
dist = nd.distance_transform_edt(~terra)
perto = np.exp(-dist / 60)
mar = np.array([20, 34, 36]) / 255 + np.array([14, 26, 24]) / 255 * perto[..., None]
sombra = nd.gaussian_filter(terra.astype(float), 5)
mar = mar * (1 - .5 * sombra[..., None])
img = np.where(terra[..., None], verde, mar)
# contorno escuro fino da costa
costa = terra & ~nd.binary_erosion(terra, iterations=2)
img[costa] = img[costa] * .55
# fronteiras brancas finas
fr = np.asarray(Image.open(os.path.join(SRC, 'fronteiras.png')))[..., 3].astype(float) / 255
img = img * (1 - .7 * fr[..., None]) + np.array([.92, 1, .9]) * .7 * fr[..., None]
Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).save(os.path.join(DIR, 'material', 'mapa-verde.jpg'), quality=88)
print('ok')
