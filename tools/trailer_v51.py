"""TRAILER v5.1 — THE GREEN PATH: A SILENT WAR (Toca do Anão). Diretiva Final de Fechamento (3/12) sobre a v5. O montador v5 fica como estava.
V5.1: mais textos (pedido do diretor — PROPOSTAS, aguardando validação: TUDO MUDOU. / UMA CIDADE APÓS A OUTRA. / NADA FICOU DE PÉ.),
      trilha nova (tools/trilha_v51.py) e as cenas 125/126/127 corrigidas (mortes de perto em Cruz Formosa, o rasgo de St. Albans, a poeira).
- IMAGEM (≤ 2:00): o país de cima (117, de dia) → SANTA CLARISSA viva, a ameaça, o míssil e o impacto na igreja (121) → o depois, à noite
  (124) → CRUZ FORMOSA, a batalha dos tanques e o escudo partido (125) → MONTE CALVÁRIO, os mísseis e a fuga, o entorno em chamas (127) →
  AULTON, os mísseis nas torres e o ursinho (128) → Aulton depois: a cidade arrasada e os mortos (129) → as 4 bandeiras (126) → Barloth (106)
  → o mapa partido (105) → as brasas com o título (106). Sem tela preta: cada passagem tem motivo (fumaça, clarão, poeira, fogo, o rasgo).
  Barloth, o mapa e o encerramento ficam IGUAIS aos da v4 (aprovados).
- TEXTO (Cinzel, OFL): só as 3 frases aprovadas (UM PAÍS. / NENHUMA IDENTIDADE SOBROU. / DUAS PARTES.) e os letreiros das cidades
  aprovados pelo diretor em 2/12 (CIDADE / PROVÍNCIA DE ...). Título, estreia e a Toca do Anão como na v4.
- SOM: tools/trilha_v51.py (os mesmos tempos; importa PL/INI daqui) — só 2 músicas (The Parting → Devastation and Revenge) + efeitos.
uso: python3 tools/trailer_v51.py <saída.mp4> [--sem-audio] [--tempos]"""
import sys, os, subprocess, tempfile
D = 'material/producao/minisserie/'
LOGO_TOCA = D + 'logo_toca_do_anao.png'; LOGO_TGP = D + 'logo_oficial_the_green_path_a_silent_war.png'; CINZEL = 'lib/fonts/Cinzel-wght.ttf'
# ── os planos: (cena, início no render, duração, transição PRA a próxima: (tipo xfade, duração))
PL = [('117-v4-abertura', 0.0, 6.5, ('fade', .6)),             # 0 · o país de cima, de dia, a cidade inteira
      ('121-v5-sc-antes', 0.0, 14.0, ('fade', .8)),            # 1 · a rua viva → ameaça → míssil (9,4) → impacto (11,5 e 12,7) → fuga
      ('124-v5-sc-depois', 0.0, 9.0, ('fade', .6)),            # 2 · a mesma rua, à noite: o depois
      ('125-v5-cruz-formosa', 0.0, 17.5, ('fade', .6)),        # 3 · tanques, míssil antitanque (5,8→6,6), resposta (10,4); o escudo
      ('127-v5-monte-calvario', 0.0, 19.0, ('fade', .6)),      # 4 · mísseis (2,3 · 3,9 · 7,3), a fuga, o entorno em chamas
      ('128-v5-aulton', 0.0, 13.5, ('fade', .6)),              # 5 · mísseis nas torres (1,9 · 3,5 · 7,6), o ursinho
      ('129-v5-aulton-depois', 0.0, 10.0, ('fade', .5)),       # 6 · a cidade arrasada, os mortos
      ('126-v5-bandeiras', 0.0, 12.0, ('fade', .4)),           # 7 · as 4 bandeiras, cada uma destruída de um jeito
      ('106-v3-bandeira-nacional', .8, 7.6, ('fade', .5)),     # 8 · o vento RASGA a bandeira (5,2 s) → a rachadura do mapa
      ('105-v3-divisao', 0.0, 6.5, ('fade', .7)),              # 9 · o brilho do abismo → o céu em brasa da bandeira
      ('106-v3-bandeira-nacional', 10.2, 7.8, None)]           # 10 · as brasas: título, estreia, Toca
