# COMÍCIO — animação pose a pose no Blender (esqueleto personagem-simples, 64 ossos; serve pra todo o elenco desse esqueleto).
#   python tools/blender/comicio_anim.py   (ou blender -b -P …) → material/producao/comicio/comicio_anim.glb + .blend
# Cada ação = lista de poses-chave (tempo, controles). Os controles são interpolados com curva suave (PCHIP) e, em CADA quadro, o corpo é
# resolvido: quadril → coluna → cabeça → braços por IK (mão no espaço do peito) → pernas por IK (pé preso no chão). Nada de pé patinando.
# Espaço do boneco: x = esquerda dele, f = frente, z = alto (metros do modelo, 2,05 m de altura).
import bpy, os, math, sys
import numpy as np
from mathutils import Vector, Matrix, Quaternion
RAIZ = os.getcwd(); FPS = 30
# argumento opcional: 'phantom' = resolve as mesmas ações no esqueleto do Phantom (26 ossos, outra pose de descanso) → fica na pasta dele (fora do git)
PH = 'phantom' in sys.argv; SAI = os.path.join(RAIZ, 'material/producao/personagens/phantom' if PH else 'material/producao/comicio'); NOME = 'phantom_comicio_anim' if PH else 'comicio_anim'
RIG = 'material/producao/personagens/phantom/phantom_classica_anim_v2.glb' if PH else 'material/modelos/personagem-simples.glb'
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = FPS
bpy.ops.import_scene.gltf(filepath=os.path.join(RAIZ, RIG))
arm = [o for o in bpy.data.objects if o.type == 'ARMATURE'][0]
if arm.animation_data: arm.animation_data_clear()
for a_ in list(bpy.data.actions): bpy.data.actions.remove(a_)
ESC = arm.scale[0]
OSSOS = []                                                                      # do pai pro filho
def desce(b): OSSOS.append(b); [desce(c) for c in b.children]
[desce(b) for b in arm.data.bones if b.parent is None]
REST = {b.name: b.matrix_local.copy() for b in OSSOS}; PAI = {b.name: b.parent.name if b.parent else None for b in OSSOS}
REL = {n: (REST[PAI[n]].inverted() @ REST[n]) if PAI[n] else REST[n].copy() for n in REST}
H0 = {n: REST[n].to_translation() * ESC for n in REST}
V = lambda x, f, z: Vector((x, -f, z))
eul = lambda p, y, r: Matrix.Rotation(math.radians(y), 3, 'Z') @ Matrix.Rotation(math.radians(p), 3, 'X') @ Matrix.Rotation(math.radians(r), 3, 'Y')    # inclina pra frente · vira pra esquerda · tomba

class Corpo:
    def __init__(s): s.B = {n: Matrix.Identity(4) for n in REST}; s.P = {}; s.fk()
    def fk(s, de=None):
        for b in OSSOS: n = b.name; s.P[n] = (s.P[PAI[n]] @ REL[n] if PAI[n] else REL[n]) @ s.B[n]
    def pos(s, n): return s.P[n].to_translation() * ESC
    def gira(s, n, R):                                                         # rotação R (mundo) por cima da pose atual do osso
        base = s.P[PAI[n]] @ REL[n] if PAI[n] else REL[n]; alvo = R @ s.P[n].to_3x3(); q = (base.to_3x3().inverted() @ alvo).to_quaternion()
        s.B[n] = Matrix.Translation(s.B[n].to_translation()) @ q.to_matrix().to_4x4(); s.fk()
    def aponta(s, n, filho, d): a = (s.pos(filho) - s.pos(n)).normalized(); s.gira(n, a.rotation_difference(Vector(d).normalized()).to_matrix())
    def ik(s, a, b, c, alvo, polo):
        A = s.pos(a); l1 = (H0[b] - H0[a]).length; l2 = (H0[c] - H0[b]).length; d = alvo - A; L = max(.05, min(d.length, l1 + l2 - .004)); dn = d.normalized()
        ca = max(-1, min(1, (l1 * l1 + L * L - l2 * l2) / (2 * l1 * L))); po = Vector(polo); po = (po - dn * po.dot(dn)); po = po.normalized() if po.length > 1e-5 else Vector((0, 0, -1))
        j = A + dn * l1 * ca + po * l1 * math.sqrt(1 - ca * ca); s.aponta(a, b, j - A); s.aponta(b, c, A + dn * L - s.pos(b))

PADRAO = dict(q=(0, 0, 0), qr=(0, 0, 0), c=(3, 0, 0), t=(0, 0, 0), h=(0, 0, 0), sL=0, sR=0,
    mL=(.07, .07, -.53), mR=(-.07, .07, -.53), eL=(.5, -.8, -.2), eR=(-.5, -.8, -.2), dL=(0, 0, 0), dR=(0, 0, 0), gL=.35, gR=.35, pL=(0, 0, 0), pR=(0, 0, 0), aL=0, aR=0, yL=0, yR=0)
