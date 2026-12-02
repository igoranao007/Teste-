"""TRAILER v3 — THE GREEN PATH: A SILENT WAR (Toca do Anão). A ilha é a protagonista (diretiva do diretor, 02/12; plano em
entrega/trailer/PLANO_TRAILER_v3.md). Os montadores da v1 e da v2 ficam como estavam.
- IMAGEM: abertura (99) → Santa Clarissa (100) → Cruz Formosa (101) → Monte Calvário (102) → Aulton (103) → as 4 bandeiras (104)
  → a divisão (105) → a bandeira nacional e o título (106). SEM TELA PRETA entre cenas; cada transição tem motivo:
  fumaça, clarão de explosão, poeira, dissolução e o fogo.
- TEXTO sobre a imagem em movimento (Cinzel, OFL), só quatro frases. Título: a logo oficial nasce das brasas da bandeira; depois, a
  estreia; por último, a Toca do Anão sobre as brasas.
- SOM: tools/trilha_v3.py (trilha original + efeitos sincronizados) → TRAILER_TMP/trilha_v3.wav.
uso: python3 tools/trailer_v3.py <saída.mp4> [--sem-audio]"""
import sys, os, subprocess, tempfile
OUT = sys.argv[1]; SEM_AUDIO = '--sem-audio' in sys.argv
TMP = os.environ.get('TRAILER_TMP') or tempfile.mkdtemp(prefix='trailer_'); os.makedirs(TMP, exist_ok=True)
D = 'material/producao/minisserie/'
LOGO_TOCA = D + 'logo_toca_do_anao.png'; LOGO_TGP = D + 'logo_oficial_the_green_path_a_silent_war.png'; CINZEL = 'lib/fonts/Cinzel-wght.ttf'
def ff(*a): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
# ── os planos: (cena, início no render, duração, transição PRA a próxima: (tipo xfade, duração))
PL = [('99-v3-abertura', 0.0, 6.3, ('fade', .6)),
      ('100-v3-santa-clarissa', .2, 9.8, ('fade', .6)),
      ('101-v3-cruz-formosa', 0.0, 8.25, ('fadewhite', .3)),       # o corte no CLARÃO da explosão perto (7,85 s)
      ('102-v3-monte-calvario', .2, 11.8, ('fade', .6)),           # a fumaça na lente → a poeira de Aulton
      ('103-v3-aulton', 0.0, 8.0, ('fade', .5)),
      ('104-v3-bandeiras', 0.0, 8.0, ('fade', .5)),
      ('105-v3-divisao', 0.0, 6.5, ('fade', .7)),                  # o brilho do abismo → o céu em brasa da bandeira
      ('106-v3-bandeira-nacional', .8, 17.2, None)]
INI = []; t = 0.0
for k, (n, a, d, tr) in enumerate(PL): INI.append(t); t += d - (tr[1] if tr else 0)
DUR = t
if __name__ == '__main__' and '--tempos' in sys.argv:
    for (n, a, d, tr), t0 in zip(PL, INI): print(f'{t0:6.2f}  {n}')
    print('total', round(DUR, 2)); sys.exit()
vi, vf = [], []
for k, (n, a, d, tr) in enumerate(PL):
    vi += ['-ss', f'{a:.3f}', '-t', f'{d:.3f}', '-i', f'out/{n}.mp4']; vf.append(f'[{k}:v]fps=30,format=yuv420p,setpts=PTS-STARTPTS,settb=AVTB[c{k}]')
cur, acc = '[c0]', PL[0][2]
for k in range(1, len(PL)):
    tipo, dt = PL[k - 1][3]; off = acc - dt
    vf.append(f'{cur}[c{k}]xfade=transition={tipo}:duration={dt}:offset={off:.3f}[x{k}]'); cur = f'[x{k}]'; acc = off + PL[k][2]
