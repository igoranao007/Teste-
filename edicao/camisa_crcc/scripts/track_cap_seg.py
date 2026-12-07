import cv2,numpy as np,json,sys,math
S=sys.argv[1]; res=[]
for i in range(1,835):
    f=cv2.imread(f'{S}/frames/f{i:04d}.png'); seg=cv2.imread(f'{S}/seg/s{i:04d}.png').astype(np.float32)/255
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV).astype(np.float32)
    acc=seg[...,0]; face=seg[...,1]
    fy,fx=np.where(face>0.5)
    capm=(acc>0.4).astype(np.uint8)
    if len(fy)>50: capm[int(np.percentile(fy,2)+15):]=0
    capm=cv2.dilate(capm,np.ones((7,7),np.uint8))
    br=((hsv[...,2]>85)&(hsv[...,1]<100)&(capm>0)).astype(np.uint8)
    if len(fy)>50: br[int(np.percentile(fy,2)):]=0
    n,l,st,c=cv2.connectedComponentsWithStats(br)
    if n<=1: res.append([0,0,0,1,0,1]); continue
    # merge components close to largest (star + ring may split)
    k=1+np.argmax(st[1:,4]); cx,cy=c[k]
    keep=np.zeros_like(br)
    for j in range(1,n):
        if st[j,4]>=3 and math.hypot(c[j][0]-cx,c[j][1]-cy)<35: keep[l==j]=1
    ys,xs=np.where(keep>0); pts=np.stack([xs,ys],1).astype(np.float32)
    area=len(xs)
    if area<12: res.append([0,0,0,1,0,1]); continue
    mean=pts.mean(0); cov=np.cov((pts-mean).T); ev,evec=np.linalg.eigh(cov)
    major=evec[:,1]; th=math.degrees(math.atan2(major[1],major[0]))
    if th>90: th-=180
    if th<-90: th+=180
    th=float(np.clip(th,-40,40))
    R=np.array([[math.cos(math.radians(th)),math.sin(math.radians(th))],[-math.sin(math.radians(th)),math.cos(math.radians(th))]])
    q=(pts-mean)@R.T
    w=np.percentile(q[:,0],98)-np.percentile(q[:,0],2)+2; h=np.percentile(q[:,1],98)-np.percentile(q[:,1],2)+2
    # bbox center (more stable than centroid for a ring+star)
    ccx=mean[0]+((np.percentile(q[:,0],98)+np.percentile(q[:,0],2))/2)*math.cos(math.radians(th))-((np.percentile(q[:,1],98)+np.percentile(q[:,1],2))/2)*math.sin(math.radians(th))
    ccy=mean[1]+((np.percentile(q[:,0],98)+np.percentile(q[:,0],2))/2)*math.sin(math.radians(th))+((np.percentile(q[:,1],98)+np.percentile(q[:,1],2))/2)*math.cos(math.radians(th))
    sc=w/55.0; sy=float(np.clip((h/w)/(40/55),0.3,1.05))
    res.append([1.0 if w>18 else 0.0,float(ccx),float(ccy),float(sc),-th,sy])
json.dump(res,open(f'{S}/work/cap.json','w'))
a=np.array(res); print('bad',(np.where(a[:,0]<0.5)[0]+1).tolist()); print('sc',a[a[:,0]>0,3].min(),a[a[:,0]>0,3].max(),'sy',a[:,5].min())
dx=np.hypot(np.diff(a[:,1]),np.diff(a[:,2])); print('jumps',[(int(k+2),round(float(dx[k]),1)) for k in np.where(dx>6)[0]])