# q quadril (x, f, z) · qr quadril (inclina, vira, tomba) · c coluna · t torção extra do peito · h cabeça · s ombro sobe · m mão (a partir do ombro, no espaço do peito) · e cotovelo aponta
# d direção da mão (0 = segue o antebraço) · g fecha os dedos 0–1 · p pé (deslocamento do lugar) · a ponta do pé pra baixo (graus) · y pé vira
def espelha(d):
    o = {}
    for k, v in d.items():
        if k[-1] in 'LR' and len(k) == 2: o[k[0] + ('R' if k[1] == 'L' else 'L')] = ((-v[0],) + tuple(v[1:])) if isinstance(v, tuple) else (-v if k[0] == 'y' else v)
        elif k == 'q': o[k] = (-v[0], v[1], v[2])
        else: o[k] = (v[0], -v[1], -v[2])
    return o
def pchip(ts, ys, t, ciclo=False):
    n = len(ts); ys = np.asarray(ys, float); ts = np.asarray(ts, float)
    if n == 1: return ys[0]
    h = np.diff(ts); dl = np.diff(ys, axis=0) / h[:, None]; m = np.zeros_like(ys)
    def meio(a, b, ha, hb): w1, w2 = 2 * hb + ha, hb + 2 * ha; ok = a * b > 0; r = np.zeros_like(a); r[ok] = (w1 + w2) / (w1 / a[ok] + w2 / b[ok]); return r
    for i in range(1, n - 1): m[i] = meio(dl[i - 1], dl[i], h[i - 1], h[i])
    if ciclo: m[0] = m[-1] = meio(dl[-1], dl[0], h[-1], h[0])
    i = min(n - 2, max(0, int(np.searchsorted(ts, t, 'right') - 1))); u = min(1, max(0, (t - ts[i]) / h[i]))
    return (2 * u**3 - 3 * u**2 + 1) * ys[i] + (u**3 - 2 * u**2 + u) * h[i] * m[i] + (-2 * u**3 + 3 * u**2) * ys[i + 1] + (u**3 - u**2) * h[i] * m[i + 1]

def resolve(C, K):
    C.B = {n: Matrix.Identity(4) for n in REST}; C.fk(); v = lambda k: tuple(K[k]) if len(K[k]) > 1 else float(K[k][0])
    q = V(*v('q')); C.B['spine'] = Matrix.Translation(REST['spine'].to_3x3().inverted() @ (q / ESC)); C.fk(); C.gira('spine', eul(*v('qr')))
    c, t = v('c'), v('t')
    for n, k in (('spine.001', .3), ('spine.002', .35), ('spine.003', .35)): C.gira(n, eul(c[0] * k + t[0] * k, c[1] * k + t[1] * k, c[2] * k + t[2] * k))
    h = v('h'); C.gira('spine.004', eul(*[x * .4 for x in h])); C.gira('spine.005', eul(*[x * .6 for x in h]))
    Rp = C.P['spine.003'].to_3x3() @ REST['spine.003'].to_3x3().inverted(); Rp = Rp.to_quaternion().to_matrix()
    for s, sg in (('L', 1), ('R', -1)):
        C.gira('shoulder.' + s, Matrix.Rotation(math.radians(-sg * v('s' + s)), 3, 'Y'))
        m, e = v('m' + s), v('e' + s); C.ik('upper_arm.' + s, 'forearm.' + s, 'hand.' + s, C.pos('upper_arm.' + s) + Rp @ V(*m), Rp @ V(*e))
        d = v('d' + s)
        if abs(d[0]) + abs(d[1]) + abs(d[2]) > .05 and 'f_middle.01.' + s in REST: C.aponta('hand.' + s, 'f_middle.01.' + s, Rp @ V(*d))
        g = v('g' + s); eixo = Vector((0, 1, 0))                                  # dedos fecham em torno do eixo da palma (na pose T, o eixo y)
        for dd in ('f_index', 'f_middle', 'f_ring', 'f_pinky'):
            for j, a in ((1, 80), (2, 85), (3, 55)):
                n = f'{dd}.0{j}.{s}'
                if n in REST: ax = REST[n].to_3x3().inverted() @ eixo; C.B[n] = Matrix.Rotation(math.radians(sg * a * g), 3, ax).to_4x4()
        for j, a in ((2, 35), (3, 40)):
            n = f'thumb.0{j}.{s}'
            if n in REST: ax = REST[n].to_3x3().inverted() @ Vector((0, 0, 1)); C.B[n] = Matrix.Rotation(math.radians(sg * a * g), 3, ax).to_4x4()
    C.fk()
    for s, sg in (('L', 1), ('R', -1)):
        a, y = v('a' + s), v('y' + s); pe = H0['foot.' + s] + V(*v('p' + s)); Ry = Matrix.Rotation(math.radians(y), 3, 'Z')
        if a > 0: pe += Ry @ V(0, .0, .115 * math.sin(math.radians(a)))            # na ponta do pé o tornozelo sobe
        C.ik('thigh.' + s, 'shin.' + s, 'foot.' + s, pe, Ry @ V(sg * .12, 1, .1))
        alvo = Ry @ Matrix.Rotation(math.radians(a), 3, 'X') @ REST['foot.' + s].to_3x3(); C.gira('foot.' + s, alvo @ C.P['foot.' + s].to_3x3().inverted())

