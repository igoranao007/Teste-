import numpy as np, subprocess, sys
S='/tmp/claude-0/s/504344572810/scratchpad/'; SR=44100; D=27.0; N=int(D*SR); M=np.zeros((N,2)); C={}
def car(f,v=1.0):
    k=(f,v)
    if k not in C:
        b=subprocess.run(['ffmpeg','-v','error','-i',S+f+'.mp3','-af',f'asetrate={int(44100*v)},aresample=44100' if 0 else f'aresample=44100,asetrate={int(44100*v)},aresample=44100','-ac','2','-f','f32le','-'],stdin=subprocess.DEVNULL,capture_output=True).stdout; a=np.frombuffer(b,'<f4').reshape(-1,2).astype(float); e=np.abs(a).max(1); i=np.argmax(e>.04*e.max()); a=a[max(0,i-200):]; C[k]=a/(np.abs(a).max()+1e-9)
    return C[k]
def lp(a,f):
    X=np.fft.rfft(a,axis=0); q=np.fft.rfftfreq(len(a),1/SR); return np.fft.irfft(X*(1/(1+(q/f)**4))[:,None],len(a),axis=0)
def poe(f,t,g,v=1,dur=None,fi=.005,fo=.3,filt=None,ini=0,pan=0):
    a=car(f,v)[int(ini*SR):]; a=a[:int(dur*SR)].copy() if dur else a.copy()
    if filt: a=lp(a,filt)
    n=len(a); i=int(min(fi,n/SR/2)*SR); o=int(min(fo,n/SR/2)*SR); a[:i]*=np.linspace(0,1,i)[:,None]; a[n-o:]*=np.linspace(1,0,o)[:,None]; s=int(t*SR); e=min(N,s+n); a=a[:e-s]*g*np.array([1-max(0,pan),1+min(0,pan)]); M[s:e]+=a
def laco(f,t,d,g,v=1,**k):
    L=len(car(f,v))/SR-.6; u=t
    while u<t+d: poe(f,u,g,v,dur=min(L+.6,t+d-u+.01),fi=.6,fo=.6,**k); u+=L
laco('som/vento_2',0,27,.42)
for t,g in zip([1.7,2.15,2.5,2.78,3.0,3.18],[.8,.75,.75,.75,.75,.85]): poe('som2/clunk_2',t-.02,g*.8,.72,dur=1.4); poe('som/impacto_1',t,.30,.6,filt=500)
laco('som2/vibra_2',1.75,5.4,.13); poe('som/impacto_2',3.88,.75,.75); poe('som4/monta_1',3.9,.32,.6,dur=4); laco('som4/monta_1',7,20,.16,.55,filt=900)
poe('som7/apito_2',4.35,.60,.62,dur=3.2,fo=1); poe('som9c/chave_1',4.6,.35,.55,dur=2.4,fo=.8); poe('som2/servo_2',5.0,.22,.55)
P=[(7.93,.85),(9.35,.9),(10.92,.95),(12.34,1),(13.91,1.05),(15.35,1.25),(16.77,1.15)]
for i,(t,g) in enumerate(P): poe('som/metal_3',t,.60*g,.62,pan=.25*(-1)**i); poe('som/expl_l_2',t+.10,.75*g,.8,dur=2.2,fo=1.5,filt=260); poe('som/impacto_1',t+.12,.45*g,.5,filt=700); poe('som2/servo_2',t-.75,.10,.6)
poe('som4/tanque_1',15.47,.75,.9,dur=1.8,fo=.8); poe('som3/lataria_2',15.5,.55,.8,dur=1.6)
poe('som2/servo_2',17.35,.18,.5); T=18.12
poe('som5/leao_2',T,.85,.62,dur=3.2,fo=1.0); poe('som5/leao_1',T+.05,.60,.60,dur=3.0,fo=1.0); poe('som5/dino_1',T+.1,.40,.55,dur=3.0,fo=1); poe('som6/porto_1',T,.55,.72,dur=3.4,fi=.05,fo=1.0); poe('som/impacto_2',T,.55,.6)
poe('som7/apito_2',21.6,.35,.55,dur=3,fo=1.2); poe('som/impacto_2',21.5,.5,.7); laco('som/faisca_3',23.0,3.9,.22,.9)
# trilha original: baixo grave em ré, sobe quando ele acorda, pancada a cada passo largo
t=np.arange(N)/SR; nota=lambda f:sum(np.sin(2*np.pi*f*k*t+k+.4*np.sin(2*np.pi*(.13+.05*k)*t))/k**1.35 for k in range(1,9)); env=lambda a,b,c,d:np.interp(t,[a,b,c,d],[0,1,1,0])
m=.10*nota(36.71)*env(0,3,26,27)+.09*nota(55.0)*env(3.9,5.5,26,27)+.055*nota(73.42)*env(4.4,6.5,26,27)+.05*nota(87.31)*(env(7,9,13.8,14.4)+env(21.5,22.2,26,27))+.05*nota(77.78)*env(14,14.6,17.6,18.2)+.05*nota(110.0)*(env(10.9,12,13.8,14.4)+env(21.5,22.5,26,27))+.035*nota(146.83)*env(21.5,23,26,27); M+=lp(np.stack([m,np.roll(m,441)],1),900)*.75
f=np.interp(t,[0,.4,26.1,27],[0,1,1,0])[:,None]; M=np.tanh(M*.9*f); import wave
w=wave.open(S+'ti/som.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((M/np.abs(M).max()*.92*32767).astype('<i2').tobytes()); w.close()
for a in range(0,27,3): q=M[a*SR:(a+3)*SR]; print(a,round(20*np.log10(np.sqrt((q**2).mean())+1e-9),1),end=' | ')
