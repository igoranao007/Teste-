"""TRAILER OFICIAL — THE GREEN PATH: A SILENT WAR (estúdio Toca do Anão). Montagem (01/12) pela diretiva do diretor + entrega/trailer/PLANO_TRAILER_OFICIAL.md.
- TRILHA: o som do teaser de Backrooms SEM as vozes (Demucs) — a imagem segue a trilha (o mesmo mapa de tempo do teaser: as mesmas marcas de
  mergulho/corte, o pico do som no fim, o silêncio da vinheta).
- IMAGENS: as 6 cenas do trailer (videos/80–85), na ordem obrigatória; entre elas o "mergulho" do teaser (a imagem sobe e o preto entra: a
  câmera afundando).
- MARCAS: a logo da TOCA DO ANÃO no lugar da A24 (dentro da 1ª cena, translúcida, como a A24 no teaser; e a vinheta final). A logo oficial de
  THE GREEN PATH surge sobre a bandeira queimando, na última fala; depois o texto da estreia.
- NARRAÇÃO: a voz do diretor (clonada com autorização) como RÁDIO MILITAR: banda de 300–3400 Hz, compressão, saturação leve, chiado de
  transmissão baixo, o clique de abrir e o de fechar o rádio (gravações CC0).
  Versões: A = a gravação original dele (as frases dele, pausas refeitas) · B = clonada (frases melhoradas) · C = mista.
uso: python3 tools/trailer_oficial.py <versão A|B|C> <saída.mp4> [--so-audio]"""
import sys, os, subprocess, tempfile
VER, OUT = sys.argv[1], sys.argv[2]; SO_AUDIO = '--so-audio' in sys.argv
TMP = os.environ.get('TRAILER_TMP') or tempfile.mkdtemp(prefix='trailer_'); os.makedirs(TMP, exist_ok=True)
D = 'material/producao/minisserie/'; DER = D + 'referencia/derivados/'
TRILHA = DER + 'trailer_trilha_backrooms_sem_vozes.wav'; ORIG = DER + 'trailer_narracao_diretor.mp3'
FS = 'material/modelos/freesound/trailer/'
LOGO_TOCA = D + 'logo_toca_do_anao.png'; LOGO_TGP = D + 'logo_oficial_the_green_path_a_silent_war.png'
FONTE = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FONTE2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
DUR = 61.0
def ff(*a): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
# ── NARRAÇÃO: (instante no trailer, arquivo, recorte a–b ou None)
VOZ = 'audio/voz/trailer/'
LINHAS = {
 'A': [(11.0, ORIG, .40, 1.55), (18.8, ORIG, 2.05, 3.98), (30.6, ORIG, 4.38, 5.45), (38.4, ORIG, 5.70, 6.95), (43.0, ORIG, 7.00, 8.00), (45.6, ORIG, 8.40, 13.35)],
 'B': [(11.0, VOZ + 't1-3.wav', None, None), (18.8, VOZ + 't2-2.wav', None, None), (30.6, VOZ + 't3-1.wav', None, None), (38.4, VOZ + 't4-2.wav', None, None),
       (43.0, VOZ + 't5-2.wav', None, None), (46.0, VOZ + 't6-1.wav', None, None)],
 'C': [(11.0, ORIG, .40, 1.55), (18.8, VOZ + 't2-2.wav', None, None), (30.6, VOZ + 't3-1.wav', None, None), (38.4, VOZ + 't4-2.wav', None, None),
       (43.0, ORIG, 7.00, 8.00), (46.0, VOZ + 't6-1.wav', None, None)]}[VER]
