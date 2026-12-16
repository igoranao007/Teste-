"""Troca só o FINAL (brasas → título → ESTREIA → Toca) de um MP4 do trailer v5.1 já montado, sem refazer as outras cenas.
O texto da estreia vem de DATA em tools/trailer_v51.py. Precisa só de out/106-v3-bandeira-nacional.mp4 (node render.mjs 106-v3).
- Corta no último quadro-chave antes do título (o fim da fusão 105 → 106) e copia tudo antes dele sem recodificar (imagem e som intactos).
- O final é refeito com o mesmo acabamento e os mesmos tempos do trailer_v51.py e codificado com os mesmos parâmetros do MP4 de entrada.
uso: python3 tools/trocar_data_v51.py <entrada.mp4> <saída.mp4> [--kbps=750]"""
import sys, os, subprocess, tempfile, json
sys.path.insert(0, os.path.dirname(__file__))
from trailer_v51 import PL, INI, DUR, T_LOGO, T_DATA, T_TOCA, DATA, LOGO_TGP, LOGO_TOCA, CINZEL

ENT, SAI = sys.argv[1], sys.argv[2]
KBPS = next((a.split('=')[1] for a in sys.argv if a.startswith('--kbps=')), '750')
TMP = os.environ.get('TROCA_TMP') or tempfile.mkdtemp(prefix='troca_data_'); os.makedirs(TMP, exist_ok=True)
def ff(*a): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)

# o quadro-chave do corte: o último antes do título e depois do fim da fusão com o mapa
fim_fusao = INI[10] + PL[9][3][1]                                                     # a fusão 105 → 106 termina aqui
kf = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-skip_frame', 'nokey', '-show_entries', 'frame=pts_time', '-of', 'csv=p=0', ENT],
                    capture_output=True, text=True, check=True).stdout.split()
kf = [float(x.strip(',')) for x in kf if x.strip(',')]
TC = max([k for k in kf if k <= T_LOGO - .1], default=None)
assert TC is not None and TC >= fim_fusao - 1e-3, f'sem quadro-chave entre {fim_fusao:.2f} e {T_LOGO:.2f} s: {kf[-4:]}'
NTOT = int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', ENT],
                          capture_output=True, text=True, check=True).stdout.strip().strip(','))
ICORTE = round(TC * 30); NFIM = NTOT - ICORTE                                          # quadros antes do corte / quadros do final novo
print(f'corte no quadro-chave {TC:.4f} s = quadro {ICORTE} de {NTOT} (fusão termina em {fim_fusao:.2f}, título em {T_LOGO:.2f}); final novo: {NFIM} quadros')

# 1 · o final, refeito: a cena 106 desde o corte, o acabamento da v5.1 e o título com a data nova
n, a0 = PL[10][0], PL[10][1]
ss = a0 + (TC - INI[10]); dur = DUR - TC
vf = [f"[0:v]fps=30,format=yuv420p,setpts=PTS-STARTPTS+{TC}/TB,settb=AVTB,"
      f"eq=contrast=1.05:saturation=.92,vignette=angle=PI/5,noise=alls=6:allf=t+u,"
      f"drawbox=x=0:y=0:w=iw:h=138:color=black:t=fill,drawbox=x=0:y=942:w=iw:h=138:color=black:t=fill[tx]"]
