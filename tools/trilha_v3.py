"""TRILHA ORIGINAL do trailer v3 (02/12) — composta aqui, sobre a montagem (tools/trailer_v3.py: os mesmos tempos), sem copiar música de
ninguém: síntese (drones graves, sub, o riser) + gravações REAIS de licença livre (sinos, coro, violoncelo, taiko, metal, multidão, animais,
fogo, vento, tecido — créditos em entrega/trailer/CREDITOS_SONS_v3.txt). A trilha EVOLUI com as cidades (pedido da diretiva):
  abertura — vento, um drone grave nascendo, um sino muito longe
  Santa Clarissa — sinos, coro grave, fogo, a torre DESABANDO (com o sino caindo)
  Cruz Formosa — impactos metálicos ritmados, explosões distantes, graves; a explosão perto (o corte)
  Monte Calvário — percussão (taiko) em pulso, gritos, passos correndo, animais, sirene longe, fogo — o caos cresce
  Aulton — QUASE SILÊNCIO: vento, cinza, um estalo, um sino muito longe
  as bandeiras — o tecido, o vento, o fogo; o coro e o violoncelo voltam e crescem (riser)
  a divisão — grave crescendo, a rachadura, a RUPTURA (impacto)
  a bandeira nacional — a música some aos poucos; sobram tecido, fogo e vento; o ÚLTIMO IMPACTO no título; brasas
uso: python3 tools/trilha_v3.py <saida.wav>"""
import sys, os, glob, subprocess, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
sys.path.insert(0, os.path.dirname(__file__))
SR = 48000
OUT = sys.argv[1]
FS3 = 'material/modelos/freesound/trailer3/'; FST = 'material/modelos/freesound/trailer/'; OGA = 'material/modelos/oga/cena71/'; HIT = OGA + '75-cc0-breaking-falling-hit-sfx/x/'
# os tempos da montagem (iguais aos do tools/trailer_v3.py)
INI = {'abertura': 0.0, 'clarissa': 5.70, 'formosa': 14.90, 'calvario': 22.85, 'aulton': 34.05, 'bandeiras': 41.55, 'divisao': 49.05, 'nacional': 54.85}
DUR = 72.05; T_LOGO = INI['nacional'] + 11.5; T_TOCA = T_LOGO + 3.4
N = int(DUR * SR) + SR; MIX = np.zeros((N, 2), np.float32)
rng = np.random.default_rng(7)
def arq(id_ou_caminho):
    if os.path.exists(id_ou_caminho): return id_ou_caminho
    g = glob.glob(FS3 + f'{id_ou_caminho}_*') + glob.glob(FST + f'{id_ou_caminho}_*'); return g[0] if g else None
_cache = {}
def carrega(c):
    c = arq(c)
    if c is None: return None
    if c not in _cache:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', c, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
        _cache[c] = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    return _cache[c]
def filtro(x, tipo, f, ordem=2): return sosfilt(butter(ordem, f, tipo, fs=SR, output='sos'), x, axis=0).astype(np.float32)
_ir = {}
def reverb(x, seg=2.5, mix=.35):
    if seg not in _ir:
        n = int(seg * SR); e = np.exp(-np.linspace(0, 7, n)); ir = (rng.standard_normal((n, 2)) * e[:, None]).astype(np.float32); ir[:, 0] = filtro(ir[:, 0:1], 'low', 5000)[:, 0]; ir[:, 1] = filtro(ir[:, 1:2], 'low', 5000)[:, 0]; _ir[seg] = ir / np.sqrt((ir ** 2).sum(0))
    ir = _ir[seg]; w = np.stack([fftconvolve(x[:, k], ir[:, k])[:len(x) + len(ir) - 1] for k in range(2)], 1)
    out = np.zeros_like(w); out[:len(x)] += x * (1 - mix); out += w * mix; return out.astype(np.float32)
def tom(x, semitons):
    if semitons == 0: return x
    k = 2 ** (semitons / 12); idx = np.arange(0, len(x) - 1, k); i0 = idx.astype(int); fr = (idx - i0)[:, None]
    return (x[i0] * (1 - fr) + x[i0 + 1] * fr).astype(np.float32)
