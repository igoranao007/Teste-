"""EP1 COMPLETO — monta o episódio 1 inteiro numa passada só (ffmpeg concat), na ORDEM das notas (MINISSERIE_NOTAS.md §9):
41 estrada · 42 Nicolas no carro · 60 posto · 61 Metalis · TÍTULO (45 + a LOGO OFICIAL) · 57 maleta · 46 Casmiron · 47 cabana · 48 senha ·
62 Nicolas (mão na arma) · 50 elevador · 51 sala do Igor · 63–68 (sala do Igor, porta, katana) · 69 Kessinburgh · 70 base do Dom · 71 casa do Phantom.
- Cenas antigas (41, 42, 45, 57, 46, 47, 48, 50, 51): o vídeo de out/ e o SOM de audio/00-ep1-antigas.wav (tools/som4_ep1.py: a mixagem do v4
  com a fala do Gusta com "ARG-14" e a voz do Nicolas), recortado pelo início de cada plano na linha do tempo do v4.
- Cenas novas: 60–62 de out/ (as aprovadas, 1080p); 63–71 nas versões entregues mais recentes.
- TÍTULO: a logo oficial (material/producao/minisserie/logo_oficial_the_green_path_a_silent_war.png) aparece quando a câmera sobe pro céu.
uso: python3 tools/montar_ep1.py <saida.mp4>"""
import sys, subprocess
OUT = sys.argv[1] if len(sys.argv) > 1 else None
A = 'audio/00-ep1-antigas.wav'; LOGO = 'material/producao/minisserie/logo_oficial_the_green_path_a_silent_war.png'
# (vídeo, início do som na linha do tempo antiga ou None = som próprio, duração)
CENAS = [('out/41-estrada.mp4', 0, 17), ('out/42-nicolas.mp4', 17, 9), ('out/60-ep1-posto.mp4', None, 39), ('out/61-ep1-metalis.mp4', None, 42),
         ('out/45-titulo.mp4', 87, 7), ('out/57-maleta.mp4', 94, 14), ('out/46-casmiron.mp4', 108, 12), ('out/47-cabana.mp4', 120, 19.5),
         ('out/48-senha.mp4', 139.5, 10), ('out/62-ep1-nicolas.mp4', None, 9), ('out/50-elevador.mp4', 157.5, 24), ('out/51-sala-igor.mp4', 181.5, 14),
         ('entrega/ep1/63-sala_v3.mp4', None, None), ('entrega/ep1/64-fita_v3.mp4', None, None), ('entrega/ep1/65-computador_v5.mp4', None, None),
         ('entrega/ep1/66-tela_v4.mp4', None, None), ('entrega/ep1/67-dom_v7.mp4', None, None), ('entrega/ep1/68-porta_v9.mp4', None, None),
         ('entrega/ep1/69-kessinburgh_v5.mp4', None, None), ('entrega/ep1/70-base-dom_v2.mp4', None, None), ('entrega/ep1/71-casa-phantom_v6.mp4', None, None)]
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)
def montar():
    args, fc, cat = [], [], ''
    for f, _, _ in CENAS: args += ['-i', f]
    na = len(CENAS); args += ['-i', A]; nl = na + 1; args += ['-loop', '1', '-t', '7', '-i', LOGO]
    for i, (f, a0, d) in enumerate(CENAS):
        D = d or dur(f); fade = f'afade=t=in:d=0.02,afade=t=out:st={D - .03:.3f}:d=0.03'
        v = f'[{i}:v]scale=1920:1080:flags=neighbor,fps=30,setsar=1,format=yuv420p,trim=duration={D:.3f},setpts=PTS-STARTPTS'
        if 'titulo' in f:
            fc.append(f'[{nl}:v]scale=1380:-1,format=rgba,fade=t=in:st=2.0:d=1.2:alpha=1,fade=t=out:st=6.3:d=0.7:alpha=1[lg]')
            fc.append(f'{v}[b{i}];[b{i}][lg]overlay=x=(W-w)/2:y=(H-h)/2-30:shortest=1,format=yuv420p[v{i}]')
        else: fc.append(f'{v}[v{i}]')
        if a0 is None: fc.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration={D:.3f},asetpts=PTS-STARTPTS,apad=whole_dur={D:.3f},{fade}[a{i}]')
        else: fc.append(f'[{na}:a]atrim=start={a0}:duration={D:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,{fade}[a{i}]')
        cat += f'[v{i}][a{i}]'
    fc.append(f'{cat}concat=n={na}:v=1:a=1[v][a]')
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', *args, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
           '-c:v', 'libx264', '-crf', '22', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT]
    subprocess.run(cmd, check=True); print('ok', OUT, round(dur(OUT), 2), 's')
if __name__ == '__main__': montar()
