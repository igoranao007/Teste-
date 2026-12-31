# trilha da TERRA 6161: vozes + efeitos CC0 (freesound) + músicas do Kevin MacLeod (CC BY 4.0) + bipes sintetizados. Lê linha.json.
# uso: python3 som.py <pasta das vozes escolhidas> <saida.wav>
import numpy as np, subprocess, wave, json, os, sys
S='/tmp/claude-0/s/504344572810/scratchpad/'; V,OUT=sys.argv[1:3]; L=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'linha.json'))); m,F=L['marcas'],L['falas']; SR=44100; D=L['dur']; N=int(D*SR); M=np.zeros((N,2)); MU=np.zeros((N,2)); VO=np.zeros((N,2)); C={}; rg=np.random.default_rng(6161)
def le(p,v=1.0,af=''):
    k=(p,v,af)
    if k not in C: C[k]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-af',f'aresample=44100,asetrate={int(44100*v)},aresample=44100'+(','+af if af else ''),'-ac','2','-f','f32le','-'],stdin=subprocess.DEVNULL,capture_output=True).stdout,'<f4').reshape(-1,2).astype(float)
    return C[k]
def lp(a,f): X=np.fft.rfft(a,axis=0); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X*(1/(1+(q/f)**4))[:,None],len(a),axis=0)
def bota(a,t,g,B,dur=None,fi=.005,fo=.2,filt=None,pan=0,ini=0):
    a=a[int(ini*SR):]; a=(a[:int(dur*SR)] if dur else a).copy(); a=lp(a,filt) if filt else a; n=len(a); i=max(1,int(min(fi,n/SR/2)*SR)); o=max(1,int(min(fo,n/SR/2)*SR)); a[:i]*=np.linspace(0,1,i)[:,None]; a[n-o:]*=np.linspace(1,0,o)[:,None]; s=int(t*SR); e=min(N,s+n); B[s:e]+=a[:max(0,e-s)]*g*np.array([1-max(0,pan),1+min(0,pan)])
def nor(a): return a/(np.abs(a).max()+1e-9)
def poe(f,t,g,v=1,B=None,**k): bota(nor(le(S+f+'.mp3',v)),t,g,M if B is None else B,**k)
def laco(f,t,d,g,v=1,**k):
    a=nor(le(S+f+'.mp3',v)); Lz=len(a)/SR; x=min(.4,Lz*.2); u=t
    while u<t+d-.05: bota(a,u,g,M,dur=min(Lz,t+d-u+.01),fi=x,fo=x,**k); u+=Lz-x
def mus(f,t0,t1,g,ini=0,v=1,fi=.4,fo=.6,filt=None): bota(le(S+'t6/mus/'+f+'.mp3',v),t0,g,MU,dur=t1-t0,fi=fi,fo=fo,filt=filt,ini=ini)
def bip(t,f=880,d=.07,g=.16): n=int(d*SR); q=np.arange(n)/SR; bota(np.repeat((np.sign(np.sin(2*np.pi*f*q))*np.exp(-q*14))[:,None],2,1),t,g,M,fo=.02,filt=5200)
def grave(t,g,d=1.2,f0=70,f1=30): n=int(d*SR); q=np.arange(n)/SR; f=f1+(f0-f1)*np.exp(-q*6); bota(np.repeat((np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-q*3.2/d))[:,None],2,1),t,g,M)
def clac(t,g=.6,v=.7): poe('som2/clunk_1',t,g,v,fo=.3); grave(t,.35*g,.5,80,40)
def susto(t,g=.8,v=1): poe('som16/susto_3',t,g,v,fo=1.2); poe('som4/berroc_1',t,g*.35,.8,fo=.6); grave(t,.6*g,1.6)
def passos(t0,t1,dt,g=.22,v=1.,filt=2600):
    a=nor(le(S+'som16/anda_2.mp3',v)); t=t0; k=0
    while t<t1: bota(a,t,g*rg.uniform(.8,1.1),M,filt=filt,pan=.18*(-1)**k); t+=dt; k+=1
