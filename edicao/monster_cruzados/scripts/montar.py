"""Edição "Absolute Monster" com escudos.

0.00–4.73  Irmandade (I.F.C.)  🤢🤮
4.73–9.40  Coventry (CRCC)     🤢🤮
9.40–14.10 Arlon               🤢🤮
14.10–19.20 Cruzados (HUMAN)   😇
19.20–fim  fotos dos Cruzados, tela cheia

Mantém o medidor da esquerda, a barra e o áudio do vídeo original;
troca só o painel da direita (x >= 412). O flash vermelho do original
é medido quadro a quadro e reaplicado por cima do painel novo.

uso: python3 montar.py VIDEO_ORIGINAL PASTA_IMAGENS SAIDA.mp4
"""
import math
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

VID, IMGS, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
W = H = 720
FPS = 30
PX = 412                      # início do painel da direita
PW = W - PX
CUTS = [0.0, 4.7333, 9.4, 14.1, 19.2]
END = 31.0

U = IMGS.rstrip("/") + "/"
ESC = {
    "ifc": U + "1fd87e39-image.png",
    "crcc": U + "d74d027a-image.png",
    "arlon": U + "d7b16a36-image.png",
    "cruz": U + "e8333c43-image.png",
}
FOTOS = [U + "e12e76c2-image.png", U + "91441ccd-image.png",
         U + "3c9afa61-image.png", U + "b609b805-image.png"]

EMOJI_FONT = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)


def emoji(ch, size):
    im = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=EMOJI_FONT, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((size, round(size * im.height / im.width)), Image.LANCZOS)


def tirar_fundo_branco(im, tol=40):
    """Fundo branco -> transparente, só a parte ligada às bordas."""
    im = im.convert("RGBA")
    rgb = im.convert("RGB")
    w, h = im.size
    for p in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1),
              (w // 2, 0), (w // 2, h - 1), (0, h // 2), (w - 1, h // 2)]:
        ImageDraw.floodfill(rgb, p, (255, 0, 255), thresh=tol)
    a = np.array(rgb)
    mask = (a[..., 0] == 255) & (a[..., 1] == 0) & (a[..., 2] == 255)
    arr = np.array(im)
    arr[..., 3] = np.where(mask, 0, 255)
    out = Image.fromarray(arr)
    # borda suave
    al = out.getchannel("A").filter(ImageFilter.GaussianBlur(1.2))
    out.putalpha(al)
    return out.crop(out.getbbox())


def preparar(path, branco):
    im = Image.open(path).convert("RGBA")
    if im.getchannel("A").getextrema()[0] < 250:   # já tem transparência
        return im.crop(im.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox())
    if branco:
        return tirar_fundo_branco(im)
    bb = im.convert("L").point(lambda v: 255 if v > 25 else 0).getbbox()
    return im.crop(bb)


def caber(im, mw, mh):
    s = min(mw / im.width, mh / im.height)
    return im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)


ESCUDOS = {
    "ifc": caber(preparar(ESC["ifc"], True), 270, 400),
    "crcc": caber(preparar(ESC["crcc"], False), 250, 420),
    "arlon": caber(preparar(ESC["arlon"], False), 270, 420),
    "cruz": caber(preparar(ESC["cruz"], True), 290, 400),
}
NOJO = [emoji("🤢", 118), emoji("🤮", 118)]
ANJO = emoji("😇", 150)


def ease_back(x):
    x = min(max(x, 0.0), 1.0)
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def fundo(kind, tl):
    if kind == "bom":
        # glow celestial
        y, x = np.mgrid[0:H, 0:PW]
        d = np.sqrt((x - PW / 2) ** 2 + ((y - 280) * 0.8) ** 2) / 380
        d = np.clip(d, 0, 1)
        top = np.array([255, 252, 235], float)
        bot = np.array([150, 200, 245], float)
        arr = top * (1 - d[..., None]) + bot * d[..., None]
        bg = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
        # raios girando
        ray = Image.new("L", (PW, H), 0)
        dr = ImageDraw.Draw(ray)
        cx, cy = PW / 2, 280
        for i in range(12):
            a0 = math.radians(i * 30 + tl * 12)
            a1 = a0 + math.radians(11)
            pts = [(cx, cy), (cx + 900 * math.cos(a0), cy + 900 * math.sin(a0)),
                   (cx + 900 * math.cos(a1), cy + 900 * math.sin(a1))]
            dr.polygon(pts, fill=60)
        ray = ray.filter(ImageFilter.GaussianBlur(6))
        bg.paste(Image.new("RGBA", (PW, H), (255, 255, 255, 255)), (0, 0), ray)
        return bg
    # ruim: preto com vinheta verde-vômito
    y, x = np.mgrid[0:H, 0:PW]
    d = np.sqrt((x - PW / 2) ** 2 + ((y - 280) * 0.8) ** 2) / 330
    d = np.clip(d, 0, 1)
    g = (1 - d) ** 2
    arr = np.stack([g * 40, g * 70, g * 10], -1)
    return Image.fromarray(arr.astype(np.uint8)).convert("RGBA")


FUNDO_RUIM = fundo("ruim", 0)


