"""Converte captura de movimento (BVH da CMU, GLB do Quaternius UAL) pro formato leve do lib/mocap.js: por quadro (30/s), posição do quadril (em alturas de quadril) e a rotação de MUNDO de cada junta em relação à pose em T.
uso: python tools/mocap_converter.py <pasta cmu/data> <UAL1.glb> <UAL2.glb> <saida.json> <lista.json>      lista = {"nome": ["02_07" | "UAL1:Clipe" | "UAL2:Clipe", t0, t1, frente], …}   (t1 null = até o fim)
Fontes: CMU Graphics Lab Motion Capture Database (mocap.cs.cmu.edu, uso livre; BVH de B. Hahne) e Quaternius Universal Animation Library 1 e 2 (CC0)."""
import sys, json, struct, glob, os, base64, numpy as np
J = ['spine', 'spine.001', 'spine.002', 'spine.003', 'spine.004', 'spine.005'] + [f'{b}.{s}' for s in 'LR' for b in ('shoulder', 'upper_arm', 'forearm', 'hand', 'thigh', 'shin', 'foot', 'toe')]
CMU = dict(zip(J[:6], ['Hips', 'LowerBack', 'Spine', 'Spine1', 'Neck1', 'Head'])); UAL = dict(zip(J[:6], ['pelvis', 'spine_01', 'spine_02', 'spine_03', 'neck_01', 'Head']))
for s, S in (('L', 'Left'), ('R', 'Right')):
    CMU.update({f'{a}.{s}': S + b for a, b in zip(('shoulder', 'upper_arm', 'forearm', 'hand', 'thigh', 'shin', 'foot', 'toe'), ('Shoulder', 'Arm', 'ForeArm', 'Hand', 'UpLeg', 'Leg', 'Foot', 'ToeBase'))})
    UAL.update({f'{a}.{s}': b + '_' + s.lower() for a, b in zip(('shoulder', 'upper_arm', 'forearm', 'hand', 'thigh', 'shin', 'foot', 'toe'), ('clavicle', 'upperarm', 'lowerarm', 'hand', 'thigh', 'calf', 'foot', 'ball'))})
UAL1 = {k: 'DEF-' + {'spine': 'hips', 'spine.004': 'neck', 'spine.005': 'head'}.get(k, k) for k in J}
def rot(ax, a): c, s = np.cos(a), np.sin(a); o, z = np.ones_like(c), np.zeros_like(c); M = {'X': [o, z, z, z, c, -s, z, s, c], 'Y': [c, z, s, z, o, z, -s, z, c], 'Z': [c, -s, z, s, c, z, z, z, o]}[ax]; return np.stack(M, -1).reshape(a.shape + (3, 3))
def q2m(q): x, y, z, w = [q[..., i] for i in range(4)]; return np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w), 2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w), 2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)], -1).reshape(q.shape[:-1] + (3, 3))
def m2q(m):
    from scipy.spatial.transform import Rotation as R
    q = R.from_matrix(m.reshape(-1, 3, 3)).as_quat().reshape(m.shape[:-2] + (4,))
    for i in range(1, len(q)): f = (q[i] * q[i - 1]).sum(-1) < 0; q[i][f] *= -1
    return q
def bvh(f, fps=30):
    L = open(f, errors='ignore').read().split('\n'); nos, pilha, i, ch = [], [], 0, 0
    while 'MOTION' not in L[i]:
        p = L[i].split()
        if p and p[0] in ('ROOT', 'JOINT'): nos.append([p[1], pilha[-1] if pilha else -1, None, None, 0]); pilha.append(len(nos) - 1); fim = False
        elif p and p[0] == 'End': pilha.append(None)
        elif p and p[0] == 'OFFSET' and pilha[-1] is not None: nos[pilha[-1]][2] = np.array(list(map(float, p[1:4])))
        elif p and p[0] == 'CHANNELS': nos[pilha[-1]][3] = p[2:]; nos[pilha[-1]][4] = ch; ch += len(p) - 2
        elif p and p[0] == '}': pilha.pop()
        i += 1
    D = np.array([list(map(float, l.split())) for l in L[i + 3:] if l.strip()]); dt = float(L[i + 2].split()[-1]); D = np.concatenate([D[:1], D[1::round(1 / fps / dt)]]); G, Pw = {}, {}
    for k, (n, pai, off, chs, c0) in enumerate(nos):
        R_ = np.broadcast_to(np.eye(3), (len(D), 3, 3)); P_ = np.broadcast_to(off, (len(D), 3)).copy()
        for j, c in enumerate(chs):
            v = D[:, c0 + j]
            if 'position' in c: P_[:, 'XYZ'.index(c[0])] = v
            else: R_ = R_ @ rot(c[0], np.radians(v))
        if pai < 0: G[n], Pw[n] = R_, P_
        else: q = nos[pai][0]; G[n] = G[q] @ R_; Pw[n] = Pw[q] + np.einsum('nij,nj->ni', G[q], P_)
        nos[k].append(n)
    T = {j: G[c][0] for j, c in CMU.items()}; h = Pw['Hips'][0][1] - min(Pw['LeftToeBase'][0][1], Pw['RightToeBase'][0][1])
    hq = (Pw['LeftUpLeg'][0][1] - Pw['LeftFoot'][0][1])          # perna (coxa → tornozelo)
    ch = min(np.percentile(np.minimum(Pw['LeftFoot'][1:, 1], Pw['RightFoot'][1:, 1]), 4), 9e9)
    return {j: G[c][1:] @ T[j].T for j, c in CMU.items()}, (Pw['Hips'][1:] - [0, ch, 0]) / hq, {j: (Pw[c][1:] - [0, ch, 0]) / hq for j, c in CMU.items()}
