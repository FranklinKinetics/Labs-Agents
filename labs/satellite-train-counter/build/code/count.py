import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
y0,x0=110,70
P=np.array([(190,57),(575,57),(615,80),(632,130),(632,250),(610,290),(575,302),(190,350),(150,330),(135,290),(135,120),(150,80),(190,57)],float)/5
# sample centreline every 1 px (10 m)
samp=[];
for a,b in zip(P[:-1],P[1:]):
    n=int(np.ceil(np.hypot(*(b-a)))); samp+= [a+(b-a)*t for t in np.arange(n)/n]
samp=np.array(samp); L=len(samp)*10
excl=(samp[:,1]<16)&(samp[:,0]>50)&(samp[:,0]<84)    # elevator / loading shed: buildings swamp radar
print("loop length m",L,"excluded m",excl.sum()*10)
db=np.load("s1db.npy")[:,y0:y0+120,x0:x0+160]; ks=open("s1keys.txt").read().split()
mx=ndi.maximum_filter(db,size=(1,3,3))
iy,ix=np.round(samp[:,1]).astype(int),np.round(samp[:,0]).astype(int)
prof=mx[:,iy,ix]                      # dates x samples
base=np.percentile(prof,25,0)         # empty-track baseline per spot
occ=(prof-base>4.0)&~excl
# smooth: a car string is continuous; close gaps <=3 samples, drop runs <5 samples (50 m)
rows=[]
for i,k in enumerate(ks):
    o=ndi.binary_closing(occ[i],structure=np.ones(4)); lab,n=ndi.label(o)
    runs=[r for r in ndi.find_objects(lab) if (r[0].stop-r[0].start)>=5]
    m=sum((r[0].stop-r[0].start) for r in runs)*10
    rows.append((k[3:13],m,round(m/18.3),len(runs)))
for r in rows: print(*r)
np.save("prof.npy",prof-base); np.save("excl.npy",excl)
# overlay check image
img=Image.open("optmed.png").convert("RGB"); d=ImageDraw.Draw(img)
for (x,y),e in zip(samp,excl): d.point((x*5,y*5),fill=(255,0,0) if not e else (255,255,0))
img.save("centreline.png")
