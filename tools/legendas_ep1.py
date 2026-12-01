"""LEGENDAS do EP1 completo (01/12, diretor: "faltou as legendas"). Os tempos vêm das próprias falas, não de estimativa:
- cenas novas (60–71): material/voz-ep1.json (início de cada fala na cena + duração = o envelope da voz, 30 por segundo);
- cenas antigas (41, 42, 45, 57, 46, 47, 48, 50, 51): edicao/src/legendas_ep1a.json (a linha do tempo do v4 refeita, tools/som4_ep1.py).
Cada cena entra no ponto em que começa no episódio (a mesma lista de tools/montar_ep1.py). Estilo do filme v4 (edicao/src/Filme4.tsx):
nome de quem fala em VERDE, texto claro numa caixa verde-escura embaixo, fonte mono.
Saídas: <base>.ass (pra gravar no vídeo) e <base>.srt (pra subir no YouTube como legenda que liga/desliga).
uso: python3 tools/legendas_ep1.py <base-sem-extensão>"""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(__file__))
from montar_ep1 import CENAS, dur
BASE = sys.argv[1]
NOME = {'adryan': 'ADRYAN', 'gusta': 'GUSTA', 'igor': 'IGOR', 'metalis': 'METALIS', 'nicolas': 'NICOLAS', 'dom': 'DOM', 'oliveira': 'OLIVEIRA', 'luan': 'LUAN'}
# onde cada cena começa no episódio
OFF, t = {}, 0.0
for f, a0, d in CENAS:
    D = d or dur(f); chave = re.search(r'/(\d\d)-', f).group(1); OFF[chave] = (t, D, a0); t += D
LEG = []   # (início, fim, quem, texto)
def partes(txt, ini, d):
    """fala longa → pedaços por frase (≤ ~80 letras), tempo proporcional ao tamanho"""
    frases = re.findall(r'[^.?!…]+(?:\.\.\.|[.?!…]+)?\s*', txt) or [txt]
    blocos, cur = [], ''
    for fr in frases:
        if cur and len(cur) + len(fr) > 80: blocos.append(cur.strip()); cur = fr
        else: cur += fr
    if cur.strip(): blocos.append(cur.strip())
    tot = sum(len(b) for b in blocos); a = ini
    for b in blocos: e = a + d * len(b) / tot; yield a, e, b; a = e
V = json.load(open('material/voz-ep1.json'))
for cena, falas in V.items():
    if cena not in OFF: continue
    o = OFF[cena][0]
    for f in falas:
        if f['texto'].startswith('('): continue                       # "(susto)": não é fala
        for a, e, b in partes(f['texto'], o + f['t'], len(f['env']) / 30): LEG.append((a, e, f['quem'], b))
A = json.load(open('edicao/src/legendas_ep1a.json')); INI, acc = {}, 0
for n, d in A['planos']: INI[n[:2]] = (acc, d); acc += d
for l in A['legendas']:
    s = l['startMs'] / 1000
    for k, (i0, d) in INI.items():
        if i0 <= s < i0 + d and k in OFF and OFF[k][2] is not None:
            LEG.append((OFF[k][0] + s - i0, OFF[k][0] + l['endMs'] / 1000 - i0 - .25, l['quem'], l['text'])); break
LEG.sort()
# fim: .25 s depois da fala, sem encostar na próxima; mínimo de 1,2 s na tela
out = []
for i, (a, e, q, txt) in enumerate(LEG):
    fim = max(e + .25, a + 1.2)
    if i + 1 < len(LEG): fim = min(fim, LEG[i + 1][0] - .05)
    out.append((a, fim, q, txt))
def ts_srt(x): h, r = divmod(x, 3600); m, s = divmod(r, 60); return f'{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}'
def ts_ass(x): h, r = divmod(x, 3600); m, s = divmod(r, 60); return f'{int(h)}:{int(m):02d}:{s:05.2f}'
with open(BASE + '.srt', 'w') as f:
    for i, (a, e, q, txt) in enumerate(out, 1): f.write(f'{i}\n{ts_srt(a)} --> {ts_srt(e)}\n{NOME.get(q, q.upper())}: {txt}\n\n')
VERDE, CLARO, CAIXA = '&H006AFF39', '&H00F0FFEA', '&H33060C02'          # ASS: &HAABBGGRR (#39ff6a · #eafff0 · caixa rgba(2,12,6,.8))
with open(BASE + '.ass', 'w') as f:
    f.write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Fala,DejaVu Sans Mono,40,{CLARO},{CLARO},{CAIXA},{CAIXA},-1,0,0,0,100,100,0,0,3,12,0,2,200,200,70,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""")
    for a, e, q, txt in out: f.write(f"Dialogue: 0,{ts_ass(a)},{ts_ass(e)},Fala,,0,0,0,,{{\\c{VERDE}&}}{NOME.get(q, q.upper())}:{{\\c{CLARO}&}} {txt}\n")
print(len(out), 'legendas →', BASE + '.ass', BASE + '.srt')
for a, e, q, txt in out: print(f'{a:7.2f}–{e:7.2f} {q:9s} {txt}')
