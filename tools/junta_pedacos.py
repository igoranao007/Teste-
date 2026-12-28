# junta_pedacos.py <video> <som.wav|-> <saida.mov> [ini fim]  → junta os pedaços renderizados (o mais NOVO vence onde dois cobrem o mesmo quadro), queima a legenda <som>.ass, 720p, som PCM
# confere sozinho se falta quadro no meio
import sys, os, glob, subprocess, json
S = '/tmp/claude-0/s/504344572810/scratchpad'; v, wav, sai = sys.argv[1:4]; ini, fim = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (0, None)
def nb(f): return int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().split(',')[0])
P = [(int(f[-9:-4]), f, os.path.getmtime(f)) for f in glob.glob(f'{S}/n3/{v}_[0-9]*.mp4') if '.p.' not in f]; P = [(q, q + nb(f), f, m) for q, f, m in P]; N = max(p[1] for p in P)
dono = [None] * N
for i, p in sorted(enumerate(P), key=lambda x: x[1][3]):
    for k in range(p[0], p[1]): dono[k] = i
falta = [k for k in range(N) if dono[k] is None]
if falta: print('FALTA quadro', falta[0], falta[-1], len(falta))
a = int(round(ini * 30)); b = min(N, int(round(fim * 30))) if fim else N; T = []; k = a
while k < b:
    j = k
    while j < b and dono[j] == dono[k]: j += 1
    if dono[k] is not None: T.append((dono[k], k, j))
    k = j
I = []; F = ''
for n, (d, x, y) in enumerate(T): q = P[d][0]; I += ['-ss', '%.5f' % ((x - q) / 30), '-t', '%.5f' % ((y - x) / 30 + .02), '-i', P[d][2]]; F += f'[{n}:v]trim=end_frame={y - x},setpts=PTS-STARTPTS,fps=30,setsar=1[v{n}];'
F += ''.join(f'[v{n}]' for n in range(len(T))) + f'concat=n={len(T)}:v=1:a=0[c];'; ass = wav[:-4] + '.ass'
eq = os.environ.get('EQ', ''); F += '[c]' + (f'setpts=PTS+{ini}/TB,ass={ass},setpts=PTS-STARTPTS,' if wav != '-' and os.path.exists(ass) else '') + (eq + ',' if eq else '') + 'format=yuv420p[o]'
C = ['ffmpeg', '-y', '-v', 'error', *I]; 
if wav != '-': C += ['-ss', str(ini), '-t', '%.5f' % ((b - a) / 30), '-i', wav]
C += ['-filter_complex', F, '-map', '[o]'] + (['-map', f'{len(T)}:a', '-ar', '44100', '-ac', '2', '-c:a', 'pcm_s16le'] if wav != '-' else []) + ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-r', '30', '-video_track_timescale', '15360', sai]
subprocess.run(C, stdin=subprocess.DEVNULL, check=True); print(os.path.basename(sai), 'quadros', nb(sai), 'pedido', b - a, [(os.path.basename(P[d][2])[:3] + '_' + str(P[d][0]), x, y) for d, x, y in T])
