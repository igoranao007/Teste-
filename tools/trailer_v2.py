"""TRAILER v2 — THE GREEN PATH: A SILENT WAR (estúdio Toca do Anão). Refeito do zero (02/12) pelo plano entrega/trailer/PLANO_TRAILER_v2.md.
O montador da v1 (tools/trailer_oficial.py) fica como estava.
- TRILHA: a mesma da v1 (o teaser de Backrooms sem as vozes), que abaixa só por baixo das falas.
- IMAGENS: ~22 planos novos (cenas 90–94) + a BANDEIRA aprovada (85), na ordem da diretiva. Entre os atos, o "mergulho" do teaser.
  Acabamento de cinema: faixas pretas 2,39:1, gradação de cor, vinheta e granulação.
- VOZ: SÓ a gravação original do diretor (sem clonagem), recortada frase por frase, tratada como RÁDIO MILITAR.
- SOM (gravações reais, CC0/CC-BY — créditos em entrega/trailer/CREDITOS_SONS_v2.txt): uma batida grave em cada mudança de ato; os sons de
  cada plano (a cadeira, as faíscas, os papéis, a estante); o FOGO estalando por baixo da bandeira; SUCÇÃO + BATIDA na logo e na data.
uso: python3 tools/trailer_v2.py <saída.mp4> [--so-audio]"""
import sys, os, subprocess, tempfile
OUT = sys.argv[1]; SO_AUDIO = '--so-audio' in sys.argv
TMP = os.environ.get('TRAILER_TMP') or tempfile.mkdtemp(prefix='trailer_'); os.makedirs(TMP, exist_ok=True)
D = 'material/producao/minisserie/'; DER = D + 'referencia/derivados/'
TRILHA = DER + 'trailer_trilha_backrooms_sem_vozes.wav'; ORIG = DER + 'trailer_narracao_diretor.mp3'
FS = 'material/modelos/freesound/trailer/'; OGA = 'material/modelos/oga/cena71/'; OGA0 = 'material/modelos/oga/100-CC0-SFX_0/'
HIT = OGA + '75-cc0-breaking-falling-hit-sfx/x/'
LOGO_TOCA = D + 'logo_toca_do_anao.png'; LOGO_TGP = D + 'logo_oficial_the_green_path_a_silent_war.png'
FONTE = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FONTE2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
DUR = 61.0
T_LOGO, T_DATA, T_FIM = 50.75, 52.2, 55.6           # a logo entra no fim da última fala; a data logo depois; a bandeira vai até 55,6
def ff(*a): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
# ── a GRAVAÇÃO DO DIRETOR, frase por frase: (instante no trailer, recorte a–b no MP3 original)
LINHAS = [(11.0, .40, 1.55),      # "A paz acabou."
          (19.1, 2.05, 3.98),     # "A Ilha de Barloth foi separando em dois."
          (30.6, 4.38, 5.45),     # "Éramos tão unidos,"
          (38.3, 5.70, 6.95),     # "tão caótico."
          (43.0, 7.00, 8.00),     # "Eu não sei o que fazer, mas…"
          (45.6, 8.40, 13.35)]    # "…que Deus tenha piedade da Ilha de Barloth."
RADIO = 'highpass=f=300,lowpass=f=3400,equalizer=f=1700:width_type=q:w=1.2:g=4,acompressor=threshold=-24dB:ratio=5:attack=3:release=90:makeup=5,asoftclip=type=tanh,volume=-1dB'
ins, fc, mix = [], [], []
def entra(arquivo, t0, filtro, a=None, b=None):
    j = sum(1 for x in ins if x == '-i')
    if a is not None: ins.extend(['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}'])
    ins.extend(['-i', arquivo]); fc.append(f'[{j}:a]aresample=48000,aformat=channel_layouts=stereo,{filtro},adelay={int(t0 * 1000)}|{int(t0 * 1000)}[m{j}]'); mix.append(f'[m{j}]')
# a TRILHA abaixa só durante as falas (rampas de 0,25 s)
JAN = [(t0 - .2, t0 + (b - a) + .25, .65 if k == len(LINHAS) - 1 else .44) for k, (t0, a, b) in enumerate(LINHAS)]
duck = '1' + ''.join(f'-{q}*min(clip((t-{a0:.2f})/0.25,0,1),clip(({b0:.2f}-t)/0.25,0,1))' for a0, b0, q in JAN)
entra(TRILHA, 0, f"volume='{duck}':eval=frame,afade=t=out:st=52.6:d=0.8", 0, 54)
for t0, a, b in LINHAS:
    d = b - a
    entra(FS + '522164_Radio_Buzz_Squelch_1.mp3', t0 - .32, 'highpass=f=300,volume=-14dB')                     # abre o rádio
    entra(ORIG, t0, RADIO + ',volume=5dB', a, b)                                                                  # a VOZ do diretor
    entra(FS + '759967_AM_radio_noise.mp3', t0 - .05, f'highpass=f=400,lowpass=f=3000,volume=-33dB,afade=t=in:d=0.05,afade=t=out:st={d:.2f}:d=0.15', 2.0, 2.0 + d + .25)
    entra(FS + '760245_Walkie_talkie_end_of_transmission.mp3', t0 + d + .12, 'volume=-15dB')                    # fecha o rádio
