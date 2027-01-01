#!/usr/bin/env python3
"""Tela de jogo de luta 2.5D (Igor x Phantom): quadro 3D (videos/347-jogo-luta, 960x540) + placar em pixel do logo_batalha.py (480x270).
Uso: python3 tools/jogo_luta.py <quadro.png> lib/fonts <saida.png>"""
import os, sys
import numpy as np
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); quadro, fontes, saida = sys.argv[1:4]
fonte = open(os.path.join(AQUI, 'logo_batalha.py'), encoding='utf-8').read(); corte = fonte.index('# ── letra talhada'); ini = fonte.index('def placar(T):'); fim = fonte.index('\nK, NR = ')
placar = '\n'.join(l for l in fonte[ini:fim].split('\n') if 'EM BREVE' not in l and 'EM_BREVE' not in l).replace("pixel(T, 'VS', 240, 19,", "pixel(T, '87', 240, 19,")
sys.argv = ['logo_batalha.py', quadro, fontes, os.path.dirname(os.path.abspath(saida))]
g = {'__name__': 'placar', '__file__': os.path.join(AQUI, 'logo_batalha.py')}
# o fundo do script é 480x270: entra uma cópia reduzida só pra ele carregar; o quadro de verdade fica em 960x540
orig = Image.open; Image.open = lambda p, *a, **k: orig(p, *a, **k).convert('RGB').resize((480, 270), 0) if p == quadro else orig(p, *a, **k)
exec(compile(fonte[:corte] + '\n' + placar, 'placar', 'exec'), g); Image.open = orig
T = g['Tela'](); g['placar'](T); px, xx, yy, deg, W = g['pixel'], g['xx'], g['yy'], g['degrade'], 480
px(T, 'ROUND 1', 240, 56, '', al='c', grad=['#ffffff', '#ffe27a', '#ffae2a'])
for lado, u0, c in ((-1, .62, ['#d8ffb0', '#5fd83a', '#0e6a34']), (1, 1.0, ['#ffe0c0', '#ff4a2a', '#7a0c14'])):      # especial, embaixo
    x = xx if lado < 0 else W - 1 - xx; inc = 262 - yy; d = lambda m: (x >= 24 + inc + m) & (x < 150 + inc - m) & (yy >= 252 + m) & (yy < 262 - m)
    T.pinta(d(-2), '#12050a'); T.pinta(d(0), '#f4f0e0'); T.pinta(d(1), '#2a0a10'); T.pinta(d(1) & ((x - 24 - inc) / 126 < u0), deg(c, 252, 262, 6))
    for k in (1, 2): T.pinta(d(1) & (x - 24 - inc == 42 * k), '#12050a')
px(T, 'ESPECIAL', 34, 239, '#ffffff'); px(T, 'MÁXIMO!', 446, 239, '', al='d', grad=['#ffffff', '#ffe27a', '#ff7a1c'])
b = np.asarray(Image.open(quadro).convert('RGB')).astype(float) / 255; hh, ww = b.shape[:2]; Y = np.arange(hh)[:, None, None] / hh
b = np.clip(b * 1.30, 0, 1) ** .92; b = b * np.array([1.03, 1.0, .98]); b = (b * 255).clip(0, 255).astype(np.uint8)
im = Image.fromarray(b).resize((1920, 1080), 0); h = Image.fromarray(np.dstack([T.c.clip(0, 255), T.a * 255]).astype(np.uint8), 'RGBA').resize((1920, 1080), 0); im.paste(h, (0, 0), h); im.save(saida)