FIM = DUR
vf.append(f"[1:v]format=rgba,scale=1000:-1,setpts=PTS-STARTPTS+{TC}/TB,fade=t=in:st={T_LOGO:.2f}:d=1.4:alpha=1,fade=t=out:st={T_TOCA - .6:.2f}:d=0.6:alpha=1[tgp]")
vf.append(f"[2:v]format=rgba,scale=440:440,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lte(hypot(X-220,Y-220),218),255,0)',setpts=PTS-STARTPTS+{TC}/TB,fade=t=in:st={T_TOCA:.2f}:d=1.0:alpha=1,fade=t=out:st={FIM - .7:.2f}:d=0.6:alpha=1[toca]")
dd = ','.join(f"drawtext=fontfile={CINZEL}:text='{tx}':fontsize={sz}:fontcolor={co}:x=(w-tw)/2:y={y}:alpha='if(lt(t,{T_DATA}),0,if(lt(t,{T_DATA + .6}),(t-{T_DATA})/.6,if(lt(t,{T_TOCA - .6}),1,max(0,({T_TOCA}-t)/.6))))':shadowcolor=black@0.7:shadowx=2:shadowy=2:enable='between(t,{T_DATA},{T_TOCA})'" for tx, sz, co, y in DATA)
vf.append(f"[tx][tgp]overlay=x=(W-w)/2:y=150:enable='between(t,{T_LOGO - .05:.2f},{T_TOCA:.2f})',{dd}[t1]")
vf.append(f"[t1][toca]overlay=x=(W-w)/2:y=(H-h)/2:enable='between(t,{T_TOCA - .05:.2f},{FIM:.2f})',setpts=PTS-STARTPTS,format=yuv420p[v]")
FINAL = os.path.join(TMP, 'final.mp4')
# mesmos parâmetros do x264 do MP4 de entrada (2 passagens, preset slow, VBV). O MP4 guarda SPS/PPS uma vez só, no cabeçalho: o final novo
# precisa sair com os MESMOS, senão o player decodifica errado depois da emenda. O pic_init_qp do PPS depende da taxa → tenta até bater.
def params(mp4):
    log = subprocess.run(['ffmpeg', '-v', 'verbose', '-i', mp4, '-c:v', 'copy', '-bsf:v', 'trace_headers', '-frames:v', '1', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr.splitlines()
    out, on = [], False
    for l in log:
        if 'trace_headers' not in l: continue
        l = l.split('] ', 1)[-1]
        if 'Sequence Parameter Set' in l or 'Picture Parameter Set' in l: on = True; continue
        if any(k in l for k in ('Supplemental', 'Slice', 'Access Unit', 'Packet')): on = False
        if on: out.append(' '.join(l.split()))
    return out
ALVO = params(ENT)
IN = ['-ss', f'{ss:.4f}', '-t', f'{dur:.4f}', '-i', f'out/{n}.mp4', '-loop', '1', '-t', f'{DUR:.2f}', '-i', LOGO_TGP, '-loop', '1', '-t', f'{DUR:.2f}', '-i', LOGO_TOCA]
FC = ['-filter_complex', ';'.join(vf), '-map', '[v]', '-frames:v', str(NFIM)]
PLOG = os.path.join(TMP, 'x264')
for kb in [int(KBPS)] + [k for k in range(775, 450, -25) if k != int(KBPS)]:
    X = ['-c:v', 'libx264', '-preset', 'slow', '-b:v', f'{kb}k', '-maxrate', '1600k', '-bufsize', '3200k', '-profile:v', 'high', '-level', '5.0',
         '-pix_fmt', 'yuv420p', '-colorspace', 'bt470bg', '-color_range', 'tv', '-r', '30', '-video_track_timescale', '15360', '-an']
    ff(*IN, *FC, *X, '-pass', '1', '-passlogfile', PLOG, '-f', 'mp4', os.devnull)
    ff(*IN, *FC, *X, '-pass', '2', '-passlogfile', PLOG, FINAL)
    if params(FINAL) == ALVO: print(f'final novo a {kb} kbps: SPS/PPS iguais aos do MP4 de entrada'); break
    print(f'{kb} kbps: SPS/PPS diferentes, tentando outra taxa')
else: sys.exit('não consegui SPS/PPS iguais; nada foi gravado')

# 2 · a emenda em MPEG-TS (guarda PTS/DTS de cada quadro): os pacotes do começo até o quadro-chave, SEM recodificar, + o final novo
# deslocado pro tempo do corte; depois volta pra MP4 com o som original inteiro
A = os.path.join(TMP, 'inicio.ts'); B = os.path.join(TMP, 'final.ts'); OFS = 10.0                       # OFS: folga pro DTS negativo
TS = ['-muxdelay', '0', '-muxpreload', '0', '-f', 'mpegts']
ff('-i', ENT, '-map', '0:v', '-c', 'copy', '-frames:v', str(ICORTE), '-output_ts_offset', str(OFS), *TS, A)
ff('-i', FINAL, '-map', '0:v', '-c', 'copy', '-output_ts_offset', f'{OFS + TC:.6f}', *TS, B)
ff('-i', f'concat:{A}|{B}', '-i', ENT, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-video_track_timescale', '15360', '-movflags', '+faststart', SAI)
print('ok', SAI)
