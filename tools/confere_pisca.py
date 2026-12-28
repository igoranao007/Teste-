# CONFERE PISCA: acha quadro que pisca (1 ou 2 quadros diferentes dos vizinhos) e plano curto demais no vídeo montado. uso: python3 tools/confere_pisca.py <video> [ini] [dur] [minimo s]
import sys,subprocess as sp,numpy as np
f=sys.argv[1]; a=float(sys.argv[2]) if len(sys.argv)>2 else 0; d=sys.argv[3] if len(sys.argv)>3 else '99999'; mi=float(sys.argv[4]) if len(sys.argv)>4 else .7
W,H=96,54; p=sp.Popen(['ffmpeg','-v','error','-ss',str(a),'-t',d,'-i',f,'-vf',f'scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-'],stdin=sp.DEVNULL,stdout=sp.PIPE); X=np.frombuffer(p.stdout.read(),np.uint8).reshape(-1,H,W).astype(np.float32)
h=lambda n:f'{int((a+n/30)//60)}:{(a+n/30)%60:05.2f}'
D=lambda k:np.array([np.abs(X[i+k]-X[i]).mean() for i in range(len(X)-k)]); d1,d2,d3=D(1),D(2),D(3)
B=[h(i+1) for i in range(len(d2)) if d1[i]>5 and d1[i+1]>5 and d2[i]<.35*min(d1[i],d1[i+1])]+[h(i+1)+'(2q)' for i in range(len(d3)) if d1[i]>5 and d1[i+2]>5 and d3[i]<.35*min(d1[i],d1[i+2])]
def cor(i): u,v=X[i]-X[i].mean(),X[i+1]-X[i+1].mean(); return (u*v).sum()/max(1,np.sqrt((u*u).sum()*(v*v).sum()))
C=[i+1 for i in range(len(d1)) if d1[i]>4 and cor(i)<.75]; C=[c for n,c in enumerate(C) if n==0 or c-C[n-1]>2]
print('PISCA:',B or 'nada'); print('PLANO CURTO:',[f'{h(x)} {(y-x)/30:.2f}s' for x,y in zip(C,C[1:]) if (y-x)/30<mi] or 'nada'); print('cortes',len(C),'média',round(len(X)/30/max(1,len(C)),1))
