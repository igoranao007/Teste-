# METALIS MONSTRO — corpo do "Glutton Demon" (OpenGameArt, CC0) repintado com o pelo azul, a pele e a luva do Metalis; dentes, espinhos e trapos novos.
#   python -I tools/blender/metalis_monstro.py <glutton_final_0.blend> <pasta de saída>
import bpy, sys, json, base64, math
import numpy as np
src, out = sys.argv[-2:]; rng = np.random.default_rng(7)
bpy.ops.wm.open_mainfile(filepath=src, use_scripts=False)
o = bpy.data.objects['glutton.lopoly']; a = bpy.data.objects['glutton_armature']; a.data.pose_position = 'REST'; bpy.context.view_layer.update()
me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; me.calc_loop_triangles(); MW = np.array(o.matrix_world)
co = np.array([v.co for v in me.vertices]) @ MW[:3, :3].T + MW[:3, 3]; n = len(co); uvl = np.array([l.uv for l in me.uv_layers['UVMap'].data])
OS = [b.name for b in a.data.bones if b.use_deform]; VG = [g.name for g in o.vertex_groups]; W = np.zeros((n, len(OS)))
for v in me.vertices:
    for g in v.groups:
        if VG[g.group] in OS: W[v.index, OS.index(VG[g.group])] = g.weight
W /= W.sum(1, keepdims=True).clip(1e-6); AM = np.array(a.matrix_world); H0 = np.array([(AM @ np.array([*a.data.bones[b].head_local, 1]))[:3] for b in OS]); T0 = np.array([(AM @ np.array([*a.data.bones[b].tail_local, 1]))[:3] for b in OS])
im = bpy.data.images['gluttonPaint.png']; IW, IH = im.size; px = np.array(im.pixels[:]).reshape(IH, IW, 4)[:, :, :3]
TR = np.array([t.vertices for t in me.loop_triangles]); TL = np.array([t.loops for t in me.loop_triangles])
par = np.arange(n)
def f(x):
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
for t in TR: par[f(t[0])] = f(t[1]); par[f(t[1])] = f(t[2])
raiz = np.array([f(i) for i in range(n)]); ids, cont = np.unique(raiz, return_counts=True); corpo = raiz == ids[cont.argmax()]
fang = np.zeros(n, bool); unha = np.zeros(n, bool)
for i in ids:
    m = raiz == i
    if m[corpo].any(): continue
    (fang if co[m][:, 1].min() < -2 else unha)[m] = True
N = np.zeros((n, 3)); fn = np.cross(co[TR[:, 1]] - co[TR[:, 0]], co[TR[:, 2]] - co[TR[:, 0]])
for k in range(3): np.add.at(N, TR[:, k], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True).clip(1e-9)
# unha maior e mais pontuda: puxa pra longe da raiz
for i in ids:
    m = np.where((raiz == i) & unha)[0]
    if not len(m): continue
    P = co[m]; mao = P[:, 0].min() > 5.5 or P[:, 0].max() < -5.5; c = P.mean(0)
    if mao: topo = P[P[:, 2].argmax()]; d = np.array([np.sign(c[0]) * .10, -.10, -1.]); d /= np.linalg.norm(d); s = ((P - topo) @ d).clip(0); co[m] = P + np.outer(s * 1.5, d) + np.outer((s / s.max()) ** 2 * .30, [-np.sign(c[0]), -.4, 0]) + (P - c) * np.outer(1 - s / s.max(), [1, 1, 0]) * .25
    else: co[m] = P + np.outer((-(P[:, 1] - P[:, 1].max())) * .9, [0, -1, -.12])
