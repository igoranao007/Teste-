# confere_emenda.py <pasta> arq:ini:fim[@c] ...  → em cada emenda, procura troca de plano a menos de 0,4 s da ponta (resto de plano velho = piscada)
import sys, subprocess as sp, numpy as np
P = sys.argv[1]; W, H = 64, 36
def le(f, a, n):
    r = sp.run(['ffmpeg', '-v', 'error', '-ss', f'{max(0, a):.4f}', '-i', f'{P}/{f}', '-frames:v', str(n), '-vf', f'crop=iw:ih*.78:0:0,scale={W}:{H}:flags=area,format=rgb24', '-f', 'rawvideo', '-'], stdin=sp.DEVNULL, capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H, W, 3).astype(float)
def cortes(X):
    d = np.array([np.abs(X[i + 1] - X[i]).mean() for i in range(len(X) - 1)]); return [(i + 1, d[i]) for i in range(len(d)) if d[i] > 5 and d[i] > 3.0 * (np.median(d) + .6)]
ruim = 0
for a in sys.argv[2:]:
    f, i, o = a.rsplit(':', 2); i = float(i); o = float(o.split('@')[0])
    if i > .05:
        for k, v in cortes(le(f, i, 14)): print(f'{f} INÍCIO {i}: sobra {k} quadro(s) → começar em {i + k / 30:.3f}  (força {v:.0f})'); ruim += 1; break
    X = le(f, o - 13 / 30, 13)
    for k, v in cortes(X)[-1:]: print(f'{f} FIM {o}: sobram {len(X) - k} quadro(s) → acabar em {o - (len(X) - k) / 30:.3f}  (força {v:.0f})'); ruim += 1
print('piscadas:', ruim)
