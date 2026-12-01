"""TRAILER-TESTE do EP1 (01/12), no espírito do 1º teaser de "Backrooms" (A24, fev/2026): esparso, lo-fi, planos lentos, VOZES conversando
por cima de imagens quietas, quase sem música, e a data no fim. (Pesquisa: Nerdist, A.V. Club, Dread Central, Fangoria — o teaser abre com
uma voz "I found something…", vozes discutindo o que acharam sobre planos lentos de cômodos; "sparse, eerie, and incredibly evocative".)
Só usa o que já existe no EP1 (imagens e falas): nada novo na história. Estreia: 11 de dezembro, no YouTube.
uso: audio/.venv/bin/python tools/trailer_ep1.py <EP1_1080p.mp4> <saida.mp4>"""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont
EP, OUT = sys.argv[1], sys.argv[2]
import tempfile; TMP = os.environ.get('TRAILER_TMP') or tempfile.mkdtemp(prefix='trailer_'); os.makedirs(TMP, exist_ok=True)   # (fora do repositório)
LOGO = 'material/producao/minisserie/logo_oficial_the_green_path_a_silent_war.png'
FONTE = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
C71 = 'material/modelos/oga/cena71/'
# ── cartelas (PNG 1920×1080)
def cartela(nome, linhas, logo=False):
    im = Image.new('RGB', (1920, 1080), 'black'); d = ImageDraw.Draw(im)
    if logo:
        lg = Image.open(LOGO).convert('RGBA'); w = 1300; lg = lg.resize((w, int(lg.height * w / lg.width)), Image.LANCZOS); im.paste(lg, ((1920 - w) // 2, (1080 - lg.height) // 2 - 20), lg)
    y = 380 if not logo else 900
    for txt, tam, cor in linhas:
        f = ImageFont.truetype(FONTE, tam); w = d.textlength(txt, font=f); d.text(((1920 - w) / 2, y), txt, font=f, fill=cor); y += int(tam * 1.7)
    p = f'{TMP}/{nome}.png'; im.save(p); return p
LOGO_C = cartela('logo', [], logo=True)
DATA_C = cartela('data', [('EPISÓDIO 1', 56, '#7fe08f'), ('11 DE DEZEMBRO', 104, '#f2f2f2'), ('ESTREIA NO YOUTUBE', 50, '#bdbdbd')])
# ── os PLANOS: ('ep', início no EP1, duração no EP1, lentidão, fade in, fade out) | ('preto', dur) | ('img', png, dur, fade in, fade out)
PL = [('preto', 2.0),
      ('ep', 1.0, 4.0, 1.25, 1.0, .5),      # o carro na estrada, de noite
      ('ep', 116.0, 3.0, 1.3, .4, .4),      # a maleta aberta brilhando no colo do Nicolas
      ('ep', 131.0, 3.0, 1.2, .4, .8),      # Casmiron City na neblina
      ('preto', .8),
      ('ep', 178.6, 4.5, 1.3, .6, .3),      # o corredor do elevador
      ('ep', 263.5, 1.9, 1.0, .2, .5),      # ARG-14
      ('preto', 1.0),
      ('ep', 283.0, 5.0, 1.1, .6, .0),      # o Dom na tela
      ('ep', 289.6, 1.2, 1.0, .0, .0),      # o susto
      ('ep', 294.0, 2.6, 1.0, .0, .4),      # a sala vermelha, a sirene: "Malditos! Eles me acharam!" (o som do próprio plano, com a boca)
      ('preto', .6),
      ('ep', 320.9, 2.6, 1.3, .3, .0),      # o corredor: as sombras descendo a escada
      ('ep', 329.55, 1.4, 1.0, .0, .0),     # os tiros (a 2ª rajada: a câmera já está na porta)
      ('ep', 334.2, 1.0, 1.0, .0, .0),      # um chute
      ('ep', 337.85, 1.6, 1.5, .0, .0),     # os pés por baixo da porta (silêncio, coração)
      ('ep', 339.5, .9, 1.0, .0, .0),       # a KATANA
      ('preto', 1.2),
      ('ep', 392.3, .45, 1.0, 0, 0), ('ep', 430.0, .45, 1.0, 0, 0), ('ep', 470.0, .45, 1.0, 0, 0),   # montagem rápida: alerta · olhos do Dom · mira
      ('ep', 492.0, .45, 1.0, 0, 0), ('ep', 502.6, .45, 1.0, 0, 0), ('ep', 512.0, .6, 1.0, 0, 0),    # Phantom · explosão · o Dom no fogo
      ('img', LOGO_C, 5.0, .8, .6),
      ('img', DATA_C, 4.0, .5, .5),
      ('preto', .8),
      ('ep', 517.0, 2.0, 1.0, .0, .0),      # o Dom na poeira (a última fala)
      ('preto', .65)]
# ── vídeo
ins, fc, cat, t, T = [], [], '', 0.0, []
for i, p in enumerate(PL):
    if p[0] == 'preto':
        fc.append(f'color=c=black:s=1920x1080:r=30:d={p[1]:.3f},format=yuv420p[v{i}]'); d = p[1]
    elif p[0] == 'img':
        ins += ['-loop', '1', '-t', f'{p[2]:.3f}', '-i', p[1]]
        idx = sum(1 for x in ins if x == '-i') - 1; d = p[2]
        fc.append(f'[{idx}:v]fps=30,format=yuv420p,trim=duration={d:.3f},setpts=PTS-STARTPTS,fade=t=in:st=0:d={p[3]},fade=t=out:st={d - p[4]:.3f}:d={p[4]}[v{i}]')
    else:
        _, a, L, k, fi, fo = p; d = L * k
        ins += ['-ss', f'{a:.3f}', '-t', f'{L:.3f}', '-i', EP]; idx = sum(1 for x in ins if x == '-i') - 1
        f = f'[{idx}:v]setpts=(PTS-STARTPTS)*{k},fps=30,format=yuv420p,trim=duration={d:.3f}'
        if fi: f += f',fade=t=in:st=0:d={fi}'
        if fo: f += f',fade=t=out:st={d - fo:.3f}:d={fo}'
        fc.append(f + f'[v{i}]')
    T.append((t, d, p)); t += d; cat += f'[v{i}]'
DUR = t
fc.append(f'{cat}concat=n={len(PL)}:v=1:a=0[v]')
VID = f'{TMP}/video.mp4'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *ins, '-filter_complex', ';'.join(fc), '-map', '[v]', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', VID], check=True)
ini = {i: T[i][0] for i in range(len(T))}
# ── som: (arquivo, início no trailer, recorte a, b (None = inteiro), ganho dB, filtro extra)
S = []
def som(f, t0, a=None, b=None, g=0, filt=''): S.append((f, t0, a, b, g, filt))
def do_ep(i, g=0, filt=''):
    """o som do próprio EP1 naquele plano (em velocidade normal; nos planos lentos fica o ambiente)"""
    t0, d, p = T[i]; som(EP, t0, p[1], p[1] + d, g, filt)
som(C71 + '4-atmospheric-ghostly-loops/x/atmosmoody/atmoseerie03.mp3.flac', 0, 0, 24.3, -8, 'afade=t=in:d=2,afade=t=out:st=22.8:d=1.5')       # o clima (CC0)
som(C71 + 'background-rumble-noise/background_ambience.wav', 0, 0, ini[17] + 1.2, -14, 'lowpass=f=900,afade=t=in:d=3')                 # o ronco grave por baixo (CC-BY gryc)
som('audio/voz/v4/cortadas/igor_p12b-1.wav', ini[2] + .5, g=-2, filt='highpass=f=75')            # "Todos eles têm potencial…"
som('audio/voz/ep1/gusta/g10b-3.wav', ini[5] + .5, g=-2, filt='highpass=f=75')                     # "Porque o ARG-14 é importante demais…"
som('audio/voz/v5/cortadas/dom_p15.wav', ini[8] + .25, g=0, filt='highpass=f=60')                  # o Dom: "Finalmente… nos encontramos."
do_ep(9, -2)                                                                                      # o susto (som da cena)
do_ep(10, 2)                                                                                      # "Malditos!" + a sirene (o som do plano)
for i in (12, 13, 14, 15, 16): do_ep(i, 0)                                                        # sombras/passos, TIROS, chute, pés + coração, KATANA
som(EP, ini[17], 340.4, 341.6, -4, 'afade=t=out:st=0.6:d=0.6')                                     # o zumbido no ouvido no preto
for i in range(18, 24): som(C71 + '2-high-quality-explosions/x/explosions/explodemini.wav', ini[i], 0, .5, -6 + (i - 18), 'aresample=48000,asetrate=31200,aresample=48000,lowpass=f=300')   # pancadas graves na montagem
som(C71 + '2-high-quality-explosions/x/explosions/explode.wav', ini[24], 0, 4.5, 2, 'aresample=48000,asetrate=24000,aresample=48000,lowpass=f=400,afade=t=out:st=3:d=1.5')   # a LOGO: um estrondo grave e longo
som(C71 + 'rumble-fx/rumble.wav', ini[24], 0, 9.5, -12, 'afade=t=in:d=0.5,afade=t=out:st=8:d=1.5')
som('audio/voz/ep1/dom/d711-4-corte-vilao.wav', ini[27] + .35, g=0)                              # "Phantom… podemos conversar?"
args, fc = [], []
for j, (f, t0, a, b, g, filt) in enumerate(S):
    if a is not None: args += ['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}']
    args += ['-i', f]
    ch = f'[{j}:a]aresample=48000,aformat=channel_layouts=stereo' + (',' + filt if filt else '') + f',volume={g}dB,adelay={int(t0 * 1000)}|{int(t0 * 1000)}[s{j}]'
    fc.append(ch)
fc.append(''.join(f'[s{j}]' for j in range(len(S))) + f'amix=inputs={len(S)}:normalize=0:duration=longest,atrim=duration={DUR:.3f},loudnorm=I=-16.5:TP=-2:LRA=14,alimiter=limit=0.89[a]')
AUD = f'{TMP}/audio.wav'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *args, '-filter_complex', ';'.join(fc), '-map', '[a]', '-ar', '48000', AUD], check=True)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', VID, '-i', AUD, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], check=True)
print('ok', OUT, round(DUR, 2), 's')
for i, (t0, d, p) in enumerate(T): print(f'{i:2d} {t0:6.2f}–{t0 + d:6.2f}  {p[0]} {p[1] if p[0] != "img" else os.path.basename(p[1])}')
