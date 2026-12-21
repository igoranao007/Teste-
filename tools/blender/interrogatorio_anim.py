# INTERROGATÓRIO — Igor sentado falando (gestos no tempo do áudio) e o cara do outro lado anotando. Mesmo rig/solver do comício (tools/blender/comicio_anim.py).
#   python tools/blender/interrogatorio_anim.py <boca.json: abertura da boca a 30 q/s, tirada do áudio> → material/producao/interrogatorio/interrogatorio_anim.glb
# Controles a mais: o? = quanto a mão obedece a um ponto FIXO do mundo (mesa) · x? = esse ponto · i? = indicador esticado
import json, sys, math
fonte = open('tools/blender/comicio_anim.py').read(); base, _, resto = fonte.partition('# ───────────── IGOR'); exporta = resto[resto.index('# ───────────── exporta'):]
base = base.replace("C.pos('upper_arm.' + s) + Rp @ V(*m), Rp @ V(*e))", "(C.pos('upper_arm.' + s) + Rp @ V(*m)).lerp(V(*v('x' + s)), max(0, min(1, v('o' + s)))), Rp @ V(*e))")
base = base.replace("Matrix.Rotation(math.radians(sg * a * g), 3, ax).to_4x4()\n        for j, a in ((2", "Matrix.Rotation(math.radians(sg * a * (g * (1 - v('i' + s)) if dd == 'f_index' else g)), 3, ax).to_4x4()\n        for j, a in ((2")
base = base.replace("aL=0, aR=0, yL=0, yR=0)\n", "aL=0, aR=0, yL=0, yR=0, oL=0, oR=0, xL=(.2, .46, .9), xR=(-.2, .46, .9), iL=0, iR=0)\n", 1)
exec(base)
SAI = os.path.join(RAIZ, 'material/producao/interrogatorio'); NOME = 'interrogatorio_anim'
BOCA = json.load(open(sys.argv[-1])); liso = np.convolve(np.array(BOCA + [0] * 90), np.hanning(9) / np.hanning(9).sum(), 'same'); voz = lambda t: float(liso[min(len(liso) - 1, int(t * 30))])
DUR = 28.5
sent = dict(q=(0, 0, -.455), qr=(-4, 0, 0), pL=(.03, .40, 0), pR=(-.03, .34, 0), yL=6, yR=-8)

# ───────────── IGOR DEPONDO ─────────────
Z = .905                                                                         # punho apoiado no tampo
mesa = dict(oL=1, oR=1, xL=(.17, .47, Z), xR=(-.15, .50, Z), eL=(.9, -.3, -.5), eR=(-.9, -.3, -.5), dL=(-.5, 1, -.55), dR=(.5, 1, -.55), gL=.35, gR=.35, iL=0, iR=0)
aberto = dict(oL=0, oR=0, mL=(.12, .40, -.20), mR=(-.12, .40, -.20), eL=(.8, -.3, -.9), eR=(-.8, -.3, -.9), dL=(.25, .8, .5), dR=(-.25, .8, .5), gL=.12, gR=.12, iL=0, iR=0)
aponta_m = dict(oR=1, eR=(-.9, -.2, .1), dR=(.15, .6, -.9), gR=.95, iR=1)         # indicador batendo na mesa
P = lambda *ds, **k: {a: b for d in ds + (k,) for a, b in d.items()}
def fala(K, t):                                                                  # a cabeça e as mãos "batem" junto com a voz
    b = voz(t); K['h'] = K['h'] + np.array([5.5 * (b - .3), 2.2 * math.sin(t * 1.7), 2.0 * math.sin(t * 1.1 + 1)]); K['c'] = K['c'] + np.array([2.2 * (b - .3), 0, 0])
    for s in 'LR': k = 1 - float(K['o' + s][0]); K['m' + s] = K['m' + s] + np.array([0, .015 * k * math.sin(t * 7.1), .035 * k * (b - .3)])
