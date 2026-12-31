# trilha do "Titã x cidade": sons CC0 do freesound (material/CREDITOS.md) + trilha sintetizada aqui
import numpy as np, subprocess, wave
S='/tmp/claude-0/s/504344572810/scratchpad/'; SR=44100; D=62.2; N=int(D*SR); M=np.zeros((N,2)); C={}; rg=np.random.default_rng(3)
def car(f,v=1.0):
    if (f,v) not in C:
        b=subprocess.run(['ffmpeg','-v','error','-i',S+f+'.mp3','-af',f'aresample=44100,asetrate={int(44100*v)},aresample=44100','-ac','2','-f','f32le','-'],stdin=subprocess.DEVNULL,capture_output=True).stdout; a=np.frombuffer(b,'<f4').reshape(-1,2).astype(float); e=np.abs(a).max(1); i=np.argmax(e>.04*e.max()); a=a[max(0,i-200):]; C[(f,v)]=a/(np.abs(a).max()+1e-9)
    return C[(f,v)]
def lp(a,f): X=np.fft.rfft(a,axis=0); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X*(1/(1+(q/f)**4))[:,None],len(a),axis=0)
def poe(f,t,g,v=1,dur=None,fi=.005,fo=.3,filt=None,pan=0,B=None):
    a=car(f,v); a=a[:int(dur*SR)].copy() if dur else a.copy()
    if filt: a=lp(a,filt)
    n=len(a); i=max(1,int(min(fi,n/SR/2)*SR)); o=max(1,int(min(fo,n/SR/2)*SR)); a[:i]*=np.linspace(0,1,i)[:,None]; a[n-o:]*=np.linspace(1,0,o)[:,None]; s=int(t*SR)
    if s<0: a=a[-s:]; s=0
    e=min(N,s+len(a)); (M if B is None else B)[s:e]+=a[:max(0,e-s)]*g*np.array([1-max(0,pan),1+min(0,pan)])
def laco(f,t,d,g,v=1,**k):
    L=len(car(f,v))/SR-.6; u=t
    while u<t+d-.05: poe(f,u,g,v,dur=min(L+.6,t+d-u+.01),fi=.4,fo=.6,**k); u+=L
