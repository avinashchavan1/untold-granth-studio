"""Do pictures kept from a preview fit the full film? keptcheck.py <layers folder> 01_karna 05_krishna ...   Every 12th picture against the middle of its two neighbours; "odd ones" far above the normal amount = draw them again (a fast gesture gives a few, too: look)."""
import cv2,numpy as np,glob,os,sys
from concurrent.futures import ThreadPoolExecutor
R=sys.argv[1]+'/'
def g(f):
    p=cv2.imread(f,-1); p=cv2.resize(p,(360,640),interpolation=cv2.INTER_AREA).astype('f')/(65535 if p.dtype=='uint16' else 255); return np.dstack([p[...,:3]*p[...,3:],p[...,3:]])
def one(a):
    d,n=a; A,B,C=[g('%s%s/%04d.png'%(R,d,k)) for k in (n-1,n,n+1)]; e=np.abs(B-(A+C)/2).max(2); return d,n,1000*e.mean()/max(.02,(B[...,3]>.5).mean()), cv2.blur(e,(15,15)).max()
for d in sys.argv[2:]:
    H={int(f[:4]) for f in os.listdir(R+d) if f.endswith('.png')}; ok=lambda n:{n-1,n,n+1}<=H
    L=[(d,n) for n in sorted(H) if ok(n) and n%12 in (0,6)]
    with ThreadPoolExecutor(4) as E: X=list(E.map(one,L))
    p=[x for x in X if x[1]%12==0]; q=[x for x in X if x[1]%12==6]
    if p and q: m=np.median([x[3] for x in q]); m2=np.median([x[2] for x in q]); print('%-16s preview %.1f  normal %.1f | worst spot preview %.3f normal %.3f | odd ones: %s'%(d,np.median([x[2] for x in p]),m2,np.max([x[3] for x in p]),np.max([x[3] for x in q]),[x[1] for x in p if x[3]>2.2*m+.02][:30]))