RADIO = 'highpass=f=300,lowpass=f=3400,equalizer=f=1700:width_type=q:w=1.2:g=4,acompressor=threshold=-24dB:ratio=5:attack=3:release=90:makeup=5,asoftclip=type=tanh,volume=-1dB'
# cada transmissão: [clique de abrir] → voz pelo rádio + chiado baixo de transmissão → [clique de fechar]
ins, fc, mix = [], [], []
def entra(arquivo, t0, filtro, a=None, b=None):
    j = sum(1 for x in ins if x == '-i')
    if a is not None: ins.extend(['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}'])
    ins.extend(['-i', arquivo]); fc.append(f'[{j}:a]aresample=48000,aformat=channel_layouts=stereo,{filtro},adelay={int(t0 * 1000)}|{int(t0 * 1000)}[m{j}]'); mix.append(f'[m{j}]')
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
# a TRILHA abaixa SÓ durante as falas (rampas de 0,25 s): −5 dB nas primeiras, −9 dB na última (o pico do som cai bem em cima dela)
JAN = []
for k, (t0, f, a, b) in enumerate(LINHAS):
    d = (b - a) if a is not None else dur(f); JAN.append((t0 - .2, t0 + d + .25, .65 if k == len(LINHAS) - 1 else .44))
duck = '1' + ''.join(f'-{q}*min(clip((t-{a0:.2f})/0.25,0,1),clip(({b0:.2f}-t)/0.25,0,1))' for a0, b0, q in JAN)
entra(TRILHA, 0, f"volume='{duck}':eval=frame,afade=t=out:st=52.6:d=0.8", 0, 54)                               # a TRILHA (o teaser sem vozes)
for t0, f, a, b in LINHAS:
    d = (b - a) if a is not None else dur(f)
    entra(FS + '522164_Radio_Buzz_Squelch_1.mp3', t0 - .32, 'highpass=f=300,volume=-14dB')                     # abre o rádio
    entra(f, t0, RADIO + ',volume=5dB', a, b)                                                                     # a VOZ
    entra(FS + '759967_AM_radio_noise.mp3', t0 - .05, f'highpass=f=400,lowpass=f=3000,volume=-33dB,afade=t=in:d=0.05,afade=t=out:st={d:.2f}:d=0.15', 2.0, 2.0 + d + .25)   # chiado de transmissão
    entra(FS + '760245_Walkie_talkie_end_of_transmission.mp3', t0 + d + .12, 'volume=-15dB')                    # fecha o rádio