acao('i_fala', DUR, [
  (0.00, P(sent, mesa, c=(12, 0, 0), h=(-6, 0, 0))),
  (0.22, P(aberto, c=(8, 0, 0), h=(-4, 0, 0))),                                                    # "é uma quadrilha"
  (0.62, dict(mL=(.26, .36, -.12), mR=(-.26, .36, -.12), c=(16, 0, 0), h=(-10, 0, 0), sL=8, sR=8)),
  (1.05, dict(mL=(.20, .40, -.24), mR=(-.20, .40, -.24), c=(19, 0, 0), sL=0, sR=0)),
  (1.45, dict(mL=(.10, .34, -.26), mR=(-.10, .34, -.26), c=(14, 0, 0))),
  (1.75, P(mesa, mR=(.10, .20, -.16), oR=0, dR=(.9, .2, .1), eR=(-1, -.2, -.5), c=(6, 0, 0), h=(-2, 0, 4))),   # "tô falando": mão no peito
  (2.12, dict(mR=(.10, .18, -.19))),
  (2.36, P(aponta_m, xR=(-.08, .52, 1.10), c=(14, 0, 0), h=(-8, 0, 0))),                             # "é uma QUA-DRI-LHA": dedo na mesa
  (2.52, dict(xR=(-.08, .55, .97))), (2.70, dict(xR=(-.08, .53, 1.07))), (2.86, dict(xR=(-.08, .55, .97), c=(18, 0, 0))), (3.02, dict(xR=(-.06, .54, 1.06))),
  (3.30, P(aberto, mL=(.16, .38, -.14), mR=(-.16, .38, -.14), c=(16, 0, 0))),
  (3.85, dict(mL=(.10, .40, -.06), mR=(-.10, .40, -.06), h=(-10, 0, -6))),
  (4.15, dict(mL=(.22, .26, .10), mR=(-.22, .26, .10), dL=(-.1, .5, 1), dR=(.1, .5, 1), c=(8, 0, 0), h=(-6, 0, 6), sL=14, sR=14)),   # arregala
  (4.62, dict(mL=(.30, .22, .04), mR=(-.30, .22, .04), h=(-4, 0, 8))),
  (4.95, dict(mL=(.14, .40, -.26), mR=(-.14, .42, -.22), dL=(.25, .8, .5), dR=(-.25, .8, .5), c=(16, 0, 0), h=(-8, 0, 12), sL=2, sR=2)),   # "certo?"
  (5.45, P(mesa, c=(12, 0, 0), h=(-6, 0, 4))),
  (5.80, P(mesa, mR=(.12, .19, -.18), oR=0, dR=(.9, .2, .1), eR=(-1, -.2, -.5), c=(6, 0, 0), h=(-4, 0, 0))),                 # "eu participei"
  (6.55, dict(mR=(.12, .18, -.20), h=(-2, -8, 2))),
  (6.95, P(aberto, mR=(-.10, .42, -.22), mL=(.12, .30, -.32), c=(10, 10, 0), h=(-4, 10, 0))),            # "vários grupos": varre a mesa
  (7.55, dict(mR=(-.36, .28, -.20), c=(10, -14, 0), h=(-4, -12, 0))),
  (7.85, dict(mL=(.22, .28, -.20), mR=(-.24, .28, -.20), sL=22, sR=22, c=(6, 0, 0), h=(-2, 0, 12))),    # "né": dá de ombro
  (8.20, dict(mL=(.0, .32, -.10), mR=(.0, .32, -.10), sL=2, sR=2, dL=(-.45, .4, 1), dR=(.45, .4, 1), eL=(1, -.1, -.6), eR=(-1, -.1, -.6), h=(-4, 0, 0), gL=0, gR=0, c=(8, 0, 0))),   # "evangélico": mãos juntas
  (8.70, dict(mL=(-.12, .32, -.08), mR=(.12, .32, -.08))),
  (9.15, dict(h=(10, 0, 0), c=(14, 0, 0))), (9.60, dict(h=(-14, 0, 0), c=(5, 0, 0), mL=(-.12, .30, -.02), mR=(.12, .30, -.02))),      # "da palavra": olha pra cima
  (10.15, P(mesa, c=(13, 0, 0), h=(-6, 0, 0))),
  (10.55, P(mesa, oR=0, mR=(-.30, .28, -.10), dR=(.4, .9, 0), eR=(-1, -.2, -.6), gR=.1, c=(12, -8, 0), h=(-6, -14, 0))),                 # "eles entram"
  (10.95, dict(mR=(.04, .44, -.20), c=(16, 6, 0), h=(-8, 6, 0))),
  (11.28, P(mesa, oL=0, oR=1, mL=(.30, .28, -.10), dL=(-.4, .9, 0), eL=(1, -.2, -.6), gL=.1, c=(12, 8, 0), h=(-6, 14, 0))),               # "eles entram"
  (11.70, dict(mL=(-.04, .44, -.20), c=(16, -6, 0), h=(-8, -6, 0))),
  (12.05, P(aberto, mL=(.02, .34, -.16), mR=(-.10, .34, -.12), gR=.9, iR=1, dR=(.6, .9, -.1), dL=(-.1, .6, .9), gL=.05, c=(12, 0, 0), h=(4, 0, -4))),   # conta nos dedos: "pastor"
  (12.40, dict(mR=(.06, .37, -.14))), (12.62, dict(mR=(-.06, .34, -.08), h=(-8, 0, 0))), (13.20, dict(mR=(-.08, .33, -.10), h=(-4, 0, 0))),
  (14.20, dict(mR=(-.06, .36, -.06), h=(4, 0, -4))), (14.50, dict(mR=(.08, .38, -.13), c=(15, 0, 0))), (14.80, dict(mR=(-.06, .34, -.06), h=(-10, 0, 0))),                          # "crente"
  (15.14, P(mesa, oR=0, mR=(-.06, .40, .02), dR=(0, .4, 1), gR=.9, iR=1, eR=(-.8, -.2, -.8), c=(15, 0, 0), h=(-8, 14, 0))),                       # "mas não são": dedo negando
  (15.32, dict(mR=(-.16, .40, .02), h=(-8, -16, 0))), (15.50, dict(mR=(-.02, .40, .02), h=(-8, 16, 0))), (15.68, dict(mR=(-.16, .40, .01), h=(-8, -14, 0))), (15.88, dict(mR=(-.05, .40, 0), h=(-8, 8, 0))),
  (16.20, P(mesa, h=(-6, 0, 0), c=(10, 0, 0))),
  (16.60, P(mesa, aponta_m, xR=(-.20, .50, 1.16), h=(6, -16, 0), c=(12, -8, 0))),                                                                 # "mandam essas coisas": aponta o celular
  (16.85, dict(xR=(-.26, .60, 1.0))), (17.15, dict(xR=(-.25, .56, 1.08))), (17.40, dict(xR=(-.26, .60, 1.0), h=(8, -18, 0))), (17.66, dict(xR=(-.25, .56, 1.08), h=(-8, 0, 0))),
  (17.72, dict(xR=(-.40, .50, 1.02), dR=(.8, .8, -.35), eR=(-1, -.2, -.2), h=(8, -18, 0), c=(16, -10, 0))), (17.95, dict(xR=(-.365, .535, .955))), (18.15, dict(xR=(-.40, .52, .985))), (18.35, dict(xR=(-.365, .535, .955))), (18.62, dict(xR=(-.385, .52, .98))),
  (18.95, P(mesa, oR=0, mR=(.17, .16, .13), dR=(.7, .1, .7), eR=(-.6, .6, -.6), gR=.25, c=(20, 0, 0), h=(20, 6, 0))),                             # mão na testa
  (19.80, dict(h=(22, 16, 0), c=(22, 4, 0))), (20.40, dict(h=(20, -10, 0))), (20.90, dict(h=(16, 0, 0), c=(16, 0, 0))),
  (21.25, P(aberto, mL=(.20, .34, .02), mR=(-.20, .34, .02), dL=(.1, .5, 1), dR=(-.1, .5, 1), c=(6, 0, 0), h=(-14, 0, 0))),                          # "terríveis de Deus": mãos pro céu
  (21.85, dict(mL=(.26, .22, .30), mR=(-.26, .22, .30), c=(-2, 0, 0), h=(-26, 0, 4), sL=16, sR=16)), (22.45, dict(mL=(.24, .24, .32), mR=(-.24, .24, .32), h=(-24, 0, -4))),
  (22.85, dict(mL=(.02, .34, -.10), mR=(-.02, .34, -.24), dL=(-1, .3, 0), dR=(1, .3, 0), eL=(1, 0, -.4), eR=(-1, 0, -.4), sL=2, sR=2, c=(12, 0, 0), h=(-6, 0, 0), gL=.3, gR=.3)),        # "ficam mandando": enrola as mãos
  (23.02, dict(mL=(.02, .44, -.18), mR=(-.02, .26, -.16))), (23.19, dict(mL=(.02, .34, -.24), mR=(-.02, .34, -.10))), (23.36, dict(mL=(.02, .26, -.16), mR=(-.02, .44, -.18))), (23.53, dict(mL=(.02, .34, -.10), mR=(-.02, .34, -.24))), (23.72, dict(mL=(.04, .42, -.20), mR=(-.04, .28, -.18))),
  (24.10, P(aberto, mL=(.16, .40, -.22), mR=(-.16, .40, -.22), c=(18, 0, 0), h=(-10, 0, 10))),                                                   # "entendeu?"
  (24.40, dict(h=(-8, 0, 2))),
  (24.66, P(mesa, oR=0, mR=(-.10, .22, .22), dR=(0, .3, 1), eR=(-.8, .2, -.6), gR=1, sR=14, c=(4, -8, 0), h=(-6, 4, 0))),                           # arma o soco
  (24.84, dict(oR=1, xR=(-.12, .56, .925), dR=(.1, 1, -.1), eR=(-1, -.2, .1), sR=0, c=(24, 4, 0), h=(-16, 0, 0))), (24.92, dict(xR=(-.12, .56, .955))), (25.02, dict(xR=(-.12, .56, .925))), (25.45, dict(c=(22, 0, 0))),     # POU na mesa (24,84)
  (25.72, P(mesa, oR=0, mR=(.12, .24, .20), dR=(.3, -.6, .8), eR=(-.8, .3, -.7), gR=.8, iR=1, c=(18, 0, 0), h=(-10, 0, -4))),                      # "ficar esperto": dedo no olho
  (26.20, dict(mR=(.12, .23, .19))), (26.48, dict(mR=(-.04, .50, -.02), dR=(.05, 1, .05), c=(24, 0, 0), h=(-14, 0, 0))), (26.95, dict(mR=(-.04, .51, -.03))),   # e aponta pro cara
  (27.55, P(mesa, c=(4, 0, 0), h=(0, 0, 0))), (28.50, P(mesa, c=(3, 0, 0), h=(-2, 0, 0))) ], vivo=.6, extra=fala)

