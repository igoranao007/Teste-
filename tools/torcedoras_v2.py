"""rosto das torcedoras (povo03 e povo07): tira o bigode e a sombra de barba, afina a sobrancelha, cílio, íris e boca. Grava povoNN_v2.glb (fora do git)."""
import json, struct, io, numpy as np
from PIL import Image
D = 'material/producao/comicio/'
for n, pele, labio, iris, sob in (('03', (222, 178, 156), (190, 78, 88), (74, 96, 70), (92, 54, 28)), ('07', (170, 116, 82), (150, 58, 56), (58, 34, 22), (34, 22, 18))):
    b = open(f'{D}povo{n}.glb', 'rb').read(); k = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + k]); B = bytearray(b[28 + k:]); im = j['images'][0]; v = j['bufferViews'][im['bufferView']]; o = v.get('byteOffset', 0)
    T = Image.open(io.BytesIO(bytes(B[o:o + v['byteLength']]))).convert('RGB'); C = T.crop((172, 70, 256, 172)).rotate(90, expand=True); a = np.array(C).astype(float); rng = np.random.default_rng(3); P = np.array(pele, float); Y, X = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    pele_ = lambda m, f=1.0: a.__setitem__(m, a[m] * (1 - f) + (P + rng.normal(0, 3.2, (int(m.sum()), 1))) * f)
    pele_((((X - 50.5) / 9.5) ** 2 + ((Y - 44.5) / 6.8) ** 2 < 1)); pele_((abs(X - 50.5) < 16) & (Y >= 49) & (Y <= 59), .72); pele_((abs(X - 50.5) < 12.5) & (Y >= 24) & (Y <= 34) & (Y > 24.5), .85)
    pele_((((X - 50.5) / 17) ** 2 + ((Y - 40) / 12) ** 2 < 1) & (Y > 34), .45)
    px = lambda x, y, c, f=1.0: a.__setitem__((y, x), a[y, x] * (1 - f) + np.array(c, float) * f)
    for s in (-1, 1):
        ex = 50.5 + s * 6.5
        for i in range(-3, 4): px(int(ex + i * 1.0 + .5 * s), 27 - (1 if -2 < i * s < 2 else 0), sob, .8)       # sobrancelha fina em arco
        for i in range(-3, 4): px(int(ex + i), 30, (26, 18, 18), .95)                                                 # cílio de cima
        px(int(ex + 4 * s), 29, (26, 18, 18), .8)
        for y in (31, 32):
            for i in range(-2, 3): px(int(ex + i), y, iris if abs(i) < 1.1 else (236, 232, 226), 1)
        px(int(ex), 31, (14, 10, 10)); [px(int(ex + i), 33, P * .78, .8) for i in range(-2, 3)]
        for y in range(37, 42):
            for x in range(-3, 4): px(int(50.5 + s * 11 + x), y, (226, 120, 112), .16)                                # bochecha
    for x, f in ((49, .5), (52, .5), (50, .2), (51, .2)): px(x, 40, P * .52, f)                                      # nariz
    for x in range(47, 55): px(x, 44, np.array(labio) * (.88 if x not in (50, 51) else .78))
    for x in range(48, 54): px(x, 45, np.array(labio) * .5); px(x, 46, np.array(labio) * 1.12)
    for x in range(49, 53): px(x, 47, np.array(labio) * 1.0, .6)
    T.paste(Image.fromarray(np.clip(a, 0, 255).astype('uint8')).rotate(-90, expand=True), (172, 70)); T.save(f'{D}tex_povo{n}_v2.png'); f = io.BytesIO(); T.save(f, 'PNG'); d = f.getvalue()
    while len(B) % 4: B.append(0)
    j['bufferViews'].append({'buffer': 0, 'byteOffset': len(B), 'byteLength': len(d)}); im['bufferView'] = len(j['bufferViews']) - 1; B += d
    while len(B) % 4: B.append(0)
    j['buffers'][0]['byteLength'] = len(B); J = json.dumps(j, separators=(',', ':')).encode(); J += b' ' * (-len(J) % 4)
    open(f'{D}povo{n}_v2.glb', 'wb').write(b'glTF' + struct.pack('<II', 2, 28 + len(J) + len(B)) + struct.pack('<I', len(J)) + b'JSON' + J + struct.pack('<I', len(B)) + b'BIN\0' + bytes(B)); print('ok', n)