ACOES = []
def acao(nome, dur, chaves, ciclo=False, vivo=1.0, extra=None):
    ts = [k[0] for k in chaves]; acc = dict(PADRAO); poses = []
    for t, d, *m in chaves: acc = {**(PADRAO if (m and m[0] == 'zera') else acc), **d}; poses.append(dict(acc))
    canal = {k: [np.atleast_1d(p[k]) for p in poses] for k in PADRAO}; act = bpy.data.actions.new(nome)
    if arm.animation_data is None: arm.animation_data_create()
    arm.animation_data.action = act; C = Corpo(); N = round(dur * FPS); ant = {}
    for f in range(N + 1):
        t = f / FPS; K = {k: pchip(ts, canal[k], t, ciclo) for k in PADRAO}
        w = 2 * math.pi * t / dur if ciclo else t * 2 * math.pi * .9                # corpo vivo: respiração e micro-balanço
        K['c'] = K['c'] + vivo * np.array([.8 * math.sin(w), .5 * math.sin(w), .4 * math.sin(2 * w if ciclo else w * .7)]); K['h'] = K['h'] + vivo * np.array([1.2 * math.sin(w + 1), 1.0 * math.sin(w + 2), 0])
        if extra: extra(K, t)
        resolve(C, K)
        for n in REST:
            pb = arm.pose.bones[n]; pb.rotation_mode = 'QUATERNION'; q = C.B[n].to_quaternion()
            if n in ant and ant[n].dot(q) < 0: q = -q
            ant[n] = q.copy(); pb.rotation_quaternion = q; pb.keyframe_insert('rotation_quaternion', frame=f)
            if n == 'spine': pb.location = C.B[n].to_translation(); pb.keyframe_insert('location', frame=f)
    act.use_fake_user = True; ACOES.append((nome, act, N)); print('ação', nome, N + 1, 'quadros')

# ───────────── IGOR: discurso 1 (cópia dos gestos do vídeo, 0–1,95 s) ─────────────
abre = dict(pL=(.05, .06, 0), pR=(-.05, -.08, 0), yL=12, yR=-14)
acao('c_fala1', 2.0, [
  (0.00, dict(**abre, q=(0, .02, -.03), c=(8, -6, 0), h=(-4, 8, 0), mR=(.12, .40, -.10), eR=(-1, -.2, -.1), gR=.9, dR=(.6, .8, .1), mL=(.05, .16, -.46), gL=.5)),
  (0.10, dict(mR=(-.05, .47, .06), c=(3, -2, 0))),                                                      # corta o ar
  (0.24, dict(mR=(-.02, .28, -.42), c=(11, -10, 0), h=(3, 10, 0), q=(0, .03, -.06), dR=(0, .5, -1))),       # bate pra baixo
  (0.50, dict(mR=(-.05, .15, -.50), c=(5, -4, 0), h=(-5, 6, 0), q=(0, .02, -.03), gR=.4)),
  (0.62, dict(mR=(.02, .54, .10), dR=(0, 1, .12), gR=.75, c=(12, 8, 0), h=(-6, -4, 0), q=(0, .06, -.04), mL=(.06, .02, -.50))),   # aponta pro povo
  (0.74, dict(mR=(-.04, .32, -.36), c=(7, 0, 0), dR=(0, .4, -1), h=(2, 6, 0))),
  (0.98, dict(mR=(-.06, .05, -.54), mL=(.05, .02, -.53), c=(6, -14, 0), h=(-3, 14, 0), q=(-.02, 0, -.04))),
  (1.12, dict(q=(-.03, -.05, -.17), c=(27, -30, 0), h=(-14, 22, 0), sR=-6, mR=(-.13, -.14, -.46), dR=(0, 0, 0), gR=1, mL=(.10, .20, -.36), gL=1, eL=(1, -.4, -.3))),   # arma: agacha e torce
  (1.25, dict(q=(.02, .10, .015), c=(-11, 26, 4), h=(-16, -14, 0), sR=22, mR=(.02, .26, .50), eR=(-1, .1, .1), gR=1, mL=(.12, -.10, -.42), aR=22)),                   # explode: punho lá em cima
  (1.36, dict(q=(.02, .08, -.02), c=(-4, 20, 2), mR=(.00, .34, .38), h=(-10, -8, 0))),
  (1.48, dict(mR=(-.04, .22, .50), c=(-10, 24, 4), h=(-14, -10, 0), q=(.02, .09, .01))),
  (1.62, dict(mR=(-.02, .36, .36), c=(-3, 18, 0), h=(-8, -6, 0), q=(.01, .08, -.03))),
  (1.76, dict(mR=(-.05, .22, .50), c=(-11, 22, 4), h=(-15, -8, 0), q=(.02, .08, .01))),
  (2.00, dict(mR=(-.04, .28, .45), c=(-7, 19, 2), h=(-11, -8, 0), q=(.01, .07, -.02))) ])