# BATIDA GRAVE em cada mudança de ato (um impacto real, grave e com cauda; discreta, por baixo da trilha)
BATIDA = 'lowpass=f=260,aecho=0.8:0.7:60|140:0.4|0.25,volume={v}dB'
for t in (8.5, 17.2, 30.0, 38.0): entra(HIT + 'bfh1_rock_hit_01.ogg', t, BATIDA.format(v=-4))
entra(HIT + 'bfh1_rock_hit_01.ogg', 42.5, BATIDA.format(v=0))                                                     # a bandeira
entra(OGA + 'rumble-fx/rumble.wav', 42.5, 'lowpass=f=200,volume=-4dB,afade=t=in:d=0.05,afade=t=out:st=1.2:d=1.3', 1.0, 3.5)
# os SONS DE CADA PLANO
entra(OGA + 'office-chair-roll-sfx-sound-effect/Office Chair Roll Sfx.wav', 32.2, 'volume=-9dB,afade=t=out:st=1.1:d=0.4', .5, 2.0)          # a cadeira girando
entra(OGA + 'electricity-sound-effects/electricFX.mp3', 38.0, 'highpass=f=150,volume=-13dB,afade=t=out:st=1.1:d=0.3', 2.3, 3.7)          # as faíscas
entra(OGA0 + 'paper_01.ogg', 39.5, 'volume=-8dB'); entra(OGA0 + 'paper_03.ogg', 39.95, 'volume=-10dB')                                  # os papéis
entra(OGA + 'wooden-debris/Moving Wood.wav', 40.65, 'lowpass=f=2500,volume=-6dB,afade=t=out:st=1.7:d=0.4', .4, 2.6)                       # a estante correndo
# o FOGO estalando por baixo da bandeira: baixo enquanto a trilha toca, sobe quando ela some
entra(FS + '181562_Fire_Crackling_02.mp3', 42.5, f"volume='0.55+1.6*clip((t-10.2)/1.2,0,1)':eval=frame,afade=t=in:d=0.4,afade=t=out:st={T_FIM - 42.5 - .5:.2f}:d=0.5", 20.0, 20.0 + T_FIM - 42.5)
# SUCÇÃO + BATIDA na logo e na data: a cauda de reverberação da própria batida, tocada AO CONTRÁRIO, termina exatamente na batida
SUC = TMP + '/succao.wav'
ff('-i', HIT + 'bfh1_hit_06.ogg', '-af', 'aresample=48000,apad=pad_dur=1.2,aecho=0.8:0.85:80|170|290:0.5|0.35|0.25,atrim=duration=1.0,areverse,afade=t=in:d=0.6', SUC)
for t, v in ((T_LOGO, -2), (T_DATA, -8)):
    entra(SUC, t - 1.0, f'volume={v - 4}dB')
    entra(HIT + 'bfh1_hit_06.ogg', t, f'lowpass=f=1800,aecho=0.8:0.6:90:0.3,volume={v}dB')
    entra(HIT + 'bfh1_rock_hit_01.ogg', t, BATIDA.format(v=v - 2))
