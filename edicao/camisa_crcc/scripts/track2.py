import cv2,numpy as np,json,sys
S=sys.argv[1]
f100=cv2.imread(f'{S}/frames/f0100.png',0); f301=cv2.imread(f'{S}/frames/f0301.png',0)
shield=f100[258:330,195:259]; shield_top=shield[:44]   # top ~60%
reebok=f100[276:304,63:124]
cap=f301[18:62,126:185]
def rot(t,a):
    h,w=t.shape; M=cv2.getRotationMatrix2D((w/2,h/2),a,1)
    return cv2.warpAffine(t,M,(w,h),borderMode=cv2.BORDER_REPLICATE)
def search(img,t,scales,angles,y0,y1,anchor):
    # anchor: (ax,ay) fraction of template giving the 'center' point
    best=(-1,)
    sub=img[y0:y1]
    for sc in scales:
        for a in angles:
            tt=cv2.resize(rot(t,a) if a else t,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)
            if tt.shape[0]>=sub.shape[0] or tt.shape[1]>=sub.shape[1]: continue
            m=cv2.matchTemplate(sub,tt,cv2.TM_CCOEFF_NORMED)
            _,v,_,p=cv2.minMaxLoc(m)
            if v>best[0]: best=(v,p[0]+tt.shape[1]*anchor[0],y0+p[1]+tt.shape[0]*anchor[1],sc,a)
    return best
out={'shield':[],'reebok':[],'cap':[]}
SC=np.arange(0.7,1.45,0.05)
for i in range(1,835):
    g=cv2.imread(f'{S}/frames/f{i:04d}.png',0)
    gp=cv2.copyMakeBorder(g,0,40,0,0,cv2.BORDER_CONSTANT,value=40)
    # shield: match top part, center = shield center (shield height 72 -> center at 36/44 of top)
    out['shield'].append(search(gp,shield_top,SC,[0],170,400,(0.5,36/44)))
    out['reebok'].append(search(gp,reebok,SC,[-8,0,8],200,400,(0.5,0.5)))
    out['cap'].append(search(g,cap,np.arange(0.6,1.35,0.05),list(range(-30,31,6)),0,170,(0.5,0.5)))
json.dump({k:[list(map(float,x)) for x in v] for k,v in out.items()},open(f'{S}/work/track2.json','w'))
for k,v in out.items():
    a=np.array(v); print(k,'score<0.6:',np.sum(a[:,0]<0.6),'<0.5:',np.sum(a[:,0]<0.5),'scale',a[:,3].min(),a[:,3].max())
