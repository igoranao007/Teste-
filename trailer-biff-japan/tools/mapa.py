"""Gera os recursos do mapa de 1902/1904 (Extremo Oriente) e do escudo BIFF.

  python3 tools/mapa.py <pasta-de-dados>
    <pasta>/tiles/{x}_{y}.png      relevo Terrarium z7, x 104–115, y 42–52 (s3.amazonaws.com/elevation-tiles-prod)
    <pasta>/countries-50m.json     world-atlas 2.0.2 (Natural Earth 50m)
    <pasta>/retratos/meiji.jpg, nicolau.jpg
  → material/mapa/*.png|jpg, material/biff-escudo-branco.png

Projeção: Web Mercator z7, origem no canto do tile (104, 42). O index.html usa a mesma conta (mapaXY).
Territórios de 1902: Japão; Império Russo; Manchúria (ocupada pela Rússia desde 1900); Kwantung (arrendado à Rússia em 1898,
Porto Artur e Dalny); Coreia (Império Coreano, 1897); Qing (resto da China e Mongólia).
"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd

DADOS = sys.argv[1]
DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(DIR, 'material', 'mapa')
os.makedirs(OUT, exist_ok=True)
Z, X0, Y0, NX, NY = 7, 104, 42, 12, 11
W, H = NX * 256, NY * 256


def px(lon, lat):
    n = 256 * 2 ** Z
    x = (lon + 180) / 360 * n
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return x - X0 * 256, y - Y0 * 256


# ---------- elevação ----------
elev = np.zeros((H, W))
for i in range(NX):
    for j in range(NY):
        a = np.asarray(Image.open(os.path.join(DADOS, 'tiles', f'{X0 + i}_{Y0 + j}.png')).convert('RGB')).astype(float)
        elev[j * 256:(j + 1) * 256, i * 256:(i + 1) * 256] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
lat_px = np.array([math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (Y0 * 256 + y) / (256 * 2 ** Z))))) for y in range(H)])
mpp = 156543.03 * np.cos(np.radians(lat_px)) / 2 ** Z
terra = nd.binary_opening(elev > 0.5, iterations=1)
terra = nd.binary_fill_holes(terra) | terra
# relevo sombreado (luz de noroeste), exagero vertical para ler bem de longe
zf = 9.0
dzdy, dzdx = np.gradient(nd.gaussian_filter(elev.clip(0), .8))
dzdx /= mpp[:, None]; dzdy /= mpp[:, None]
slope = np.arctan(zf * np.hypot(dzdx, dzdy)); aspect = np.arctan2(-dzdx, dzdy)
az, alt = math.radians(315), math.radians(40)
hs = np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect)
hs = np.clip(hs, 0, 1)
alto = np.clip(elev / 2200, 0, 1)
pap = np.array([206, 186, 146]) / 255
base = pap[None, None, :] * (0.38 + 0.78 * hs[..., None]) * (1 - .12 * alto[..., None])
mar = np.array([27, 25, 22]) / 255
prof = np.clip(-elev / 3000, 0, 1)
mar_img = mar[None, None, :] * (1.15 - .35 * prof[..., None])
img = np.where(terra[..., None], base, mar_img)
# sombra da costa sobre o mar (como nos mapas de referência)
sombra = nd.gaussian_filter(terra.astype(float), 6)
img = np.where(terra[..., None], img, img * (1 - .45 * sombra[..., None]))
Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).save(os.path.join(OUT, 'relevo.jpg'), quality=90)
print('relevo', W, H)

# ---------- países (TopoJSON) ----------
topo = json.load(open(os.path.join(DADOS, 'countries-50m.json')))
sc, tr = topo['transform']['scale'], topo['transform']['translate']
arcs = []
for a in topo['arcs']:
    x = y = 0; pts = []
    for dx, dy in a:
        x += dx; y += dy; pts.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
    arcs.append(pts)


def anel(idx):
    pts = []
    for i in idx:
        p = arcs[i] if i >= 0 else arcs[~i][::-1]
        pts.extend(p if not pts else p[1:])
    return pts


def mascara(ids):
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    for g in topo['objects']['countries']['geometries']:
        if g.get('id') not in ids:
            continue
        polys = g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]
        for poly in polys:
            for k, ring in enumerate(poly):
                pts = [px(lo, la) for lo, la in anel(ring) if -85 < la < 85]
                if len(pts) > 2 and max(abs(p[0]) for p in pts) < 1e6:
                    d.polygon(pts, fill=0 if k else 255)
    return np.asarray(m) > 0


def poligono(lonlat):
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([px(*p) for p in lonlat], fill=255); return np.asarray(m) > 0


RU, CN, JP, KP, KR, MN, TW = mascara({'643'}), mascara({'156'}), mascara({'392'}), mascara({'408'}), mascara({'410'}), mascara({'496'}), mascara({'158'})
grow = lambda m: nd.binary_dilation(m, iterations=4) & terra
MANCH_POLY = [(119.8, 39.9), (119.2, 41.0), (119.6, 42.3), (120.8, 43.5), (121.8, 44.6), (121.0, 46.2), (119.8, 47.2), (117.6, 47.8), (116.5, 49.8),
              (118.0, 53.6), (127.0, 53.6), (135.2, 48.5), (134.0, 42.6), (130.6, 42.4), (129.0, 42.0), (128.0, 41.5), (126.8, 41.7), (124.3, 40.0), (122.0, 38.4)]
KWANTUNG_POLY = [(120.9, 39.45), (122.55, 39.78), (123.3, 39.05), (121.0, 38.55)]
cn = grow(CN | MN | TW)
territ = {
    'russia': grow(RU),
    'japao': grow(JP),
    'coreia': grow(KP | KR),
    'manchuria': cn & poligono(MANCH_POLY) & ~poligono(KWANTUNG_POLY),
    'kwantung': cn & poligono(KWANTUNG_POLY),
}
territ['qing'] = cn & ~territ['manchuria'] & ~territ['kwantung']
for k in territ:   # resolve sobreposições da dilatação
    for o in territ:
        if o != k and o in ('russia', 'japao', 'coreia') and k in ('qing', 'manchuria', 'kwantung'):
            territ[k] &= ~territ[o]
territ['coreia'] &= ~territ['russia']
OFF = {}
for nome, m in territ.items():
    a = nd.gaussian_filter(m.astype(float), 2.0)
    borda = np.clip(a - nd.gaussian_filter(m.astype(float), 14) * .9, 0, 1) * m   # brilho escuro na borda interna
    rgba = np.zeros((H, W, 4), np.uint8)
    rgba[..., 0] = rgba[..., 1] = rgba[..., 2] = (255 * (1 - borda * .8)).astype(np.uint8)
    rgba[..., 3] = (a * 255).astype(np.uint8)
    ys, xs = np.where(a > .01)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    Image.fromarray(rgba[y0:y1, x0:x1]).save(os.path.join(OUT, f'terr-{nome}.png'), optimize=True)
    OFF[nome] = [int(x0), int(y0)]
json.dump(OFF, open(os.path.join(OUT, 'terr.json'), 'w'))

# fronteiras (linhas finas escuras)
lim = np.zeros((H, W), bool)
for m in [RU, CN | MN, KP | KR, JP]:
    mm = m & terra
    lim |= mm & ~nd.binary_erosion(mm, iterations=1)
lim &= nd.binary_erosion(terra, iterations=2)
la = nd.gaussian_filter(lim.astype(float), .7)
rgba = np.zeros((H, W, 4), np.uint8); rgba[..., :3] = 30; rgba[..., 3] = (np.clip(la * 2.2, 0, 1) * 200).astype(np.uint8)
Image.fromarray(rgba).save(os.path.join(OUT, 'fronteiras.png'), optimize=True)

# ---------- retratos (círculo) ----------
def retrato(arq, cx, cy, r, nome):
    im = Image.open(os.path.join(DADOS, 'retratos', arq)).convert('L').convert('RGB')
    im = im.crop((cx - r, cy - r, cx + r, cy + r)).resize((256, 256), Image.LANCZOS)
    m = Image.new('L', (256, 256), 0); ImageDraw.Draw(m).ellipse((0, 0, 255, 255), fill=255)
    im.putalpha(m); im.save(os.path.join(OUT, nome))
retrato('meiji.jpg', 552, 205, 190, 'retrato-meiji.png')
retrato('nicolau.jpg', 508, 330, 250, 'retrato-nicolau.png')

# ---------- escudo BIFF em uma cor (branco), como no vídeo de referência ----------
src = os.path.join(DADOS, 'biff-escudo.png')
if os.path.exists(src):
    im = Image.open(src).convert('RGBA'); k = im.size[0] / 1932          # coordenadas abaixo: imagem vista a 1932 px
    fundo = Image.new('RGBA', im.size, (255, 255, 255, 255)); fundo.alpha_composite(im)
    e = np.asarray(fundo.convert('RGB')).astype(float) / 255; a0 = np.asarray(im)[..., 3] / 255
    branco = e.min(2); cor = 1 - branco
    lado = [(776, 347), (788, 415), (807, 493), (836, 570), (874, 643), (918, 700), (966, 737)]
    pol = [(966 * k, 303 * k)] + [(x * k, y * k) for x, y in lado] + [((1932 - x) * k, y * k) for x, y in lado[::-1][1:]]
    mk = Image.new('L', im.size, 0); ImageDraw.Draw(mk).polygon(pol, fill=255)
    cheio = nd.binary_erosion(np.asarray(mk) > 0, iterations=4)
    alpha = np.where(cheio, branco, np.clip(cor * 1.3, 0, 1)) * a0
    # o fundo externo (branco) some; o miolo do anel (branco) também vira transparente
    out = np.zeros(e.shape[:2] + (4,), np.uint8); out[..., :3] = 255; out[..., 3] = (alpha * 255).astype(np.uint8)
    ys, xs = np.where(alpha > .05)
    Image.fromarray(out[ys.min():ys.max() + 1, xs.min():xs.max() + 1]).save(os.path.join(DIR, 'material', 'biff-escudo-branco.png'), optimize=True)

# posições úteis (px do mapa) pro index.html
LUG = {'portoArtur': (121.25, 38.81), 'dalny': (121.6, 38.92), 'chemulpo': (126.62, 37.47), 'seul': (126.98, 37.57), 'sasebo': (129.72, 33.16),
       'vladivostok': (131.89, 43.12), 'mukden': (123.43, 41.8), 'harbin': (126.63, 45.75), 'toquio': (139.69, 35.69), 'uiju': (124.53, 40.2),
       'pequim': (116.4, 39.9), 'kyoto': (135.77, 35.01), 'pyongyang': (125.75, 39.03)}
json.dump({k: [round(v, 1) for v in px(*ll)] for k, ll in LUG.items()} | {'W': W, 'H': H}, open(os.path.join(OUT, 'lugares.json'), 'w'), indent=1)
print('ok')
