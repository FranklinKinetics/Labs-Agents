import numpy as np, json
from scipy import ndimage as ndi
exec(open("count.py").read().split("print(\"loop length")[0])
ks=open("s1keys.txt").read().split()
db=np.load("s1db.npy")[:,110:230,70:230]
mx=ndi.maximum_filter(db,size=(1,5,5))
iy,ix=np.round(samp[:,1]).astype(int),np.round(samp[:,0]).astype(int)
yy,xx=np.mgrid[0:120,0:160]
field=((xx>40)&(xx<115)&(yy>22)&(yy<52))      # inside the loop, open field
bg=np.median(db[:,field],1)[:,None]
c=mx[:,iy,ix]-bg
orb=np.array([k[-5:] for k in ks]); out=[]
for TH in [3.0]:
  for i,k in enumerate(ks):
    base=np.percentile(c[orb==orb[i]],25,0)
    d=c[i]-base; o=ndi.binary_closing((d>TH)&~excl,structure=np.ones(5)); lab,n=ndi.label(o)
    runs=[(r[0].start,r[0].stop) for r in ndi.find_objects(lab) if r[0].stop-r[0].start>=8]
    m=sum(b-a for a,b in runs)*10
    out.append(dict(pass_utc=k[3:19],sensor="Sentinel-1 radar",occupied_m=m,est_cars=round(m/18.3),segments=len(runs),margin_db=round(float(np.median(d[~excl])),1)))
for r in out: print(r["pass_utc"],r["occupied_m"],r["est_cars"],r["segments"],r["margin_db"])
json.dump(out,open("s1_counts.json","w"),indent=1)
