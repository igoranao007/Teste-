"""EP2 — base de som das CENAS: vozes no lugar certo, efeitos gravados, música (VSCO 2 CE) e mixagem com a voz mandando; também grava a legenda (.ass) da cena.
uso (num som_ep2_cXX.py):  from somcena import *;  C = Cena('c02', pasta_falas, vsco, [pastas de sons]);  C.P('gota_2', t, g) · C.A('sala_1', t, d, g) · C.nota('piano', t, d, n, v) · C.fecha('saida.wav')"""
import os, sys, json, glob, subprocess, hashlib, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt
sys.path.insert(0, os.path.dirname(__file__)); from orquestra import Orquestra
SR = 44100; R_ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tm = lambda d: np.arange(int(d * SR)) / SR; filt = lambda x, tipo, f, o=2: sosfilt(butter(o, f, tipo, fs=SR, output='sos'), x, axis=0)
norm = lambda x: x / (np.abs(x).max() + 1e-9); rms = lambda x: np.sqrt((x ** 2).mean()) + 1e-9; st = lambda x: np.stack([x, x], 1) if x.ndim == 1 else x
def por(m, x, t, g=1.0, pan=0.0):
    x = st(np.asarray(x, float)); i = int(t * SR)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(m) - i)
    if n > 0: m[i:i + n] += x[:n] * g * np.array([min(1, 1 - pan), min(1, 1 + pan)])