import glob; RISO=sorted(glob.glob(S+'som*/risoh_1.mp3'))[0][len(S):-4]
C_={c['n']:(c['i'],c['f']) for c in L['cenas']}
# ambientes
q0,c1=C_['quarto'][0],C_['escuro'][1]; laco('som16/zumbido_1',q0,m['apaga1']-q0,.10); laco('som16/zumbido_1',m['acende1'],m['apaga2']-m['acende1'],.13); laco('som16/zumbido_1',m['acende2'],c1-m['acende2'],.10)
e0,e1=C_['estacao']; laco('som16/zumbido_2',e0,m['blecaute']-e0,.05); laco('som6/porto_1',e0,m['capta']-e0,.10,filt=1500); laco('som16/goteja_1',C_['beco'][0],C_['beco'][1]-C_['beco'][0],.16); laco('som/vento_2',C_['beco'][0],C_['beco'][1]-C_['beco'][0],.10,filt=900)
laco('som16/zumbido_3',C_['buraco'][0],C_['buraco'][1]-C_['buraco'][0],.10); laco('som/vento_2',C_['casa'][0],C_['casa'][1]-C_['casa'][0],.05); laco('som16/grilo_2',C_['fora'][0]+.3,m['clique1']-C_['fora'][0]-.3,.10); laco('som/vento_2',C_['fora'][0],m['clique1']-C_['fora'][0],.08,filt=700)
# música
mus('Unseen_Horrors',.2,m['ve']+.2,.34,ini=6); mus('Come_Play_with_Me',m['ve'],m['apaga1']-.05,.34,ini=0,fo=.05); mus('Come_Play_with_Me',m['acende1'],m['racha']+1.2,.5,ini=5,v=.86,fo=.5); mus('Come_Play_with_Me',m['racha']+1.0,m['apaga2'],.55,ini=9,v=.55,fo=.03,filt=2200)
mus('Zombie_Chase',m['acende2'],m['entra']+.9,.55,ini=0,fi=.02,fo=.5); mus('Unseen_Horrors',m['porta'],c1,.34,ini=60); mus('Come_Play_with_Me',m['passa'],F['q07']['i'],.30,ini=11,v=.78,filt=1800)
mus('Local_Forecast_-_Elevator',e0,m['cartaz'],.24,ini=0,v=.9,filt=3200,fo=.5); mus('Unseen_Horrors',m['cartaz'],m['blecaute'],.42,ini=60); mus('Come_Play_with_Me',L['morse']['i']+3.5,m['blecaute'],.26,ini=0,v=.7,fi=2.5,fo=.05,filt=2600); mus('Zombie_Chase',m['surge'],C_['beco'][0]+.3,.5,ini=8,fi=.02)
mus('Unseen_Horrors',C_['beco'][0],m['vira']+.4,.40,ini=110); mus('Ghostpocalypse_-_7_Master',m['hit'],m['pula']+.9,.62,ini=1.0,fi=.01,fo=.5)
mus('Unseen_Horrors',C_['casa'][0],m['abre'],.18,ini=30); mus('Come_Play_with_Me',F['q28']['i'],m['clique1']-.05,.22,ini=20,v=.72,fo=.04)
# título
poe('som/estatica_1',0,.30,dur=.5); poe('som6/vhsplay_1',.1,.5); grave(1.1,.8,2.0); poe('som16/susto_1',1.1,.45); poe('som/estatica_1',C_['quarto'][0]-.2,.35,dur=.35)
# quarto
poe('som2/arfa_1',m['acorda']-.2,.35,dur=1.6); poe('som/pano_1',F['q01']['i']+.35,.35); poe('som2/vibra_1',F['q01']['i']-.05,.22,dur=1.2); poe('som/pano_2',m['pega'],.4); poe('som2/clunk_2',m['pega']+.35,.2,1.5); passos(m['pega']+1.1,m['corredor'] if 'corredor' in m else C_['corredor'][0],.52,.16)
# corredor
for t in (C_['corredor'][0]+.1,m['olha2']-.05): poe('som/pano_3',t,.16)
clac(m['apaga1']); clac(m['acende1'],.5,.9); clac(m['apaga2']); clac(m['acende2'],.5,.9); susto(m['acende2']+.02,.95,.9); poe('som16/risinho_1',F['n01']['f']+.05,.20,1.15,dur=2)
# a transformação: madeira estalando a cada esticada, gemido subindo, música de caixinha derretendo
def estalo(t,g,v=1.): poe(f'som17/osso_{rg.integers(1,7)}',t,g*1.1,.8*v,dur=.7,fo=.12,pan=rg.uniform(-.4,.4)); poe('som/impacto_1',t,g*.35,1.5*v,dur=.25,filt=1800)
R=m['racha']
for t0,d,n,g in ((0,.8,3,.30),(1.4,1.3,5,.55),(1.8,1.5,4,.45),(2.5,1.1,4,.60),(2.9,1.2,4,.50),(3.5,1.0,2,.45)):
    for k in range(n):
        estalo(R+t0+d*k/n+rg.uniform(0,.08),g,rg.uniform(.7,1.2))
