from PIL import Image; import numpy as np, json
from scipy import ndimage as nd
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
g=np.array(Image.open('/root/.claude/uploads/1a0ba66d-d072-4611-ab10-7822416711ec/613b9d1d-image.jpg').convert('RGB')).astype(int)
CX,CY,R=299,343,226
blue=(g[...,2]-g[...,0])>60
dark=(g.sum(2)<250)&~blue
lab,n=nd.label(dark); sizes=nd.sum(dark,lab,range(1,n+1))
band=nd.binary_fill_holes(lab==(np.argmax(sizes)+1))
# sample on normalized grid, 4-fold symmetric
N=1200; u=np.linspace(-1.05,1.05,N); U,V=np.meshgrid(u,u)
def samp(mask):
    f=nd.gaussian_filter(mask.astype(float),1.0)
    X=CX+U*R; Y=CY+V*R
    return nd.map_coordinates(f,[Y,X],order=1)
def sym(a): return (a+a[:,::-1]+a[::-1,:]+a[::-1,::-1])/4
B=sym(samp(band)); L=sym(samp(blue))
out={}
for name,a in [('band',B),('lens',L)]:
    cs=plt.contour(U,V,a,levels=[0.5])
    paths=[]
    for p in cs.allsegs[0]:
        if len(p)<30: continue
        paths.append([[round(float(x),4),round(float(y),4)] for x,y in p[::2]])
    out[name]=paths; print(name,len(paths),[len(p) for p in paths])
    plt.clf()
json.dump(out,open('shapes.json','w'))
