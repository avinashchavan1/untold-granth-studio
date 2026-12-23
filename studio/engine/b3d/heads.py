import cv2,numpy as np,glob,sys   # heads.py <shot> out.jpg roots...: the head of a person seen from behind, every picture in order (cut out round the crown)
s,out=sys.argv[1:3]; d={}
for r in sys.argv[3:]:
    for f in glob.glob('%s/%s_karna/????.png'%(r,s)): d[f[-8:-4]]=(f,r)
o=[]
for k in sorted(d):
    im=cv2.imread(d[k][0],-1); 
    if im is None: continue
    im=im.astype('f4')/65535; a=im[...,3]; ys=np.nonzero((a>.9).sum(1)>8)[0]; y=ys[0]; xs=np.nonzero(a[y:y+30].max(0)>.9)[0]; x=int(xs.mean()); h=int(sys.argv[0] and (720*.0+max(60,(ys[-1]-y)*.17))); x0=max(0,min(720-h,x-h//2)); c=im[...,:3]+(1-im[...,3:])*.4; c=c[y:y+h,x0:x0+h]; c=(np.clip(cv2.resize(c,(230,230),interpolation=3),0,1)**.7*255).astype('u1').copy(); cv2.putText(c,k,(4,14),0,.45,(255,255,255),1); o.append(c)
while len(o)%11: o.append(np.zeros_like(o[0]))
cv2.imwrite(out,np.vstack([np.hstack(o[i:i+11]) for i in range(0,len(o),11)]))