poe('som16/porta_1',R+.1,.40,.62,dur=2.2); poe('som16/porta_1',R+1.5,.55,.5,dur=2.4); poe('som16/sussurro_1',R+.7,.38,.6,dur=3); grave(R+.5,.5,2.2); grave(R+2.5,.7,2.4,55,24); poe('som/riser_1',R+2.9,.5,dur=1.6,fo=.05); poe('som14/grito_1',R+4.0,.40,.62,dur=.6,fo=.05); poe('som17/rugido_3',R+3.55,.55,.85,dur=1.0,fo=.08); susto(R+4.05,.7,.8)
laco('som/coracao_1',m['ve'],m['entra']-m['ve'],.35); passos(m['corre']-.4,m['entra']+.6,.27,.34,1.1); poe('som2/arfa_2',m['corre']+.4,.28); poe('som2/arfa_3',m['corre']+2.4,.28); bip(F['q05']['i'],700); bip(F['q05']['i']+.5,700); bip(F['q05']['i']+1.0,1100,.16)
t=m['corre']
while t<m['entra']: poe('som16/passo_g' if 0 else 'som/impacto_1',t,.16,.7,filt=700); t+=.41
poe('som16/porta_2',m['entra']+.75,.6)
# escuro
laco('som/coracao_1',m['porta'],F['q07']['i']-m['porta']-.4,.5,.85)
for k in range(5): poe('som/impacto_1',m['passa']+k*.25,.10+.05*k,.6,filt=500)
poe('som16/sussurro_1',m['passa']+1.15,.42,.7); poe('som16/porta_3',m['passa']+1.5,.22,.7)
for k in range(4): poe('som/impacto_1',m['passa']+2.4+k*.25,.24-.05*k,.6,filt=450)
poe('som/pano_1',m['cama'],.2); poe('som6b/mastiga_1',m['cama']+.8,.30,1.1,dur=1.4)
for c in ('carrega1','carrega2'):
    i,f=C_[c]
    for k in range(6): bip(i+.1+k*.17,520+60*k,.05,.10)
    clac(f-.05,.35,1)
