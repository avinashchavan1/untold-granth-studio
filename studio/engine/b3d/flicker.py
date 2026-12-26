"""Flicker in a joined film, with all movement taken out: a spot that differs from BOTH its neighbour pictures while they agree with each other. python3 flicker.py film.mp4 heat.jpg [id:first picture,id:first picture,...]
Prints one line per shot (strong px = how many spots flicker) and paints them bright in heat.jpg. Walking pleats (even stripes) are marked too although their light is steady: compare the patch's brightness over neighbouring pictures."""
import cv2,numpy as np,sys
from concurrent.futures import ThreadPoolExecutor as P
f,out=sys.argv[1:3]; W,H=540,960; c=cv2.VideoCapture(f); F=[]
while 1:
    ok,a=c.read()
    if not ok: break
    F.append(cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA))
Q_=[x.split(':') for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [('film','0')]; SH=[(n,int(a),int(Q_[k+1][1]) if k+1<len(Q_) else len(F)) for k,(n,a) in enumerate(Q_)]; yy,xx=np.mgrid[0:H,0:W].astype('f4'); cv2.setNumThreads(1)
def warp(g0,g1,im):
    d=cv2.DISOpticalFlow_create(1); fl=d.calc(g0,g1,None); return cv2.remap(im,xx+fl[...,0],yy+fl[...,1],1,borderMode=cv2.BORDER_REPLICATE)
def one(i):
    g=[cv2.cvtColor(F[j],6) for j in (i-1,i,i+1)]; a=warp(g[1],g[0],g[0].astype('f4')); b=warp(g[1],g[2],g[2].astype('f4')); x=g[1].astype('f4'); r=x-(a+b)/2; r[np.abs(a-b)>np.maximum(6,np.abs(r)*.8)]=0   # neighbours agree with each other, this picture does not = flicker
    return cv2.GaussianBlur(r,(0,0),1.2), float((x.mean()-(g[0].astype('f4').mean()+g[2].astype('f4').mean())/2))
tl=[]
for n,a,b in SH:
    with P(5) as p: Q=list(p.map(one,range(a+1,b-1)))
    R=np.stack([q[0] for q in Q]); L=np.array([q[1] for q in Q]); m=np.abs(R).reshape(len(R),-1).mean(1); big=(np.abs(R)>5).reshape(len(R),-1).sum(1)
    print(n,'mean %.3f'%m.mean(),'by picture mod 4',[round(float(np.mean([m[k] for k in range(len(m)) if (k+1)%4==j])),3) for j in range(4)],'light jump max %.2f at %d'%(np.abs(L).max(),np.abs(L).argmax()+1),'strong px mean',int(big.mean()),'worst',[(int(i)+1,int(big[i])) for i in np.argsort(-big)[:6]])
    h=np.sqrt((R**2).mean(0)); t=cv2.addWeighted(F[(a+b)//2],.4,cv2.applyColorMap(np.clip(h*50,0,255).astype('u1'),cv2.COLORMAP_INFERNO),1,0); cv2.putText(t,n,(8,40),0,1.4,(255,255,255),2); tl.append(t)
cv2.imwrite(out,np.hstack(tl))
