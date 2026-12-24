# ok.py <id>:<tomada> → ep2v/ok/<id>.wav. Corta silêncio sem comer fim de fala baixinho (-56 dB) e levanta de leve a parte que some
import sys; sys.path.insert(0,'/tmp/claude-0/s/504344572810/scratchpad/ep2v')
import numpy as np, soundfile as sf
from scipy.ndimage import uniform_filter1d, maximum_filter1d
from lim import lev,fim
S='/tmp/claude-0/s/504344572810/scratchpad/ep2v/'
# sobra que é só respiro/ruído (conferido palavra por palavra): segundo em que a fala acaba na tomada
FIM={'c06_08':1.25,'c11_02':10.45,'c12_04':1.85,'c10_28':.72,'c12_10':4.1}
INI={'c10_04':1.12,'c10_06':.28}
def faz(a):
    i,k=a.split(':'); p=S+f'tom/{i}-{k}.wav'; x,sr=sf.read(p); x=x if x.ndim==1 else x.mean(1); e=lev(p); s0,_=fim(e,-42); s1,b=fim(e,-56); b=min(b+.12,FIM.get(i,99))
    # começo: só recua do corte antigo se for por pouco (consoante fraca); recuo longo é respiro
    a0=max(0,s0-.04 if s0-s1>.35 else s1-.04); a0=INI.get(i,a0); y=x[int(a0*sr):int(b*sr)].copy()
    n=int(sr*.05); env=20*np.log10(np.sqrt(uniform_filter1d(y*y,n))+1e-6); alvo=np.percentile(env,90)-11; g=np.clip(alvo-env,0,9)*np.clip((env+58)/8,0,1); g=uniform_filter1d(g,int(sr*.08)); y*=10**(g/20)
    f=int(sr*.012); y[:f]*=np.linspace(0,1,f); f=int(sr*.05); y[-f:]*=np.linspace(1,0,f); sf.write(S+f'ok/{i}.wav',y,sr); return round(s0-s1,2)
if __name__=='__main__':
    for a in sys.argv[1:]: print(a,faz(a))
