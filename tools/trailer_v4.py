"""TRAILER v4 — THE GREEN PATH: A SILENT WAR (Toca do Anão), pelo Documento Mestre (entrega/trailer/PLANO_TRAILER_v4.md).
Os montadores v1/v2/v3 ficam como estavam.
- IMAGEM: abertura (117: Santa Clarissa ANTES, de dia) → CORTE no clarão do 1º estrondo → Santa Clarissa (110) → Cruz Formosa (111, com o
  escudo do clube partido) → Monte Calvário (112, civis fugindo) → Aulton (113) → as 4 bandeiras (116) → a bandeira nacional (106) →
  o rasgo vira a rachadura do MAPA (105) → as brasas da bandeira (106) com o título. SEM TELA PRETA: cada passagem tem motivo
  (clarão, fumaça, poeira, o fogo, o rasgo).
- TEXTO (Cinzel, OFL), só as 3 frases do Documento: UM PAÍS. / NENHUMA IDENTIDADE SOBROU. / DUAS PARTES. Título: a logo oficial nasce
  das brasas; ESTREIA NO YOUTUBE / 11 DE DEZEMBRO DE 2026 / 20:30; por último a Toca do Anão.
- SOM: tools/trilha_v4.py (os mesmos tempos; importa PL/INI daqui).
uso: python3 tools/trailer_v4.py <saída.mp4> [--sem-audio] [--tempos]"""
import sys, os, subprocess, tempfile
D = 'material/producao/minisserie/'
LOGO_TOCA = D + 'logo_toca_do_anao.png'; LOGO_TGP = D + 'logo_oficial_the_green_path_a_silent_war.png'; CINZEL = 'lib/fonts/Cinzel-wght.ttf'
# ── os planos: (cena, início no render, duração, transição PRA a próxima: (tipo xfade, duração))
PL = [('117-v4-abertura', 0.0, 10.45, ('fadewhite', .25)),       # o CORTE no clarão do primeiro estrondo (10,2 s)
      ('110-v4-santa-clarissa', 0.0, 18.0, ('fade', .6)),         # a fumaça da rua comercial → a avenida de Cruz Formosa
      ('111-v4-cruz-formosa', 0.0, 20.0, ('fade', .6)),           # a fumaça do estádio → o campo
      ('112-v4-monte-calvario', 0.0, 20.0, ('fade', .6)),         # a fumaça sobre o centro → a silhueta de Aulton
      ('113-v4-aulton', 0.0, 15.0, ('fade', .5)),
      ('116-v4-bandeiras', 0.0, 12.0, ('fade', .4)),
      ('106-v3-bandeira-nacional', .8, 7.6, ('fade', .5)),        # o vento RASGA a bandeira (5,2 s) → a rachadura do mapa
      ('105-v3-divisao', 0.0, 6.5, ('fade', .7)),                 # o brilho do abismo → o céu em brasa da bandeira
      ('106-v3-bandeira-nacional', 10.2, 7.8, None)]              # as brasas: título, estreia, Toca