# ───────────── O CARA ANOTANDO (mão direita com a caneta; linhas da esquerda pra direita do papel) ─────────────
LIN = json.load(open('material/producao/interrogatorio/linhas.json'))                              # [início, fim, texto] de cada linha; a página é a mesma do motor
YP = .86; X0, X1, F0, PASSO = -.005, -.205, .640, .0235                                            # papel no espaço do boneco: começo/fim da linha, 1ª linha, entrelinha
def escreve(K, t):
    w = max(min(1, max(0, (t - a + .22) / .22), 1) * min(1, max(0, (b + .22 - t) / .22)) for a, b, _ in LIN)
    n = max([0] + [i for i, (a, b, _) in enumerate(LIN) if t > a - .12]); a, b, tx = LIN[n]; u = max(0, min(1, (t - a) / (b - a))); lev = 0 if a < t < b else .018
    x = X0 + (X1 - X0) * u * min(1, len(tx) / 27); f = F0 - PASSO * n
    alvo = np.array([x - .035 + .006 * math.sin(t * 41), f - .075 + .008 * math.sin(t * 33), YP + lev + .004 * math.sin(t * 52)])
    K['xR'] = K['xR'] * (1 - w) + alvo * w; K['h'] = K['h'] + w * np.array([1.2 * math.sin(t * 6), 3 - 8 * u, 0])