INI = []; _t = 0.0
for k, (n, a, d, tr) in enumerate(PL): INI.append(_t); _t += d - (tr[1] if tr else 0)
DUR = _t
T_LOGO = INI[10] + 1.0; T_DATA = T_LOGO + 1.8; T_TOCA = T_LOGO + 4.6
# a ESTREIA (16/12: o diretor mudou de 11/12 20:30 para 21/12 20:00). tools/trocar_data_v51.py troca só o final de um MP4 já montado
DATA = [('ESTREIA NO YOUTUBE', 34, '0xE8E2D6', 742), ('21 DE DEZEMBRO DE 2026', 52, '0xF4EEE2', 790), ('20\\:00', 38, '0xC8C0B4', 860)]
# ajuste de luz por plano (só na montagem; a cena fica como está): o Aulton depois é noite fechada e, com a vinheta e o contraste do
# acabamento, os corpos sumiam
AJUSTE = {'129-v5-aulton-depois': 'eq=gamma=1.18:brightness=.015,'}
# letreiros das cidades (decisão do diretor, 2/12): no começo do 1º plano de cada cidade, ~3,4 s
CIDADES = [(1, 'SANTA CLARISSA', 'PROVÍNCIA DE SANTA BARBARA'), (3, 'CRUZ FORMOSA', 'PROVÍNCIA DE ST. ALBANS'),
           (4, 'MONTE CALVÁRIO', 'PROVÍNCIA DE AURUM PORT'), (5, 'AULTON', 'PROVÍNCIA DE CASMIRON')]
