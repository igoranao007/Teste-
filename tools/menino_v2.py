"""menino v2: linha do cabelo mais baixa (na v1 parecia testa de adulto calvo vista de baixo) e pele do queixo lisa (tinha granulado de barba).
uso: python tools/menino_v2.py <menino_rosto_v1.glb> <menino_rosto_v2.glb>     (o glb fica fora do git)"""
import json, struct, sys, io, numpy as np
from PIL import Image, ImageFilter
b = open(sys.argv[1], 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); B = bytearray(b[28 + n:])
def acc(i):
    a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; c = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]; return np.frombuffer(B, dtype={5126: '<f4', 5123: '<u2', 5121: 'u1', 5125: '<u4'}[a['componentType']], count=a['count'] * c, offset=v.get('byteOffset', 0) + a.get('byteOffset', 0)).reshape(-1, c)
# ── malha: a franja sai de dentro da testa e desce em cachos
m = [m for m in j['meshes'] if m['name'] == 'cabelo'][0]['primitives'][0]; p = acc(m['attributes']['POSITION']); q = p.copy()
fr = np.clip((p[:, 2] - .030) / .045, 0, 1) * np.clip((.075 - abs(p[:, 0])) / .02, 0, 1); alto = np.clip((p[:, 1] - 1.93) / .02, 0, 1) * np.clip((2.055 - p[:, 1]) / .03, 0, 1); k = fr * alto
ang = np.round(p[:, 0] / .012); cacho = .004 * np.sin(ang * 2.4) + .003 * np.cos(ang * 4.1)
baixo = np.clip((2.0 - p[:, 1]) / .03, 0, 1); q[:, 1] -= k * (.010 + (.013 + cacho) * baixo); q[:, 2] += k * (.016 + .009 * baixo); q[:, 0] *= 1 + .05 * k; p[:] = q
a = j['accessors'][m['attributes']['POSITION']]; a['min'] = [float(x) for x in p.min(0)]; a['max'] = [float(x) for x in p.max(0)]
# ── textura
im = [i for i in j['images'] if i['name'] == 'menino_cabeca'][0]; bv = j['bufferViews'][im['bufferView']]; o = bv.get('byteOffset', 0); T = Image.open(io.BytesIO(bytes(B[o:o + bv['byteLength']]))).convert('RGBA'); w, h = T.size; e = w / 768; A = np.array(T).astype(float); Y, X = np.mgrid[0:h, 0:w] / e
rng = np.random.default_rng(7)
# queixo liso: a pele borrada entra onde tinha granulado, menos na boca
bl = np.array(T.filter(ImageFilter.GaussianBlur(9 * e))).astype(float); suave = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1)
mk = suave(Y, 262, 285) * suave(-Y, -384, -374) * suave(X, 135, 165) * suave(-X, -470, -440); boca = np.exp(-(((X - 300) / 38) ** 4 + ((Y - 312) / 17) ** 4)); nariz = np.exp(-(((X - 300) / 34) ** 4 + ((Y - 262) / 18) ** 4)); mk = (mk * (1 - boca) * (1 - nariz))[..., None]; A[..., :3] = A[..., :3] * (1 - mk) + bl[..., :3] * mk
# linha do cabelo: arco mais baixo, borda em cachinhos
u = (X - 300) / 118; lim = 126 + 62 * np.abs(u) ** 3.2; ond = 5 * np.sin(X / 6.1) + 4 * np.sin(X / 3.7 + 1.3) + 3 * np.sin(X / 13 + .4); dentro = (Y < lim + ond) & (Y > 40) & (np.abs(u) < 1.15); src = A[int(20 * e):int(72 * e), int(60 * e):int(240 * e), :3]; yy, xx = np.nonzero(dentro); A[yy, xx, :3] = src[(yy * 3 + (xx // 5)) % src.shape[0], (xx * 2) % src.shape[1]] * (.86 + .28 * rng.random(len(yy)))[:, None]
T2 = Image.fromarray(np.clip(A, 0, 255).astype('uint8'), 'RGBA'); T2.save(sys.argv[2].replace('.glb', '_cabeca.png')); f = io.BytesIO(); T2.save(f, 'PNG'); d = f.getvalue()
B = bytearray(bytes(B)) if 'nova' not in globals() else B; nova = 1
while len(B) % 4: B.append(0)
j['bufferViews'].append({'buffer': 0, 'byteOffset': len(B), 'byteLength': len(d)}); im['bufferView'] = len(j['bufferViews']) - 1; B += d
B = bytearray(bytes(B)) if 'nova' not in globals() else B; nova = 1
while len(B) % 4: B.append(0)
j['buffers'][0]['byteLength'] = len(B); J = json.dumps(j, separators=(',', ':')).encode(); J += b' ' * (-len(J) % 4)
open(sys.argv[2], 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(J) + len(B)) + struct.pack('<I', len(J)) + b'JSON' + J + struct.pack('<I', len(B)) + b'BIN\0' + bytes(B)); print('ok', sys.argv[2])