# ───────────── IGOR: discurso 2 (3,93–5,43: mãozinha, mão no rosto, desce e fica se achando) ─────────────
cint = dict(mL=(.02, .13, -.38), eL=(1, -.45, -.1), dL=(-1, .45, -.1), gL=.7)
acao('c_fala2', 1.8, [
  (0.00, dict(**cint, c=(2, 8, -2), h=(-4, 10, 0), mR=(-.16, .30, -.36), eR=(-1, -.5, -.4), gR=.3, dR=(-.3, 1, .3), pL=(.03, 0, 0), pR=(-.03, .02, 0), yL=10, yR=-12)),
  (0.16, dict(mR=(-.18, .34, -.24), h=(-8, 14, 3), c=(0, 10, -2), sR=4)),
  (0.30, dict(mR=(-.15, .28, -.36), h=(-2, 8, 0), c=(5, 6, -2), sR=0)),
  (0.44, dict(mR=(-.02, .36, .05), dR=(.1, .5, 1), gR=.55, c=(-3, 2, 3), h=(-9, 2, -6), sR=10, q=(-.03, 0, 0))),        # sobe a mão, dedos juntos
  (0.58, dict(mR=(.02, .40, .00), c=(5, 0, 3), h=(5, -2, -5))),
  (0.70, dict(mR=(-.04, .33, .10), c=(-4, 4, 3), h=(-10, 4, -8), sR=13)),
  (0.86, dict(mR=(.04, .44, -.04), c=(8, -2, 0), h=(6, -4, 0), sR=4, dR=(.1, 1, .3), gR=.2)),                                # joga a pergunta pro povo
  (1.04, dict(mR=(-.14, .30, -.36), c=(-2, 8, -3), h=(-12, 14, 5), sR=0, dR=(-.3, 1, .1), q=(.03, -.02, 0))),                # queixo pra cima, se achando
  (1.80, dict(mR=(-.13, .24, -.40), c=(-4, 9, -3), h=(-15, 16, 6))) ])
