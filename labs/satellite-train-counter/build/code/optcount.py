import numpy as np, json
from scipy import ndimage as ndi
exec(open("count.py").read().split("print(\"loop length")[0])
z=np.load("pasqua_stack.npz"); ks=sorted(k for k in z.files if k.startswith("S2_"))
# drop duplicate same-day tiles
seen=set(); ks=[k for k in ks if not (k[3:13] in seen or seen.add(k[3:13]))]
iy,ix=np.round(samp[:,1]).astype(int),np.round(samp[:,0]).astype(int)
yy,xx=np.mgrid[0:120,0:160]; field=((xx>40)&(xx<115)&(yy>22)&(yy<52))
rel=[]
for k in ks:
    b=z[k][:3,110:230,70:230].mean(0); b=ndi.minimum_filter(b,size=3)   # darkest within ±10 m
    rel.append(b[iy,ix]/np.median(b[field]))
rel=np.array(rel)
import datetime as dt
T=np.array([dt.date.fromisoformat(k[3:13]).toordinal() for k in ks])
out=[]
for i,k in enumerate(ks):
    nb=(abs(T-T[i])<=30)&(np.arange(len(ks))!=i)
    base=np.median(rel[nb],0) if nb.sum()>=3 else np.median(rel[np.argsort(abs(T-T[i]))[1:4]],0)
    drop=(base-rel[i])/base
    o=ndi.binary_closing((drop>0.25)&~excl,structure=np.ones(5)); lab,n=ndi.label(o)
    runs=[r[0].stop-r[0].start for r in ndi.find_objects(lab) if r[0].stop-r[0].start>=8]
    m=sum(runs)*10; out.append(dict(pass_utc=k[3:19],sensor="Sentinel-2 optical",occupied_m=m,est_cars=round(m/18.3),segments=len(runs)))
    print(k[3:13],m,round(m/18.3),len(runs))
json.dump(out,open("s2_counts.json","w"),indent=1)