AUD = TMP + '/audio_v2.wav'
ff(*ins, '-filter_complex', ';'.join(fc) + ';' + ''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=duration={DUR},alimiter=limit=0.9[a]', '-map', '[a]', '-ar', '48000', AUD)
if SO_AUDIO: ff('-i', AUD, '-c:a', 'pcm_s16le', OUT); print('ok (só áudio)', OUT); sys.exit()
# ── IMAGEM: (cena, início no trailer, duração, início no render)
PL = [('90-tr2-estrada', 0.0, 7.5, 0.0), ('preto', 7.5, 1.0, 0), ('91-tr2-posto', 8.5, 8.0, 0.0), ('preto', 16.5, .7, 0),
      ('92-tr2-igor', 17.2, 11.8, 0.0), ('preto', 29.0, 1.0, 0), ('93-tr2-base', 30.0, 7.0, 0.0), ('preto', 37.0, 1.0, 0),
      ('94-tr2-sala', 38.0, 4.5, 0.0), ('85-trailer-bandeira', 42.5, T_FIM - 42.5, 0.4), ('preto', T_FIM, DUR - T_FIM, 0)]
vi, vf, cat = [], [], ''
for k, (n, t0, d, a) in enumerate(PL):
    if n == 'preto': vf.append(f'color=c=black:s=1920x1080:r=30:d={d:.3f},format=yuv420p[p{k}]'); cat += f'[p{k}]'; continue
    j = sum(1 for x in vi if x == '-i'); vi += ['-ss', f'{a:.3f}', '-t', f'{d:.3f}', '-i', f'out/{n}.mp4']
    f = f'[{j}:v]fps=30,format=yuv420p,setpts=PTS-STARTPTS,trim=duration={d:.3f}'
    # o MERGULHO do teaser entre os atos: a imagem sobe e o preto entra por baixo; a próxima nasce descendo
    if k + 1 < len(PL) and PL[k + 1][0] == 'preto' and n != '85-trailer-bandeira':
        f += f",pad=1920:2160:0:0:black,crop=1920:1080:0:'if(gt(t,{d - .45:.2f}),min(1080,(t-{d - .45:.2f})/.45*1080),0)'"
    if k > 0 and PL[k - 1][0] == 'preto':
        f += f",pad=1920:2160:0:1080:black,crop=1920:1080:0:'min(1080,t/.45*1080)'"
    vf.append(f + f'[p{k}]'); cat += f'[p{k}]'
vf.append(f'{cat}concat=n={len(PL)}:v=1:a=0[base]')
# ACABAMENTO DE CINEMA: gradação (contraste, menos saturação, sombras puxadas pro verde), vinheta, granulação; faixas 2,39:1 (138 px)
vf.append("[base]eq=contrast=1.07:saturation=0.88:gamma=1.02,colorbalance=rs=-.03:gs=.02:bs=-.01:rh=.02:bh=-.03,vignette=angle=PI/5,"
          "noise=alls=7:allf=t+u,drawbox=x=0:y=0:w=iw:h=138:color=black:t=fill,drawbox=x=0:y=942:w=iw:h=138:color=black:t=fill[cine]")
j = sum(1 for x in vi if x == '-i'); vi += ['-loop', '1', '-t', str(DUR), '-i', LOGO_TOCA, '-loop', '1', '-t', str(DUR), '-i', LOGO_TGP]
jt, jg = j, j + 1
vf.append(f"[{jt}:v]format=rgba,scale=420:420,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lte(hypot(X-210,Y-210),208),255,0)'[toca0]")
vf.append("[toca0]split[toca1][toca2]")
vf.append("[toca1]colorchannelmixer=aa=0.32,fade=t=in:st=2.0:d=1.0:alpha=1,fade=t=out:st=6.2:d=0.8:alpha=1[tocaA]")
vf.append(f"[toca2]scale=520:520,fade=t=in:st={T_FIM + .4:.2f}:d=1.0:alpha=1,fade=t=out:st=59.8:d=1.0:alpha=1[tocaB]")
# THE GREEN PATH: entra NA batida (0,25 s), cresce de leve; a data entra na 2ª batida; tudo some antes da vinheta
vf.append(f"[{jg}:v]format=rgba,scale=920:-1,fade=t=in:st={T_LOGO:.2f}:d=0.25:alpha=1,fade=t=out:st={T_FIM - .5:.2f}:d=0.5:alpha=1[tgp]")
TXT = [('ESTREIA NO YOUTUBE', FONTE, 34, 'white', 752), ('11 DE DEZEMBRO DE 2026', FONTE, 54, '0xF2F2F2', 800), ('20\\:30', FONTE2, 40, '0xBDBDBD', 872)]
draw = ','.join(f"drawtext=fontfile={fo}:text='{tx}':fontsize={sz}:fontcolor={co}:x=(w-tw)/2:y={y}:alpha='if(lt(t,{T_DATA}),0,if(lt(t,{T_DATA + .2}),(t-{T_DATA})/.2,if(lt(t,{T_FIM - .5}),1,max(0,1-(t-{T_FIM - .5})/.5))))':shadowcolor=black@0.8:shadowx=3:shadowy=3"
                for tx, fo, sz, co, y in TXT)
vf.append("[cine][tocaA]overlay=x=(W-w)/2:y=(H-h)/2-40:enable='between(t,1.9,7.1)'[b1]")
vf.append(f"[b1][tgp]overlay=x=(W-w)/2:y=160:enable='between(t,{T_LOGO - .05:.2f},{T_FIM:.2f})'[b2]")
vf.append(f"[b2]drawbox=x=0:y=740:w=iw:h=190:color=black@0.5:t=fill:enable='between(t,{T_DATA - .05:.2f},{T_FIM - .1:.2f})',{draw}[b3]")
vf.append(f"[b3][tocaB]overlay=x=(W-w)/2:y=(H-h)/2:enable='between(t,{T_FIM + .3:.2f},60.9)',format=yuv420p[v]")
ff(*vi, '-i', AUD, '-filter_complex', ';'.join(vf), '-map', '[v]', '-map', f'{j + 2}:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p',
   '-c:a', 'aac', '-b:a', '192k', '-t', str(DUR), '-movflags', '+faststart', OUT)
print('ok', OUT)
