"""check60.py <30 fps merged folder> <60 fps folder>...: every in-between picture against the mean of its two 30 fps neighbours; a light or hair that differs shows as a steady offset"""
import sys,cv2,numpy as np,glob,os
def r(p):
    im=cv2.imread(p,-1)
    if im is None: return None
    im=im.astype('f')/65535; a=im[...,3:]; return cv2.resize(np.dstack([im[...,:3]*a,a]),(90,160),interpolation=cv2.INTER_AREA)
A=sys.argv[1]
for F in sys.argv[2:]:
    for d in sorted(glob.glob(F+'/*_*')):
        n=os.path.basename(d); o=[]
        if n.endswith('_set'): continue
        for p in sorted(glob.glob(d+'/????.png')):
            i=int(os.path.basename(p)[:4]); a,b,x=r('%s/%s/%04d.png'%(A,n,i//2)),r('%s/%s/%04d.png'%(A,n,i//2+1)),r(p)
            if a is None or b is None or x is None: continue
            m=(a+b)/2; w=x[...,3]>.9; dl=(x-m)[...,:3].mean(-1); q=np.maximum(0,np.abs(x-m)[...,:3].mean(-1)-.5*np.abs(a-b)[...,:3].mean(-1)); o.append((i,float(dl[w].mean()),float(np.sort(q.ravel())[-140:].mean())))
        if o: print(n,len(o),'mean light diff %+.4f'%np.mean([v[1] for v in o]),'worst area %.3f'%np.median([v[2] for v in o]),flush=True)
