"""TRILHA do trailer v5.1 — sobre os MESMOS tempos da montagem (importa PL/INI de tools/trailer_v51.py). A trilha v5 fica como estava.
V5.1 (pedido do diretor, 3/12: "não faz muito sentido a música" e "aquele som de suspense nas bandeiras e no mapa rasgando ficou ruim"):
  - continua com SÓ DUAS MÚSICAS, agora duas peças orquestrais longas de Kevin MacLeod (incompetech.com, CC BY 4.0), sem laço nenhum:
    Música 1 — "The Parting": o país em paz e a cidade viva; some quando a ameaça aparece.
    Música 2 — "Devastation and Revenge": o zumbido escuro entra com a ameaça; a ORQUESTRA (0:49 da faixa) entra exatamente no IMPACTO na
      igreja; a parte orquestral acaba (2:01) no começo das bandeiras e o fecho da própria faixa (guitarra e voz de luto, 2:36) leva as
      bandeiras, Barloth, o mapa e o título até o último segundo. (A "Doom Approaches" da v5 era uma vinheta de 15 s repetida 6 vezes.)
  - bandeiras, Barloth e mapa: SAÍRAM o braam distorcido, os taikos a cada corte, o riser, os drones e o "Machine War". Fica só o som do
    que está na tela (o pano, o fogo, o vento, o tremor quando o mapa racha).
  - o resto (eventos sincronizados das cidades) é o da v5.
uso: python3 tools/trilha_v51.py <saida.wav>"""
import sys, os, glob, subprocess, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
sys.path.insert(0, os.path.dirname(__file__))
import trailer_v51 as TV
SR = 48000
OUT = sys.argv[1]
FS4 = 'material/modelos/freesound/trailer4/'; FS3 = 'material/modelos/freesound/trailer3/'; FST = 'material/modelos/freesound/trailer/'
OGA = 'material/modelos/oga/'; HIT = OGA + 'cena71/75-cc0-breaking-falling-hit-sfx/x/'
WHOOSH = OGA + 'cena71/air-whoosh/whoosh2_0.wav'; RUMBLE = OGA + 'cena71/rumbleexplosion/rumble.flac'
CANHAO = [OGA + f'25-CC0-bang-sfx/cannon_0{k}.ogg' for k in range(1, 6)]
IC = 'material/modelos/incompetech/'; T4 = 'material/modelos/itch/trailer4/'; CR = T4 + 'crowshade__post-dream-music/x/'; SW = T4 + 'therealswirls__psx-horror-music/x/'
MOTOR = T4 + 'ggbot__psx-style-cars/x/Sound effects/Car_Engine_Loop.ogg'; MOTOR2 = T4 + 'ggbot__psx-style-cars/x/Sound effects/Car2_Engine_Loop.ogg'
INI = TV.INI; DUR = TV.DUR; T_LOGO = TV.T_LOGO; T_TOCA = TV.T_TOCA
AB, SC, SD, CF, MC, AU, AD, BA, NA, DV, BR = INI
N = int(DUR * SR) + SR; MIX = np.zeros((N, 2), np.float32)
rng = np.random.default_rng(11)
def arq(id_ou_caminho):
    if os.path.exists(id_ou_caminho): return id_ou_caminho
    g = glob.glob(FS4 + f'{id_ou_caminho}_*') + glob.glob(FS3 + f'{id_ou_caminho}_*') + glob.glob(FST + f'{id_ou_caminho}_*'); return g[0] if g else None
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
    i = max(0, int(t0 * SR)); j = min(N, i + n); MIX[i:j] += x[:j - i]
# ── SÍNTESE: drone, riser, sub (as mesmas da v4)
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
# ── os EVENTOS de guerra (um jeito pra cada, reusado em todas as cidades)
def missil(t0, t1, db=-12, pan=0):
    """o assobio do míssil chegando: o 'whoosh' esticado (tom mais grave = mais longo) e subindo de volume até o impacto"""
    w = carrega(WHOOSH); st = -12 * np.log2(max(1.0, (t1 - t0) / (len(w) / SR)))   # estica pra durar o voo
    x = tom(w, max(-14, st)); x = x[:int((t1 - t0) * SR)].copy(); n = len(x); x *= (np.linspace(.15, 1, n) ** 2)[:, None]
    poe(x, t1 - n / SR, db, fi=.05, fo=.02, lp=6000, pan=pan)