# estação
for k in range(3): bip(m['fraca']+k*.3,980,.12,.2); bip(m['fraca']+.13+k*.3,740,.12,.2)
for a in ('igor','gusta','afton','sinal','mifi','lucas','ermac','ittu','cartaz'): passos(m[a],m[a]+.4,.21,.17)
bip(m['menu1']+.7,600,.05,.14); bip(m['menu1']+1.0,600,.05,.14); bip(F['a01']['i']-.12,900,.08,.16)
# morse: tom puro de rádio, com chiado por baixo e a luz caindo entre as palavras
q=L['morse']; poe('som/estatica_1',m['capta'],.30,dur=.45); laco('som/estatica_1',q['i']-.1,q['f']-q['i']+.3,.045,filt=3000)
for t,d in q['tons']: n=int(d*SR); z=np.arange(n)/SR; e=np.minimum(1,np.minimum(z,z[::-1])/.004); bota(np.repeat((np.sin(2*np.pi*740*z)*e)[:,None],2,1),t,.13,M,fi=.001,fo=.001)
for p in q['pal']: clac(p['f']-.12,.26,.8)
laco('som/coracao_1',q['i']+q['f']/2-q['i']/2,m['blecaute']-q['i']/2-q['f']/2,.45); poe('som/estatica_1',q['f'],.32,dur=.3); poe('som16/risinho_1',m['fimsinal']+.1,.22,1.0,dur=2)
clac(m['blecaute'],.7,.7); susto(m['surge'],1.0,.85); poe('som14/grito_1',m['surge']+.02,.42,.62,dur=1.2,fo=.5); passos(F['q19']['i']+.6,C_['estacao'][1]-.1,.27,.32,1.1)
# beco
passos(C_['beco'][0]+.2,m['beco']+1.6,.55,.24,.95); poe('som16/porta_1',m['olho'],.10,.6); passos(F['o02']['i']+.3,F['o02']['f'],.62,.16,.95); pass
for k in (.0,.16,.32): bip(m['itens']+k,480+k*700,.04,.12)
bip(m['itens']+.9,600,.05,.14); bip(m['itens']+1.6,600,.05,.14); bip(m['itens']+2.6,950,.09,.17); poe('som/pano_1',m['mao'],.22); laco('som/coracao_1',m['mao'],m['hit']-m['mao'],.5); poe('som/riser_1',m['vira']-.3,.45,dur=1.2,fo=.05); poe('som/estatica_1',m['vira']+.35,.28,dur=.7)
susto(m['hit'],1.05,.92); poe('som3/soco_1',m['hit'],.6); poe('som16/risinho_2',m['hit']+.5,.30,.72,dur=3); passos(m['corre2']+.1,C_['beco'][1],.25,.36,1.12); poe('som2/arfa_2',m['corre2']+.3,.34); poe('som2/arfa_3',m['corre2']+2,.34); [bip(m['corre2']+.2+k*.5,1000 if k%2 else 760,.16,.10) for k in range(6)]
# buraco
poe('som16/porta_2',C_['buraco'][0],.6); passos(C_['buraco'][0]+.1,m['sala']+.4,.3,.3); poe('som16/porta_1',m['olhatras']-.2,.55,.8); susto(m['olhatras']+.25,.6,1.1); poe('som16/queda_1',m['pula']+.1,.55,1.1,dur=1.7); poe('som/corpo_1',C_['casa'][0]+.02,.65,.8)
# casa
poe('som2/arfa_1',C_['casa'][0]+.2,.35,dur=2); passos(m['levanta']+.2,m['levanta']+.6,.35,.2,.8,1400); passos(m['anda'],m['abre']+1.0,.42,.22,.8,1400); poe('som16/porta_1',m['abre'],.35,1); poe('som/riser_2',m['abre']-.4,.25,dur=1.7,fo=.2)
# fora
laco('som16/zumbido_1',C_['fora'][0]+.5,m['placa']-C_['fora'][0],.14); passos(m['placa']+.3,F['q28']['i']+1.0,.55,.18,.8,1400); bip(m['morre']+.1,520,.2,.14); bip(m['morre']+.35,390,.25,.14); bip(m['morre']+.65,260,.45,.14); poe('som5/desliga_1',m['morre']+.4,.3)
poe('som5/liga_1',m['gira']-.1,.38,1.3,dur=1.1,fo=.7); poe('som/pano_3',m['gira']+.1,.2); clac(m['clique1'],.55,1.5); poe('som16/sussurro_1',m['clique1']+.15,.50,.8,dur=.8); clac(m['clique2'],.5,1.5); [estalo(m['clique2']+.40+.07*k,.6,.9+.05*k) for k in range(7)]; poe('som17/rugido_3',m['clique2']+.62,.75,.9,dur=.8,fo=.04); susto(m['clique2']+.80,1.1,.85)
# a morte
ca,ch,ab,en,de,pr,a3,pg=[m[k] for k in ('cai','chegaperto','abreboca','engole','dentro','preto','acende3','pegam')]
poe('som/corpo_1',ca+.02,.8,.8); poe('som3/soco_1',ca,.5,.7); grave(ca,.6,1.4); poe('som17/zunido_1',ca+.1,.16,dur=3.2,fi=.05,fo=1.8); laco('som/coracao_1',ca+.7,en-ca-.7,.55,.85); poe('som2/arfa_1',ca+1.0,.35,dur=2); laco('som/vento_2',ca,en-ca,.07,filt=700)
passos(ca+1.0,ch+.7,.36,.20,1.2); poe('som16/risinho_1',ch+.2,.22,1.1,dur=1.4,fo=.5); mus('Come_Play_with_Me',ch-.4,ab+.05,.42,ini=0,v=.72,fi=.6,fo=.04,filt=2600); mus('Come_Play_with_Me',ab,en,.5,ini=9,v=.5,fo=.03,filt=1800)
[estalo(ab+.05+.085*k+rg.uniform(0,.04),.45+.03*k,rg.uniform(.7,1.15)) for k in range(13)]; poe('som16/porta_1',ab+.05,.45,.5,dur=1.2); poe('som/riser_1',en-1.1,.5,dur=1.1,fo=.03); poe('som17/rugido_1',en-.15,.60,.85,dur=pr-en+.1,fo=.06); poe('som14/grito_1',en+.05,.35,.6,dur=.8,fo=.1); susto(en,1.0,.8)
poe('som17/mordida_3',pr-.10,1.0,.62,dur=.8); poe('som17/osso_4',pr-.06,.8,.7,dur=.6,fo=.05); grave(pr-.05,1.0,.9,85,26)
poe('som5/liga_1',a3,.22,1.3,dur=.7,fo=.4); bip(a3+.05,660,.08,.15); bip(a3+.16,990,.12,.15); poe('som14/risoh_1' if os.path.exists(S+'som14/risoh_1.mp3') else RISO,F['q35']['f']-.05,.34,1.12,dur=pg+.75-F['q35']['f'],fo=.12,filt=3800); poe('som/pano_2',pg+.05,.45); poe('som2/clunk_2',pg+.3,.3,1.4)
poe('som/estatica_1',C_['fim'][0]-.05,.5,dur=.4); grave(C_['fim'][0]+.12,.6,1.2)
# vozes: celular = caixinha; Oliveira = grave e molhado; o resto entortado de leve
AF={'nina':'highpass=f=260,equalizer=f=3000:t=q:w=1:g=3,aecho=0.8:0.4:60:0.10','igor':'aecho=0.8:0.5:42:0.22','gusta':'highpass=f=130,aecho=0.8:0.5:42:0.22','ermac':'aecho=0.8:0.55:70|130:0.30|0.18','ittu':'highpass=f=150,aecho=0.8:0.5:14|50:0.35|0.2','q':'highpass=f=330,lowpass=f=4300,acompressor=threshold=-20dB:ratio=4:makeup=3,aecho=0.8:0.35:9:0.22','afton':'highpass=f=110,aecho=0.8:0.5:42:0.22','mifi':'highpass=f=120,aecho=0.8:0.5:42:0.22','lucas':'highpass=f=120,equalizer=f=2600:t=q:w=1:g=4,aecho=0.8:0.5:55:0.12','oli':'asubboost=dry=0.9:wet=0.35,aecho=0.8:0.6:38|71:0.3|0.2'}; TOM={'nina':1.05,'igor':.88,'gusta':1.12,'ermac':.95,'ittu':.97,'q':1.06,'afton':.94,'mifi':.95,'lucas':1.05,'oli':.84}
for id,f in F.items():
    p=f'{V}/{id}.wav'
    if not os.path.exists(p): print('sem voz',id); continue
    q=f['q']; af=(f"rubberband=pitch={TOM[q]}," if TOM[q]!=1 else '')+AF[q]; a=le(p,1.0,af); r=np.sqrt((a[np.abs(a).max(1)>.02]**2).mean()); bota(a,f['i'],(.155 if q=='q' else .17)*{'n01':1.9,'l01':1.7,'o03':1.4,'q19':1.3,'n03':1.6,'n02':1.8}.get(id,1)/r,VO,fo=.05,pan=-.12 if q=='q' else 0)
e=np.abs(VO).max(1); k=int(.12*SR); e=np.convolve(e,np.ones(k)/k,'same'); duck=1-np.clip(e/.09,0,1)*.68; X=np.tanh((M*.62+MU*.85)*duck[:,None]+VO*1.05)
# corte no escuro do final
w=wave.open(OUT,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(X,-1,1)*32000).astype('<i2').tobytes()); w.close(); print('ok',D)