_g = {}
def glb(f, clipe, fps=30):
    if f not in _g:
        b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; _g[f] = (json.loads(b[20:20 + n]), b[20 + n + 8:])
    j, bi = _g[f]
    def ac(i): a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; k = {'SCALAR': 1, 'VEC3': 3, 'VEC4': 4}[a['type']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); return np.frombuffer(bi, np.float32, a['count'] * k, o).reshape(-1, k)
    N = j['nodes']; pai = {c: i for i, n in enumerate(N) for c in n.get('children', [])}; nome = {n.get('name'): i for i, n in enumerate(N)}
    def anim(c):
        A = next(a for a in j['animations'] if a['name'] == c); C = {(q['target']['node'], q['target']['path']): A['samplers'][q['sampler']] for q in A['channels']}; d = max(j['accessors'][s['input']]['max'][0] for s in A['samplers']); t = np.arange(0, d + 1e-4, 1 / fps); W = {}
        def am(i, p, base):
            s = C.get((i, p))
            if s is None: return np.broadcast_to(np.array(base, float), (len(t), len(base)))
            x, y = ac(s['input'])[:, 0], ac(s['output']).astype(float)
            if p == 'rotation':
                y = y.copy()
                for q in range(1, len(y)):
                    if (y[q] * y[q - 1]).sum() < 0: y[q] *= -1
            v = np.stack([np.interp(t, x, y[:, q]) for q in range(y.shape[1])], 1); return v / np.linalg.norm(v, axis=1, keepdims=True) if p == 'rotation' else v
        def mundo(i):
            if i in W: return W[i]
            n = N[i]; T_, R_, S_ = am(i, 'translation', n.get('translation', [0, 0, 0])), q2m(am(i, 'rotation', n.get('rotation', [0, 0, 0, 1]))), np.array(n.get('scale', [1, 1, 1]))
            if i in pai: Rp, Pp, Sp = mundo(pai[i]); W[i] = (Rp @ R_, Pp + np.einsum('nij,nj->ni', Rp, T_ * Sp), Sp * S_)
            else: W[i] = (R_, T_, S_)
            return W[i]
        return {k: mundo(nome[c_]) for k, c_ in (UAL if 'pelvis' in nome else UAL1).items()}
    T, X = anim('A_TPose'), anim(clipe); hq = T['thigh.L'][1][0][1] - T['foot.L'][1][0][1]; ch = T['foot.L'][1][0][1]
    return {k: X[k][0] @ T[k][0][0].T for k in J}, (X['spine'][1] - [0, ch, 0]) / hq, {k: (X[k][1] - [0, ch, 0]) / hq for k in J}
def clipe(fonte, cmu, u1, u2, fps=30):
    if fonte.startswith('UAL'): return glb(u1 if fonte[3] == '1' else u2, fonte[5:], fps)
    return bvh(f'{cmu}/{fonte.split("_")[0].zfill(3)}/{fonte}.bvh')
if __name__ == '__main__':
    # lista: {"nome": [fonte, t0, t1, frente]}  frente = null (0 no UAL; giro do quadril em t0 na CMU) | graus | "foot.R@0.95" (pra onde a junta aponta, a partir do quadril, naquele instante da fonte = +z)
    cmu, u1, u2, sai, lista = sys.argv[1:6]; out = {'juntas': J, 'clipes': {}}; cache = {}
    for n, (f, a, b, *fr) in json.load(open(lista)).items():
        fps = 60 if f.startswith('UAL') else 30
        if f not in cache: cache[f] = clipe(f, cmu, u1, u2, fps)
        R_, P_, X_ = cache[f]; fr = fr[0] if fr else None
        if isinstance(fr, str): k, t = fr.split('@'); v = X_[k][round(float(t) * fps)] - P_[round(float(t) * fps)]; g = np.arctan2(v[0], v[2])
        elif fr is not None: g = np.radians(fr)
        elif f.startswith('UAL'): g = 0
        else: v = R_['spine'][round(a * fps)] @ [0, 0, 1]; g = np.arctan2(v[0], v[2])
        Y = rot('Y', np.array(-g)); i, j = round(a * fps), (round(b * fps) + 1 if b is not None else None)
        q = np.stack([m2q(Y @ R_[k][i:j] @ Y.T) for k in J], 1); p = (P_[i:j]) @ Y.T; p = p - [p[0, 0], 0, p[0, 2]]
        # contato do pé: ponta baixa e quase parada (na fonte)
        c = []
        for s_ in 'LR':
            t_ = X_['toe.' + s_]; v = np.linalg.norm(np.gradient(t_[:, [0, 2]], axis=0), axis=1) * fps; ym = np.percentile(t_[:, 1], 5); c.append(((t_[:, 1] < ym + .10) & (v < .75))[i:j])
        out['clipes'][n] = {'fps': fps, 'n': len(p), 'p': base64.b64encode((p * 4096).round().clip(-32767, 32767).astype('<i2').tobytes()).decode(), 'q': base64.b64encode((q * 32767).round().astype('<i2').tobytes()).decode(), 'c': ''.join(str(int(x) + 2 * int(y)) for x, y in zip(*c))}
    json.dump(out, open(sai, 'w')); print(len(out['clipes']), 'clipes', os.path.getsize(sai) // 1024, 'KB', {n: round((c['n'] - 1) / c['fps'], 2) for n, c in out['clipes'].items()})
