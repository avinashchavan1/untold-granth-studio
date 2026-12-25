"""flick3.py <merged folder>: finds rendered pictures that differ from both neighbours (flicker: hair, light, cloth that jump for one frame). Quick real movement and blinks show up as runs of neighbours: look at those, single or regularly spaced numbers are faults. mod5 = level per machine share"""
import sys,cv2,numpy as np,glob,os
from concurrent.futures import ProcessPoolExecutor
def one(d):
    P=sorted(glob.glob(d+'/????.png')); X=[]
    for p in P:
        im=cv2.imread(p,-1); al=im[...,3:].astype('f')/65535; X.append(cv2.resize(im[...,:3].astype('f')/65535*al,(72,128),interpolation=cv2.INTER_AREA))
    X=np.array(X); I=[int(os.path.basename(p)[:4]) for p in P]
    if len(X)<5: return d,None
    e=[]
    for i in range(1,len(X)-1):
        m=(X[i-1]+X[i+1])/2; q=np.maximum(0,np.abs(X[i]-m).mean(-1)-.5*np.abs(X[i-1]-X[i+1]).mean(-1)); e.append(float(np.sort(q.ravel())[-60:].mean()))
    e=np.array(e); I=np.array(I[1:-1]); med=np.median(e); return d,(med,e.max(),[int(i) for i,a in zip(I,e) if a>max(.02,2.2*med)],[round(float(np.median(e[I%5==k]))/max(med,1e-4),2) if (I%5==k).any() else None for k in range(5)])
if __name__=='__main__':
    D=sorted(d for d in glob.glob(sys.argv[1]+'/*') if not d.endswith('_set') and len(os.listdir(d))>4)
    with ProcessPoolExecutor(2) as E:
        for d,o in E.map(one,D):
            if o: print(os.path.basename(d),'med %.3f max %.3f'%o[:2],'mod5',o[3],o[2][:30])