if __name__ == '__main__':
    if '--tempos' in sys.argv:
        for (n, a, d, tr), t0 in zip(PL, INI): print(f'{t0:7.2f}  {n}  ({d}s)')
        print('total', round(DUR, 2), 's'); sys.exit()
    OUT = sys.argv[1]; SEM_AUDIO = '--sem-audio' in sys.argv
    TMP = os.environ.get('TRAILER_TMP') or tempfile.mkdtemp(prefix='trailer_'); os.makedirs(TMP, exist_ok=True)
    def ff(*a): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
    vi, vf = [], []
    for k, (n, a, d, tr) in enumerate(PL):
        vi += ['-ss', f'{a:.3f}', '-t', f'{d:.3f}', '-i', f'out/{n}.mp4']; vf.append(f'[{k}:v]fps=30,{AJUSTE.get(n, "")}format=yuv420p,setpts=PTS-STARTPTS,settb=AVTB[c{k}]')
    cur, acc = '[c0]', PL[0][2]
    for k in range(1, len(PL)):
        tipo, dt = PL[k - 1][3]; off = acc - dt
        vf.append(f'{cur}[c{k}]xfade=transition={tipo}:duration={dt}:offset={off:.3f}[x{k}]'); cur = f'[x{k}]'; acc = off + PL[k][2]
    # ACABAMENTO (igual à v4): faixas 2,39:1, granulação, vinheta, contraste leve
    vf.append(f"{cur}eq=contrast=1.05:saturation=.92,vignette=angle=PI/5,noise=alls=6:allf=t+u,drawbox=x=0:y=0:w=iw:h=138:color=black:t=fill,drawbox=x=0:y=942:w=iw:h=138:color=black:t=fill[cine]")
    def alfa(t0, t1, fi=.7, fo=.6): return f"if(lt(t,{t0}),0,if(lt(t,{t0 + fi}),(t-{t0})/{fi},if(lt(t,{t1 - fo}),1,max(0,({t1}-t)/{fo}))))"
    def txt(linhas, t0, t1, y0=776, tam=60, cor='0xEDE6D8', faixa=False):
        out = []
        if faixa: out.append(f"drawbox=x=0:y={y0 - 26}:w=iw:h={len(linhas) * (tam + 16) + 40}:color=black@0.42:t=fill:enable='between(t,{t0},{t1})'")
        for i, l in enumerate(linhas):
            out.append(f"drawtext=fontfile={CINZEL}:text='{l}':fontsize={tam}:fontcolor={cor}:x=(w-tw)/2:y={y0 + i * (tam + 16)}:alpha='{alfa(t0, t1)}':shadowcolor=black@0.7:shadowx=2:shadowy=2:enable='between(t,{t0},{t1})'")
        return out
    # LETREIRO da cidade: embaixo à esquerda, dentro do quadro (acima da faixa preta): o nome grande e a província menor, com um fio entre eles
    def letreiro(t0, cidade, prov, t1=None):
        t1 = t1 or t0 + 3.6; a = alfa(t0, t1, .5, .6); X = 120
        return [f"drawbox=x={X}:y=852:w=360:h=2:color=0xC8B89A@0.85:t=fill:enable='between(t,{t0 + .3},{t1 - .3})'",
                f"drawtext=fontfile={CINZEL}:text='{cidade}':fontsize=58:fontcolor=0xF2ECE0:x={X}:y=786:alpha='{a}':shadowcolor=black@0.75:shadowx=2:shadowy=2:enable='between(t,{t0},{t1})'",
                f"drawtext=fontfile={CINZEL}:text='{prov}':fontsize=28:fontcolor=0xD2C8B4:x={X}:y=866:alpha='{a}':shadowcolor=black@0.75:shadowx=2:shadowy=2:enable='between(t,{t0},{t1})'"]
    TEXTOS = [txt(['UM PAÍS.'], 1.6, 5.9, tam=70)]
    TEXTOS += [letreiro(INI[k] + (.9 if k else 0), c, p) for k, c, p in CIDADES]
    # V5.1 — textos curtos nos momentos da diretiva (§11.1): início do conflito, bombardeios, consequências (propostas pro diretor validar)
    TEXTOS += [txt(['TUDO MUDOU.'], INI[2] + 1.0, INI[2] + 4.8, tam=64),                     # Santa Clarissa depois (à noite)
               txt(['UMA CIDADE APÓS A OUTRA.'], INI[4] + 14.8, INI[4] + 18.3),               # Monte Calvário: a fumaça sobre o centro, na saída
               txt(['NADA FICOU DE PÉ.'], INI[6] + 2.4, INI[6] + 6.6, y0=200)]                # Aulton depois: em CIMA (os corpos ficam embaixo)
    TEXTOS += [txt(['NENHUMA IDENTIDADE SOBROU.'], INI[7] + 9.8, INI[8] + 2.6, faixa=True),
               txt(['DUAS PARTES.'], INI[9] + 3.2, INI[9] + 6.4, tam=70, faixa=True)]
    vf.append('[cine]' + ','.join(sum(TEXTOS, [])) + '[tx]')
    # TÍTULO (igual à v4): a logo oficial nasce das brasas; a ESTREIA; e a Toca do Anão por último
    FIM = DUR; j = len(PL); vi += ['-loop', '1', '-t', f'{DUR:.2f}', '-i', LOGO_TGP, '-loop', '1', '-t', f'{DUR:.2f}', '-i', LOGO_TOCA]
    vf.append(f"[{j}:v]format=rgba,scale=1000:-1,fade=t=in:st={T_LOGO:.2f}:d=1.4:alpha=1,fade=t=out:st={T_TOCA - .6:.2f}:d=0.6:alpha=1[tgp]")
    vf.append(f"[{j + 1}:v]format=rgba,scale=440:440,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lte(hypot(X-220,Y-220),218),255,0)',fade=t=in:st={T_TOCA:.2f}:d=1.0:alpha=1,fade=t=out:st={FIM - .7:.2f}:d=0.6:alpha=1[toca]")
    dd = ','.join(f"drawtext=fontfile={CINZEL}:text='{tx}':fontsize={sz}:fontcolor={co}:x=(w-tw)/2:y={y}:alpha='if(lt(t,{T_DATA}),0,if(lt(t,{T_DATA + .6}),(t-{T_DATA})/.6,if(lt(t,{T_TOCA - .6}),1,max(0,({T_TOCA}-t)/.6))))':shadowcolor=black@0.7:shadowx=2:shadowy=2:enable='between(t,{T_DATA},{T_TOCA})'" for tx, sz, co, y in DATA)
    vf.append(f"[tx][tgp]overlay=x=(W-w)/2:y=150:enable='between(t,{T_LOGO - .05:.2f},{T_TOCA:.2f})',{dd}[t1]")
    vf.append(f"[t1][toca]overlay=x=(W-w)/2:y=(H-h)/2:enable='between(t,{T_TOCA - .05:.2f},{FIM:.2f})',format=yuv420p[v]")
    VID = OUT if SEM_AUDIO else os.path.join(TMP, 'trailer_v51_video.mp4')
    ff(*vi, '-filter_complex', ';'.join(vf), '-map', '[v]', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-t', f'{DUR:.3f}', VID)
    if not SEM_AUDIO:
        WAV = os.path.join(TMP, 'trilha_v51.wav'); subprocess.run([sys.executable, 'tools/trilha_v51.py', WAV], check=True)
        ff('-i', VID, '-i', WAV, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', OUT)
    print('ok', OUT, round(DUR, 2), 's')