# ───────────── IGOR: percebe e desvia dos tomates (3,2 s) ─────────────
sus = dict(gL=.05, gR=.05)
acao('c_desvia', 3.2, [
  (0.00, dict(**cint, c=(-4, 9, -3), h=(-14, 12, 4), mR=(-.13, .24, -.40), pL=(.03, 0, 0), pR=(-.03, .02, 0))),
  (0.22, dict(h=(4, 0, 0), c=(6, 0, 0), mR=(-.08, .2, -.44))),                                                              # ué?
  (0.36, dict(**sus, q=(0, -.05, .02), c=(-12, 0, 0), h=(-6, 0, 0), sL=16, sR=16, mL=(.22, .30, .0), mR=(-.22, .30, .0), eL=(1, -.2, -.6), eR=(-1, -.2, -.6), dL=(.2, .4, 1), dR=(-.2, .4, 1), aL=14, aR=14)),   # susto
  (0.50, dict(q=(.20, 0, -.20), qr=(0, 0, 10), c=(8, 6, 24), h=(-4, 0, -16), sL=4, sR=10, aL=0, aR=20, mL=(.36, .10, -.18), mR=(-.30, .20, .12), pL=(.24, .02, 0))),   # joga pra esquerda dele
  (0.68, dict(q=(.23, 0, -.24), c=(10, 8, 27))),
  (0.86, dict(q=(-.20, .02, -.20), qr=(0, 0, -10), c=(8, -8, -26), h=(-4, 0, 16), mL=(.30, .22, .14), mR=(-.38, .08, -.16), pL=(.06, 0, 0), pR=(-.26, .02, 0), aR=0, aL=20)),   # pra direita
  (1.04, dict(q=(-.23, 0, -.24), c=(10, -10, -28))),
  (1.20, dict(q=(0, -.02, -.50), qr=(18, 0, 0), c=(42, 0, 0), h=(-22, 0, 0), mL=(-.02, .24, .20), mR=(.02, .24, .20), eL=(1, .3, -.2), eR=(-1, .3, -.2), dL=(-.7, -.2, .6), dR=(.7, -.2, .6), pL=(.14, .04, 0), pR=(-.14, -.04, 0), aL=8, aR=26)),   # abaixa com as mãos na cabeça
  (1.46, dict(q=(0, 0, -.54), c=(46, 4, 0))),
  (1.66, dict(q=(0, .16, -.20), qr=(-26, 0, 0), c=(-40, 0, 0), h=(24, 0, 0), sL=10, sR=10, mL=(.46, -.12, .06), mR=(-.46, -.12, .06), eL=(.2, -1, -.4), eR=(-.2, -1, -.4), dL=(1, -.3, .3), dR=(-1, -.3, .3), aL=24, aR=24, pL=(.12, .10, 0), pR=(-.12, .06, 0))),   # Matrix
  (2.00, dict(q=(0, .18, -.23), c=(-46, 0, 0), h=(28, 0, 0), mL=(.44, -.18, .16), mR=(-.44, -.18, .16))),
  (2.22, dict(q=(0, .02, .16), qr=(0, 0, 0), c=(6, 0, 0), h=(0, 0, 0), sL=14, sR=14, mL=(.30, .06, .34), mR=(-.30, .06, .34), eL=(1, 0, -.3), eR=(-1, 0, -.3), dL=(0, 0, 1), dR=(0, 0, 1), pL=(.10, .10, .36), pR=(-.10, .10, .36), aL=30, aR=30)),   # pula por cima de um
  (2.40, dict(q=(0, 0, -.22), c=(22, 0, 0), pL=(.08, 0, 0), pR=(-.08, 0, 0), aL=0, aR=0, mL=(.26, .24, -.26), mR=(-.26, .24, -.26), dL=(0, 0, 0), dR=(0, 0, 0), sL=0, sR=0)),
  (2.56, dict(q=(0, 0, -.04), c=(4, 40, 0), h=(0, 34, 0), mL=(.1, .12, -.42), mR=(-.12, .22, -.30))),                              # olha a saída
  (2.76, dict(q=(-.08, -.02, -.20), c=(20, 30, -8), h=(-10, 44, 0), mL=(.04, -.26, -.34), mR=(-.10, .34, -.14), gL=1, gR=1, pR=(-.2, -.12, 0), aR=30)),    # arma a corrida
  (3.20, dict(q=(.12, .0, -.10), qr=(6, 50, 0), c=(26, 20, 0), h=(-14, 10, 0), mL=(.04, .32, -.10), mR=(-.06, -.28, -.34), pL=(.25, .02, .06), aR=40, yL=40, yR=30)) ], vivo=.4)
# ───────────── IGOR: corrida desesperada (ciclo 0,46 s) — braços pra cima balançando ─────────────
def passo(u, sg):      # trajetória do pé num ciclo: apoio (0–.38) vai pra trás, voo dobra o joelho e volta
    if u < .38: k = u / .38; return .40 - .86 * k, 0, (-14 + 14 * min(1, k * 3)) if k < .33 else max(0, (k - .55) / .45) * 42
    k = (u - .38) / .62; return -.46 + .86 * (k * k * (3 - 2 * k)), .50 * math.sin(math.pi * min(1, k * 1.05)) ** 1.0 * (1 - .35 * k), 42 * (1 - k) ** 1.5 - 14 * k
def correndo(bracos):
    def ex(K, t):
        u = t / .46 % 1
        for s, sg, f in (('L', 1, 0), ('R', -1, .5)): fr, al, a = passo((u + f) % 1, sg); K['p' + s] = np.array([-sg * .05, fr, max(0, al)]); K['a' + s] = np.array([a])
        w = 2 * math.pi * u; K['q'] = K['q'] + np.array([.025 * math.cos(w), 0, -.09 + .055 * math.cos(2 * w + 2.6)]); K['qr'] = K['qr'] + np.array([0, -10 * math.cos(w), 3 * math.sin(w)]); K['c'] = K['c'] + np.array([0, 20 * math.cos(w), -3 * math.sin(w)]); K['h'] = K['h'] + np.array([3 * math.cos(2 * w), -9 * math.cos(w), 0])
        if bracos == 'panico':
            K['mL'] = np.array([.16 + .10 * math.sin(2 * w), .10 + .10 * math.cos(w), .48 + .04 * math.sin(2 * w + 1)]); K['mR'] = np.array([-.16 + .10 * math.sin(2 * w + 1.3), .10 - .10 * math.cos(w), .48 + .04 * math.sin(2 * w + 2.4)])
        else:
            c = math.cos(w); K['mL'] = np.array([.02, .10 - .34 * c, -.30 + .16 * max(0, -c)]); K['mR'] = np.array([-.02, .10 + .34 * c, -.30 + .16 * max(0, c)])
    return ex
