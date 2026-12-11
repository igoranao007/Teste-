from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, math
import sys
U=sys.argv[1] if len(sys.argv)>1 else './'  # pasta com os dois escudos originais
OUT='grenal_fusao.png'
RED=np.array([227,6,19]); BLUE=(13,128,191)
g=np.array(Image.open(U+'gremio.jpg').convert('RGB')).astype(float)
i=np.array(Image.open(U+'inter.jpg').convert('RGB')).astype(float)
GCX,GCY,GR=299,343,226
H0,W0,_=g.shape
yy,xx=np.mgrid[0:H0,0:W0]
# 2) apaga "GRÊMIO" (pinta a faixa preta por coluna, bordas suavizadas)
from scipy.ndimage import median_filter
dark=(g.sum(2)<230)&~((g[...,2]-g[...,0])>40)
xs_=np.arange(96,503); tops=[];bots=[]
for x in xs_:
    lo,hi=262,(436 if 240<x<360 else 455)
    col=np.where(dark[lo:hi,x])[0]
    tops.append(lo+col[0]); bots.append(lo+col[-1])
tops=median_filter(np.array(tops),15,mode='nearest'); bots=median_filter(np.array(bots),15,mode='nearest')
for x,t,bb in zip(xs_,tops,bots):
    ys_=np.arange(t+2,bb-1); ys_=ys_[np.hypot(x-GCX,ys_-GCY)<199]
    g[ys_,x]=(30,27,26)
# 3) apaga "FBPA"
g[436:476,245:355]=255
# 1) metade de baixo: azul vira vermelho colorado
r,gr,b=g[...,0],g[...,1],g[...,2]
blue=np.clip((b-r-20)/(150-20),0,1)
sel=(yy>GCY)
newc=(1-blue)[...,None]*g + blue[...,None]*RED[None,None,:]
g=np.where(sel[...,None],newc,g)
G=Image.fromarray(g.clip(0,255).astype(np.uint8))
# stars region separado
S=2.0
G2=G.resize((int(W0*S),int(H0*S)),Image.LANCZOS)
crest_r=GR*S
# monograma SI do Inter (branco dentro do disco vermelho)
ICX,ICY=375,355
iy,ix=np.mgrid[0:i.shape[0],0:i.shape[1]]
rr=np.hypot(ix-ICX,iy-ICY)
alpha=np.clip((i[...,1]-40)/180,0,1)*(rr<220)
ys,xs=np.where(alpha>0.5)
box=(xs.min()-3,ys.min()-3,xs.max()+4,ys.max()+4)
mono_a=Image.fromarray((alpha*255).astype(np.uint8)).crop(box)
# ---- canvas
W,H=1300,1500; CX,CY=650,800; RING=78
canvas=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(canvas)
Rout=crest_r+RING
d.ellipse((CX-Rout,CY-Rout,CX+Rout,CY+Rout),fill='white',outline=None)
# anel bicolor: azul em cima, vermelho em baixo
d.pieslice((CX-Rout,CY-Rout,CX+Rout,CY+Rout),180,360,fill=BLUE)
d.pieslice((CX-Rout,CY-Rout,CX+Rout,CY+Rout),0,180,fill=tuple(RED))
Rin=Rout-16
d.ellipse((CX-Rin,CY-Rin,CX+Rin,CY+Rin),fill='white')
# escudo do Grêmio editado (só o círculo)
cm=Image.new('L',G2.size,0); ImageDraw.Draw(cm).ellipse((GCX*S-crest_r-2,GCY*S-crest_r-2,GCX*S+crest_r+2,GCY*S+crest_r+2),fill=255)
canvas.paste(G2,(int(CX-GCX*S),int(CY-GCY*S)),cm.filter(ImageFilter.GaussianBlur(1)))
# texto curvo no anel
def arc_text(text,font,radius,center_deg,fill,bottom=False,spacing=1.0):
    widths=[font.getlength(c) for c in text]
    total=sum(widths)*spacing
    ang=total/radius
    a=math.radians(center_deg)+(ang/2 if bottom else -ang/2)
    for k,(c,w) in enumerate(zip(text,widths)):
        step=w*spacing/radius
        mid=a+(-step/2 if bottom else step/2)
        px=CX+radius*math.cos(mid); py=CY+radius*math.sin(mid)
        im=Image.new('RGBA',(200,200),(0,0,0,0))
        ImageDraw.Draw(im).text((100,100),c,font=font,fill=(fill[k] if isinstance(fill,list) else fill),anchor='mm')
        rot=-(math.degrees(mid)+90) if not bottom else -(math.degrees(mid)-90)
        im=im.rotate(rot,resample=Image.BICUBIC)
        canvas.paste(im,(int(px-100),int(py-100)),im)
        a+= -step if bottom else step
fr=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',50)
tr=crest_r+RING/2-2
segs=[('GRÊMIO',BLUE),('  ★  ',(30,27,26)),('INTERNACIONAL',tuple(RED))]
full=''.join(t for t,_ in segs); cols=[c for t,c in segs for _ in t]
arc_text(full,fr,tr,-90,cols,spacing=1.18)
arc_text('PORTO ALEGRE · RS',ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',44),tr,90,(30,27,26),bottom=True,spacing=1.2)
# estrelas do Grêmio, acima do anel
st=G.crop((130,25,470,126)).resize((int(340*S*0.9),int(101*S*0.9)),Image.LANCZOS)
sa=np.array(st.convert('L')); m=np.clip((250-sa.astype(float))*4,0,255)
sy=int((110-25)*S*0.9); sx0=int((230-130)*S*0.9); sx1=int((370-130)*S*0.9)
m[sy:,sx0:sx1]=0
sm=Image.fromarray(m.astype(np.uint8))
canvas.paste(st,(int(CX-st.width/2),int(CY-Rout-st.height-15)),sm)
# faixa central: GRE  [SI]  NAL
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',112)
d=ImageDraw.Draw(canvas)
mh=250; mw=int(mono_a.width*mh/mono_a.height)
gap=26; wl=f.getlength('GRE'); wr=f.getlength('NAL')
d.text((CX-mw/2-gap-wl/2,CY+6),'GRE',font=f,fill='white',anchor='mm')
d.text((CX+mw/2+gap+wr/2,CY+6),'NAL',font=f,fill='white',anchor='mm')
ma=mono_a.resize((mw,mh),Image.LANCZOS)
ox,oy=int(CX-mw/2),int(CY-mh/2+6)
canvas.paste((255,255,255),(ox,oy),ma.filter(ImageFilter.MaxFilter(13)))
canvas.paste((30,27,26),(ox,oy),ma.filter(ImageFilter.MaxFilter(5)))
canvas.paste(tuple(RED),(ox,oy),ma)
# datas
fd=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',66)
d.text((CX,CY+(456-GCY)*S),'1909',font=fd,fill=(30,27,26),anchor='mm')
canvas.save(OUT); print(mw,mh)