INI = []; _t = 0.0
for k, (n, a, d, tr) in enumerate(PL): INI.append(_t); _t += d - (tr[1] if tr else 0)
DUR = _t
T_LOGO = INI[8] + 1.0; T_DATA = T_LOGO + 1.8; T_TOCA = T_LOGO + 4.6
if __name__ == '__main__':
    if '--tempos' in sys.argv:
        for (n, a, d, tr), t0 in zip(PL, INI): print(f'{t0:7.2f}  {n}  ({d}s)')
        print('total', round(DUR, 2), 's'); sys.exit()
    OUT = sys.argv[1]; SEM_AUDIO = '--sem-audio' in sys.argv
    TMP = os.environ.get('TRAILER_TMP') or tempfile.mkdtemp(prefix='trailer_'); os.makedirs(TMP, exist_ok=True)
    def ff(*a): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
    vi, vf = [], []
    for k, (n, a, d, tr) in enumerate(PL):
        vi += ['-ss', f'{a:.3f}', '-t', f'{d:.3f}', '-i', f'out/{n}.mp4']; vf.append(f'[{k}:v]fps=30,format=yuv420p,setpts=PTS-STARTPTS,settb=AVTB[c{k}]')
    cur, acc = '[c0]', PL[0][2]
    for k in range(1, len(PL)):
        tipo, dt = PL[k - 1][3]; off = acc - dt
        vf.append(f'{cur}[c{k}]xfade=transition={tipo}:duration={dt}:offset={off:.3f}[x{k}]'); cur = f'[x{k}]'; acc = off + PL[k][2]
    # ACABAMENTO: faixas 2,39:1, granulação, vinheta, contraste leve
    vf.append(f"{cur}eq=contrast=1.05:saturation=.92,vignette=angle=PI/5,noise=alls=6:allf=t+u,drawbox=x=0:y=0:w=iw:h=138:color=black:t=fill,drawbox=x=0:y=942:w=iw:h=138:color=black:t=fill[cine]")
    def txt(linhas, t0, t1, y0=776, tam=60, cor='0xEDE6D8', faixa=False):
        out = []
        if faixa: out.append(f"drawbox=x=0:y={y0 - 26}:w=iw:h={len(linhas) * (tam + 16) + 40}:color=black@0.42:t=fill:enable='between(t,{t0},{t1})'")
        for i, l in enumerate(linhas):
            a = f"if(lt(t,{t0}),0,if(lt(t,{t0 + .7}),(t-{t0})/.7,if(lt(t,{t1 - .6}),1,max(0,({t1}-t)/.6))))"
            out.append(f"drawtext=fontfile={CINZEL}:text='{l}':fontsize={tam}:fontcolor={cor}:x=(w-tw)/2:y={y0 + i * (tam + 16)}:alpha='{a}':shadowcolor=black@0.7:shadowx=2:shadowy=2:enable='between(t,{t0},{t1})'")
        return out
    # as 3 frases do Documento: o país inteiro (abertura) · depois das bandeiras · na rachadura do mapa
    TEXTOS = [txt(['UM PAÍS.'], 4.4, 8.6, tam=70), txt(['NENHUMA IDENTIDADE SOBROU.'], INI[5] + 9.8, INI[6] + 2.6, faixa=True),
              txt(['DUAS PARTES.'], INI[7] + 3.2, INI[7] + 6.4, tam=70, faixa=True)]
    vf.append('[cine]' + ','.join(sum(TEXTOS, [])) + '[tx]')
    # TÍTULO: a logo oficial nasce das brasas; a ESTREIA; e a Toca do Anão por último
    FIM = DUR; j = len(PL); vi += ['-loop', '1', '-t', f'{DUR:.2f}', '-i', LOGO_TGP, '-loop', '1', '-t', f'{DUR:.2f}', '-i', LOGO_TOCA]
    vf.append(f"[{j}:v]format=rgba,scale=1000:-1,fade=t=in:st={T_LOGO:.2f}:d=1.4:alpha=1,fade=t=out:st={T_TOCA - .6:.2f}:d=0.6:alpha=1[tgp]")
    vf.append(f"[{j + 1}:v]format=rgba,scale=440:440,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lte(hypot(X-220,Y-220),218),255,0)',fade=t=in:st={T_TOCA:.2f}:d=1.0:alpha=1,fade=t=out:st={FIM - .7:.2f}:d=0.6:alpha=1[toca]")
    DATA = [('ESTREIA NO YOUTUBE', 34, '0xE8E2D6', 742), ('11 DE DEZEMBRO DE 2026', 52, '0xF4EEE2', 790), ('20\\:30', 38, '0xC8C0B4', 860)]
    dd = ','.join(f"drawtext=fontfile={CINZEL}:text='{tx}':fontsize={sz}:fontcolor={co}:x=(w-tw)/2:y={y}:alpha='if(lt(t,{T_DATA}),0,if(lt(t,{T_DATA + .6}),(t-{T_DATA})/.6,if(lt(t,{T_TOCA - .6}),1,max(0,({T_TOCA}-t)/.6))))':shadowcolor=black@0.7:shadowx=2:shadowy=2:enable='between(t,{T_DATA},{T_TOCA})'" for tx, sz, co, y in DATA)
    vf.append(f"[tx][tgp]overlay=x=(W-w)/2:y=150:enable='between(t,{T_LOGO - .05:.2f},{T_TOCA:.2f})',{dd}[t1]")
    vf.append(f"[t1][toca]overlay=x=(W-w)/2:y=(H-h)/2:enable='between(t,{T_TOCA - .05:.2f},{FIM:.2f})',format=yuv420p[v]")
    VID = OUT if SEM_AUDIO else os.path.join(TMP, 'trailer_v4_video.mp4')
    ff(*vi, '-filter_complex', ';'.join(vf), '-map', '[v]', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-t', f'{DUR:.3f}', VID)
    if not SEM_AUDIO:
        WAV = os.path.join(TMP, 'trilha_v4.wav'); subprocess.run([sys.executable, 'tools/trilha_v4.py', WAV], check=True)
        ff('-i', VID, '-i', WAV, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', OUT)
    print('ok', OUT, round(DUR, 2), 's')
