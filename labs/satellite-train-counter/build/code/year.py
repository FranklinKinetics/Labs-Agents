import numpy as np, json
from scipy import ndimage as ndi
exec(open("count.py").read().split("print(\"loop length")[0])
z1=np.load("pasqua_stack.npz"); z0=np.load("pasqua_stack_early.npz")
S={k:z0[k] for k in z0.files if k.startswith("S1_")}; S.update({k:z1[k] for k in z1.files if k.startswith("S1_")})
ks=sorted(S); db=np.stack([10*np.log10(np.maximum(S[k][0,110:230,70:230],1e-4)) for k in ks])
iy,ix=np.round(samp[:,1]).astype(int),np.round(samp[:,0]).astype(int)
yy,xx=np.mgrid[0:120,0:160]; field=((xx>40)&(xx<115)&(yy>22)&(yy<52))
pA=ndi.maximum_filter(db,size=(1,3,3))[:,iy,ix]
pB=ndi.maximum_filter(db,size=(1,5,5))[:,iy,ix]-np.median(db[:,field],1)[:,None]
orb=np.array([k[-5:] for k in ks])
def runs(d,th,clo,mn):
    o=ndi.binary_closing((d>th)&~excl,structure=np.ones(clo)); lab,n=ndi.label(o)
    return sum(r[0].stop-r[0].start for r in ndi.find_objects(lab) if r[0].stop-r[0].start>=mn)*10
out=[]
for i,k in enumerate(ks):
    g=orb==orb[i]
    A=runs(pA[i]-np.percentile(pA[g],25,0),4,4,5); B=runs(pB[i]-np.percentile(pB[g],25,0),3,5,8)
    call="train" if min(A,B)>=900 else ("uncertain" if max(A,B)>=1000 else "empty")
    out.append((k[3:19],orb[i],A,B,call))
import collections; print(collections.Counter(orb))
for r in out:
    if r[4]!="empty": print(*r)
print(collections.Counter((r[0][:7]>="2026-05-28", r[4]) for r in out))
json.dump(out,open("year_s1.json","w"))