def poe(fonte, t0, db=0, a=0, dur=None, fi=.01, fo=.05, lp=None, hp=None, st=0, rev=None, pan=0, loop=False):
    """coloca um som: fonte (id do Freesound, caminho ou array), em t0 (s), ganho em dB, recorte a..a+dur, fades, filtros, tom, reverb, pan"""
    x = fonte if isinstance(fonte, np.ndarray) else carrega(fonte)
    if x is None: print('  (faltou)', fonte); return
    x = x[int(a * SR):]
    if dur is not None:
        n = int(dur * SR)
        if loop and len(x) < n: x = np.tile(x, (n // max(1, len(x)) + 1, 1))
        x = x[:n]
    x = tom(x, st)
    if hp: x = filtro(x, 'high', hp)
    if lp: x = filtro(x, 'low', lp)
    if rev: x = reverb(x, *rev)
    x = x.copy(); n = len(x); nfi, nfo = min(n, int(fi * SR)), min(n, int(fo * SR))
    if nfi: x[:nfi] *= np.linspace(0, 1, nfi)[:, None]
    if nfo: x[-nfo:] *= np.linspace(1, 0, nfo)[:, None]
    x *= 10 ** (db / 20); x[:, 0] *= min(1, 1 - pan); x[:, 1] *= min(1, 1 + pan)
    i = int(t0 * SR); j = min(N, i + n); MIX[i:j] += x[:j - i]
# ── SÍNTESE: drone (sub + quinta + oitava, levemente desafinado, filtrado), riser (ruído subindo + tom subindo)
def drone(t0, dur, nota=36.7, db=-18, fi=2, fo=2, brilho=600, trem=.08):
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for mult, amp in [(1, 1), (1.5, .45), (2, .5), (3, .18), (4.01, .12)]:
        for det in (-.12, .12): s += amp * np.sin(2 * np.pi * nota * mult * (1 + det / 100) * t + rng.random() * 6)
    s *= 1 + trem * np.sin(2 * np.pi * .17 * t); x = np.stack([s, np.roll(s, 37)], 1).astype(np.float32); x = filtro(x, 'low', brilho) / 4
    poe(x, t0, db, fi=fi, fo=fo)
def riser(t0, dur, db=-14):
    n = int(dur * SR); t = np.arange(n) / SR; u = t / dur
    ru = rng.standard_normal((n, 2)).astype(np.float32); x = np.zeros((n, 2), np.float32)
    for k in range(8): seg = slice(k * n // 8, (k + 1) * n // 8); x[seg] = filtro(ru[seg], 'band', [200 + 2500 * k / 8, 400 + 5000 * k / 8])
    f = 80 * 2 ** (3 * u); ph = 2 * np.pi * np.cumsum(f) / SR; x += (np.sin(ph) * .5)[:, None]
    x *= (u ** 2.2)[:, None]; poe(x.astype(np.float32), t0, db, fi=.05, fo=.02)
def sub(t0, db=-6, f0=55, dur=1.6):
    n = int(dur * SR); t = np.arange(n) / SR; f = f0 * np.exp(-t * 1.2) + 28; s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2)
    poe(np.stack([s, s], 1).astype(np.float32), t0, db, fi=.003, fo=.2)
A = INI
print('compondo…')
# ── ABERTURA
poe('785818', 0, -12, dur=6.6, fi=2.0, fo=1.2, lp=3000)                                  # vento
drone(0, 6.4, nota=36.7, db=-16, fi=3.0, fo=1.5, brilho=420)
poe('426642', 1.0, -20, a=0, dur=5, lp=2200, rev=(3.5, .6), fo=2.5)                      # um sino muito longe
poe(HIT + 'bfh1_rock_hit_01.ogg', 1.6, -14, lp=300, rev=(2.5, .5), fo=1.5)              # o texto entra (batida surda)
# ── SANTA CLARISSA: sinos, coro grave, fogo, a torre desabando
S = A['clarissa']
poe('622816', S - .4, -14, a=2, dur=9.6, fi=1.2, fo=1.5, lp=4500, rev=(2.5, .35))         # os sinos
poe('278903', S, -15, a=0, dur=9.4, fi=1.5, fo=1.2, st=-2, rev=(3.0, .4))                 # o coro, grave
drone(S, 9.4, nota=36.7, db=-20, fi=.6, fo=1.0, brilho=520)
poe(FST + '181562_Fire_Crackling_02.mp3', S, -16, a=40, dur=9.2, fi=.8, fo=1.0)           # fogo
T_DES = S + (1.7 - .2)
poe('855092', T_DES - .1, -3, dur=4.5, fo=1.5, lp=6000)                                   # a torre desabando
poe('426642', T_DES + .5, -10, a=0, dur=2.5, st=-5, lp=3000, rev=(2.0, .45), fo=1.0)      # o SINO caindo (o som dele, mais grave, se perdendo)
sub(T_DES + .9, -4, 50)
poe('712918', T_DES + 1.2, -10, dur=3.0, fo=1.2)                                          # entulho
# ── CRUZ FORMOSA: metal ritmado, explosões distantes, graves; a explosão perto = o corte
C = A['formosa']
drone(C, 8.2, nota=32.7, db=-15, fi=.5, fo=.3, brilho=380, trem=.2)
for k, tt in enumerate(np.arange(C + .3, C + 7.8, 1.2)): poe('352717', tt, -15 - (k % 3) * 2, dur=1.2, st=-3 - (k % 3) * 2, lp=2500, rev=(1.5, .3), fo=.6)
for tt in (2.4, 4.6): poe('476225', C + tt, -9, dur=3.5, lp=1200, rev=(2.5, .35), fo=1.5); sub(C + tt + .05, -10, 45)
poe('642947', C + 7.85, -2, dur=3.5, lp=4000, fo=1.4); sub(C + 7.85, 0, 60, 2.0)       # a explosão PERTO (o clarão do corte)
# ── MONTE CALVÁRIO: o pulso (taiko) e o caos
M_ = A['calvario']
poe('491277', M_ + .2, -11, dur=10.8, loop=True, fi=1.5, fo=.4, lp=5000)                  # taiko em pulso
poe('486140', M_ + 5.6, -8, dur=2); poe('486140', M_ + 8.0, -8, dur=2)
poe('459101', M_ + .5, -13, dur=10.5, fi=1.0, fo=.5); poe('491405', M_ + 2.5, -14, dur=8.5, fi=1.0, fo=.5, pan=-.3); poe('435716', M_ + 4.5, -12, dur=6.5, fi=.6, fo=.4, pan=.3)
poe('760552', M_ + 3.0, -12, dur=5.0, fi=.4, fo=.8)                                       # gente correndo (o plano de lado)
poe('682772', M_ + 5.6, -10, dur=2.6, fo=.6)                                              # passos passando pela câmera
poe('324276', M_ + 1.0, -24, dur=10, fi=2.0, fo=.6, lp=2500, rev=(2.5, .4))               # sirene longe
poe('177253', M_ + 7.9, -14, dur=2.2, fo=.6); poe('479756', M_ + 8.3, -12, dur=2.0, fo=.6)  # vaca, cavalo (o plano dos animais)
poe(FST + '181562_Fire_Crackling_02.mp3', M_, -18, a=80, dur=11, fi=.5, fo=.6)
riser(M_ + 8.6, 2.6, -13)
# ── AULTON: quase silêncio
U = A['aulton']
poe('438861', U, -15, dur=7.6, fi=1.2, fo=.8, lp=2500)                                    # vento
drone(U, 7.6, nota=27.5, db=-28, fi=2.5, fo=1.0, brilho=200)
poe('453823', U + 2.2, -24, dur=2.5, lp=3000, rev=(2.0, .5), fo=1.0)                      # um estalo, entulho mexendo longe
poe('426642', U + 4.6, -27, dur=4, lp=1500, rev=(4.0, .7), fo=2.5)                        # um sino muito, muito longe
# ── AS BANDEIRAS: tecido, vento, fogo; o coro e o violoncelo voltam e crescem
B = A['bandeiras']
for k, (ini, src) in enumerate([(0, '448975'), (2.0, '701647'), (4.0, '448975'), (6.0, '701647')]): poe(src, B + ini, -5 if k != 3 else -11, a=k * 1.5, dur=2.3, fi=.15, fo=.3)
poe('483323', B, -9, dur=2.2, fo=.4)                                                     # A: o fogo pegando
poe('785818', B + 2.0, -11, a=10, dur=2.2, fi=.1, fo=.3)                                  # C: a ventania que rasga
poe(HIT + 'bfh1_hit_06.ogg', B + 4.55, -9, lp=1500); poe(HIT + 'bfh1_hit_04.ogg', B + 4.8, -14, lp=1500)   # B: o pano bate no chão
poe('278903', B + .5, -11, a=3, dur=7.5, fi=2.0, fo=.3, st=-2, rev=(3.0, .4))
poe('867608', B, -8, dur=7.6, fi=2.0, fo=.4, loop=True)                                  # violoncelo grave
riser(B + 4.6, 3.0, -12)
# ── A DIVISÃO: grave crescendo, a rachadura, a RUPTURA
V = A['divisao']
drone(V, 3.2, nota=27.5, db=-12, fi=2.5, fo=.05, brilho=300, trem=.3)
poe('571173', V + 1.2, -10, dur=1.9, fi=.2, fo=.1, lp=3000)                               # a rachadura raspando
poe('453823', V + 1.4, -12, dur=1.6, fo=.2)
for k in range(6): poe(HIT + 'bfh1_rock_hit_01.ogg', V + 1.25 + k * .3, -16 + k, lp=800)
poe('697057', V + 3.0, -2, dur=4.5, fo=1.8)                                               # a RUPTURA (braam)
poe('486140', V + 3.0, -4, dur=2.0); sub(V + 3.0, 0, 62, 2.4)
poe('476225', V + 3.05, -10, dur=4.0, lp=900, fo=2.0)
drone(V + 3.2, 3.6, nota=24.5, db=-14, fi=.1, fo=1.2, brilho=260, trem=.25)               # a terra afastando (grave longo)
# ── A BANDEIRA NACIONAL: a música some aos poucos; tecido, fogo, vento; o último impacto no título; brasas
Nn = A['nacional']
poe('278903', Nn, -15, a=6, dur=9.0, fi=1.0, fo=6.0, st=-2, rev=(3.5, .5))                # o coro vai sumindo
drone(Nn, 10, nota=36.7, db=-19, fi=1.0, fo=7.0, brilho=400)
for k in range(6): poe('448975' if k % 2 == 0 else '701647', Nn + k * 2.0, -7 + (2 if 2 <= k <= 4 else 0), a=2 + k, dur=2.4, fi=.3, fo=.4)   # o pano batendo
poe('438861', Nn, -16, a=4, dur=12, fi=1.5, fo=2.0)                                        # vento
poe('628274', Nn + 1.8, -7, dur=9.5, fi=1.5, fo=2.5)                                     # o fogo crescendo
poe(FST + '181562_Fire_Crackling_02.mp3', Nn + 3, -7, a=120, dur=12, fi=1.0, fo=2.5)
poe('697057', T_LOGO, -3, dur=5.0, fo=3.0); sub(T_LOGO, -2, 48, 3.0); poe('486140', T_LOGO, -7, dur=2.5)   # o ÚLTIMO IMPACTO (o título)
poe(FST + '181562_Fire_Crackling_02.mp3', T_LOGO + .5, -14, a=150, dur=DUR - T_LOGO - .5, fi=.5, fo=1.5)    # as brasas
poe('426642', T_TOCA - .3, -13, a=.8, dur=DUR - T_TOCA + .3, lp=2800, rev=(3.5, .6), fo=1.2)               # a Toca: um sino distante
# ── master: limita os picos e normaliza
pk = np.abs(MIX).max(); print('pico antes', round(float(pk), 2))
MIX = np.tanh(MIX * 1.15) / np.tanh(1.15); MIX *= .89 / max(1e-6, np.abs(MIX).max())
MIX = MIX[:int(DUR * SR)]
f = np.linspace(1, 0, int(.6 * SR)); MIX[-len(f):] *= f[:, None]
import wave
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(MIX, -1, 1) * 32767).astype('<i2').tobytes())
print('ok', OUT)