pc = dict(oL=1, oR=1, xL=(.20, .48, .86), xR=(-.14, .50, YP + .03), eL=(1, -.3, -.4), eR=(-1, -.4, -.3), dL=(-.8, .8, -.35), dR=(.35, 1, -.55), gL=.15, gR=.62)
baixo = dict(c=(20, 0, 0), h=(22, 0, 0)); olha = dict(c=(13, 0, 0), h=(-6, 0, 0))
acao('i_escreve', DUR, [
  (0.00, P(sent, pc, olha)), (.55, P(olha)), (.95, P(baixo)), (2.6, P(baixo, h=(21, 4, 0))), (3.05, P(c=(17, 0, 0), h=(4, 0, 0))), (3.4, P(c=(17, 0, 0), h=(3, 0, 0))), (3.75, P(baixo)),
  (4.35, P(baixo)), (4.62, P(olha, h=(-8, 0, 0))), (5.0, P(olha, h=(6, 0, 0))), (5.25, P(olha, h=(-5, 0, 0))), (5.75, P(olha)),                                                       # "certo?" → levanta e faz que sim
  (6.15, P(baixo)), (9.65, P(baixo)), (10.0, P(olha)), (10.55, P(olha)), (10.95, P(baixo)), (12.6, P(baixo, h=(24, -6, 0))), (14.7, P(baixo)), (15.1, P(olha, h=(-4, 0, 8))), (15.5, P(olha, h=(-4, 0, 8))), (15.75, P(baixo)),
  (17.35, P(baixo)), (17.8, P(c=(18, 6, 0), h=(16, 16, 0))), (18.55, P(c=(18, 6, 0), h=(16, 16, 0))),                                                     # espia o celular
  (19.0, P(baixo, h=(18, 0, 0), gR=.62)), (19.45, P(c=(16, 0, 0), h=(8, 0, 0))), (19.95, P(c=(11, 0, 0), h=(-5, 0, 3))), (20.9, P(c=(10, 0, 0), h=(-6, 0, 8))), (21.35, P(c=(12, 0, 0), h=(-2, 0, 6))),   # para de escrever e encara devagar
  (21.75, P(baixo)), (24.6, P(baixo)), (24.84, P(baixo)), (24.96, P(c=(-4, 0, 0), h=(-10, 0, 0), sL=20, sR=20, oR=0, oL=0, mR=(-.08, .24, -.10), mL=(.10, .26, -.08), dR=(0, .5, .9), dL=(0, .4, 1), q=(0, -.03, -.435))),       # pulo de susto com o soco
  (25.25, P(c=(2, 0, 0), h=(-8, 0, 0), sL=8, sR=8, q=(0, -.03, -.455))), (25.95, P(olha, pc, sL=0, sR=0, q=(0, 0, -.455))), (26.25, P(baixo)), (27.6, P(baixo)), (28.0, P(baixo, xR=(-.27, .34, .90))), (28.5, P(baixo, h=(16, 0, 0), xR=(-.27, .33, .90))) ], vivo=.6, extra=escreve)
exec(exporta)