# ACABAMENTO: faixas 2,39:1, granulação, vinheta, contraste leve
vf.append(f"{cur}eq=contrast=1.05:saturation=.92,vignette=angle=PI/5,noise=alls=6:allf=t+u,drawbox=x=0:y=0:w=iw:h=138:color=black:t=fill,drawbox=x=0:y=942:w=iw:h=138:color=black:t=fill[cine]")
# ── TEXTOS sobre a imagem (Cinzel), entram e saem devagar; posição: terço de baixo, dentro do quadro de cinema
def txt(linhas, t0, t1, y0=776, tam=60, cor='0xEDE6D8', faixa=False):
    out = []
    if faixa: out.append(f"drawbox=x=0:y={y0 - 26}:w=iw:h={len(linhas) * (tam + 16) + 40}:color=black@0.42:t=fill:enable='between(t,{t0},{t1})'")
    for i, l in enumerate(linhas):
        a = f"if(lt(t,{t0}),0,if(lt(t,{t0 + .7}),(t-{t0})/.7,if(lt(t,{t1 - .6}),1,max(0,({t1}-t)/.6))))"
        out.append(f"drawtext=fontfile={CINZEL}:text='{l}':fontsize={tam}:fontcolor={cor}:x=(w-tw)/2:y={y0 + i * (tam + 16)}:alpha='{a}':shadowcolor=black@0.7:shadowx=2:shadowy=2:enable='between(t,{t0},{t1})'")
    return out
TEXTOS = [txt(['QUATRO PROVÍNCIAS.'], 1.6, 4.8), txt(['NENHUMA CIDADE FOI POUPADA.'], INI[3] + .6, INI[3] + 3.0),
          txt(['UMA NAÇÃO EM RUÍNAS.'], INI[4] + 4.2, INI[4] + 7.4), txt(['ILHA DE BARLOTH', 'FOI DIVIDIDA EM DUAS.'], INI[6] + 3.1, INI[6] + 6.3, y0=736, faixa=True)]
dt = sum(TEXTOS, [])
vf.append('[cine]' + ','.join(dt) + '[tx]')
# ── TÍTULO: a logo oficial nasce das brasas (entra devagar, cresce de leve); a ESTREIA; e a Toca do Anão por último, sobre as brasas
T_LOGO = INI[7] + 12.3 - .8; T_DATA = T_LOGO + 1.6; T_TOCA = T_LOGO + 3.4; FIM = DUR
j = len(PL); vi += ['-loop', '1', '-t', f'{DUR:.2f}', '-i', LOGO_TGP, '-loop', '1', '-t', f'{DUR:.2f}', '-i', LOGO_TOCA]
vf.append(f"[{j}:v]format=rgba,scale=1000:-1,fade=t=in:st={T_LOGO:.2f}:d=1.4:alpha=1,fade=t=out:st={T_TOCA - .6:.2f}:d=0.6:alpha=1[tgp]")
vf.append(f"[{j + 1}:v]format=rgba,scale=440:440,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lte(hypot(X-220,Y-220),218),255,0)',fade=t=in:st={T_TOCA:.2f}:d=1.0:alpha=1,fade=t=out:st={FIM - .7:.2f}:d=0.6:alpha=1[toca]")
DATA = [('ESTREIA NO YOUTUBE', 34, '0xE8E2D6', 742), ('11 DE DEZEMBRO DE 2026', 52, '0xF4EEE2', 790), ('20\\:30', 38, '0xC8C0B4', 860)]
dd = ','.join(f"drawtext=fontfile={CINZEL}:text='{tx}':fontsize={sz}:fontcolor={co}:x=(w-tw)/2:y={y}:alpha='if(lt(t,{T_DATA}),0,if(lt(t,{T_DATA + .6}),(t-{T_DATA})/.6,if(lt(t,{T_TOCA - .6}),1,max(0,({T_TOCA}-t)/.6))))':shadowcolor=black@0.8:shadowx=2:shadowy=2:enable='between(t,{T_DATA},{T_TOCA})'" for tx, sz, co, y in DATA)
vf.append(f"[tx][tgp]overlay=x=(W-w)/2:y=150:enable='between(t,{T_LOGO - .05:.2f},{T_TOCA:.2f})',{dd}[t1]")
vf.append(f"[t1][toca]overlay=x=(W-w)/2:y=(H-h)/2:enable='between(t,{T_TOCA - .05:.2f},{FIM:.2f})',format=yuv420p[v]")
aud = [] if SEM_AUDIO else ['-i', TMP + '/trilha_v3.wav']
mapa = ['-map', '[v]'] + ([] if SEM_AUDIO else ['-map', f'{j + 2}:a', '-c:a', 'aac', '-b:a', '224k'])
ff(*vi, *aud, '-filter_complex', ';'.join(vf), *mapa, '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-t', f'{DUR:.2f}', '-movflags', '+faststart', OUT)
print('ok', OUT, 'dur', round(DUR, 2), 'título', round(T_LOGO, 2), 'toca', round(T_TOCA, 2))
