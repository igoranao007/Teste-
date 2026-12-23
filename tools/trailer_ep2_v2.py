"""TRAILER DO EP2, versão 2 — montagem com LEGENDA. uso: python3 tools/trailer_ep2_v2.py <pasta com mix.wav> <saida.mp4> [MB]
Corta os clipes de out/ pela linha do tempo (tools/ep2_tempos.py), acabamento de cinema (faixas 2,39:1 só DEPOIS da fita, vinheta, granulado leve, cor) e compressão em 2 passadas até caber."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(__file__)); from ep2_tempos2 import *
D, SAI = sys.argv[1:3]; MB = float(sys.argv[3]) if len(sys.argv) > 3 else 12.6; F = 30; FONTE = 'Inter'; run = lambda *a: subprocess.run(['ffmpeg', '-y', '-v', 'error', *a], check=True)
# a faixa de cima esconde 128 px: nos closes o quadro DESCE (até 128 px, de graça) pra não cortar olhos, orelhas e crista. {página: [(de, até, px)]} em segundos da página
DESCE = {'172': [(3.6, 5.7, 100), (11.9, 14, 90)], '173': [(0, 2.65, 100), (6.95, 9.2, 120)], '175': [(2.9, 5.6, 125)], '177': [(3.05, 5.95, 125), (5.95, 6.95, 50), (10.55, 12.95, 128), (12.95, 15.0, 70), (19.21, 20, 60)], '178': [(5.35, 5.9, 100)],
         '179': [(0, 2.75, 128), (2.75, 5.6, (0, 128, 1.7)), (6.4, 8.2, 120)], '180': [(1.75, 4.05, 60), (5.5, 7.95, (0, 115)), (15.05, 16.23, 90), (16.23, 18.67, 60), (18.67, 20, (30, 110))]}          # (0, 115) = desliza de um valor ao outro em 0,6 s
passo = lambda px, a: str(px) if not isinstance(px, tuple) else f'({px[0]}+{px[1] - px[0]}*(0.5-0.5*cos(PI*clip((t-{a + .15:.3f})/{px[2] if len(px) > 2 else .6},0,1))))'
ent, fil, k = [], [], 0
for i, (p, a, d) in enumerate(PLANOS):
    n = round(d * F)
    if p == 'preto': ent += ['-f', 'lavfi', '-i', f'color=black:s=1920x1080:r={F}:d={d + .2}']; fil.append(f'[{i}:v]trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[v{i}]'); continue
    ent += ['-i', f'out/{p}.mp4']; cor = '' if p[:3] in ('161', '169') else ',eq=contrast=1.06:saturation=1.08:gamma=1.10,vignette=PI/5.2,drawbox=0:0:iw:128:black:fill,drawbox=0:ih-128:iw:128:black:fill'
    if p[:3] in DESCE: cor = ",pad=iw:ih+256:0:128,crop=iw:1080:0:'128-(" + '+'.join(f'{passo(px, x - a)}*gte(t,{x - a - .001:.3f})*lt(t,{y - a - .001:.3f})' for x, y, px in DESCE[p[:3]]) + ")'" + cor
    fil.append(f'[{i}:v]fps={F},trim=start_frame={round(a * F)}:end_frame={round(a * F) + n},setpts=PTS-STARTPTS{cor},format=yuv420p[v{i}]')
# ── legenda: branca, centrada na faixa preta de baixo (nunca briga com a imagem); voz em off em itálico
def tc(t): return f'{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}'
dur = lambda f: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
ev = []
for i, (f, a, b, txt) in enumerate(LEG):
    t0 = em(*FALAS[f]); a = t0 + a - .04; b = t0 + (dur(f'{D}/falas/{f}.wav') + .45 if b is None else b); ev.append(f"Dialogue: 0,{tc(a)},{tc(b)},{'Off' if txt[0] == '*' else 'Fala'},,0,0,0,,{{\\fad(70,90)}}{txt.lstrip('*')}")
est = lambda n, it: f'Style: {n},{FONTE},54,&H00F2F2F2,&H00FFFFFF,&H00000000,&H96000000,0,{it},0,0,100,100,0.4,0,1,2.2,0,2,80,80,37,1'
open(f'{D}/leg.ass', 'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n' + est('Fala', 0) + '\n' + est('Off', -1) + '\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n' + '\n'.join(ev) + '\n')
m = f'{D}/_mestre.mp4'; fi = TOTAL
if '--so-comprimir' not in sys.argv: run(*ent, '-filter_complex', ';'.join(fil) + ';' + ''.join(f'[v{i}]' for i in range(len(PLANOS))) + f'concat=n={len(PLANOS)}:v=1:a=0[c];[c]ass={D}/leg.ass[v]', '-map', '[v]', '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '10', m)
# som: a mixagem já sai em −14 LUFS; só uma folga pros picos não estourarem no AAC, e 112 kb/s; o resto dos bits vai pra imagem
run('-i', f'{D}/mix.wav', '-af', 'volume=0.86', '-ar', '48000', '-c:a', 'aac', '-b:a', '112k', f'{D}/_som.m4a'); ka = os.path.getsize(f'{D}/_som.m4a')
kb = int((MB * 1e6 - ka) * 8 / TOTAL / 1000 * .985); print('vídeo a', kb, 'kb/s'); base = ['-i', m, '-vf', 'scale=1280:720:flags=area,setsar=1', '-c:v', 'libx264', '-preset', 'slow', '-b:v', f'{kb}k', '-maxrate', f'{kb * 4}k', '-bufsize', f'{kb * 8}k', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-x264-params', 'aq-mode=3:deblock=-1,-1', '-passlogfile', f'{D}/_2p']
run(*base, '-pass', '1', '-an', '-f', 'null', '/dev/null'); run('-i', f'{D}/_som.m4a', *base, '-pass', '2', '-map', '1:v', '-map', '0:a', '-c:a', 'copy', '-movflags', '+faststart', '-metadata', 'title=The Green Path — Trailer do Episódio 2', SAI); print(SAI, round(os.path.getsize(SAI) / 1e6, 2), 'MB')