def ir(d, corte, sem): r = np.random.default_rng(sem); x = r.normal(size=(int(d * SR), 2)) * np.exp(-6.2 * tm(d) / d)[:, None]; x = filt(filt(x, 'low', corte, 1), 'high', 180, 1); x[:int(.012 * SR)] *= .2; return x / np.sqrt((x ** 2).sum(0))
SALA, SALAO, CELA = ir(.9, 5200, 1), ir(3.4, 4600, 2), ir(2.2, 3000, 5)
def rev(x, i, k, sobra=1.6): x = np.concatenate([st(x), np.zeros((int(sobra * SR), 2))]); return x + k * np.stack([fftconvolve(x[:, c], i[:, c])[:len(x)] for c in (0, 1)], 1)
def vari(x, r): x = st(x); r = np.interp(np.linspace(0, 1, len(x) * 3), np.linspace(0, 1, len(np.atleast_1d(r))), np.atleast_1d(r)); i = np.cumsum(r); i = i[i < len(x) - 1]; return np.stack([np.interp(i, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
def borda(x, ent, sai): x = x.copy(); i, o = max(1, int(ent * SR)), max(1, int(min(sai, len(x) / SR * .8) * SR)); i = min(i, len(x)); x[:i] *= np.linspace(0, 1, i)[:, None]; x[-o:] *= np.linspace(1, 0, o)[:, None]; return x
def grave(d=2.6, f0=92, f1=30, dec=1.7): t = tm(d); f = f1 + (f0 - f1) * np.exp(-t * 7); return np.tanh(1.7 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * dec) * np.minimum(1, t * 500)
_L = {}
PROIBIDO = {'6f11fed571f310c5061cba5b9c74beff', '5daf890e75869315efe914e7d9db07b4', 'e21787cbd41bb453eebcc11a1e87d439', '4aec75494a5b95f9f95e059628b59bd5'}      # gravação com gente FALANDO outra língua, barrada pelo CONTEÚDO (o nome do arquivo já enganou uma vez)
def ler(f):
    if hashlib.md5(open(f, 'rb').read()).hexdigest() in PROIBIDO: raise SystemExit(f'SOM PROIBIDO (gente falando outra língua): {f}')
    if f not in _L: x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32).reshape(-1, 2).astype(float); _L[f] = norm(x)
    return _L[f]
# timbre: (instrumento do VSCO, volume, lado, reverb)
TIMBRE = dict(piano=('piano', .46, 0, .75), pianoG=('piano', .30, -.1, .6), celloS=('celloS', .5, .25, .22), baixo=('baixo', .42, .3, .3), violaS=('violaS', .3, .1, .25), cello=('cello', .40, .2, .5), viol=('viol', .32, -.3, .5), violT=('violT', .2, -.2, .5), trompa=('trompa', .42, -.25, .5), tuba=('tuba', .3, .1, .3))
VOL = {'c13_68': .66, 'c13_74': .66, 'c13_44': 1.3}      # acerto fino de fala que, medida no vídeo pronto, saiu alta (grito) ou baixa demais
def presenca(x):      # voz grave que some no celular (Dom): segura o ronco, traz o corpo e a boca pra frente, com um pouco de harmônico; e comprime de leve
    x = x / (np.abs(x).max() + 1e-9); g = filt(x, 'high', 130); h = filt(filt(np.tanh(x * 5) * .5, 'high', 450), 'low', 4200); m = filt(filt(x, 'high', 380), 'low', 3800); y = .55 * g + 1.5 * m + .42 * h
    e = np.sqrt(np.convolve(y ** 2, np.ones(int(.03 * SR)) / int(.03 * SR), 'same')) + 1e-6; return norm(y * (e / e.max() + .06) ** -.32)
class Cena:
    def __init__(s, id, falas, vsco, pastas):
        s.id = id; s.J = json.load(open(f'{R_}/material/ep2/{id}.json')); s.F = s.J['falas']; s.dur = s.J['dur']; s.N = int((s.dur + .5) * SR); s.X, s.M = np.zeros((s.N, 2)), np.zeros((s.N, 2)); s.pasta = falas; s.pastas = pastas; s.O = Orquestra(vsco); s.I = {}
    def e(s, n): return s.F[f'{s.id}_{n:02d}']['t']
    def f(s, n): q = s.F[f'{s.id}_{n:02d}']; return q['t'] + q['d']
    def arq(s, n): return next(p for p in (f'{d}/{n}.mp3' for d in s.pastas) if os.path.exists(p))
    def som(s, n, a=0, d=None, ent=.008, sai=.15): return borda(ler(s.arq(n))[int(a * SR):][: int(d * SR) if d else None], ent, sai)
    def P(s, n, t, g=.5, pan=0, fx=None, **k): por(s.X, (fx or (lambda y: y))(s.som(n, **k)), t, g, pan)                                                   # efeito único
    def A(s, n, t, d, g=.2, a=0, ent=.5, sai=.5, fx=None):                                                                                                 # ambiente (emenda em laço)
        x = ler(s.arq(n))[int(a * SR):]; x = x[: int(max(d, .1) * SR)] if len(x) >= d * SR else np.tile(x, (int(np.ceil(d * SR / len(x))), 1))[: int(d * SR)]; por(s.X, (fx or (lambda y: y))(borda(x, ent, sai)), t, g)
    def nota(s, inst, t, d, n, v=60): s.I.setdefault(inst, []).append((t, d, n, v))
    def cama(s, t, d, notas=(38, 45), v=36, g=1.0): n = int(d * SR); m = s.O.naipe('baixo', [(0, d - .5, notas[0], v)], n) + sum(s.O.naipe('cello', [(.3, d - .9, x, v)], n) for x in notas[1:]) * .7; m = filt(m / rms(m) * .062, 'low', 900, 1); u = tm(d)[:n]; por(s.M, m[: len(u)] * np.minimum(1, np.minimum(u / 1.4, (d - u) / 1.4))[:, None], t, g)
    def golpe(s, t, g=.4, d=3.5, gongo='gongHit_mf'):
        n = int(d * SR); m = np.zeros((n, 2)); por(m, norm(s.O.solto('Percussion/BDrumNewhit_v5_rr1_Sum')), 0, 1); por(m, norm(s.O.solto('Percussion/' + gongo)), 0, .5); por(m, grave(d, 78, 32, 2), 0, .5); por(s.M, borda(m, .001, .4), t, g)
    def cresc(s, t, d=2.0, g=.3): x = norm(s.O.solto(f"Percussion/susCymb1-cresc-{'Short' if d < 2.4 else 'Median'}_v1")); a = np.abs(x).max(1); k = int(np.argmax(np.convolve(a[::64], np.ones(24) / 24, 'same')) * 64); por(s.M, borda(x[: k + 600], .01, .01), t - k / SR, g)     # o pico cai em t
    def vozes(s, sala=None, alvo=.17):
        V = np.zeros((s.N, 2))
        for id, q in s.F.items():
            x = ler(f'{s.pasta}/{id}.wav')[:, 0]; x = filt(x, 'high', 75); dq = q['q'] == 'dom'; x = presenca(x) if dq else x; y = x * alvo * VOL.get(id, 1) * (1.34 if dq and s.id[0] == 'q' else 1.08 if dq else 1) / np.sqrt((x[np.abs(x) > .02] ** 2).mean()); y = np.tanh(y * 1.25) / 1.25; i, k = (sala or {}).get(id, (SALA, .10)); por(V, rev(st(borda(st(y), .005, .03)), i, k), q['t'])
        return V
    def fecha(s, saida, sala=None, GM=.8, GE=.55, cortes=(), fv=None, fm=None):          # fv(voz) e fm(música, efeitos): filtros da cena (fita, rádio…)
        for k, ns in s.I.items():
            nome, g, pan, rv = TIMBRE[k]; y = np.zeros((s.N, 2)); por(y, s.O.naipe(nome, ns, s.N), 0, 1, pan); y = rev(y, SALAO, rv, 0); a = np.abs(y).max(1); r = np.percentile(a[a > a.max() * .06], 97) + 1e-9; s.M += y / r * g * .5
        t = np.arange(s.N) / SR
        for a, b, piso in cortes: s.M *= (1 - (1 - piso) * np.clip((t - a) / .2, 0, 1) * np.clip((b - t) / .3, 0, 1))[:, None]
        v = s.vozes(sala); v = fv(v) if fv else v; s.M, s.X = fm(s.M, s.X) if fm else (s.M, s.X); en = np.abs(v).max(1); j = int(.05 * SR); en = np.maximum.reduceat(en, np.arange(0, s.N, j)); en = np.repeat(np.convolve(np.maximum(np.maximum(en, np.roll(en, -2)), np.roll(en, 3)), np.ones(5) / 5, 'same'), j)[:s.N]; duck = (1 / (1 + 6 * np.clip(en, 0, .35)))[:, None]
        mu, ef = s.M * GM * duck, s.X * GE * duck ** .8; x = filt(mu + ef + v, 'high', 26); p = np.abs(x).max(1); w = int(.004 * SR); q = np.maximum.reduceat(p, np.arange(0, s.N, w)); q = np.maximum(np.maximum(q, np.roll(q, -1)), np.roll(q, 1)); g = np.minimum(1, .89 / (q + 1e-9))
        for i in range(1, len(g)): g[i] = min(g[i], g[i - 1] + .012)
        x = np.clip(x * np.interp(np.arange(s.N), np.arange(len(g)) * w + w / 2, g)[:, None], -.93, .93)[: int(s.dur * SR)]; sf.write(saida, x.astype(np.float32), SR)
        dq = {i: round(20 * np.log10(rms(v[int(q['t'] * SR):int((q['t'] + q['d']) * SR)]) / rms((mu + ef)[int(q['t'] * SR):int((q['t'] + q['d']) * SR)])), 1) for i, q in s.F.items()}; print('voz acima do fundo (dB), menores:', sorted(dq.items(), key=lambda z: z[1])[:4])
        db = lambda y: round(20 * np.log10(rms(y)), 1); print('mix', round(s.dur, 1), 's · pico', round(float(np.abs(x).max()), 2), '· voz', db(v), 'música', db(mu), 'efeitos', db(ef), '· limitou', round(float((g < .9).mean() * 100), 1), '%'); s.legenda(saida.rsplit('.', 1)[0] + '.ass')
    def legenda(s, ass):
        import re; h = lambda t: f'{int(t // 3600)}:{int(t // 60) % 60:02d}:{t % 60:05.2f}'; L = []
        for q in s.F.values():
            bl, cur = [], ''
            for fr in re.findall(r'[^.?!…,]+(?:\.\.\.|[.?!…,]+)?\s*', q['tx']):
                if cur and len(cur) + len(fr) > 62: bl.append(cur.strip()); cur = fr
                else: cur += fr
            bl.append(cur.strip())
            for i in range(len(bl) - 1):                                                  # frase começada no fim do bloco ("… vestiário. Bora,") passa inteira pro bloco seguinte
                m = re.match(r'(.*[.?!…])\s+([^.?!…]+,)$', bl[i])
                if m and len(m[2]) + len(bl[i + 1]) <= 62: bl[i], bl[i + 1] = m[1], m[2] + ' ' + bl[i + 1]
            tot = sum(map(len, bl)); a = q['t']
            for b in bl: z = a + q['d'] * len(b) / tot; L.append((a, z, q['q'].upper(), b)); a = z
        open(ass, 'w', encoding='utf-8').write(LEG + ''.join(f"Dialogue: 0,{h(a)},{h(min(z + .25, next((q[0] for q in L if q[0] > a + .01), 9e9)))},L,,0,0,0,,{{\\c{cor(n)}}}{NOMES.get(n, n)}: {tx}\n" for a, z, n, tx in L))
# cor da legenda pelo LADO do personagem (diretor, 24/12): verde = Igor e aliados · amarelo = lado do Dom · branco = neutro. Caixa escura e nome, como no EP1
LADO = {**{q: '&H6AFF39&' for q in ('IGOR', 'GAUL', 'GUSTA', 'ADRYAN', 'NICOLAS')}, **{q: '&H3CD8FF&' for q in ('DOM', 'PEDRO', 'PHANTOM', 'LUAN', 'OLIVEIRA')}}; cor = lambda n: LADO.get(n, '&HFFFFFF&')
NOMES = {'TORC1': 'TORCEDOR', 'TORC2': 'TORCEDOR', 'TORC3': 'TORCEDOR', 'REPORTER': 'REPÓRTER', 'CELIA': 'DONA CÉLIA', 'FUNCIONARIA': 'FUNCIONÁRIA'}
LEG = '''[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: L,DejaVu Sans Mono,40,&H00FFFFFF,&H00FFFFFF,&H33060C02,&H33060C02,-1,0,0,0,100,100,0,0,3,12,0,2,200,200,60,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
