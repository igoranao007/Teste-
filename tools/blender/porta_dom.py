"""A PORTA DA SALA DO DOM e o corredor que chega nela (EP2, Parte 2 v3). Tudo modelado aqui.
eixos da CENA, com a porta no plano z = 0: x largura, y altura, +z = lado da sala, −z = corredor. A folha corre pra dentro da parede (x +).
uso: python tools/blender/porta_dom.py <pasta>  → folha.glb, batente.glb, corredor.glb"""
import sys, os
PASTA = sys.argv[-1]; os.makedirs(PASTA, exist_ok=True); F = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'casa_phantom.py')).read()
cab, resto = F.split("# ───────── peças", 1); defs = resto[:resto.index('def toras(')]; junta = F[F.index('# ═══ junta por material'):]
def chapa(c0, c1, c2):
    def f(a, r):
        a[..., :3] = hx(c0); ruido(a, r, 90, [c1, c0], 9); H, W = a.shape[:2]
        for _ in range(9): x, y = r.randint(W), r.randint(H); n = 2 + r.randint(6); a[y:min(H, y + n), x:x + 1 + r.randint(2), :3] = hx(c2)
    return f
def faixa(a, r):
    H, W = a.shape[:2]
    for i in range(H):
        for j in range(W): a[i, j, :3] = hx('#c89a20' if ((i + j) // 8) % 2 else '#17171a')
    ruido(a, r, 46, ['#4a3c1c', '#2a2420'], 5)
def mao(a, r):
    a[..., :3] = hx('#201408'); c = hx('#ffb040'); a[1, 1:31, :3] = a[30, 1:31, :3] = c * .6; a[1:31, 1, :3] = a[1:31, 30, :3] = c * .6
    a[15:25, 10:21, :3] = c; a[25:28, 12:19, :3] = c
    for x, y in ((10, 7), (13, 5), (16, 5), (19, 8)): a[y:16, x:x + 2, :3] = c
    for k in range(5): a[17 + k:19 + k, 9 - k // 1:11 - k, :3] = c
for parte in ('folha', 'batente', 'corredor'):
    G = {'__name__': 'x'}; sys.argv[-1] = os.path.join(PASTA, parte + '.glb'); exec(cab, G); G.update(chapa=chapa, faixa=faixa, mao=mao); [g.__globals__.update({k: G[k] for k in ('hx', 'ruido')}) for g in (chapa, faixa, mao)]
    exec('''
UV = lambda bm: bm.loops.layers.uv.get('uv') or bm.loops.layers.uv.new('uv')
mat('aco', im=img('aco', 64, 64, chapa('#4c5262', '#3e4454', '#2a2c36')), dens=.9); mat('claro', im=img('claro', 32, 32, chapa('#6e7688', '#5c6476', '#343846')), dens=1.2); mat('escuro', '#1c1f28'); mat('ferrugem', im=img('ferr', 32, 32, chapa('#5a3a28', '#4a2c1e', '#7a4a2c')), dens=1.5)
mat('faixa', im=img('faixa', 64, 16, faixa), dens=0); mat('leitor_brilho', im=img('mao', 32, 32, mao), dens=0); mat('vidro_brilho', '#ffb088'); mat('aviso_brilho', '#ff3020'); mat('luz_brilho', '#cfe0ff'); mat('caixa', '#4a5a3c'); mat('caixa2', '#5c6c4c'); mat('lencol', '#b8bcb4'); mat('sangue', '#5a0c0a'); mat('cabo', '#121318')
mat('chao', im=img('chao', 64, 64, chapa('#30343f', '#282b35', '#1c1e26')), dens=.8); mat('grade', im=img('grade', 16, 16, lambda a, r: (a[..., :3].fill(.10), a[::4, :, :3].fill(.26), a[:, ::4, :3].fill(.26))), dens=2.4)
''' + defs + {'folha': '''
W, H = 1.36, 2.36
caixa('aco', (W, H, .070), (0, H / 2, 0), bis=.012, seg=(3, 4, 1))
for s in (1, -1):
    for y, h in ((.44, .50), (1.02, .46)): caixa('claro', (W - .22, h, .02), (0, y, s * .042), bis=.010); [torno('escuro', [(.016, 0), (.012, .010)], (x, yy, s * .050), r=(s * PI / 2, 0, 0), n=6) for x in (-.50, .50) for yy in (y - h / 2 + .05, y + h / 2 - .05)]
    placa('faixa', W - .02, .13, (0, .10, s * .0365), r=(0, 0 if s > 0 else PI, 0)); placa('faixa', W - .02, .08, (0, 2.26, s * .0365), r=(0, 0 if s > 0 else PI, 0))
    torno('claro', [(.205, 0), (.215, .012), (.205, .030), (.165, .034), (.160, .0)], (0, 1.68, s * .036), r=(s * PI / 2, 0, 0), n=18)
    for i in range(8): a = i * PI / 4 + PI / 8; torno('escuro', [(.013, 0), (.010, .010)], (.187 * math.cos(a), 1.68 + .187 * math.sin(a), s * .068), r=(s * PI / 2, 0, 0), n=6)
    caixa('claro', (.05, .62, .045), (-.52, 1.55, s * .058), bis=.010); caixa('escuro', (.07, .05, .05), (-.52, 1.30, s * .052)); caixa('escuro', (.07, .05, .05), (-.52, 1.80, s * .052))
    for x, y, a in ((.30, 1.32, .5), (.22, 1.28, .5), (.38, 2.05, -.3)): caixa('ferrugem', (.24, .012, .004), (x, y, s * .037), r=(0, 0, a))
torno('vidro_brilho', [(.163, -.004), (.163, .004)], (0, 1.68, 0), r=(PI / 2, 0, 0), n=18)
''', 'batente': '''
A, B = .68, 2.36
for q in (1, -1):
    caixa('escuro', (.17, B + .16, .40), (q * (A + .085), (B + .16) / 2, -.0), bis=.02, seg=(1, 3, 1))
    for s in (1, -1): caixa('claro', (.10, B - .1, .02), (q * (A + .085), B / 2, s * .205), bis=.006); [torno('escuro', [(.018, 0), (.013, .012)], (q * (A + .085), y, s * .214), r=(s * PI / 2, 0, 0), n=6) for y in (.25, .80, 1.95)]
caixa('escuro', (2 * A + .34, .26, .44), (0, B + .13, 0), bis=.02); caixa('claro', (2 * A + .10, .12, .02), (0, B + .13, .225), bis=.006); caixa('claro', (2 * A + .10, .12, .02), (0, B + .13, -.225), bis=.006)
for s in (1, -1): caixa('escuro', (.22, .09, .06), (0, B + .30, s * .16), bis=.01); caixa('aviso_brilho', (.16, .05, .02), (0, B + .30, s * .198))
caixa('grade', (2 * A, .02, .40), (0, .008, 0))
for s in (1, -1):
    X = 1.02; caixa('claro', (.22, .32, .05), (X, 1.18, s * .125), bis=.012); placa('leitor_brilho', .15, .19, (X, 1.20, s * .1525), r=(0, 0 if s > 0 else PI, 0)); caixa('escuro', (.15, .02, .03), (X, 1.055, s * .148)); tubo('cabo', [(X, 1.34, s * .12), (X, 1.9, s * .115), (X - .05, B + .1, s * .115), (X - .30, B + .12, s * .16)], .014, 5)
''', 'corredor': '''
L_, W, H = 13.0, 2.4, 2.9; Z0 = -.10; zc = Z0 - L_ / 2
caixa('chao', (W, .10, L_), (0, -.05, zc), seg=(2, 1, 13)); caixa('escuro', (W, .10, L_), (0, H + .05, zc), seg=(1, 1, 8))
for q in (1, -1):
    caixa('aco', (.10, H, L_), (q * (W / 2 + .05), H / 2, zc), seg=(1, 3, 13))
    for i in range(7): z = Z0 - .95 - i * 1.95; caixa('escuro', (.16, H, .16), (q * (W / 2 - .06), H / 2, z), bis=.02); caixa('claro', (.06, .10, 1.55), (q * (W / 2 - .02), 1.02, z - .97), bis=.01) if i < 6 else None; caixa('claro', (.03, .62, 1.30), (q * (W / 2 - .008), 1.75, z - .97), bis=.012) if (i + (q > 0)) % 2 and i < 6 else None
for i in range(7): caixa('escuro', (W, .16, .16), (0, H - .07, Z0 - .95 - i * 1.95), bis=.02)
for q in (1, -1): caixa('aco', (.54, H, .03), (q * .94, H / 2, -.115), seg=(1, 3, 1))
caixa('aco', (1.40, H - 2.36, .03), (0, (H + 2.36) / 2, -.115))
# cano, eletrocalha e fio solto
for x, r_, m in ((-.92, .055, 'ferrugem'), (-.76, .035, 'claro'), (.95, .045, 'claro')): tubo(m, [(x, H - .22, Z0), (x, H - .22, Z0 - L_ + .1)], r_, 7); [torno('escuro', [(r_ + .02, -.03), (r_ + .02, .03)], (x, H - .22, Z0 - .4 - k * 1.95), r=(PI / 2, 0, 0), n=8) for k in range(6)]
caixa('claro', (.26, .05, L_ - .3), (.55, H - .18, zc))
for x0, z0, dy in ((.50, -3.3, .75), (.62, -3.6, .55), (-.80, -7.6, .9)): tubo('cabo', [(x0, H - .2, z0), (x0 + .05, H - .2 - dy * .6, z0 + .06), (x0 + .02, H - .2 - dy, z0 + .20), (x0 + .10, H - .28 - dy * .9, z0 + .34)], .012, 5)
# luminárias: uma na frente da porta, uma caída
for z in (-1.7, -5.6, -9.6): caixa('escuro', (.90, .07, .26), (0, H - .04, z), bis=.01); caixa('luz_brilho', (.78, .02, .16), (0, H - .085, z))
# grade no chão, com cano embaixo
caixa('grade', (.62, .015, L_ - 1.0), (0, .006, zc)); [caixa('claro', (.03, .02, L_ - 1.0), (q * .325, .010, zc)) for q in (1, -1)]
# placa do teto caída, entulho
caixa('claro', (1.0, .03, .62), (.72, .33, -4.05), r=(.12, .35, -.62)); 
for i in range(26): e = .03 + .09 * R(); caixa(('chao', 'claro', 'aco')[i % 3], (e * 1.5, e, e), (.35 + .8 * R(), e / 2, -3.4 - 1.5 * R()), r=(0, R() * 3, R() * .4))
# maca encostada e caixas de socorro: o hospital improvisado
M = TM((-.80, 0, -6.6), (0, .05, 0)); caixa('claro', (.62, .04, 1.86), (0, .50, 0), M=M); almofada('caixa', (.60, .12, 1.80), (0, .58, 0), M=M); almofada('lencol', (.64, .06, 1.10), (.01, .655, .28), M=M); caixa('sangue', (.22, .006, .30), (.10, .688, .10), r=(0, .4, 0), M=M)
for x in (-.27, .27):
    for z in (-.8, .8): tubo('claro', [(x, .05, z), (x, .50, z)], .016, 5, M=M); torno('cabo', [(.045, -.015), (.045, .015)], (x, .045, z), r=(0, 0, PI / 2), n=9, M=M)
for x, y, z, a in ((.90, 0, -2.0, .1), (.92, 0, -2.75, -.05), (.90, .32, -2.35, .2), (-.92, 0, -4.6, .0), (.92, 0, -8.6, .1), (.90, .32, -8.62, -.12)): caixa('caixa', (.36, .30, .60), (x, y + .15, z), r=(0, a, 0), bis=.012); caixa('caixa2', (.38, .03, .62), (x, y + .27, z), r=(0, a, 0)); caixa('lencol', (.004, .10, .10), (x - math.copysign(.182, x), y + .15, z), r=(0, a, 0))
# rastro: arrastaram alguém por aqui
for i in range(9): caixa('sangue', (.05 + .05 * R(), .004, .16 + .30 * R()), (-.42 + .10 * math.sin(i), .003, -5.4 + i * .52), r=(0, .3 * math.sin(i * 2), 0))
# fundo: porta do elevador, entreaberta, com a luz de fora
Z = Z0 - L_; caixa('aco', (W, H, .1), (0, H / 2, Z - .35)); [caixa('claro', (.62, 2.3, .06), (q * .44, 1.15, Z + .02), bis=.012) for q in (1, -1)]; caixa('escuro', (W, .60, .16), (0, 2.6, Z + .02)); [caixa('escuro', (.46, H, .16), (q * .98, H / 2, Z + .02)) for q in (1, -1)]; caixa('aviso_brilho', (.30, .09, .02), (0, 2.5, Z + .11)); caixa('luz_brilho', (.24, 2.2, .01), (0, 1.12, Z - .28))
'''}[parte] + junta, G)