def bum(t,g,v=.8,pan=0): poe('som/expl_l_2',t,.85*g,v,dur=3,fo=1.6,pan=pan); poe('som/impacto_1',t,.45*g,.6,filt=1200,pan=pan)
def grave(t,g,d=1.0,f0=70,f1=28): n=int(d*SR); q=np.arange(n)/SR; f=f1+(f0-f1)*np.exp(-q*7); s=int(t*SR); a=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-q*3.6/d)*g; e=min(N,s+n); M[s:e]+=a[:e-s,None]
def cai(t,g,v=.8,pan=0): poe('som4/predio_1',t,.7*g,v,dur=4.2,fo=1.8,pan=pan); poe('som/desabe_1',t+.35,.55*g,v*.9,pan=pan); grave(t+.6,.35*g,1.4)
laco('som/vento_2',0,62,.20)
# 0 · bagunça
for t,g,p in ((1.35,.55,-.4),(3.0,.5,.4)): bum(t,g,.9,p); poe('som/vidro_1',t+.1,.25,.9,pan=p)
for t,v in ((.5,.62),(1.9,.7),(3.2,.6)): poe('som14/galinha_1',t,.42,v,pan=.4)
poe('som14/gorila_1',.9,.30,.8,pan=-.4); poe('som14/dragao_3',2.2,.30,1.1); poe('som14/elefante_2',3.5,.25,.7)
for i in range(7): poe('som/impacto_1',.4+.56*i,.12,1.1,filt=900)
for t,g in ((4.35,.8),(5.35,1.0)): bum(t,g*.8,.62); grave(t,.6*g,1.2)
poe('som14/galinha_3',5.05,.35,.75,pan=.3)
# chegada
PASSO=[6.02,6.99,7.95,8.90]
for i,t in enumerate(PASSO): poe('som/metal_3',t,.55,.62); poe('som/expl_l_2',t+.05,.65,.8,dur=2,fo=1.4,filt=300); grave(t,.45,.9); poe('som2/servo_2',t-.6 if t>.6 else t,.12,.6)
for t in (6.5,6.7,6.9,7.05,7.2,7.35): poe('som2/clunk_2',t,.55,.75,dur=1.2)
poe('som/impacto_2',7.5,.45,.75); poe('som6/porto_1',9.35,.42,.66,dur=1.6,fi=.04,fo=.6); poe('som14/galinha_3',9.35,.4,.8); poe('som14/galinha_1',9.75,.3,.9)
# 1 · refletor
for i in range(9): poe('som/impacto_1',10.4+.22*i,.16+.02*i,1.0,filt=1400)
poe('som14/grito_2',10.5,.22,.8,dur=1.6); poe('som2/carga_3',11.15,.50,1.5,dur=1.25,fo=.05); poe('som/zap_1',12.35,.85,.75); poe('som/impacto_2',12.35,.8,.7); grave(12.35,.8,1.3); laco('som3/raio_2',12.4,2.0,.20,.9)
for i in range(5): t=13.10+i*.16; bum(t,.42,1.15,(-.4,.4)[i%2]); poe('som14/gosma_3',t,.32,.8+.08*i)
# 2 · mísseis
poe('som2/servo_2',15.2,.42,.8); poe('som/metal_3',15.8,.35,.9)
for i in range(20): poe('som/missil_2',16.0+i*.062,.30,.95+.25*rg.random(),dur=1.3,fo=.6,pan=(-.4,.4)[i%2])
poe('som6b/foguete_3',16.4,.35,1.1,dur=2.2,fo=.6); poe('som14/dragao_3',17.3,.35,1.2)
for i,t in enumerate((18.05,18.4,18.75,19.1)): bum(t,.72,1.0,(-.3,.3)[i%2]); [bum(t-.05+.07*k,.22,1.3) for k in range(3)]
poe('som14/dragao_2',19.15,.55,1.15,dur=1.4); bum(20.15,1.0,.8,-.3); cai(20.33,1.0,.85,-.3); poe('som/vidro_2',20.2,.4,.9)
# 3 · escudo
for i in range(11): t=21.05+i*.18; poe('som/impacto_1',t,.22+.03*i,.75,filt=900); grave(t,.10+.02*i,.3,60,40)
poe('som14/elefante_2',21.3,.42,.62); [poe('som/metal_3',22.08+.055*i,.26,1.3+.06*i,dur=.5) for i in range(7)]; poe('som/zap_1',22.15,.25,1.3)
poe('som/metal_3',23.0,1.0,.55); poe('som/impacto_2',23.0,.95,.7); grave(23.0,.9,1.4); laco('som/faisca_2',23.05,.95,.32); poe('som3/raspa_2',23.05,.42,.7,dur=.6); poe('som14/elefante_1',23.2,.35,.7,dur=1.0)
poe('som/whoosh_1',23.75,.5,.8); poe('som/impacto_2',24.05,.9,.8); grave(24.05,.7,1.0); poe('som14/elefante_2',24.1,.45,.8); bum(24.62,.95,.85,-.3); cai(24.92,.9,.9,-.3)
# 4 · corrente
poe('som14/gorila_1',26.15,.80,.72); [poe('som/impacto_1',26.35+.155*i,.34,1.35,dur=.3,filt=1600) for i in range(7)]
poe('som2/servo_2',26.95,.3,.8); poe('som/missil_2',27.55,.5,.8,dur=.7); poe('som14/corrente_1',27.55,.75,1.0,dur=1.1,fo=.3); poe('som/metal_3',28.05,.7,.9); poe('som14/gorila_1',28.1,.45,.9,dur=1.0); poe('som14/corrente_1',28.5,.65,.8,dur=1.1); poe('som/whoosh_1',28.6,.7,.7); bum(28.55,.4,1.1,-.3); poe('som14/gorila_1',28.8,.6,1.05,dur=.9)
# 5 · garra
poe('som/metal_3',28.8,.45,1.5,dur=.5); laco('som/faisca_2',28.9,2.3,.16)
for t in (29.62,30.18): poe('som/whoosh_3',t-.22,.55,1.3,dur=.7); poe('som3/corte_1',t-.05,.8,.8); poe('som/metal_3',t,.55,1.2); poe('som2/curto_3',t,.6,.8); poe('som/impacto_2',t,.8,.85); grave(t,.6,.8)
bum(30.22,.85,.95); poe('som14/gosma_3',30.24,.3,.7)
# 6 · coroa-serra
poe('som2/servo_2',31.9,.3,.7); poe('som/metal_3',32.4,.45,.8); poe('som14/serra_1',32.75,.34,.8,dur=.9,fi=.5,fo=.2); poe('som/whoosh_1',33.25,.75,.8)
laco('som14/serra_1',33.4,3.2,.17,1.15); [poe('som/whoosh_3',t,.42,1.2,dur=.9,pan=p) for t,p in ((33.7,.4),(34.8,0),(35.5,-.4),(36.1,-.2))]
poe('som14/grito_3',34.33,.35,1.2); poe('som14/gosma_3',34.36,.5,.8); bum(34.36,.35,1.2,.3)
for t,p in ((34.38,.3),(35.58,-.3)): poe('som14/serra2_2',t,.45,.7,pan=p); poe('som14/serra_1',t,.55,1.5,dur=.55,fo=.3,pan=p); poe('som/vidro_1',t+.05,.4,.9,pan=p)
cai(35.55,.8,.75,.3); cai(36.85,.8,.8,-.3); poe('som/metal_3',36.62,.95,.7); poe('som/impacto_2',36.62,.6,.9); poe('som/metal_3',37.3,.5,.9)
# 7 · rugido
for i in range(12): poe('som14/gosma_1',38.05+i*.11,.28,.8+.5*rg.random(),pan=.8*(rg.random()-.5))
poe('som2/servo_2',39.0,.2,.5); T=39.65
poe('som5/leao_2',T,1.0,.60,dur=3,fo=1); poe('som5/leao_1',T+.05,.70,.58,dur=3,fo=1); poe('som5/dino_1',T+.1,.50,.52,dur=3,fo=1); poe('som6/porto_1',T,.55,.72,dur=3,fi=.04,fo=1); poe('som/impacto_2',T,.8,.6); grave(T,.9,2.2,60,30)
for i in range(6): poe('som/vidro_1' if i%2 else 'som/vidro_2',39.85+.13*i,.34,.8+.1*i,pan=(-.5,.5)[i%2]); poe('som14/gosma_3',40.4+.06*i,.26,.9+.05*i)
for i in range(5): poe('som/metal_3',41.1+.17*i,.22,1.2+.1*i,pan=(-.5,.5)[i%2])
# 8 · dragão e raio
poe('som/whoosh_1',43.3,.6,.55); bum(44.05,1.0,.6); grave(44.05,1.0,1.8); poe('som/desabe_1',44.1,.5,.8); poe('som14/dragao_2',44.75,1.0,.72,dur=2.0,fo=.7); poe('som14/dragao_1',44.8,.7,.6)
poe('som/metal_3',46.3,.4,.8); [poe('som2/clunk_2',t,.65,.65,dur=1) for t in (47.0,47.25,47.5,47.75,48.0,48.25)]; poe('som2/carga_3',46.5,.45,.95,dur=2.0,fi=.6,fo=.1); laco('som3/raio_2',46.7,1.7,.14,.6)
TX=49.6; TF=52.0
E=np.interp(np.arange(N)/SR,[0,48.35,48.5,TX-.02,TX,D],[1,1,.05,.02,1,1]); M*=E[:,None]                     # um segundo de silêncio antes do raio
poe('som/zap_1',TX,1.0,.55); poe('som/impacto_2',TX,1.0,.55); grave(TX,1.1,2.4,80,30); laco('som3/raio_2',TX,2.5,.55,.55); laco('som/faisca_2',TX,2.4,.30,.8); laco('som6b/foguete_3',TX,2.4,.40,.6); [bum(TX+.3+.075*i,.30,1.0+.1*(i%3),(-.3,.3)[i%2]) for i in range(9)]; poe('som14/dragao_2',50.6,.6,.9,dur=1.4)
bum(TF,1.6,.5); bum(TF+.1,1.2,.65); grave(TF,1.4,3.0,70,22); poe('som/vidro_2',TF+.2,.4,.7)
for i,t in enumerate((.3,.7,1.1)): cai(TF+t,.75,.75,(-.4,.4,0)[i])
# 9 · a galinha
A=54.8; laco('som/vento_2',A,7,.30,.8); poe('som2/servo_2',A+.3,.12,.4,filt=900)
for i in range(6): poe('som/impacto_1',A+.2+.45*i,.20,1.2,filt=700,pan=-.3)
for t,v in ((55.6,.85),(56.9,.9)): poe('som14/galinha_1',t,.55,v,pan=-.2)
for t in (58.32,58.88,59.44): poe('som/metal_3',t,.45,1.7,dur=.7,pan=-.1)
poe('som14/galinha_1',59.55,.5,1.0,dur=.5); poe('som2/clunk_2',60.1,.7,.8,dur=.9); poe('som2/servo_2',60.3,.4,.6,dur=.8); poe('som14/galo_1',60.4,.85,.85,dur=.85,fo=.1)
# trilha: baixo em ré + bumbo, cresce por ataque; pára no silêncio e no fim
t=np.arange(N)/SR; nota=lambda f:sum(np.sin(2*np.pi*f*k*t+k+.4*np.sin(2*np.pi*(.13+.05*k)*t))/k**1.25 for k in range(1,10)); env=lambda *p:np.interp(t,[q[0] for q in p],[q[1] for q in p],left=0,right=0)
B=np.zeros(N); bpm=132; b=60/bpm; seq=[36.71,36.71,43.65,36.71,36.71,49.0,43.65,41.2]
i0=10.2
for k in range(int((48.3-i0)/b*2)):
    a=i0+k*b/2; f=seq[(k//4)%8]; s=int(a*SR); n=int(b*.46*SR); q=np.arange(n)/SR; x=sum(np.sin(2*np.pi*f*h*q)/h**.9 for h in range(1,12))*np.exp(-q*7)*(.8 if k%4 else 1.1); e=min(N,s+n); B[s:e]+=x[:e-s]*.16
    if k%2==0: n=int(.22*SR); q=np.arange(n)/SR; x=np.sin(2*np.pi*(46*q+3.2*(1-np.exp(-q*32))))*np.exp(-q*14); e=min(N,s+n); B[s:e]+=x[:e-s]*.42
    if k%4==2: n=int(.16*SR); q=np.arange(n)/SR; x=rg.normal(0,1,n)*np.exp(-q*24); e=min(N,s+n); B[s:e]+=x[:e-s]*.13
B*=env((10.2,0),(10.6,.7),(14.8,.7),(15.2,1),(22.8,1),(23.0,.5),(24.1,1),(38,1),(38.3,.55),(39.5,.55),(39.7,.25),(42.6,.25),(43,.8),(46.2,.8),(48.0,.5),(48.35,0))
B+=.09*nota(36.71)*env((0,0),(2,.7),(9.8,.9),(10.4,.3),(48.2,.4),(48.4,0))+.05*nota(55.)*env((6,0),(7.5,1),(10,1),(10.4,0))+.06*nota(87.31)*env((26,0),(27,1),(30,1),(31,0))+.05*nota(110.)*env((44,0),(45,1),(48.2,1),(48.4,0))+.10*nota(36.71)*env((TX,0),(TX+.05,1.3),(TF+2,1),(55.5,0))+.06*nota(146.83)*env((TX,0),(TX+.1,1),(TF,1),(TF+1.5,0))
M+=lp(np.stack([B,np.roll(B,330)],1),2600)*.62
f=np.interp(t,[0,.3,61.15,61.22],[0,1,1,0])[:,None]; M=np.tanh(M*.85*f); w=wave.open(S+'ti/som2.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((M/np.abs(M).max()*.92*32767).astype('<i2').tobytes()); w.close()
for a in range(0,62,2): q=M[a*SR:(a+2)*SR]; print(a,round(20*np.log10(np.sqrt((q**2).mean())+1e-9),1),end=' | ')
