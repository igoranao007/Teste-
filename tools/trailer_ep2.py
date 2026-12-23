"""TRAILER DO EP2 — montagem. uso: python3 tools/trailer_ep2.py <pasta com mix.wav> <saida.mp4> [MB]
Corta os clipes de out/ pela linha do tempo (tools/ep2_tempos.py), acabamento de cinema (faixas 2,39:1 só DEPOIS da fita, vinheta, granulado leve, cor) e compressão em 2 passadas até caber."""
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(__file__)); from ep2_tempos import *
D, SAI = sys.argv[1:3]; MB = float(sys.argv[3]) if len(sys.argv) > 3 else 12.6; F = 30; run = lambda *a: subprocess.run(['ffmpeg', '-y', '-v', 'error', *a], check=True)
# a faixa de cima esconde 128 px: nos closes o quadro DESCE (até 128 px, de graça) pra não cortar olhos, orelhas e crista. {página: [(de, até, px)]} em segundos da página
DESCE = {'165': [(2.9, 5.6, 125)], '167': [(1.2, 2.7, 70), (2.7, 5.3, 110)], '168': [(23.0, 25.7, 60), (25.7, 32.4, 110)]}
ent, fil, k = [], [], 0
for i, (p, a, d) in enumerate(PLANOS):
    n = round(d * F)
    if p == 'preto': ent += ['-f', 'lavfi', '-i', f'color=black:s=1920x1080:r={F}:d={d + .2}']; fil.append(f'[{i}:v]trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[v{i}]'); continue
    ent += ['-i', f'out/{p}.mp4']; cor = '' if p[:3] in ('161', '169') else ',eq=contrast=1.06:saturation=1.08:gamma=1.10,vignette=PI/5.2,drawbox=0:0:iw:128:black:fill,drawbox=0:ih-128:iw:128:black:fill'
    if p[:3] in DESCE: cor = ",pad=iw:ih+256:0:128,crop=iw:1080:0:'128-(" + '+'.join(f'{px}*gte(t,{x - a - .001:.3f})*lt(t,{y - a - .001:.3f})' for x, y, px in DESCE[p[:3]]) + ")'" + cor
    fil.append(f'[{i}:v]fps={F},trim=start_frame={round(a * F)}:end_frame={round(a * F) + n},setpts=PTS-STARTPTS{cor},format=yuv420p[v{i}]')
m = f'{D}/_mestre.mp4'; fi = TOTAL
if '--so-comprimir' not in sys.argv: run(*ent, '-filter_complex', ';'.join(fil) + ';' + ''.join(f'[v{i}]' for i in range(len(PLANOS))) + f'concat=n={len(PLANOS)}:v=1:a=0[v]', '-map', '[v]', '-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '10', m)
# som: a mixagem já sai em −14 LUFS; só uma folga pros picos não estourarem no AAC, e 112 kb/s; o resto dos bits vai pra imagem
run('-i', f'{D}/mix.wav', '-af', 'volume=0.86', '-ar', '48000', '-c:a', 'aac', '-b:a', '112k', f'{D}/_som.m4a'); ka = os.path.getsize(f'{D}/_som.m4a')
kb = int((MB * 1e6 - ka) * 8 / TOTAL / 1000 * .985); print('vídeo a', kb, 'kb/s'); base = ['-i', m, '-vf', 'scale=1280:720:flags=area,setsar=1', '-c:v', 'libx264', '-preset', 'slow', '-b:v', f'{kb}k', '-maxrate', f'{kb * 4}k', '-bufsize', f'{kb * 8}k', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-x264-params', 'aq-mode=3:deblock=-1,-1', '-passlogfile', f'{D}/_2p']
run(*base, '-pass', '1', '-an', '-f', 'null', '/dev/null'); run('-i', f'{D}/_som.m4a', *base, '-pass', '2', '-map', '1:v', '-map', '0:a', '-c:a', 'copy', '-movflags', '+faststart', '-metadata', 'title=The Green Path — Trailer do Episódio 2', SAI); print(SAI, round(os.path.getsize(SAI) / 1e6, 2), 'MB')