acao('c_corre', .46, [(0, dict(c=(16, 0, 0), h=(-12, 0, 0), gL=.95, gR=.95)), (.46, {})], ciclo=True, vivo=0, extra=correndo('forte'))
acao('c_corre_panico', .46, [(0, dict(c=(6, 0, 0), h=(-14, 0, 0), sL=16, sR=16, eL=(1, -.1, 0), eR=(-1, -.1, 0), gL=.05, gR=.05)), (.46, {})], ciclo=True, vivo=0, extra=correndo('panico'))
# ───────────── IGOR: salto pro outro lado (1,5 s; decola em .30, no ar até .95) — a altura/distância vem da cena ─────────────
acao('c_salto', 1.5, [
  (0.00, dict(q=(0, .02, -.08), qr=(6, 0, 0), c=(16, 10, 0), h=(-12, 0, 0), mL=(.03, .30, -.20), mR=(-.03, -.26, -.34), gL=.9, gR=.9, pL=(-.05, -.34, .22), pR=(.05, .34, 0), aL=40)),
  (0.16, dict(q=(0, .02, -.30), qr=(16, 0, 0), c=(30, 0, 0), h=(-20, 0, 0), mL=(.08, -.38, -.28), mR=(-.08, -.38, -.28), pL=(-.02, -.06, .10), pR=(.03, .10, 0), aL=20, aR=0)),   # agacha, braços pra trás
  (0.30, dict(q=(0, .10, .06), qr=(-4, 0, 0), c=(-14, 0, 0), h=(-14, 0, 0), sL=20, sR=20, mL=(.12, .26, .48), mR=(-.12, .26, .48), eL=(1, 0, 0), eR=(-1, 0, 0), gL=.1, gR=.1, pL=(-.02, .26, .44), pR=(0, -.26, .02), aL=20, aR=58)),   # estica
  (0.52, dict(q=(0, 0, 0), qr=(10, 0, 0), c=(18, 0, 0), h=(-18, 0, 0), mL=(.32, .22, .30), mR=(-.32, .22, .30), pL=(.05, .40, .48), pR=(-.05, .02, .56), aL=10, aR=50)),    # encolhe
  (0.74, dict(q=(0, -.02, 0), qr=(0, 0, 0), c=(4, 0, 0), h=(6, 0, 0), mL=(.42, .10, .22), mR=(-.42, .10, .22), pL=(.05, .30, .20), pR=(-.05, .20, .26), aL=12, aR=12)),
  (0.94, dict(q=(0, 0, .02), c=(8, 0, 0), h=(10, 0, 0), sL=6, sR=6, pL=(.05, .12, 0), pR=(-.05, .02, 0), aL=6, aR=6, mL=(.36, .16, .12), mR=(-.36, .16, .12))),
  (1.06, dict(q=(0, .04, -.46), qr=(20, 0, 0), c=(38, 0, 0), h=(-24, 0, 0), sL=0, sR=0, mL=(.24, .30, -.34), mR=(-.24, .30, -.34), aL=0, aR=14)),                          # amortece
  (1.24, dict(q=(0, .08, -.30), c=(30, 0, 0))),
  (1.50, dict(q=(0, .06, -.09), qr=(6, 0, 0), c=(18, 10, 0), h=(-12, 0, 0), mL=(.03, .26, -.22), mR=(-.03, -.24, -.34), gL=.9, gR=.9, pL=(-.05, -.30, .16), pR=(.05, .36, 0), aL=40, aR=0)) ], vivo=0)

# ───────────── POVO ─────────────
def pulo(alt, dur, n=1):                                    # quadril/pés sobem juntos em saltinhos
    def ex(K, t):
        u = (t / dur * n) % 1; y = max(0, math.sin(2 * math.pi * u - .6)) * alt; ag = max(0, -math.sin(2 * math.pi * u - .6)) * .09
        K['q'] = K['q'] + np.array([0, 0, y - ag]); 
        for s in 'LR': K['p' + s] = K['p' + s] + np.array([0, 0, max(0, y - .02)]); K['a' + s] = K['a' + s] + np.array([min(30, y * 260)])
    return ex