def painel(seg, tl):
    nome = ["ifc", "crcc", "arlon", "cruz"][seg]
    bom = nome == "cruz"
    bg = fundo("bom", tl) if bom else FUNDO_RUIM.copy()
    esc = ESCUDOS[nome]
    # entrada do escudo: pop de escala + flutuação leve
    s = 0.6 + 0.4 * ease_back(tl / 0.45)
    s *= 1 + 0.025 * math.sin(tl * 2.2)
    e = esc.resize((max(1, round(esc.width * s)), max(1, round(esc.height * s))), Image.LANCZOS)
    cy = 265 + (5 * math.sin(tl * 1.7) if bom else 0)
    if not bom:   # tremidinha de nojo
        dx = 2.5 * math.sin(tl * 23)
    else:
        dx = 0
    if bom:
        glow = Image.new("RGBA", bg.size, (0, 0, 0, 0))
        gl = e.getchannel("A").filter(ImageFilter.GaussianBlur(14))
        gx, gy = round(PW / 2 - e.width / 2), round(cy - e.height / 2)
        glow.paste(Image.new("RGBA", e.size, (255, 240, 170, 255)), (gx, gy), gl)
        bg = Image.alpha_composite(bg, glow)
        bg = Image.alpha_composite(bg, glow)
    bg.alpha_composite(e, (round(PW / 2 - e.width / 2 + dx), round(cy - e.height / 2)))

    # emojis
    t_in = tl - 0.55
    if t_in > 0:
        k = ease_back(t_in / 0.35)
        if bom:
            em = ANJO
            sc = max(0.01, k) * (1 + 0.05 * math.sin(tl * 3))
            ee = em.resize((max(1, round(em.width * sc)), max(1, round(em.height * sc))), Image.LANCZOS)
            yy = 590 + 6 * math.sin(tl * 2.4)
            bg.alpha_composite(ee, (round(PW / 2 - ee.width / 2), round(yy - ee.height / 2)))
        else:
            for i, em in enumerate(NOJO):
                ki = ease_back((t_in - 0.18 * i) / 0.35) if t_in - 0.18 * i > 0 else 0
                if ki <= 0:
                    continue
                ang = 8 * math.sin(tl * 6 + i * 2)
                sc = ki * (1 + 0.06 * math.sin(tl * 5 + i))
                ee = em.resize((max(1, round(em.width * sc)), max(1, round(em.height * sc))), Image.LANCZOS)
                ee = ee.rotate(ang, resample=Image.BICUBIC, expand=True)
                cx = PW / 2 + (-72 if i == 0 else 72)
                yy = 600 + 7 * math.sin(tl * 4 + i * 1.5)
                bg.alpha_composite(ee, (round(cx - ee.width / 2), round(yy - ee.height / 2)))
    return bg.convert("RGB")


# --- fotos finais (tela cheia, crossfade + zoom lento) ---
def quadrada(path):
    im = Image.open(path).convert("RGB")
    s = min(im.size)
    l, t = (im.width - s) // 2, (im.height - s) // 2
    return im.crop((l, t, l + s, t + s)).resize((900, 900), Image.LANCZOS)


FOTOS_Q = [quadrada(p) for p in FOTOS]
T0 = CUTS[4]
DUR_F = (END - T0) / len(FOTOS_Q)
XF = 0.45


def kb(im, k, i):
    z = 1.0 + 0.12 * k
    sz = 900 / (900 / W * 1.0) / z  # tamanho do recorte em px da fonte
    sz = 900 / z
    dx = (i % 2 * 2 - 1) * 25 * k
    cx, cy = 450 + dx, 450 - 15 * k
    box = (cx - sz / 2, cy - sz / 2, cx + sz / 2, cy + sz / 2)
    return im.resize((W, H), Image.BICUBIC, box=box)


def foto_frame(t):
    tt = t - T0
    i = min(int(tt / DUR_F), len(FOTOS_Q) - 1)
    loc = tt - i * DUR_F
    k = (loc + XF) / (DUR_F + XF)
    cur = kb(FOTOS_Q[i], k, i)
    if i > 0 and loc < XF:
        prev = kb(FOTOS_Q[i - 1], (DUR_F + loc + XF) / (DUR_F + XF), i - 1)
        cur = Image.blend(prev, cur, loc / XF)
    if tt < XF:  # entrada a partir do último quadro do medidor fica a cargo do chamador
        pass
    return cur


# --- leitura do original ---
def ler_frames():
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", VID, "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)


frames = list(ler_frames())
N = round(END * FPS)
while len(frames) < N:
    frames.append(frames[-1])

# referência limpa de cada segmento (1,3 s depois do corte) para medir o flash
RED = np.array([255, 0, 0], float)
refs = [frames[min(len(frames) - 1, round((c + 1.3) * FPS))].astype(float) for c in CUTS[:4]]


def alpha_flash(f, seg):
    R = refs[seg][60:, :330]
    F = f[60:, :330].astype(float)
    d = (RED - R)
    a = ((F - R) * d).sum() / max((d * d).sum(), 1)
    a = float(np.clip(a, 0, 1))
    return 0.0 if a < 0.04 else a


enc = subprocess.Popen(
    ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
     "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", VID,
     "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium",
     "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
     "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)

ultimo = None
for n in range(N):
    t = n / FPS
    if t < T0:
        seg = max(i for i in range(4) if CUTS[i] <= t + 1e-6)
        f = frames[n].copy()
        pan = np.asarray(painel(seg, t - CUTS[seg]), float)
        a = alpha_flash(frames[n], seg)
        pan = pan * (1 - a) + RED * a
        f[:, PX:] = pan.astype(np.uint8)
        ultimo = f
        out = f
    else:
        img = np.asarray(foto_frame(t))
        tt = t - T0
        if tt < 0.35:  # flash branco na virada
            w = 1 - tt / 0.35
            img = (img * (1 - w) + 255 * w).astype(np.uint8)
        out = img
    enc.stdin.write(np.ascontiguousarray(out).tobytes())
    if n % 90 == 0:
        print(f"{t:5.1f}s", flush=True)
enc.stdin.close()
enc.wait()
print("ok", OUT)
