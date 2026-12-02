"""TRILHA do trailer v4 (Documento Mestre §10) — sobre os MESMOS tempos da montagem (importa PL/INI de tools/trailer_v4.py).
Só áudio licenciado (créditos em entrega/trailer/CREDITOS_v4.txt): trilhas Crowshade (Post-Dream Ambient, CC BY 4.0), TheRealSwirls
(Generic PSX Horror Music, CC BY — "Svirls"), CAPTNPHANTOM (PSX Ambient Pack) + efeitos CC0/CC BY do Freesound (os da v3 e os novos) +
síntese própria (drones, sub, riser). A paisagem sonora muda com cada cidade (Doc §10):
  abertura — o país em paz: ambiente calmo, vento; o PRIMEIRO ESTRONDO no clarão (o corte)
  Santa Clarissa — sinos, fogo, vidro (a estátua e o vitral), coro grave, multidão distante
  Cruz Formosa — sirenes e alarmes, metal, motor de caminhão, rajadas distantes; no ESCUDO: tudo some, só um zumbido grave e o vento
  Monte Calvário — gritos, passos correndo, motores, fogo; percussão em pulso (o caos)
  Aulton — vento, estalos, ruído distante e silêncio (CAPTNPHANTOM "Hollow")
  bandeiras — tecido, fogo, um impacto em cada corte, riser acelerando · a divisão — a RUPTURA · as brasas — o último impacto, o sino da Toca
uso: python3 tools/trilha_v4.py <saida.wav>"""
import sys, os, glob, subprocess, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
sys.path.insert(0, os.path.dirname(__file__))
import trailer_v4 as TV
SR = 48000
OUT = sys.argv[1]
FS4 = 'material/modelos/freesound/trailer4/'; FS3 = 'material/modelos/freesound/trailer3/'; FST = 'material/modelos/freesound/trailer/'
OGA = 'material/modelos/oga/cena71/'; HIT = OGA + '75-cc0-breaking-falling-hit-sfx/x/'
T4 = 'material/modelos/itch/trailer4/'; CR = T4 + 'crowshade__post-dream-music/x/'; SW = T4 + 'therealswirls__psx-horror-music/x/'; CP = T4 + 'captnphantom__psx-ambient-pack/x/'
INI = TV.INI; DUR = TV.DUR; T_LOGO = TV.T_LOGO; T_TOCA = TV.T_TOCA
AB, SC, CF, MC, AU, BA, NA, DV, BR = INI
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

# ═══ ABERTURA (0–10,2): o país em paz — ambiente calmo (Crowshade), vento leve, um sino muito longe; o PRIMEIRO ESTRONDO no clarão
poe(CR + 'Post-Dream.ogg', AB, -8, a=20, dur=10.6, fi=2.0, fo=.15)
poe('438861', AB, -24, a=2, dur=10.5, fi=2.0, fo=.2, lp=3000)
poe('426642', AB + 2.5, -26, a=1, dur=6, lp=2400, rev=(3.5, .6), fo=2.0)
poe('476225', SC - .05, -1, dur=5.0, fo=2.5); sub(SC - .05, 0, 52, 2.6); poe('486140', SC - .05, -6, dur=1.6)
# ═══ SANTA CLARISSA: drone grave, sinos tortos, fogo; vidro quebrando na estátua/vitral; coro; multidão longe
drone(SC, 18.2, nota=36.7, db=-20, fi=1.5, fo=1.0, brilho=500)
poe(SW + 'Doom Approaches.m4a', SC + .3, -14, dur=15, fi=1.5, fo=2.5, lp=4000, loop=True)
poe('622816', SC + 1.0, -17, a=3, dur=9, lp=2600, rev=(3.0, .5), fi=.5, fo=2.0)
poe('483323', SC + 2.0, -12, a=10, dur=16, fi=1.5, fo=1.0)                                    # fogo
poe('435716', SC + 4.0, -24, a=2, dur=8, lp=1800, fi=2.0, fo=2.0)                             # gente gritando, longe
poe('141563', SC + 10.4, -9, dur=2.5, rev=(2.0, .35))                                         # o vidro (a estátua, o vitral)
poe('278903', SC + 10.0, -16, a=8, dur=6, fi=1.0, fo=2.0, st=-3, rev=(3.5, .5))              # o coro grave na igreja
poe('389793', SC + 14.6, -12, dur=2.2)                                                        # vitrine estourando na rua
poe(FST + '181562_Fire_Crackling_02.mp3', SC + 14, -8, a=60, dur=4.2, fi=.4, fo=.6)          # a rua em chamas, perto
# ═══ CRUZ FORMOSA: sirene longe, alarme, motor de caminhão parado, metal, rajadas distantes; o ESCUDO: tudo some
poe('264408', CF, -18, dur=10.5, fi=1.5, fo=1.2, lp=2500, rev=(2.5, .4))                     # a sirene (Doc §4.2)
poe('324276', CF + 3.5, -24, dur=7, lp=2000, fi=1.0, fo=1.0)
poe('332383', CF + .5, -15, dur=9.5, fi=1.0, fo=1.0)                                          # caminhão em marcha lenta
poe('618895', CF + 6.5, -20, dur=3.5, fi=.3, fo=.6, lp=3500)                                  # bipes de alarme no quartel
poe('337242', CF + 4.2, -14, lp=2200, rev=(2.5, .5)); poe('337242', CF + 8.1, -17, lp=1800, rev=(2.5, .5))
drone(CF, 10.2, nota=32.7, db=-19, fi=1.0, fo=.3, brilho=420)
for k in range(5): poe(HIT + f'bfh1_metal_falling_0{1 + k % 3}.ogg', CF + 1.2 + k * 1.9, -18 + k, lp=1600, rev=(1.5, .3), dur=1.2)
# o ESCUDO (CF+10 → +16): a sirene corta; sobra o vento e um zumbido grave de violoncelo (o choque)
poe('867608', CF + 10.0, -8, dur=6.5, fi=.4, fo=1.2)
poe('785818', CF + 10.0, -18, a=5, dur=10, fi=.8, fo=1.5)
poe('483323', CF + 16.0, -10, a=40, dur=4.2, fi=.8, fo=.6)                                    # o estádio queimando
sub(CF + 16.0, -8, 40, 3.0)
# ═══ MONTE CALVÁRIO: caos — gente gritando e correndo, motores, fogo, percussão em pulso
poe('486140', MC, -10, dur=2); poe(SW + 'Deep.m4a', MC + .2, -13, dur=19.6, fi=1.2, fo=2.0, loop=True)
poe('491277', MC + 4.6, -14, dur=10.5, fi=.8, fo=1.5, loop=True)                              # taiko em pulso
poe('459101', MC + 5.0, -12, a=1, dur=6.2, fi=.3, fo=.8); poe('491405', MC + 5.5, -14, a=2, dur=9, fi=.5, fo=1.5)
poe('682772', MC + 5.0, -11, dur=6.0, fi=.2, fo=.4); poe('682772', MC + 11.0, -14, a=1.5, dur=4, fi=.2, fo=.4)
poe('454103', MC + 11.0, -14, dur=4.2, fi=.4, fo=.6)                                          # o caminhão parado de motor ligado
poe('483323', MC + 2, -14, a=80, dur=18, fi=2, fo=1.5); poe('628274', MC + 15, -9, a=4, dur=5, fi=1.2, fo=1.2)
# ═══ AULTON: quase silêncio — vento, ambiente vazio, estalos, um tiro muito longe
poe(CP + 'Hollow.mp3', AU, -6, a=40, dur=15.2, fi=1.2, fo=1.0)
poe('785818', AU, -14, a=15, dur=15.2, fi=1.5, fo=1.0)
poe('109484', AU + 2.0, -18, a=6, dur=7, fi=1.5, fo=2.0)
poe('453823', AU + 6.5, -22, dur=1.8, lp=2500, rev=(2.5, .5))
# ═══ BANDEIRAS: o tecido, o fogo, um IMPACTO em cada corte; riser até a última
for k, tc in enumerate([0, 3.6, 6.8, 9.6]):
    poe('701647' if k % 2 else '448975', BA + tc, -7, a=1 + k, dur=3.2 - k * .3, fi=.1, fo=.3)
    if tc: poe('486140', BA + tc, -6 - k, dur=1.6); sub(BA + tc, -9, 60, 1.2)