AUD = TMP + '/audio.wav'
ff(*ins, '-filter_complex', ';'.join(fc) + ';' + ''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=duration={DUR},alimiter=limit=0.9[a]', '-map', '[a]', '-ar', '48000', AUD)
if SO_AUDIO: ff('-i', AUD, '-c:a', 'pcm_s16le', OUT); print('ok (só áudio)', OUT); sys.exit()
# ── IMAGEM: (cena, início, duração no trailer, início no render)
PL = [('80-trailer-carro', 0.0, 7.5, 0.0), ('preto', 7.5, 1.0, 0), ('81-trailer-posto', 8.5, 8.0, 0.3), ('preto', 16.5, .7, 0),
      ('82-trailer-igor-pc', 17.2, 11.8, 0.3), ('preto', 29.0, 1.0, 0), ('83-trailer-base-vazia', 30.0, 7.0, 0.8), ('preto', 37.0, 1.0, 0),
      ('84-trailer-sala-destruida', 38.0, 4.5, 1.6), ('85-trailer-bandeira', 42.5, 12.5, 0.4), ('preto', 55.0, 6.0, 0)]
vi, vf, cat = [], [], ''
for k, (n, t0, d, a) in enumerate(PL):
    if n == 'preto': vf.append(f'color=c=black:s=1920x1080:r=30:d={d:.3f},format=yuv420p[p{k}]'); cat += f'[p{k}]'; continue
    j = sum(1 for x in vi if x == '-i'); vi += ['-ss', f'{a:.3f}', '-t', f'{d:.3f}', '-i', f'out/{n}.mp4']
    f = f'[{j}:v]fps=30,format=yuv420p,setpts=PTS-STARTPTS,trim=duration={d:.3f}'
    # o MERGULHO do teaser: nos últimos 0,45 s a imagem SOBE e o preto entra por baixo (a câmera afundando); a próxima nasce descendo
    if k + 1 < len(PL) and PL[k + 1][0] == 'preto' and n != '85-trailer-bandeira':
        f += f",pad=1920:2160:0:0:black,crop=1920:1080:0:'if(gt(t,{d - .45:.2f}),min(1080,(t-{d - .45:.2f})/.45*1080),0)'"
    if k > 0 and PL[k - 1][0] == 'preto':
        f += f",pad=1920:2160:0:1080:black,crop=1920:1080:0:'min(1080,t/.45*1080)'"
    vf.append(f + f'[p{k}]'); cat += f'[p{k}]'
vf.append(f'{cat}concat=n={len(PL)}:v=1:a=0[base]')
# marcas e textos (overlays com tempo)
j = sum(1 for x in vi if x == '-i'); vi += ['-loop', '1', '-t', str(DUR), '-i', LOGO_TOCA, '-loop', '1', '-t', str(DUR), '-i', LOGO_TGP]
jt, jg = j, j + 1
# Toca do Anão: o desenho ORIGINAL, sem os cantos pretos do quadrado (recorte circular), translúcido dentro da 1ª cena (2–7 s) como a A24 no teaser
vf.append(f"[{jt}:v]format=rgba,scale=420:420,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lte(hypot(X-210,Y-210),208),255,0)'[toca0]")
vf.append(f"[toca0]split[toca1][toca2]")
vf.append(f"[toca1]colorchannelmixer=aa=0.42,fade=t=in:st=2.0:d=1.0:alpha=1,fade=t=out:st=6.2:d=0.8:alpha=1[tocaA]")
vf.append(f"[toca2]scale=520:520,fade=t=in:st=55.6:d=1.0:alpha=1,fade=t=out:st=59.6:d=1.0:alpha=1[tocaB]")
# The Green Path: surge sobre a bandeira na última fala (46,5 s), cresce de leve, fica; o texto da estreia entra embaixo (50,5 s)
vf.append(f"[{jg}:v]format=rgba,scale=1180:-1,fade=t=in:st=46.5:d=1.6:alpha=1,fade=t=out:st=54.4:d=0.6:alpha=1[tgp]")
TXT = [('ESTREIA NO YOUTUBE', FONTE, 40, 'white', 812, 50.6), ('11 DE DEZEMBRO DE 2026', FONTE, 58, '0xF2F2F2', 870, 51.0), ('20\\:30', FONTE2, 44, '0xBDBDBD', 948, 51.4)]
draw = ','.join(f"drawtext=fontfile={fo}:text='{tx}':fontsize={sz}:fontcolor={co}:x=(w-tw)/2:y={y}:alpha='if(lt(t,{st}),0,if(lt(t,{st + .6}),(t-{st})/.6,if(lt(t,54.4),1,max(0,1-(t-54.4)/.6))))':shadowcolor=black@0.8:shadowx=3:shadowy=3"
                for tx, fo, sz, co, y, st in TXT)
vf.append(f"[base][tocaA]overlay=x=(W-w)/2:y=(H-h)/2-40:enable='between(t,1.9,7.1)'[b1]")
vf.append(f"[b1][tgp]overlay=x=(W-w)/2:y=150:enable='between(t,46.4,55)'[b2]")
vf.append(f"[b2]drawbox=x=0:y=790:w=iw:h=220:color=black@0.45:t=fill:enable='between(t,50.4,54.9)',{draw}[b3]")
vf.append(f"[b3][tocaB]overlay=x=(W-w)/2:y=(H-h)/2:enable='between(t,55.5,60.7)',format=yuv420p[v]")
ff(*vi, '-i', AUD, '-filter_complex', ';'.join(vf), '-map', '[v]', '-map', f'{j + 2}:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p',
   '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), '-movflags', '+faststart', OUT)
print('ok', OUT)
