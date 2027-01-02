"""Where the head, hands and elbows of a person lie in the picture, in % (0 0 = top left), at nine moments of every shot: framepts.py <poses of posedump.py, .npz> ...   No rendering (M27, Jan 1 2027)."""
import sys, glob, numpy as np
for f in sys.argv[1:]:
    z=np.load(f); bn=[str(b) for b in z['bn']]; V,W,PV,B=z['V'],z['W'],z['PV'],z['B']; n=len(B); I=np.linspace(0,n-1,min(n,9)).astype(int)
    def pts(k,i): p=(np.einsum('kb,bij->kij',W[k],B[i])@V[k][:,:,None])[:,:,0]; q=(PV[i]@np.c_[p,np.ones(len(p))].T).T; return p,q[:,0]/q[:,3]/2+.5,.5-q[:,1]/q[:,3]/2
    sel=lambda P:np.flatnonzero(W[:,[i for i,b in enumerate(bn) if any(b.startswith(x) for x in P)]].sum(1)>.5)
    H=sel(['head']); hL,hR=sel(['wrist.L','finger','metacarpal']),None
    g={s:np.flatnonzero(W[:,[i for i,b in enumerate(bn) if b.endswith('.'+s) and b.startswith(('wrist','finger','metacarpal'))]].sum(1)>.5) for s in 'LR'}; el={s:sel(['lowerarm01.'+s]) for s in 'LR'}
    print(f.split('/')[-1],n,'pictures; %: head top, head x | R hand x,y range | L hand | elbows R L | soles')
    for i in I:
        _,x,y=pts(H,i); o='%4.1fs top %3.0f x %3.0f-%3.0f low %3.0f'%(i/60,100*y.min(),100*x.min(),100*x.max(),100*y.max())
        for s in 'RL': _,a,b=pts(g[s],i); o+=' | %s x %3.0f-%3.0f y %3.0f-%3.0f'%(s,100*a.min(),100*a.max(),100*b.min(),100*b.max())
        for s in 'RL': _,a,b=pts(el[s],i); o+=' | e%s %3.0f %3.0f'%(s,100*a.mean(),100*b.mean())
        _,a,b=pts(np.arange(len(V)),i); print(o+' | lowest %3.0f'%(100*b.max()))