poe('628274', BA, -12, a=1, dur=12, fi=.5, fo=.8); poe('483323', BA, -14, a=120, dur=12, fi=.5, fo=.5)
poe(SW + 'Insanity.m4a', BA, -10, dur=12.0, fi=.6, fo=.4, loop=True)
riser(BA + 6.0, 6.3, db=-12)
# ═══ BANDEIRA NACIONAL → A DIVISÃO → AS BRASAS (o mesmo desenho da v3: pano, fogo, a RUPTURA, o último impacto)
poe('697057', NA, -6, dur=3.0, fo=1.5); sub(NA, -4, 55, 2.0)
for k in range(4): poe('448975' if k % 2 == 0 else '701647', NA + k * 1.9, -8, a=2 + k, dur=2.2, fi=.3, fo=.4)
poe('628274', NA + 1.0, -8, dur=7, fi=1.0, fo=1.0); poe('438861', NA, -16, a=4, dur=8, fi=1.0, fo=1.0)
drone(DV, 7.0, nota=27.5, db=-14, fi=.5, fo=.8, brilho=300)
poe('453823', DV + 1.4, -12, dur=1.6, fo=.2)
for k in range(6): poe(HIT + 'bfh1_rock_hit_01.ogg', DV + 1.25 + k * .3, -16 + k, lp=800)
poe('697057', DV + 3.0, -2, dur=4.5, fo=1.8); poe('486140', DV + 3.0, -4, dur=2.0); sub(DV + 3.0, 0, 62, 2.4)   # a RUPTURA ("DUAS PARTES.")
poe('476225', DV + 3.05, -10, dur=4.0, lp=900, fo=2.0)
poe('438861', BR, -16, a=4, dur=DUR - BR, fi=1.0, fo=1.5)
poe(FST + '181562_Fire_Crackling_02.mp3', BR, -10, a=150, dur=DUR - BR, fi=.5, fo=1.5)       # as brasas
poe('697057', T_LOGO, -3, dur=5.0, fo=3.0); sub(T_LOGO, -2, 48, 3.0); poe('486140', T_LOGO, -7, dur=2.5)   # o ÚLTIMO IMPACTO (o título)
poe('426642', T_TOCA - .3, -13, a=.8, dur=DUR - T_TOCA + .3, lp=2800, rev=(3.5, .6), fo=1.2)               # a Toca: um sino distante
# ── master: limita os picos e normaliza
pk = np.abs(MIX).max(); print('pico antes', round(float(pk), 2))
MIX = np.tanh(MIX * 1.15) / np.tanh(1.15); MIX *= .89 / max(1e-6, np.abs(MIX).max())
MIX = MIX[:int(DUR * SR)]
f = np.linspace(1, 0, int(.6 * SR)); MIX[-len(f):] *= f[:, None]
import wave
with wave.open(OUT, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(MIX, -1, 1) * 32767).astype('<i2').tobytes())
print('ok', OUT)