co[:, 2] = np.maximum(co[:, 2], -4.80)
fica = ~fang[TR[:, 0]]; TR, TL = TR[fica], TL[fica]
# testa do bicho achatada: quem fica em cima da boca é a cara do Metalis
kc = (W[:, OS.index('head.001')] + W[:, OS.index('jaw')] + .55 * W[:, OS.index('head')]).clip(0, 1); sv = lambda x: (lambda q: q * q * (3 - 2 * q))(np.clip(x, 0, 1)); co[:, 0] *= 1 - kc * (.14 + .10 * sv((co[:, 2] - .9) / .8) + .40 * sv((-.9 - co[:, 2]) / 1.5)); q = kc * sv((co[:, 2] - 1.45) / 1.0); co[:, 1] += q * 2.5 * sv((-1.4 - co[:, 1]) / 2.0); co[:, 2] -= kc * (co[:, 2] - 1.6).clip(0) * .55; co[:, 1] -= kc * .16 * np.exp(-((co[:, 2] - .95) / .45) ** 2) * np.exp(-((abs(co[:, 0]) - .55) / .40) ** 2) * (co[:, 1] < -3.2)          # duas bochechas de focinho embaixo do nariz
# ═══ textura 512: por texel, posição no corpo → cor ═══
Z = 512; T = np.zeros((Z, Z, 3)); C = np.zeros((Z, Z), bool); smooth = lambda x: (lambda q: q * q * (3 - 2 * q))(np.clip(x, 0, 1))
h3 = lambda p, s, k: (lambda i, fr: sum(((np.sin((i + d) @ np.array([12.9898, 78.233, 37.719]) + k) * 43758.5453) % 1) * np.prod(np.where(np.array(d) == 1, fr, 1 - fr), axis=-1) for d in [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]))(np.floor(p * s), smooth(p * s - np.floor(p * s)))
AZ, PE, LU, BR = (np.array(c, float) for c in ((52, 84, 150), (196, 158, 126), (178, 172, 152), (104, 84, 58)))
def pinta(p, nn, w, un, lum, orig):
    b = lambda *k: sum(w[:, OS.index(q)] for q in k); g = h3(p, 1.1, 1.) * .5 + h3(p, 3.1, 2.) * .3 + h3(p, 8., 3.) * .2; fino = h3(p * np.array([5, 5, 1.2]), 2.2, 5.); x, y, z = p.T; ax = abs(x)
    cab = b('head', 'head.001', 'jaw'); bra = b('Bone.002_L.001', 'Bone.002_R.001'); ant = b('Bone.002_L.002', 'Bone.002_R.002')
    pelo = nn[:, 1] * .75 + nn[:, 2] * .55 + (g - .5) * 1.3 + .10; pelo -= b('head.001', 'jaw') * 4; pelo += bra * .35 - ant * .15
    k = smooth((pelo + .12) / .24)[:, None]; pele = PE * (.60 + .36 * g)[:, None]; ve = smooth((abs(h3(p, 1.5, 9.) - .5) - .035) / -.03)[:, None]; pele = pele * (1 - .16 * ve) + np.array([84, 44, 52]) * .16 * ve; pele *= (1 - .30 * smooth((fino - .60) / .2))[:, None]
    azul = AZ * (.72 + .42 * fino)[:, None] * (.80 + .4 * g)[:, None]; c = pele * (1 - k) + azul * k
    br = (4 * k[:, 0] * (1 - k[:, 0]))[:, None] * .5; c = c * (1 - br) + np.array([92, 26, 24]) * br          # pele rasgando na divisa
    mao = (ax > 4.6) & (w[:, [OS.index('Bone.002_L.002'), OS.index('Bone.002_R.002')]].sum(1) > .5); pun = .72 + (g - .5) * 1.5; lu = mao & (z < pun); ras = (g - .5) * 1.4; de = mao & (z < -.72 + ras * .55); fen = lu & (abs(h3(p, 1.1, 21.) - .5) < .022)
    c[lu] = (LU * (.62 + .55 * g)[:, None])[lu]; c[lu & (z > pun - .16)] *= .55; c[fen] = np.array([58, 14, 14]); c[de] = (np.array([66, 26, 26]) * (.5 + g)[:, None])[de]
    pe = z < -3.55 + (g - .5) * 1.6; c[pe] = (np.array([96, 94, 92]) * (.5 + .8 * g)[:, None])[pe]; dp = (z < -4.0) & (y < .75 + (g - .5) * 2); c[dp] = (np.array([84, 40, 36]) * (.5 + g)[:, None])[dp]
    dentro = (ax < 1.75) & (y < -1.0) & (z > -1.75) & (z < .95) & (orig[:, 2] / orig[:, 0].clip(.02) > .30) & (cab > .5); fu = smooth((y + 3.9) / 1.25)[:, None]; c[dentro] = (np.array([92, 18, 22]) * (1 - fu) + np.array([9, 2, 3]) * fu)[dentro]
    lab = (cab > .5) & ~dentro & (ax < 1.95) & (y < -2.0); dl = np.minimum(abs(z - .42 - .05 * ax), abs(z + .84 - .10 * ax) + .08); kl = (lab * smooth((.20 + (g - .5) * .34 - dl) / .22))[:, None] * .85; c = c * (1 - kl) + np.array([66, 16, 18]) * kl
    esc = lab & (z < -.9) & (z > -2.2 + 1.3 * h3(np.stack([x * 6, x * 0, x * 0], 1), 1., 31.)) & (h3(np.stack([x * 7, x * 0, x * 0], 1), 1., 33.) > .70); c[esc] = np.array([62, 9, 10])
    c[un] = (np.array([34, 26, 22]) * (.6 + 1.0 * g)[:, None])[un]; return c * np.where(un | dentro, 1, .55 + .45 * lum / .16).clip(.45, 1.35)[:, None]
