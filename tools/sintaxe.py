#!/usr/bin/env python3
"""Checagem de sintaxe OBRIGATÓRIA antes de qualquer QA/render: lib/*.js, tools/*.mjs e o <script type="module"> de cada plano.
(registro #29: um comentário // inserido no meio de uma linha derrubou um plano inteiro — duas vezes)"""
import glob, re, subprocess, sys, tempfile, os
ruins = 0
alvos = sorted(glob.glob('lib/*.js') + glob.glob('tools/*.mjs'))
for f in alvos:
    r = subprocess.run(['node', '--check', f], capture_output=True, text=True)
    if r.returncode: ruins += 1; print('✗', f, r.stderr.strip().splitlines()[:3])
with tempfile.TemporaryDirectory() as d:
    for f in sorted(glob.glob('videos/*/index.html')):
        m = re.search(r'<script type="module">(.*?)</script>', open(f).read(), re.S)
        if not m: continue
        p = os.path.join(d, 'x.mjs'); open(p, 'w').write(m.group(1))
        r = subprocess.run(['node', '--check', p], capture_output=True, text=True)
        if r.returncode: ruins += 1; print('✗', f, r.stderr.strip().splitlines()[:3])
# registro (01/12, cena 71 v2): um comentário // no MEIO da linha engoliu código VÁLIDO (a sintaxe passava, a cena quebrava).
# Procura, nos <script> dos planos e em lib/, código depois de um // (ex.: "...;   // comentário x.y(1); z = 2;")
# já existiam em cenas ENTREGUES/aprovadas (achados em 01/12; relatados ao diretor, não corrigidos sem autorização):
CONHECIDOS = ["F.telaCodigo(pc, t); I.pose(t, { R: dd(0, .05 - desce",          # 55: I.animar(t) engolido
              "if (false && mao > 0 && puxa <= 0) {",                             # 68: bloco desligado (sem efeito)
              "const h = osso(Dom, 'spine.005'); Dom.olhos.position.copy(h)"]     # 70 v2: Dom.olhos.rotation.y = ry engolido
def engolido(texto):
    achados = []
    for n, l in enumerate(texto.split('\n'), 1):
        s = re.sub(r"'(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"|`[^`]*`", "''", l)
        i = s.find('//')
        if i < 0 or s[:i].strip() == '' or s[max(0, i - 1)] == ':': continue
        resto = s[i + 2:]
        if re.search(r"\w[\w.]*\([^)]*\)\s*;|\b[A-Za-z_]\w*(\.\w+)*\s*=[^=>].*;", resto): achados.append((n, l.strip()[:140]))
    return achados
for f in sorted(glob.glob('lib/*.js') + glob.glob('videos/*/index.html')):
    t = open(f).read()
    if f.endswith('.html'):
        m = re.search(r'<script type="module">(.*?)</script>', t, re.S); t = m.group(1) if m else ''
    for n, l in engolido(t):
        if any(k in l for k in CONHECIDOS): print('· (conhecido, cena já aprovada — não mexer sem o diretor)', f, l[:90]); continue
        ruins += 1; print('✗ código depois de // (engolido?)', f, n, l)
print('✓ sintaxe ok' if not ruins else f'⚠ {ruins} arquivo(s) com erro de sintaxe'); sys.exit(1 if ruins else 0)