def impacto(t, db=-2, grande=True, pan=0):
    poe('476225', t - .02, db, dur=5.0, fo=2.5, pan=pan); sub(t, db + 1, 52 if grande else 62, 2.4 if grande else 1.4)
    poe('642947', t, db - 5, dur=2.5, fo=1.0, pan=pan); poe(RUMBLE, t + .05, db - 8, dur=4.0, fo=2.0, lp=2500)
def tiro_canhao(t, k=0, db=-4, pan=0):
    poe(CANHAO[k % 5], t, db, dur=2.5, fo=1.0, pan=pan); sub(t, db - 2, 70, .9)
def desaba(t, db=-10, dur=5.0): poe('712918', t, db, dur=dur, fi=.05, fo=1.5, lp=4000)
# ═══ ABERTURA (0 → SC): o país em paz — "The Parting" (MÚSICA 1), vento leve; ela some enquanto a ameaça cresce (até o impacto)
M1_FIM = SC + 11.5
poe(IC + 'The Parting.mp3', AB, -3, a=0, dur=M1_FIM - AB, fi=1.2, fo=5.0)
poe('438861', AB, -24, a=2, dur=SC + 1, fi=2.0, fo=1.0, lp=3000)
# ═══ SANTA CLARISSA ANTES (121): a rua viva — carros passando, um sino da matriz; a AMEAÇA; o MÍSSIL; o IMPACTO (11,5 · 12,7); a fuga
poe(MOTOR, SC + .2, -24, dur=9.0, fi=1.2, fo=1.5, lp=2200, loop=True); poe(MOTOR2, SC + 2.5, -27, dur=6.5, fi=1.5, fo=1.5, lp=1800, st=-2, loop=True, pan=.3)
poe('426642', SC + 1.2, -22, a=1, dur=7, lp=2600, rev=(3.5, .6), fo=2.5)                      # o sino da igreja (a que vai cair)
missil(SC + 9.4, SC + 11.5, -10); missil(SC + 10.9, SC + 12.7, -14, pan=.3)
impacto(SC + 11.5, -1); impacto(SC + 12.7, -6, grande=False, pan=.25)
poe('141563', SC + 11.6, -12, dur=2.0, rev=(2.0, .35))                                          # o vitral estourando
poe('459101', SC + 12.0, -14, a=1, dur=3.0, fi=.2, fo=1.0); poe('682772', SC + 12.3, -16, dur=2.6, fi=.2, fo=.6)   # gritos, gente correndo
# ═══ MÚSICA 2 — "Devastation and Revenge", em DOIS trechos da própria faixa (sem laço):
#   A: 0:41 → 2:01,4 da faixa, posta de modo que a ORQUESTRA (0:49,0) caia no impacto (SC+11,5): o zumbido entra com a ameaça (SC+3,5)
#   B: o fecho (2:36,3 → fim: guitarra e voz) a partir do fim da parte orquestral — bandeiras, Barloth, o mapa e o título
D_R = IC + 'Devastation and Revenge.mp3'; ORQ = 49.0; M2 = SC + 11.5; A0 = M2 - (ORQ - 41.0); FA = M2 + (121.4 - ORQ); FB = 156.3
mA = carrega(D_R)[int(41.0 * SR):int(121.4 * SR)].copy(); mB = carrega(D_R)[int(FB * SR):].copy()
env = [(A0, -2), (M2, -2), (CF + 11.2, -2), (CF + 12.0, -9), (CF + 16.0, -9), (CF + 17.0, -2), (AD, -2), (AD + 1.0, -7), (FA, -7)]
tt = np.arange(len(mA)) / SR + A0; g = 10 ** (np.interp(tt, [p for p, _ in env], [v for _, v in env]) / 20); mA *= g[:, None].astype(np.float32)
poe(mA, A0, 0, fi=3.0, fo=.6)
poe(mB, FA - .1, 8, dur=DUR - FA + .1, fi=.15, fo=1.2)
# ═══ SANTA CLARISSA DEPOIS (124): a mesma rua à noite — fogo perto, vento, sirene muito longe
poe('483323', SD - .5, -11, a=10, dur=9.6, fi=1.2, fo=1.0); poe(FST + '181562_Fire_Crackling_02.mp3', SD, -12, a=60, dur=9, fi=.8, fo=1.0)
poe('785818', SD, -18, a=5, dur=9.2, fi=1.0, fo=1.0); poe('324276', SD + 1.5, -28, dur=7, lp=1800, fi=1.5, fo=1.5, rev=(2.5, .4))
# ═══ CRUZ FORMOSA (125): sirene longe, os motores dos tanques; tiro do tanque 1 (4,6); o míssil antitanque (5,8 → 6,6); a resposta (10,4)
poe('264408', CF, -22, dur=11, fi=1.5, fo=1.2, lp=2500, rev=(2.5, .4))
poe('332383', CF, -14, dur=11.5, fi=1.0, fo=1.0, st=-5, lp=1400); poe(MOTOR2, CF + .5, -20, dur=10.5, fi=1.0, fo=1.0, st=-10, lp=900, loop=True)   # motor + esteiras
tiro_canhao(CF + 4.6, 0, -3); impacto(CF + 4.85, -8, grande=False, pan=-.3)
poe(WHOOSH, CF + 5.8, -10, dur=.9, st=-3, fo=.2, pan=.3); impacto(CF + 6.6, -4, grande=False)
for k in range(4): poe(HIT + f'bfh1_metal_falling_0{1 + k % 3}.ogg', CF + 6.8 + k * .35, -16 + k, lp=1800, dur=1.0)
poe('337242', CF + 7.4, -14, lp=2600, rev=(1.5, .3)); poe('337242', CF + 8.9, -16, lp=2200, rev=(1.5, .3), pan=.4)   # rajadas
tiro_canhao(CF + 10.4, 2, -2, pan=.2); impacto(CF + 10.6, -6, grande=False, pan=.3)
# o ESCUDO (CF+11,5 → fim): o barulho some; o vento e um zumbido grave de violoncelo (o choque, como na v4)
poe('867608', CF + 11.4, -8, dur=6.0, fi=.4, fo=1.2); poe('785818', CF + 11.4, -18, a=5, dur=6.2, fi=.8, fo=1.0)
poe('483323', CF + 15.5, -12, a=40, dur=2.6, fi=.6, fo=.6); sub(CF + 16.4, -10, 40, 2.4)
# ═══ MONTE CALVÁRIO (127): o entorno ardendo; 3 mísseis (2,3 · 3,9 · 7,3); a fuga (gritos, passos); o incêndio no plano final
poe('483323', MC, -10, a=80, dur=19, fi=1.2, fo=1.5); poe('628274', MC + 14.5, -10, a=4, dur=4.6, fi=1.2, fo=1.0)
for T, d, p in [(2.3, -4, -.2), (3.9, -6, .25), (7.3, -2, 0)]: missil(MC + T - 1.6, MC + T, -12, pan=p); impacto(MC + T, d, pan=p)
desaba(MC + 7.6, -11, 5.0)
poe('459101', MC + 7.8, -12, a=1, dur=6.8, fi=.3, fo=1.2); poe('491405', MC + 8.5, -15, a=2, dur=6.5, fi=.5, fo=1.5)
poe('682772', MC + 8.0, -12, dur=6.0, fi=.2, fo=.4); poe('682772', MC + 11.5, -15, a=1.5, dur=3.5, fi=.2, fo=.4, pan=-.3)
poe('454103', MC + 11.0, -18, dur=4.0, fi=.4, fo=.6)                                            # o caminhão parado de motor ligado
# ═══ AULTON (128): vento, os 3 mísseis nas torres (1,9 · 3,5 · 7,6), os desabamentos; o URSINHO: quase silêncio
poe('438861', AU, -18, a=4, dur=13.6, fi=1.0, fo=1.0); poe('785818', AU, -16, a=15, dur=13.6, fi=1.0, fo=1.0)
for T, d, p in [(1.9, -6, .3), (3.5, -6, -.3), (7.6, -2, -.2)]: missil(AU + T - 1.7, AU + T, -13, pan=p); impacto(AU + T, d, pan=p); desaba(AU + T + .3, -12, 4.0)
poe('453823', AU + 8.6, -16, dur=1.8, lp=2500, rev=(2.5, .5))
# ═══ AULTON DEPOIS (129): a cidade arrasada e os mortos — vento uivando, brasas estalando perto, tiros muito longe; nenhum grito
poe('438861', AD - .3, -8, a=10, dur=10.6, fi=1.2, fo=1.0); poe(FST + '181562_Fire_Crackling_02.mp3', AD, -10, a=100, dur=10, fi=1.0, fo=1.0)
poe('109484', AD + 1.0, -16, a=6, dur=8.5, fi=1.5, fo=2.0)
poe('867608', AD + 6.0, -14, dur=4.5, fi=1.5, fo=1.2)                                            # o olhar desce pro corpo
# ═══ BANDEIRAS (126): só o que está na tela — A queima (fogo), C rasga e a tira voa (pano), B despenca do mastro (pano), D vira cinza (vento)
for k, tc in enumerate([0, 3.6, 6.8, 9.6]): poe('701647' if k % 2 else '448975', BA + tc, -10, a=1 + k, dur=3.4 - k * .3, fi=.2, fo=.5)
poe('483323', BA, -14, a=120, dur=3.8, fi=.4, fo=.8)                                              # A: o fogo no pano
poe('701647', BA + 3.6 + 1.3, -6, a=4, dur=1.6, fi=.05, fo=.6, hp=300)                            # C: o rasgo (o pano estala solto)
poe(HIT + 'bfh1_hit_06.ogg', BA + 6.8 + 2.0, -18, lp=900)                                         # B: o pano bate no chão (abafado)
poe('438861', BA + 9.6, -14, a=6, dur=2.8, fi=.5, fo=.8)                                          # D: o vento leva a cinza
# ═══ BARLOTH → O MAPA → AS BRASAS: o pano e o vento; o mapa racha com um TREMOR de terra (sem braam, sem taiko, sem riser)
for k in range(4): poe('448975' if k % 2 == 0 else '701647', NA + k * 1.9, -10, a=2 + k, dur=2.2, fi=.3, fo=.4)
poe('438861', NA, -17, a=4, dur=8, fi=1.0, fo=1.0)
poe('855092', DV + .9, -12, dur=4.2, fi=.6, fo=1.4, lp=1800)                                       # a terra treme enquanto a rachadura abre
poe(RUMBLE, DV + 2.9, -14, dur=3.5, lp=700, fi=.1, fo=1.8)                                        # a RUPTURA ("DUAS PARTES."), grave e contida
poe('438861', BR, -18, a=4, dur=DUR - BR, fi=1.0, fo=1.5)
poe(FST + '181562_Fire_Crackling_02.mp3', BR, -13, a=150, dur=DUR - BR, fi=.5, fo=1.5)       # as brasas
sub(T_LOGO, -12, 44, 2.6)                                                                          # o título: só um grave surdo por baixo da música
poe('426642', T_TOCA - .3, -15, a=.8, dur=DUR - T_TOCA + .3, lp=2800, rev=(3.5, .6), fo=1.2)               # a Toca: um sino distante
# ── master: limita os picos e normaliza
pk = np.abs(MIX).max(); print('pico antes', round(float(pk), 2))
MIX = np.tanh(MIX * 1.15) / np.tanh(1.15); MIX *= .89 / max(1e-6, np.abs(MIX).max())
MIX = MIX[:int(DUR * SR)]
f = np.linspace(1, 0, int(.6 * SR)); MIX[-len(f):] *= f[:, None]
import wave
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(MIX, -1, 1) * 32767).astype('<i2').tobytes())
print('ok', OUT)