lumi = px @ np.array([.3, .59, .11])
for t, l in zip(TR, TL):
    u = uvl[l] * Z; x0, y0 = np.floor(u.min(0)).astype(int) - 1; x1, y1 = np.ceil(u.max(0)).astype(int) + 1; X, Y = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1)); q = np.stack([X.ravel() + .5, Y.ravel() + .5], 1); M = np.array([u[1] - u[0], u[2] - u[0]]).T
    if abs(np.linalg.det(M)) < 1e-9: continue
    r = np.linalg.solve(M, (q - u[0]).T).T; B = np.stack([1 - r.sum(1), r[:, 0], r[:, 1]], 1); den = (B > -.001).all(1); X, Y = X.ravel() % Z, Y.ravel() % Z; use = den | ((B > -.35).all(1) & ~C[Y, X])
    if not use.any(): continue
    Bc = B.clip(0); Bc /= Bc.sum(1, keepdims=True); Bc = Bc[use]; X, Y = X[use], Y[use]; sx, sy = (X * IW // Z) % IW, (Y * IH // Z) % IH
    T[Y, X] = pinta(Bc @ co[t], Bc @ N[t], Bc @ W[t], np.repeat(unha[t[0]], len(X)), lumi[sy, sx], px[sy, sx]); C[Y[den[use]], X[den[use]]] = True
for _ in range(6):          # sobra de cor pra fora da ilha: sem risco preto na emenda
    soma = np.zeros_like(T); q = np.zeros((Z, Z))
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)): m = np.roll(C, (dy, dx), (0, 1)); soma += np.roll(T, (dy, dx), (0, 1)) * m[:, :, None]; q += m
    novo = ~C & (q > 0); T[novo] = soma[novo] / q[novo][:, None]; C |= novo
img = bpy.data.images.new('mm', Z, Z); A = np.ones((Z, Z, 4)); A[:, :, :3] = (T / 255).clip(0, 1); img.colorspace_settings.name = 'sRGB'; img.pixels = A.ravel().astype(np.float32); img.filepath_raw = out + '/metalis_monstro.png'; img.file_format = 'PNG'; img.save()
# ═══ malhas: corpo (textura) + peças por cor ═══
VP, VU, VW, VG_, IX = [], [], [], [], {}; cha = {}
def add(p, u, w, g):
    k = (p.tobytes(), u.tobytes(), g)
    if k not in cha: cha[k] = len(VP); VP.append(p); VU.append(u); VW.append(w); VG_.append(g)
    return cha[k]
IX['corpo'] = [add(co[v], uvl[l], W[v], 0) for t, l in zip(TR, TL) for v, l in zip(t, l)]
OX = OS + ['dente_c', 'dente_b']; VW = [np.r_[w, 0, 0] for w in VW]; gid = [1]; um = lambda b: np.eye(len(OX))[OX.index(b)]
def peca(nome, V, FA, w, UVs=None):
    g = gid[0]; gid[0] += 1; z = np.zeros(2); IX.setdefault(nome, []); IX[nome] += [add(np.array(V[i], float), z if UVs is None else np.array(UVs[i], float), w, g) for q in FA for i in ([q[0], q[1], q[2]] + ([q[0], q[2], q[3]] if len(q) == 4 else []))]
