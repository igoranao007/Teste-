# Logo "TOCA DO ANÃO: The Day of the Legendary Battle" em tela de jogo de luta 16 bits (480x270 ampliado 4x).
# uso: python3 tools/logo_batalha.py material/producao/props/logo_batalha/fundo.png lib/fonts entrega/divulgacao/legendary_battle
# fundo = quadro de videos/346-logo-batalha (o terraço da cidade destruída do EP2, sem personagem). Fontes: Bungee e Press Start 2P (OFL).
import sys, os, numpy as np
from scipy import ndimage as N
from PIL import Image, ImageDraw, ImageFont
FUNDO, FT, SAI = sys.argv[1:4]; W, H = 480, 270; PSP = os.path.join(FT, 'PressStart2P-Regular.ttf')
BAY = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - .47
bay = np.tile(BAY, (H // 4 + 1, W // 4 + 1))[:H, :W]

cor = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float)
def desloca(m, dx, dy): o = np.zeros_like(m); y0, y1, x0, x1 = max(0, dy), min(H, H + dy), max(0, dx), min(W, W + dx); o[y0:y1, x0:x1] = m[y0 - dy:y1 - dy, x0 - dx:x1 - dx]; return o
def engorda(m, r): o = m.copy(); [np.logical_or(o, desloca(m, x, y), out=o) for x in range(-r, r + 1) for y in range(-r, r + 1) if x * x + y * y <= r * r + 1]; return o
class Tela:
    def __init__(s, base=None): s.c = np.zeros((H, W, 3)) if base is None else base.astype(float); s.a = np.zeros((H, W), bool) if base is None else np.ones((H, W), bool)
    def pinta(s, m, c): c = cor(c) if isinstance(c, str) else c; s.c[m] = c[m] if c.ndim == 3 else c; s.a |= m
    def salva(s, n, k=4): Image.fromarray(np.dstack([s.c.clip(0, 255), s.a * 255]).astype(np.uint8), 'RGBA').resize((W * k, H * k), 0).save(n)
def degrade(cores, y0, y1, passos=14):            # faixas + pontilhado, como na paleta de 16 bits
    P = np.array([cor(c) for c in cores]); u = np.clip((np.arange(H)[:, None] - y0) / (y1 - y0), 0, .999) * np.ones((1, W)); u = np.clip((np.floor(u * passos + bay + .5)) / passos, 0, 1) * (len(P) - 1); i = np.minimum(u.astype(int), len(P) - 2); f = (u - i)[..., None]; return P[i] * (1 - f) + P[i + 1] * f
def pixel(t, txt, x, y, c, sombra='#1a0408', k=1, al='e', grad=None, cont=True):   # letra 8x8
    F = ImageFont.truetype(PSP, 8); im = Image.new('1', (len(txt) * 8 + 2, 14)); ImageDraw.Draw(im).text((0, 4), txt, font=F, fill=1); A = np.asarray(im).repeat(k, 0).repeat(k, 1); w = (len(txt) * 8 - 1) * k; x = x - w if al == 'd' else x - w // 2 if al == 'c' else x; m = np.zeros((H, W), bool); h_, w_ = A.shape; y -= 4 * k; m[y:y + h_, x:x + w_] = A[:H - y, :W - x]
    if cont: t.pinta(engorda(m, 1) | desloca(engorda(m, 1), 1, 1), sombra)
    t.pinta(m, c if grad is None else degrade(grad, y + 4 * k, y + 12 * k, 8)); return m

# ── fundo: clareia e esquenta o céu, fecha numa paleta pequena com pontilhado
b = np.asarray(Image.open(FUNDO).convert('RGB')).astype(float) / 255; yy, xx = np.mgrid[0:H, 0:W]; lum = b.max(2, keepdims=True)
b = np.clip(b * 1.75, 0, 1) ** 1.12; ceu = np.clip(1 - (yy / 205), 0, 1)[..., None]; red = ((b[..., 0] - b[..., 2]) > .10)[..., None]; b = b * (1 + .45 * red) * np.array([1.05, .96, .92]); brilho = np.exp(-(((xx - 240) / 190) ** 2 + ((yy - 128) / 62) ** 2))[..., None]; b = b + brilho * np.array([.20, .06, .02]) * (lum < .5); n = 13; b = np.clip(np.floor(np.clip(b, 0, 1) * n + .5 + bay[..., None] * .9) / n, 0, 1); T = Tela(b * 255)

# ── letra talhada
Q=6
def fita(txt,fonte,cx,cy,larg,alt,sobe=0,incl=0,arco=0,abre=0,esp=0,til=True):
    # devolve (máscara, relevo): texto com subida (sobe), itálico (incl), barriga (arco) e pontas maiores (abre)
    F=ImageFont.truetype(fonte,300); L=sum(F.getlength(c)+esp for c in txt); im=Image.new('L',(int(L)+300,800)); d=ImageDraw.Draw(im); x=150
    for c in txt: d.text((x,250),c,font=F,fill=255); x+=F.getlength(c)+esp
    b=d.textbbox((0,250),'N',font=F); A=np.asarray(im)/255; xs_=np.where(A.any(0))[0]; a0,a1=xs_[0],xs_[-1]
    ys,xs=np.mgrid[0:H*Q,0:W*Q]; ys=(ys+.5)/Q; xs=(xs+.5)/Q; u=(xs-cx)/larg*2; yc=cy-sobe*u/2+arco*(u*u-.5); k=alt*(1+abre*u*u); v=(ys-yc)/k; xo=xs+incl*(ys-yc); u=(xo-cx)/larg*2
    px=(u+1)/2*(a1-a0)+a0; py=b[1]+(v+.5)*(b[3]-b[1]); M=N.map_coordinates(A,[py,px],order=1,mode='constant')>.5
    D=N.distance_transform_edt(M); D=np.minimum(D,Q*5.5); D=N.gaussian_filter(D,1.6); gy,gx=np.gradient(D); m=M.reshape(H,Q,W,Q).mean((1,3))>.5; r=lambda z:z.reshape(H,Q,W,Q).mean((1,3))
    return m,r(gx),r(gy),yc.reshape(H,Q,W,Q).mean((1,3)),k.reshape(H,Q,W,Q).mean((1,3))
def metal(t,f,pal):   # letra talhada: cada face pega uma faixa da paleta conforme olha pra luz
    m,gx,gy,yc,k=f; P=np.array([cor(c) for c in pal]); v=(yy-yc)/k+.5; val=.47-.36*(gx*.5+gy*.88)
    val=np.clip(val+ .30*(v-.5),0,.999); n=len(P); q=np.clip(np.floor(val*(n-1)+.5+bay*.9),0,n-1).astype(int); t.pinta(m,P[q])
def contorno(t,ms,voltas,queda,dx=0):  # voltas=[(raio,cor)...] de fora pra dentro; queda=(px,cor)
    U=np.logical_or.reduce(ms); R=voltas[0][0]
    g=engorda(U,R)
    for k in range(queda[0],0,-1): t.pinta(desloca(g,round(dx*k),k),queda[1])
    for r,c in voltas: t.pinta(engorda(U,r),c)
FOGO=['#fffef0','#fff6a0','#ffe040','#ffb41c','#ff7a10','#e83c0c','#a81408','#5c0808']; ACO=['#ffffff','#e6f0f4','#b8ccd6','#8aa2b4','#5f7488','#40506a','#2a3048','#181828']
def sub(t,f,pal,r=2,q=3):
    contorno(t,[f[0]],[(r,'#0a0408')],(q,'#0a0408')); m,gx,gy,yc,k=f;
    v=np.clip((yy-yc)/k+.5,0,.999); P=np.array([cor(c) for c in pal]); t.pinta(m,P[np.clip(np.floor(v*(len(P)-1)+.5+bay*.9),0,len(P)-1).astype(int)]); t.pinta(m&~desloca(m,0,1),P[0])

def brilho4(t,x,y,r):
    d=np.minimum(abs(xx-x)*4+abs(yy-y),abs(xx-x)+abs(yy-y)*4); t.pinta(d<r*2.3,'#ffe98a'); t.pinta(d<r*1.4,'#ffffff')
def logo_fogo(t):    # pincel subindo na diagonal
    a=fita('TOCA',K,194,93,204,52,sobe=18,incl=.05); d=fita('DO',K,331,80,48,26,sobe=5); b=fita('ANÃO',K,264,148,232,54,sobe=20,incl=.05)
    contorno(t,[a[0],d[0],b[0]],[(6,'#0a0408'),(4,'#35e04a'),(2,'#0a0408')],(5,'#0a0408'),-.4); metal(t,a,FOGO); metal(t,d,ACO); metal(t,b,FOGO)
    sub(t,fita('LEGENDARY BATTLE',K,262,203,296,23,sobe=25,incl=.06),['#ffffff','#e4ffe0','#8cf488','#30c050','#0c6c3c']); sub(t,fita('THE DAY OF THE',K,90,193,92,11,sobe=8),['#ffffff','#ffffff','#ffe9b0'],1,2); brilho4(t,287,66,5); brilho4(t,160,168,4)
def logo_aco(t):     # aço de anão, letra medieval
    a=fita('TOCA',NR,220,88,212,48,arco=-4,abre=.22); b=fita('ANAO',NR,240,154,272,50,arco=4,abre=.18); d=fita('DO',NR,357,94,42,27); cx=289; w=17
    til=(abs(xx-cx)<w)&(abs(yy-118.5-2.4*np.sin((xx-cx)/w*3))<3.6-1.4*(abs(xx-cx)/w)**3)
    contorno(t,[a[0],d[0],b[0],til],[(6,'#0a0408'),(4,'#ffb41c'),(2,'#0a0408')],(5,'#0a0408')); metal(t,a,ACO); metal(t,d,FOGO); metal(t,b,ACO); t.pinta(til,degrade(ACO[:6],113,125,8)); t.pinta(til&~desloca(til,0,1),'#ffffff')
    sub(t,fita('LEGENDARY BATTLE',NR,240,209,286,21),['#fffbe0','#ffe040','#ffb41c','#ff7a10','#d83008']); pixel(t,'THE DAY OF THE',240,188,'#ffffff',al='c'); brilho4(t,128,72,5); brilho4(t,368,137,5)

def placar(T):
    pixel(T, 'EM BREVE 2027', 240, 239, '#fff', k=2, al='c', grad=['#ffffff', '#ffe27a', '#ffae2a'])
    
    # ── placar: barras de vida
    def caixa(x0, y0, x1, y1): return (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
    def barra(lado, vida, dano, cheio):               # encostada no meio, ponta de fora cortada na diagonal
        x = xx if lado < 0 else W - 1 - xx; inc = (yy - 17) ; dentro = lambda m: (x >= 24 + inc + m) & (x < 224 - m) & (yy >= 17 + m) & (yy < 33 - m); T.pinta(dentro(-2) | desloca(dentro(-2), 0, 2), '#12050a'); T.pinta(dentro(0), '#f4f0e0'); T.pinta(dentro(1), '#a8a090'); T.pinta(dentro(2), '#3a0a10')
        u = (x - 26) / 196; q = 1 - u; T.pinta(dentro(2) & (q < dano), '#e8f0ff'); T.pinta(dentro(2) & (q < dano) & (q >= vida), degrade(['#ffd0a0', '#e85a20', '#a02010'], 18, 32, 6)); T.pinta(dentro(2) & (q < vida), degrade(cheio, 18, 32, 8))
    barra(-1, .80, .93, ['#f0ffb0', '#8cf03c', '#2fb838', '#0e6a34']); barra(1, .74, .88, ['#ffd8b0', '#ff6a3a', '#dc2018', '#7a0c14'])
    d = abs(xx - 239.5) + abs(yy - 26)                                            # VS no losango
    for r, c in ((25, '#12050a'), (23.5, '#f4f0e0'), (22, '#12050a'), (21, '#a01414')): T.pinta(d <= r, c)
    T.pinta((d <= 21), degrade(['#ffcf3a', '#ff7a1c', '#b01a14'], 8, 46, 9)); pixel(T, 'VS', 240, 19, '#ffffff', k=2, al='c')
    pixel(T, 'IGOR', 30, 39, '', k=2, grad=['#ffffff', '#d8ff8a', '#5fd83a']); pixel(T, 'PHANTOM', 450, 39, '', k=2, al='d', grad=['#ffffff', '#ffc08a', '#ff4a2a'])
    pixel(T, '1P 006161', 26, 5, '#ffe27a'); pixel(T, '002027 2P', 454, 5, '#ffe27a', al='d')

K, NR = os.path.join(FT, 'Knewave-Regular.ttf'), os.path.join(FT, 'NewRocker-Regular.ttf'); BASE = T.c.copy()
for nome, logo in (('fogo', logo_fogo), ('aco', logo_aco)):
    L = Tela(); logo(L); L.salva(os.path.join(SAI, f'logo_{nome}_transparente.png'))
    T = Tela(BASE); T.c *= (1 - .42 * np.exp(-(((xx - 240) / 200) ** 4 + ((yy - 140) / 66) ** 4)))[..., None]; logo(T); placar(T); T.salva(os.path.join(SAI, f'tela_{nome}.png'))