cima = dict(eL=(1, 0, -.1), eR=(-1, 0, -.1), sL=16, sR=16)
acao('c_eu_eu', 1.2, [(0, dict(**cima, mR=(-.02, .06, .54), gR=.0, mL=(.12, .16, -.40), gL=.8, c=(-4, 8, 6), h=(-10, 0, 0))), (.3, dict(mR=(-.20, .06, .50), c=(-4, 4, 10))), (.6, dict(mR=(.0, .08, .54), c=(-2, 8, 4))), (.9, dict(mR=(.12, .10, .50), c=(-5, 12, 0))), (1.2, dict(mR=(-.02, .06, .54), c=(-4, 8, 6)))], ciclo=True, extra=pulo(.13, 1.2, 2))   # "eu! eu!": mão levantada balançando
acao('c_bracos', 1.0, [(0, dict(**cima, mL=(.14, .06, .52), mR=(-.14, .06, .52), gL=.05, gR=.05, h=(-12, 0, 0), c=(-5, 0, 0))), (.25, dict(mL=(-.02, .10, .53), mR=(-.30, .08, .44), c=(-5, 0, -8))), (.5, dict(mL=(.14, .06, .52), mR=(-.14, .06, .52), c=(-5, 0, 0))), (.75, dict(mL=(.30, .08, .44), mR=(.02, .10, .53), c=(-5, 0, 8))), (1.0, dict(mL=(.14, .06, .52), mR=(-.14, .06, .52), c=(-5, 0, 0)))], ciclo=True, extra=pulo(.17, 1.0, 2))
acao('c_soco', 1.0, [(0, dict(**cima, mL=(.10, .26, .10), mR=(-.10, .26, .10), gL=1, gR=1, c=(8, 0, 0), h=(-14, 0, 0))), (.2, dict(mL=(.08, .10, .52), mR=(-.10, .28, .06), c=(-4, -14, 0))), (.5, dict(mL=(.10, .28, .06), mR=(-.10, .26, .10), c=(8, 0, 0))), (.7, dict(mL=(.10, .28, .06), mR=(-.08, .10, .52), c=(-4, 14, 0))), (1.0, dict(mL=(.10, .26, .10), mR=(-.10, .26, .10), c=(8, 0, 0)))], ciclo=True, extra=pulo(.06, 1.0, 2))
acao('c_palma', .8, [(0, dict(sL=10, sR=10, eL=(1, -.1, -.4), eR=(-1, -.1, -.4), mL=(-.20, .30, .30), mR=(.20, .30, .30), dL=(-.2, .3, 1), dR=(.2, .3, 1), gL=0, gR=0, h=(-10, 0, 0))), (.2, dict(mL=(.10, .26, .28), mR=(-.10, .26, .28), c=(-3, 0, 0))), (.4, dict(mL=(-.20, .30, .30), mR=(.20, .30, .30), c=(4, 0, 0))), (.6, dict(mL=(.10, .26, .28), mR=(-.10, .26, .28), c=(-3, 0, 0))), (.8, dict(mL=(-.20, .30, .30), mR=(.20, .30, .30), c=(3, 0, 0)))], ciclo=True)
# bandeira: as duas mãos numa haste na frente do peito, balançando (a haste segue as mãos na cena)
hB = dict(eL=(1, -.3, -.6), eR=(-1, -.3, -.6), gL=.95, gR=.95, dL=(-1, .5, 0), dR=(1, .5, 0), h=(-14, 0, 0))
acao('c_bandeira', 1.6, [(0, dict(**hB, mL=(-.20, .34, .26), mR=(.16, .34, -.12), c=(0, 0, 0))), (.4, dict(mL=(-.04, .34, .24), mR=(.18, .33, -.14), c=(-2, 0, 10), q=(.05, 0, 0))), (.8, dict(mL=(-.20, .36, .28), mR=(.16, .34, -.12), c=(0, 0, 0), q=(0, 0, 0))), (1.2, dict(mL=(-.36, .30, .22), mR=(.12, .34, -.12), c=(-2, 0, -10), q=(-.05, 0, 0))), (1.6, dict(mL=(-.20, .34, .26), mR=(.16, .34, -.12), c=(0, 0, 0), q=(0, 0, 0)))], ciclo=True, extra=pulo(.05, 1.6, 2))
# silêncio: para, olha pro lado, olha de volta (2 s)
acao('c_ue', 2.0, [(0, dict(mL=(.10, .20, -.44), mR=(-.10, .20, -.44), h=(-6, 0, 0), c=(2, 0, 0))), (.35, dict(mL=(.06, .06, -.53), mR=(-.06, .06, -.53), h=(2, 0, 0), c=(5, 0, 0))), (.62, dict(h=(0, 46, 6), c=(4, 10, 0))), (1.0, dict(h=(4, 48, 8))), (1.2, dict(h=(2, 0, 0), c=(4, 0, 0))), (1.55, dict(h=(10, 0, 0), c=(7, 0, 0), sL=5, sR=5, gL=1, gR=1, mL=(.10, .10, -.50), mR=(-.10, .10, -.50))), (2.0, dict(h=(8, 0, 0), c=(9, 0, 0), sL=8, sR=8))])
# vaia: mãos em concha na boca, inclinando
acao('c_vaia', 1.0, [(0, dict(mL=(-.12, .24, .13), mR=(.12, .24, .13), eL=(1, .1, -.6), eR=(-1, .1, -.6), dL=(-.3, .6, .7), dR=(.3, .6, .7), gL=.2, gR=.2, c=(2, 0, 0), h=(-6, 0, 0), sL=6, sR=6)), (.4, dict(c=(20, 4, 0), h=(-20, 0, 0), q=(0, .05, -.05))), (.7, dict(c=(17, -2, 0), h=(-16, 0, 0))), (1.0, dict(c=(2, 0, 0), h=(-6, 0, 0), q=(0, 0, 0)))], ciclo=True)
acao('c_punho_bravo', .7, [(0, dict(mR=(-.08, .28, .26), gR=1, eR=(-1, .1, -.5), mL=(.10, .16, -.42), gL=1, c=(10, 0, 0), h=(-10, 0, 0), sR=8)), (.17, dict(mR=(-.08, .16, .42), c=(4, 8, 0))), (.35, dict(mR=(-.08, .32, .22), c=(13, -4, 0))), (.52, dict(mR=(-.08, .16, .42), c=(4, 8, 0))), (.7, dict(mR=(-.08, .28, .26), c=(10, 0, 0)))], ciclo=True)
# joga o tomate (1,2 s; solta em .50): pega embaixo, arma atrás com o pé da frente no alto, chicoteia, acompanha
acao('c_joga', 1.2, [
  (0.00, dict(mR=(-.10, .22, -.40), gR=.6, mL=(.10, .20, -.42), c=(8, 0, 0), h=(0, 0, 0), pL=(0, .04, 0), pR=(-.02, -.10, 0))),
  (0.20, dict(q=(-.02, -.10, -.08), qr=(-4, -28, 0), c=(-6, -34, -6), h=(-4, 46, 0), mR=(-.30, -.20, .16), eR=(-.8, -.6, .1), dR=(-.2, -.6, .8), mL=(.10, .46, .12), eL=(.6, 0, -.8), dL=(0, 1, .2), sR=8, pL=(.0, .16, .22), aL=-10, yR=-35)),
  (0.36, dict(q=(-.01, -.12, -.09), c=(-13, -40, -8), mR=(-.26, -.30, .24), pL=(.0, .30, .20))),
  (0.46, dict(q=(.01, .08, -.10), qr=(4, 4, 0), c=(6, 6, 0), h=(-6, 0, 0), mR=(-.16, .02, .50), eR=(-1, .3, .2), dR=(-.1, -.2, 1), mL=(.18, .10, -.24), dL=(0, 0, 0), pL=(.0, .34, 0), aL=0)),
  (0.52, dict(q=(.02, .16, -.12), qr=(8, 22, 0), c=(20, 26, 4), mR=(-.04, .46, .26), dR=(.1, 1, -.1), gR=.0, h=(-14, -18, 0), aR=36)),
  (0.68, dict(q=(.02, .18, -.15), qr=(12, 30, 0), c=(34, 34, 6), mR=(.16, .34, -.34), dR=(.3, .4, -1), h=(-26, -28, 0), sR=0, aR=52, pR=(-.02, .02, .06))),
  (0.90, dict(q=(.0, .12, -.08), qr=(4, 14, 0), c=(18, 14, 0), mR=(-.02, .24, -.42), h=(-14, -10, 0), aR=20, pR=(-.02, -.02, 0))),
  (1.20, dict(q=(0, 0, 0), qr=(0, 0, 0), c=(8, 0, 0), mR=(-.10, .22, -.40), mL=(.10, .20, -.42), gR=.6, h=(0, 0, 0), dR=(0, 0, 0), pL=(0, .04, 0), pR=(-.02, -.10, 0), aR=0, yR=0)) ], vivo=.3)

# ───────────── exporta: 1 trilha NLA por ação ─────────────
arm.animation_data.action = None
for nome, act, N in ACOES: tr = arm.animation_data.nla_tracks.new(); tr.name = nome; st = tr.strips.new(nome, 0, act); st.name = nome
for o in list(bpy.data.objects):
    if o.name.startswith('Icosphere'): bpy.data.objects.remove(o)
bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); bpy.context.view_layer.objects.active = arm
bpy.ops.export_scene.gltf(filepath=os.path.join(SAI, NOME + '.glb'), use_selection=True, export_animations=True, export_animation_mode='NLA_TRACKS', export_force_sampling=True, export_yup=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(SAI, NOME + '.blend'), compress=True)
print('FIM', len(ACOES), 'ações')