def dente(c, larg, h, d, w, nome, tw=0., inc=0.):          # c = raiz, h>0 desce; arredondado: raiz larga, corpo, ponta gasta
    R = [(-.34, .86, .95), (.0, 1., 1.), (.42, .80, .78), (.78, .46, .44), (1., .10, .10)]; V = []; r = np.array([math.cos(tw), math.sin(tw), 0]); fr = np.array([math.sin(tw), -math.cos(tw), 0]); up = np.array([0, 0, -np.sign(h)])
    for k, lx, ly in R:
        for j in range(6): an = j / 6 * 2 * math.pi + math.pi / 6; V.append(c + r * math.cos(an) * larg * .56 * lx + fr * (math.sin(an) * d * ly - inc * k * k) + up * abs(h) * k + r * .0)
    FA = [(i * 6 + j, i * 6 + (j + 1) % 6, i * 6 + 6 + (j + 1) % 6, i * 6 + 6 + j) for i in range(4) for j in range(6)] + [(24, 25, 26, 27), (24, 27, 28, 29)]; peca(nome, V, FA, w, [(j / 6, .03 + .94 * max(0, k)) for k, _, _ in R for j in range(6)])
arco = lambda x, y0, f: np.array([x, y0 + f * abs(x / 1.5) ** 2.3, 0])
NC, NB = 15, 14          # muito dente, fino, torto e comprido, uma fileira em cima e outra embaixo, saindo de gengiva
for i in range(NC):
    s = (i + .5) / NC * 2 - 1; x = 1.44 * s; h = .60 * (.82 + .42 * rng.random()) * (1.45 if i in (3, 11) else 1.) * (1 - .30 * abs(s) ** 3); p = arco(x, -3.80, .62) + [0, 0, .56 - .34 * abs(s) ** 2.4]; dente(p, .205 * (.9 + .25 * rng.random()), h, .105, um('dente_c'), 'dente%d' % (i % 2), tw=.62 * s + .3 * (rng.random() - .5), inc=-.16 + .10 * rng.random())
for i in range(NB):
    s = (i + .5) / NB * 2 - 1; x = 1.28 * s; h = .54 * (.80 + .45 * rng.random()) * (1.45 if i in (2, 11) else 1.) * (1 - .25 * abs(s) ** 3); p = arco(x, -3.86, .60) + [0, 0, -.88 + .34 * abs(s) ** 2.4]; dente(p, .20 * (.9 + .25 * rng.random()), -h, .105, um('dente_b'), 'dente%d' % ((i + 1) % 2), tw=.58 * s + .3 * (rng.random() - .5), inc=-.14 + .10 * rng.random())
for sg, X, y0, f_, z0, zz, b in ((1, 1.52, -3.77, .62, .60, -.34, 'dente_c'), (-1, 1.36, -3.83, .60, -.92, .34, 'dente_b')):          # gengiva
    V = []; ng = 26
    for i in range(ng + 1):
        s = i / ng * 2 - 1; c = arco(X * s, y0, f_) + [0, 0, z0 + zz * abs(s) ** 2.4]; rr = .125 + .03 * abs(math.sin(i * math.pi * 15 / ng))
        for j in range(5): an = j / 5 * 2 * math.pi; V.append(c + np.array([math.sin(.6 * s) * math.cos(an), -math.cos(.6 * s) * math.cos(an), math.sin(an) * 1.15]) * rr)
    peca('gengiva', V, [(i * 5 + j, i * 5 + (j + 1) % 5, i * 5 + 5 + (j + 1) % 5, i * 5 + 5 + j) for i in range(ng) for j in range(5)], um(b))
