"""EP2 · PARTE 1 · CENA 1 (A FITA): monta a propaganda com filme de arquivo de domínio público (Prelinger, baixado em <ia>), desenhos e os pedaços em PS1 da página 201,
passa tudo por uma fita VHS (numpy) dentro de um tubo 4:3 e grava o vídeo mudo.
uso: python tools/ep2_c01.py <ia> <201 renderizado.mp4> <saida.mp4> [--at t1,t2,…  → folha.jpg]"""
import sys, json, subprocess, numpy as np, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); IA, PS, OUT = sys.argv[1:4]; AT = [float(a) for a in sys.argv[5].split(',')] if len(sys.argv) > 5 else None
J = json.load(open(f'{R}/material/ep2/c01.json')); F = J['falas']; e = lambda n: F[f'c01_{n:02d}']['t']; f = lambda n: e(n) + F[f'c01_{n:02d}']['d']; DUR = J['dur']; FPS = 30; W, H = 640, 480
A0, A3, B1 = f(3) - 2.6, e(4) - .35, e(4) + 2.2                       # os mesmos da página 201
GOL = e(2) - .35 - 1.45; EST = GOL - 3.35                               # futebol: estádio lotado, o lance, a torcida
INV = f(4) + .02; VOL = e(5) - .28; MASC = f(5) + .9; TRAVA = MASC + 2.6
ft = lambda n, s: ImageFont.truetype(f'{R}/{n}', s)
import glob; BOLD = next(iter(glob.glob('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))); SERIF = next(iter(glob.glob('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf')), BOLD); MONO = next(iter(glob.glob('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf')))
fo = lambda p, s: ImageFont.truetype(p, s); s = lambda a, b, t: (lambda k: k * k * (3 - 2 * k))(min(1, max(0, (t - a) / (b - a)))); hs = lambda i: (np.sin(i * 127.1 + 3.7) * 43758.5453) % 1
# ── roteiro de corte: (começa, filme, segundo do filme, tom, ano)
q = lambda a, b, k: a + (b - a) * k
CORTES = [(1.5, 'SafeInPort', 14, 'k', ''), (e(1) + .55, 'MAPA0', 0, '', ''), (e(1) + 2.6, 'BrazilSo1948', 600, 'k', '1952'), (e(1) + 4.6, 'BrazilSo1948', 556, 'k', ''), (e(1) + 5.6, 'BrazilSo1948', 622, 'k', ''), (e(1) + 6.9, 'DetroitC1965', 781, 'v', ''), (e(1) + 8.0, 'Rocheste1963', 497, 'v', ''), (EST, 'Cinejornal1962', 242.2, 'z', ''), (EST + 1.25, 'Cinejornal1962', 266.0, 'z', 'est'), (GOL, 'Cinejornal1962', 279.7, 'z', 'est'),
          (e(2) - .35, 'OnGuard1956', 10.5, 'k', ''), (e(2) + 2.2, 'OnGuard1956', 379, 'k', ''), (e(2) + 3.7, 'OnGuard1956', 428, 'k', ''), (e(2) + 5.0, 'BrazilSo1948', 135, 'v', ''), (e(2) + 6.4, 'Rocheste1963', 381, 'v', ''), (e(2) + 7.7, 'DetroitC1965', 163, 'v', ''), (e(2) + 8.9, 'BrazilSo1948', 473, 'v', ''),
          (f(2) + .5, 'Rocheste1963', 543, 'v', ''), (f(2) + 1.7, '97325_hm_family_scenes_1963', 357, 'c', ''), (e(3) - .7, 'LOGO', 0, '', ''), (e(3) + 5.6, 'Rocheste1963', 659, 'v', ''), (e(3) + 7.0, 'IndustryOnPa', 385, 'z', ''), (A0, 'PS1', 0, '', ''), (A3, 'PSV', 0, '', ''), (e(4) + 2.2, 'SteelASy1936', 316, 'z', ''), (e(4) + 3.1, 'Brazilat1943', 144, 'z', ''),
          (INV, 'INVASAO', 0, '', ''), (VOL, 'DetroitC1965', 1037, 'v', ''), (e(5) + 1.5, 'OnGuard1956', 60, 'v', ''), (e(5) + 2.7, 'JORNAL', 0, '', ''), (e(5) + 5.9, 'MAPA', 0, '', '')]
CORTES.sort(key=lambda c: c[0])
class Filme:                                                                    # lê o trecho em ordem, 640×480, 30 qps
    def __init__(s, arq, t0, crop=True): s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(t0), '-i', arq, '-vf', f"{'crop=ih*4/3:ih,' if crop else ''}fps=30,scale={W}:{H}:flags=bilinear", '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); s.u = None
    def le(s): b = s.p.stdout.read(W * H * 3); s.u = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32) if len(b) == W * H * 3 else s.u; return s.u
def tom(x, k):
    l = x @ np.array([.3, .59, .11], np.float32); lo, hi = np.percentile(l[::4, ::4], [2, 98.5]); x = (x - lo) * (222 / max(60, hi - lo)) + 12; l = (l - lo) * (222 / max(60, hi - lo)) + 12
    if k == 'k': x = l[..., None] * .22 + x * .78; x = x * [1.04, .99, .88] + [8, 4, 0]                       # anos 50: cor de cartão-postal
    elif k == 'v': x = l[..., None] * -.18 + x * 1.18; x = x * [1.05, 1.0, .95] + [6, 2, 4]                 # 70/80
    elif k == 'z': x = l[..., None] * [1.06, .96, .80] + [10, 4, 0]                                       # preto e branco envelhecido
    elif k == 'c': x = l[..., None] * .1 + x * .9; x = 255 * (np.clip(x, 0, 255) / 255) ** .8 * [1.05, .98, .85]
    return x
esc = lambda n: Image.open(next(iter(glob.glob(f'{R}/material/producao/minisserie/times/{n}')))).convert('RGBA')
def texto(d, xy, tx, fnt, cor, anc='la', som=3): d.text((xy[0] + som, xy[1] + som), tx, font=fnt, fill=(0, 0, 0), anchor=anc); d.text(xy, tx, font=fnt, fill=cor, anchor=anc)
_pl = {}
def _placar(a, b):                                                              # desenhado em 3× e reduzido: letra e borda retas; [escudo][nome][gol × gol][nome][escudo], espelhado no centro
    if (a, b) in _pl: return _pl[a, b]
    Q = 3; w, h = 560, 84; im = Image.new('RGBA', (w * Q, h * Q)); d = ImageDraw.Draw(im); r = lambda x0, y0, x1, y1, c, **o: d.rectangle((x0 * Q, y0 * Q, x1 * Q - 1, y1 * Q - 1), fill=c, **o); AN = f'{R}/trailer-biff-japan/fonts/Anton.ttf'
    grad = lambda x0, y0, x1, y1, c0, c1: [r(x0, y0 + j, x1, y0 + j + 1, tuple(int(c0[n] + (c1[n] - c0[n]) * j / (y1 - y0)) for n in range(3)) + (255,)) for j in range(int(y1 - y0))]
    r(4, 16, w - 4, 72, (0, 0, 0, 120)); grad(0, 12, w, 68, (44, 74, 168), (12, 22, 78)); r(0, 12, w, 14, (214, 224, 250, 255)); r(0, 64, w, 68, (255, 146, 40, 255)); m = w / 2; grad(m - 62, 6, m + 62, 74, (250, 246, 232), (206, 204, 196)); r(m - 62, 70, m + 62, 74, (255, 146, 40, 255)); r(m - 62, 6, m + 62, 8, (255, 255, 255, 255))
    tx = lambda x, y, t, tam, c, f=AN: (d.text((x * Q + 4, y * Q + 4), t, font=ImageFont.truetype(f, tam * Q), fill=(0, 0, 0, 150), anchor='mm') if c[0] > 120 else None, d.text((x * Q, y * Q), t, font=ImageFont.truetype(f, tam * Q), fill=c, anchor='mm'))
    for lado, n, g in ((-1, 'cruzados*.png', a), (1, 'irmandade_fc.png', b)):
        e0 = esc(n); e0 = e0.crop(e0.split()[3].getbbox()); e0.thumbnail((66 * Q, 76 * Q), Image.LANCZOS); cx = m + lado * 242; im.alpha_composite(e0, (int(cx * Q - e0.width / 2), int(41 * Q - e0.height / 2))); tx(m + lado * 34, 39, str(g), 46, (16, 24, 74, 255))
    tx(m - 136, 31, 'CRUZADOS', 26, (255, 255, 255, 255)); tx(m - 136, 54, 'DE BARLOTH', 14, (255, 214, 150, 255)); tx(m + 136, 31, 'IRMANDADE', 26, (255, 255, 255, 255)); tx(m + 136, 54, 'FUTEBOL CLUBE', 14, (255, 214, 150, 255)); c = (120, 116, 108, 255)
    for q in (-1, 1): d.line(((m - 7 * q) * Q, 32 * Q, (m + 7 * q) * Q, 46 * Q), fill=c, width=4 * Q)
    im = im.resize((w, h), Image.LANCZOS); _pl[a, b] = im; return im
def placar(x, u, gol):                                                          # entra deslizando de baixo; no gol, o número troca e a barra pisca
    im = Image.fromarray(np.clip(x, 0, 255).astype(np.uint8)).convert('RGBA'); k = s(0, .35, u); p = _placar(1 if gol >= 0 else 0, 0)
    if 0 <= gol < .5 and int(gol * 10) % 2 == 0: p = Image.blend(p, Image.merge('RGBA', [Image.new('L', p.size, 255)] * 3 + [p.split()[3]]), .45)
    im.alpha_composite(p, (40, int(302 + (1 - k) * 190))) if k > .02 and 302 + (1 - k) * 190 < 480 - 84 or k >= .99 else im.paste(p, (40, int(302 + (1 - k) * 190)), p); return np.asarray(im.convert('RGB')).astype(np.float32)
_logo = None
def logo(u):                                                                    # a logo da estatal (mesmo desenho da vinheta do trailer) montando
    im = Image.new('RGB', (W, H)); a = np.zeros((H, W, 3), np.float32); g = np.linspace(0, 1, H)[:, None]; a[:] = (np.array([7, 11, 48]) * (1 - g) + np.array([84, 40, 116]) * g)[:, None]; im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im); hz = 372
    for i in range(9): z = ((i + u * .5) % 9) / 9; y = hz + (H - hz) * z * z; d.line((0, y, W, y), fill=(int(60 + 60 * z), int(44 + 46 * z), int(120 + 88 * z)))
    for i in range(-14, 15): d.line((W / 2 + i * 22, hz, W / 2 + i * 110, H), fill=(80, 60, 150))
    for i in range(70): c = int(90 + 150 * abs(np.sin(u * 1.3 + i))); d.rectangle((hs(i) * W, hs(i + 80) * 340, hs(i) * W + 1, hs(i + 80) * 340 + 1), fill=(c, c, c))
    cx, cy, Rr = 320, 170, 104; cam = Image.new('RGBA', (W, H)); c = ImageDraw.Draw(cam); cores = [(255, 233, 160), (255, 202, 104), (255, 170, 72), (255, 150, 62), (246, 116, 78), (232, 84, 98), (206, 62, 122), (150, 58, 148), (92, 58, 168)]
    m = Image.new('L', (W, H)); ImageDraw.Draw(m).ellipse((cx - Rr, cy - Rr, cx + Rr, cy + Rr), fill=255); fx = Image.new('RGBA', (W, H)); fd = ImageDraw.Draw(fx)
    for i in range(9): k = s(.05 + i * .09, .55 + i * .09, u); y = cy - Rr + i * 2 * Rr / 9; o = (1 - k) * (1 if i % 2 else -1) * Rr * 2.2; fd.rectangle((cx - Rr + o, y, cx + Rr + o, y + 2 * Rr / 9 * (.96 - i * .062)), fill=cores[i] + (int(255 * k),))
    kq = s(.9, 1.4, u); fd.polygon([(cx - 1.1 * Rr, cy + Rr * .6)] + [(cx + a * Rr, cy + (b + (1 - kq) * .5) * Rr) for a, b in [(-.8, .44), (-.62, .3), (-.5, .34), (-.3, .02), (-.16, -.16), (-.06, -.1), (.08, .1), (.2, .02), (.34, .2), (.5, .28), (.66, .36), (1.1, .5)]] + [(cx + 1.1 * Rr, cy + Rr * .6)], fill=(18, 24, 60, int(255 * kq))); im.paste(fx, (0, 0), Image.composite(fx.split()[3], Image.new('L', (W, H)), m))
    ko = s(1.2, 1.9, u); th = np.linspace(.2 * np.pi, .2 * np.pi + ko * 1.6 * np.pi, 60); co, si = np.cos(-.38), np.sin(-.38); pts = [(cx + (np.cos(t) * 1.32 * Rr) * co - (np.sin(t) * .3 * 1.32 * Rr) * si, cy + (np.cos(t) * 1.32 * Rr) * si + (np.sin(t) * .3 * 1.32 * Rr) * co) for t in th]
    if ko > 0: d.line(pts, fill=(244, 240, 224), width=7); x0, y0 = pts[-1]; d.ellipse((x0 - 8, y0 - 8, x0 + 8, y0 + 8), fill=(255, 255, 255))
    kt = s(1.7, 2.3, u); al = lambda c0: tuple(int(v * kt + 40 * (1 - kt)) for v in c0)
    if kt > 0: texto(d, (320, 292), 'A R G', fo(BOLD, 60), al((232, 238, 255)), 'ma', 4); d.rectangle((320 - 190 * kt, 366, 320 + 190 * kt, 369), fill=(255, 154, 60)); texto(d, (320, 376), 'BARLOTH RESEARCH CENTER', fo(BOLD, 23), al((255, 255, 255)), 'ma'); texto(d, (320, 410), 'DESDE 1980', fo(BOLD, 17), al((255, 210, 140)), 'ma')
    a = np.asarray(im).astype(np.float32); b = np.asarray(im.filter(ImageFilter.GaussianBlur(10))).astype(np.float32); return np.clip(a + b * .45 + 255 * max(0, 1 - abs(u - 2.5) / .14) * .5, 0, 255)
def invasao(u, t):                                                              # EXPERIMENTOS HUMANOS: 1–13 riscados, o 14 não
    im = Image.new('RGB', (W, H), (34 + int(30 * hs(int(t * 30))), 0, 0)); d = ImageDraw.Draw(im); tr = lambda k: (hs(int(t * 30) + k) - .5) * (22 if hs(int(t * 15) + 9 * k) > .8 else 3)
    d.text((320 + tr(1), 34), 'EXPERIMENTOS', font=fo(BOLD, 62), fill=(255, 30, 18), anchor='ma'); d.text((320 + tr(2), 102), 'HUMANOS', font=fo(BOLD, 62), fill=(255, 30, 18), anchor='ma')
    for i in range(14):
        if u < .25 + i * .055: break
        l, c = divmod(i, 7); x, y = 78 + c * 81, 236 + l * 104; z = i == 13; d.text((x + tr(i), y), f'{i + 1:02d}', font=fo(MONO, 50), fill=(255, 255, 255) if z else (200, 20, 14), anchor='mm')
        if not z and u > .95 + i * .05: d.line((x - 38, y + 18 + 6 * hs(i), x + 38, y - 18 - 6 * hs(i + 3)), fill=(255, 60, 40), width=8)
        if z and u > 1.7: r = 42 + 3 * np.sin(t * 14); d.ellipse((x - r, y - r, x + r, y + r), outline=(255, 255, 255), width=5)
    return np.asarray(im).astype(np.float32)
def jornal(u, foto):
    im = Image.new('RGB', (760, 600), (214, 204, 178)); d = ImageDraw.Draw(im); pr = (34, 30, 28); d.text((380, 18), 'DIÁRIO DE BARLOTH', font=fo(SERIF, 52), fill=pr, anchor='ma'); d.line((30, 88, 730, 88), fill=pr, width=3); d.text((34, 94), 'EDIÇÃO DE DOMINGO', font=fo(SERIF, 13), fill=pr); d.text((726, 94), '20 DE JANEIRO DE 1991', font=fo(SERIF, 13), fill=pr, anchor='ra'); d.line((30, 114, 730, 114), fill=pr, width=1)
    d.text((380, 124), 'PESQUISA RACHA A ESTATAL', font=fo(SERIF, 41), fill=pr, anchor='ma'); g = np.asarray(Image.fromarray(np.clip(foto, 0, 255).astype(np.uint8)).convert('L').resize((330, 330)).crop((25, 10, 305, 320))).astype(np.float32); g = np.clip((g - g.min()) / (np.ptp(g) + 1) * 250, 0, 255); yy, xx = np.mgrid[0:g.shape[0], 0:g.shape[1]]; pt = 128 + 60 * np.sin(xx * 1.57 + yy * 1.57) * np.sin(xx * 1.57 - yy * 1.57); b = np.where(g + (pt - 128) * .9 > 118, 208, 40)[..., None] * np.array([1, .955, .84]); im.paste(Image.fromarray(b.astype(np.uint8)), (40, 190)); d.rectangle((40, 190, 320, 500), outline=pr, width=2); d.text((40, 506), 'O cientista Wallen Gaul, autor do estudo.', font=fo(SERIF, 12), fill=pr)
    for c in range(2):
        for l in range(24): x0 = 340 + c * 200; w = 182 * (.6 if l % 7 == 6 else .94 + .06 * hs(l + c * 9)); d.line((x0, 200 + l * 15, x0 + w, 200 + l * 15), fill=(96, 88, 78), width=5)
    k = 1.02 + .10 * u / 3.2; a = -6 + 1.2 * u; im = im.rotate(a, Image.BICUBIC, expand=False, fillcolor=(26, 20, 18)); w2, h2 = W / k, H / k; cx, cy = 330 + 6 * u, 300 - 4 * u; return np.asarray(im.crop((int(cx - w2 / 2), int(cy - h2 / 2), int(cx + w2 / 2), int(cy + h2 / 2))).resize((W, H), Image.BILINEAR)).astype(np.float32)
_mp = {}
def mapas():                                                                    # o MAPA ORIGINAL da ilha (e as duas metades na linha oficial da divisão, as mesmas do trailer)
    if not _mp:
        D = f'{R}/material/producao/minisserie/trailer_v3_origem/'; ab_ = lambda n: Image.open(D + n).convert('RGBA'); _mp['todo'] = ab_('mapa_politico_ilha_de_barloth.png').convert('RGB'); m = np.asarray(_mp['todo']).astype(np.float32); terra = (m[..., 1] > m[..., 2] * 1.04)
        t_ = Image.fromarray((terra * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MinFilter(9)); g = t_.copy(); ImageDraw.floodfill(g, (4, 1530), 128); ilha = np.asarray(g) != 128
        L_ = m @ np.array([.3, .59, .11], np.float32); oeste = np.asarray(ab_('mapa_metade_oeste.png').split()[3]).astype(np.float32) / 255 > .5
        for n, lado, cor in (('o', oeste, (1.02, 1.18, .86)), ('l', ~oeste, None)):
            c = m * np.array(cor or (1, 1, 1), np.float32); c = c if cor else np.clip(L_[..., None] / 112, 0, 2.1) * np.array([206, 160, 40], np.float32); claro = L_ > 165; c[claro] = m[claro]; a = (ilha & lado) * 255; _mp[n] = Image.fromarray(np.dstack([np.clip(c, 0, 255), a]).astype(np.uint8), 'RGBA')
        mar = m.copy(); mar[ilha] = (30, 74, 138); mar[80:520, :445] = mar[960:1400, :445][::-1]; _mp['mar'] = Image.fromarray(mar.astype(np.uint8)).filter(ImageFilter.GaussianBlur(14)); J_ = json.load(open(D + 'mapa_divisao_linha.json')); _mp['linha'] = J_['linha']
    return _mp
def _vista(im, cx, cy, z): w = 2048 / z; h = w * .75; x0 = min(2048 - w, max(0, cx - w / 2)); y0 = min(1536 - h, max(0, cy - h / 2)); return im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))
def mapa0(u): return np.asarray(_vista(mapas()['todo'], 1140, 760, 1.0 + .035 * s(0, 3.5, u))).astype(np.float32)      # 1952: o mapa na parede da escola
def mapa(u):                                                                    # 1991: a ilha racha na linha da divisão; oeste verde, leste amarelo
    M = mapas(); z = 1.0 + .012 * u; k = s(.95, 1.9, u); g = 46 * k
    if u < .95: im = _vista(M['todo'], 1140, 770, z)
    else:
        B_ = M['mar'].copy(); c = s(.95, 1.5, u)
        for n, dx, dy in (('o', -g, 10 * k), ('l', g, -8 * k)):
            q = M[n]; sb = Image.new('RGBA', q.size, (6, 18, 44, 255)); sb.putalpha(q.split()[3].point(lambda v: v * 150 // 255)); B_.paste(sb, (int(dx) + 14, int(dy) + 18), sb); B_.paste(q, (int(dx), int(dy)), q)
        im = _vista(B_, 1140, 770, z)
    d = ImageDraw.Draw(im); texto(d, (20, 292), '1991', fo(BOLD, 44), (255, 240, 200)); return np.asarray(im).astype(np.float32) + 200 * max(0, 1 - abs(u - .95) / .1)
rng = np.random.default_rng(7); YY, XX = np.mgrid[0:H, 0:W]; VG = (1 - .32 * ((XX / W * 2 - 1) ** 4 + (YY / H * 2 - 1) ** 4) - .10 * ((XX / W * 2 - 1) ** 2 + (YY / H * 2 - 1) ** 2)).astype(np.float32)
def fita(x, t, sujo, puxa=0):                                                   # cor atrasada e borrada, linhas que tremem, faixa de rastreio, chuvisco, varredura
    j = np.arange(H); yl = x @ np.array([.3, .59, .11], np.float32); yl = (yl + np.roll(yl, 1, 1) + np.roll(yl, -1, 1)) / 3 + .5 * (yl - (np.roll(yl, 2, 1) + np.roll(yl, -2, 1)) / 2); cr = x - (x @ np.array([.3, .59, .11], np.float32))[..., None]; p = cr[:, ::8]; cr = np.repeat((p + np.roll(p, 1, 1)) / 2, 8, 1); cr = np.roll(cr, 6, 1); cr = (cr + np.roll(cr, 1, 0) + np.roll(cr, -1, 0)) / 3; x = yl[..., None] + cr * 1.05
    fb = (t * 61) % 900 - 160; fx = np.clip(1 - np.abs(j - fb) / 14, 0, 1); cab = np.clip(j - (H - 14), 0, None) * 1.6; r = rng.random(H); dx = 1.0 * np.sin(j * .11 + t * 9) * (1 + sujo * 6) + (r - .5) * (1 + fx * 24 + sujo * 14) + cab * (1 + rng.random()) + puxa * 60 * np.sin(j * .02 + t * 7) * (np.abs(j - H * (.5 + .4 * np.sin(t * 5))) < 90)
    ix = (XX + dx[:, None].astype(int)) % W; x = x[YY, ix]; n = rng.normal(size=(H, W)).astype(np.float32); n = (n + np.roll(n, 1, 1)) * .6; x = x * .93 + 10 + n[..., None] * (8 + sujo * 90 + fx[:, None, None] * 45); ris = (fx > .5)[:, None] & (rng.random((H, W)) > .93); x[ris] += 120
    if sujo > .25: L = rng.random(H) < sujo * .10; x[L] = x[L] * .3 + 190
    x *= VG[..., None] * np.where(j % 2, .86, 1)[:, None, None] * (1 + .025 * np.sin(t * 50)); return x
TUBO = None
def tubo(x):                                                                    # 640×480 → 1440×1080 no meio da tela, canto arredondado, brilho derramando no escuro
    global TUBO; im = Image.fromarray(np.clip(x, 0, 255).astype(np.uint8)); g = im.resize((1440, 1080), Image.BICUBIC); o = np.zeros((1080, 1920, 3), np.float32); pe = np.asarray(im.resize((48, 36), Image.BOX).filter(ImageFilter.GaussianBlur(5)).resize((1920, 1080), Image.BICUBIC)).astype(np.float32); o += pe * .10
    if TUBO is None: m = Image.new('L', (1440, 1080)); ImageDraw.Draw(m).rounded_rectangle((4, 4, 1435, 1075), 70, fill=255); TUBO = (np.asarray(m.filter(ImageFilter.GaussianBlur(3))).astype(np.float32) / 255)[..., None]
    o[:, 240:1680] = o[:, 240:1680] * (1 - TUBO) + np.asarray(g).astype(np.float32) * TUBO; return o
def osd(x, itens):
    im = Image.fromarray(np.clip(x, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); [texto(d, xy, tx, fo(MONO, 28), (255, 255, 255), an) for xy, tx, an in itens]; return np.asarray(im).astype(np.float32)
ab = {}; TC = lambda i, i0: (i, i0)
def quadro(t, i0, t0, c, nxt):
    _, nome, ini, k, ano = c; u = t - t0
    if nome == 'LOGO': x = logo(u)
    elif nome == 'INVASAO': x = invasao(u, t)
    elif nome == 'MAPA': x = mapa(u)
    elif nome == 'MAPA0': x = tom(mapa0(u), 'k')
    elif nome == 'JORNAL': x = jornal(u, FOTO())
    elif nome in ('PS1', 'PSV'): x = None
    else:
        if i0 not in ab: ab.clear(); ab[i0] = Filme(f'{IA}/{nome}/v.mp4', ini + (u if AT else 0))
        x = tom(ab[i0].le(), k)
        if ano == 'est': x = placar(x, t - EST - 1.35, t - GOL)
        elif ano: im = Image.fromarray(np.clip(x, 0, 255).astype(np.uint8)); texto(ImageDraw.Draw(im), (52, 380), ano, fo(BOLD, 52), (255, 240, 200)); x = np.asarray(im).astype(np.float32)
        if nome[0] == 'O' and ini < 11: pass
    return x
_ft = None
def quad_ps(t):                                                                 # um quadro da página 201 (1920×1080)
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(0, t - T201):.3f}', '-i', PS, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout; return np.frombuffer(b, np.uint8).reshape(1080, 1920, 3).astype(np.float32)
C02 = None
if os.environ.get('C02'): C02 = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.environ['C02'], '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout, np.uint8).reshape(1080, 1920, 3).astype(np.float32)
T201 = float(os.environ.get('T201', '36.3'))
def FOTO():
    global _ft
    if _ft is None: _ft = quad_ps(float(os.environ.get('TFOTO', '45')))[:, 420:1500]
    return _ft
def main():
    N = int(min(DUR, TRAVA + .35) * FPS); ps = None; congela = None
    if AT: idx = [int(a * FPS) for a in AT]
    else:
        idx = range(int(os.environ.get('DE', '0')), min(N, int(os.environ.get('ATE', '999999')))); enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE); ps = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', PS, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); n201 = round(T201 * FPS); buf = None
    folhas = []
    for n in idx:
        t = n / FPS; i0 = max([-1] + [i for i, c in enumerate(CORTES) if c[0] <= t + 1e-6]); c = CORTES[i0] if i0 >= 0 else None; nome = c[1] if c else ''; pq = None
        if nome in ('PS1', 'PSV'):
            if AT: pq = quad_ps(t)
            else:
                while n201 <= n: b = ps.stdout.read(1920 * 1080 * 3); buf = np.frombuffer(b, np.uint8).reshape(1080, 1920, 3).astype(np.float32) if len(b) == 1920 * 1080 * 3 else buf; n201 += 1
                pq = buf
        if nome == 'PS1': o = pq                                                 # fora da fita: a vida real, tela cheia
        else:
            if c is None: x = np.zeros((H, W, 3), np.float32); x[:] = (24, 40, 200) if t > .35 else 0
            elif nome == 'PSV': x = np.asarray(Image.fromarray(pq[:, 240:1680].astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32); x = tom(x, 'v')
            else: x = quadro(t, i0, c[0], c, None)
            sujo = .04 + .05 * (hs(int(t * 1.7)) > .8)
            if t < .35: sujo = .9
            elif t < 1.5: sujo = .10
            for tr in (1.5, INV, VOL): sujo = max(sujo, .85 * max(0, 1 - abs(t - tr) / .16))
            if INV < t < VOL: sujo = max(sujo, .22 + .3 * (hs(int(t * 9)) > .75))
            puxa = 0
            if t > MASC:                                                            # a fita mastiga: engasga, dobra, trava, e a luz vai comendo tudo até sobrar um retângulo branco
                m = (t - MASC) / (TRAVA - MASC); puxa = min(1, m * 1.6); sujo = max(sujo, .16 + .5 * min(1, m) * (hs(int(t * 11)) > .4))
                if congela is None or (m < .62 and hs(int(t * 7)) > .45): congela = x.copy()
                x = np.roll(congela, int((hs(int(t * 13)) - .5) * 180 * min(1, m)) + int(t * 400 * m) * (m > .35 and m < .75), 0); b = s(.55, .95, m); x = x * (1 - b) + np.array([246, 246, 242]) * b; sujo *= 1 - s(.8, 1, m); puxa *= 1 - s(.8, 1, m)
            it = []
            if .5 < t < 5 and not (t < 1.4 and int(t * 4) % 2): it.append(((40, 34), 'PLAY ►', 'la'))
            if .5 < t < MASC and nome not in ('MAPA', 'JORNAL') and not INV - .1 < t < VOL: it.append(((600, 34), f'SP 0:00:{int(t):02d}', 'ra'))
            if t < 5 and t > .5: it.append(((40, 424), 'FITA 14', 'la'))
            if it: x = osd(x, it)
            if t <= TRAVA: x = fita(x, t, sujo, puxa)
            o = tubo(x)
            k = s(TRAVA - .30, TRAVA + .05, t)                                        # assenta no 1º quadro da cena 2: o mesmo tubo, branco e limpo
            if k > 0 and C02 is not None: o = o * (1 - k) + C02 * k
        o = np.clip(o, 0, 255).astype(np.uint8)
        if AT: folhas.append(Image.fromarray(o).resize((640, 360)))
        else: enc.stdin.write(o.tobytes())
    if AT:
        c = 5; l = -(-len(folhas) // c); S = Image.new('RGB', (c * 640, l * 360)); [S.paste(q, (i % c * 640, i // c * 360)) for i, q in enumerate(folhas)]; S.resize((c * 420, l * 236)).save(OUT, quality=88)
    else: enc.stdin.close(); enc.wait(); print('ok', N)
main()
