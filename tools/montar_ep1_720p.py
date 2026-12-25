# EP1 inteiro em 720p: cenas antigas do filme v4 (com a legenda gravada) + som refeito + cenas novas entregues + elevador refeito
import subprocess, re, sys
S='/tmp/claude-0/s/504344572810/scratchpad/ep1/'; V='entrega/the-green-path-v4-720p.mp4'; A='audio/00-ep1-antigas.wav'; LOGO='material/producao/minisserie/logo_oficial_the_green_path_a_silent_war.png'
E='entrega/ep1/'
C=[('v',0,17),('v',17,9),(E+'60-posto_v2.mp4',None,39),(E+'61-metalis_v1.mp4',None,42),('t',87,7),('v',94,14),('v',108,12),('v',120,19.5),('v',139.5,10),(E+'62-nicolas_v1.mp4',None,9),('out/50-elevador.mp4',157.5,24),('v',181.5,14)]+[(E+f,None,None) for f in ('63-sala_v3.mp4','64-fita_v3.mp4','65-computador_v5.mp4','66-tela_v4.mp4','67-dom_v7.mp4','68-porta_v9.mp4','69-kessinburgh_v5.mp4','70-base-dom_v2.mp4','71-casa-phantom_v6.mp4')]
dur=lambda f: float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
args=[];fc=[];cat='';T=0;gr=[];n=0
sel=sys.argv[1:]
for i,(f,a0,d) in enumerate(C):
    D=d or round(round(dur(f)*30)/30,4); print(i,f,round(T,2),D)
    if f in 'vt': args+=['-ss',str(a0),'-t',str(D),'-i',V]; gr.append((T,T+D))
    else: args+=['-i',f]
    vi=n;n+=1
    v=f'[{vi}:v]scale=1280:720:flags=neighbor,fps=30,setsar=1,format=yuv420p,trim=duration={D},setpts=PTS-STARTPTS'
    if f=='t':
        args+=['-loop','1','-t','7','-r','30','-i',LOGO]; fc.append(f"[{n}:v]scale=1235:-1,format=rgba,fade=t=in:st=2.1:d=0.7:alpha=1,fade=t=out:st=6.3:d=0.7:alpha=1[lg]"); n+=1
        fc.append(f"{v},delogo=x=50:y=300:w=1180:h=122:enable='gte(t,2.0)',delogo=x=460:y=460:w=360:h=52:enable='gte(t,2.0)',fade=t=out:st=6.5:d=0.5[b];[b][lg]overlay=x=(W-w)/2:y=(H-h)/2:shortest=1,format=yuv420p[v{i}]")
    else: fc.append(f'{v}[v{i}]')
    fa=f'afade=t=in:d=0.02,afade=t=out:st={D-.03:.3f}:d=0.03'
    if a0 is None: fc.append(f'[{vi}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration={D},asetpts=PTS-STARTPTS,apad=whole_dur={D},{fa}[a{i}]')
    else: args+=['-ss',str(a0),'-t',str(D),'-i',A]; fc.append(f'[{n}:a]aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS,{fa}[a{i}]'); n+=1
    cat+=f'[v{i}][a{i}]'; T+=D
# legenda: só onde a do v4 não está gravada
seg=lambda x:(lambda h,m,s:int(h)*3600+int(m)*60+float(s))(*x.split(':')); L=[]
for l in open(E+'EP1_the_green_path_legendas_v1.ass'):
    if l.startswith('Dialogue'):
        t=seg(l.split(',')[1])
        if any(a<=t<b for a,b in gr): continue
    L.append(l)
open(S+'leg.ass','w').writelines(L); print('legendas',sum(x.startswith('Dial') for x in L),'total',round(T,2))
fc.append(f"{cat}concat=n={len(C)}:v=1:a=1[vc][a];[vc]ass={S}leg.ass[v]")
subprocess.run(['ffmpeg','-y','-v','error',*args,'-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-crf','25','-preset','fast','-maxrate','3500k','-bufsize','7000k','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',S+'EP1_THE_GREEN_PATH_720p.mp4'],check=True); print('EP1_FIM')