# espinhos azuis dele, nas costas
cos_ = corpo & (N[:, 1] * .8 + N[:, 2] * .6 > .55); ci = np.where(cos_)[0]
for x, z, L, r in ((0, 5.0, 1.9, .55), (0, 3.9, 2.4, .62), (0, 2.6, 2.3, .58), (0, 1.2, 1.7, .48), (1.35, 4.9, 1.6, .46), (-1.35, 4.9, 1.6, .46), (1.25, 3.4, 2.0, .52), (-1.25, 3.4, 2.0, .52), (1.0, 1.9, 1.5, .42), (-1.0, 1.9, 1.5, .42)):
    i = ci[np.argmin((co[ci][:, 0] - x) ** 2 * 1.5 + (co[ci][:, 2] - z) ** 2 - co[ci][:, 1] * .15)]; p = co[i] - N[i] * .35; d = N[i] * .75 + np.array([x * .12, .75, .22]); d /= np.linalg.norm(d); e1 = np.cross(d, [1, 0, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(d, e1); V = []
    for k, q, cv in ((0, 1., 0), (.4, .72, .05), (.75, .36, -.05), (1., .02, -.22)):
        for j in range(6): an = j / 6 * 2 * math.pi; V.append(p + d * L * k + (e1 * math.cos(an) + e2 * math.sin(an)) * r * q + np.array([0, 0, 1]) * cv * L)
    peca('espinho', V, [(i_ * 6 + j, i_ * 6 + (j + 1) % 6, i_ * 6 + 6 + (j + 1) % 6, i_ * 6 + 6 + j) for i_ in range(3) for j in range(6)], np.r_[W[i], 0, 0])
# trapos: o que sobrou da roupa, na cintura
pe_ = corpo & (W[:, [OS.index(k) for k in ('head', 'head.001', 'jaw')]].sum(1) < .05) & (abs(co[:, 0]) < 3.2) & (co[:, 2] > -1.6) & (co[:, 2] < .6)
for i in range(22):
    an = i / 22 * 2 * math.pi + rng.random() * .1; d = np.array([math.sin(an), -math.cos(an)]); c0 = np.array([0, 1.7]); q = np.where(pe_)[0]; v = co[q][:, :2] - c0; al = v @ d - 3 * abs(v @ np.array([d[1], -d[0]])); r = max(1.0, (co[q][:, :2] - c0)[al.argmax()] @ d) + .07; tg = np.array([-d[1], d[0]]); lw = .34 + .16 * rng.random(); le = 1.0 + 1.3 * rng.random(); V = []
    for k, wd in ((0, 1.15), (.35, 1.), (.7, .85), (1., .25 + .5 * rng.random())):
        for s in (-1, 1): xy = c0 + d * (r + .16 * k) + tg * s * lw * wd; V.append([*xy, .15 - le * k + .10 * s * k * (rng.random() - .5) * 4])
    peca('trapo%d' % (i % 2), V, [(j * 2, j * 2 + 1, j * 2 + 3, j * 2 + 2) for j in range(3)], um('core'))
VP, VU, VW, VG_ = np.array(VP), np.array(VU), np.array(VW), np.array(VG_)
# eixo do three.js: x, z→y, -y→z; 0 no chão, no meio dos pés
con = lambda p: np.stack([p[:, 0], p[:, 2] + 4.80, -(p[:, 1] - 1.0)], 1); P3 = con(VP); FN = {}; NO = np.zeros_like(P3); cp = {}
key = np.array([cp.setdefault((*np.round(p, 4), g), len(cp)) for p, g in zip(P3, VG_)]); AC = np.zeros((len(cp), 3))
for k, ix in IX.items():
    t = np.array(ix).reshape(-1, 3); fn = np.cross(P3[t[:, 1]] - P3[t[:, 0]], P3[t[:, 2]] - P3[t[:, 0]])
    for j in range(3): np.add.at(AC, key[t[:, j]], fn)
NO = AC[key]; NO /= np.linalg.norm(NO, axis=1, keepdims=True).clip(1e-9); od = np.argsort(-VW, 1)[:, :4]; ww = np.take_along_axis(VW, od, 1); ww /= ww.sum(1, keepdims=True).clip(1e-6)
b64 = lambda x, t: base64.b64encode(np.ascontiguousarray(x, dtype=t).tobytes()).decode()
json.dump({'fonte': 'Glutton Demon, OpenGameArt, CC0 (modificado)', 'ossos': [{'n': b, 'h': con(H0[i:i + 1])[0].round(4).tolist(), 't': con(T0[i:i + 1])[0].round(4).tolist()} for i, b in enumerate(OS)] + [{'n': 'dente_c', 'h': [0, 5.42, 0], 't': [0, 5, 0]}, {'n': 'dente_b', 'h': [0, 3.74, 0], 't': [0, 4, 0]}], 'pos': b64(P3, np.float32), 'nor': b64(NO, np.float32), 'uv': b64(VU, np.float32), 'si': b64(od, np.uint16), 'sw': b64(ww, np.float32), 'ind': {k: b64(v, np.uint32) for k, v in IX.items()}}, open(out + '/metalis_monstro.json', 'w'))
print('OK', len(P3), {k: len(v) // 3 for k, v in IX.items()}, P3.min(0), P3.max(0), OS)
