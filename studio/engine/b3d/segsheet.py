"""segsheet.py out.jpg <cols> <width> <shot,shot...> [segment folder]: every frame of the joined shots on sheets, numbered, for the every-frame audit (12 cols x 190 is readable). ODD=1: only the pictures in between (60 fps, when the 30 fps film was already looked at)"""
import os, sys, cv2, numpy as np
out,n,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); o=[]; h=w*16//9
for s in sys.argv[4].split(','):
    c=cv2.VideoCapture('%s/%s.mp4'%(sys.argv[5] if len(sys.argv)>5 else 'seg30',s)); i=0
    while 1:
        ok,im=c.read()
        if not ok: break
        if os.environ.get('ODD') and i%2==0: i+=1; continue
        im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA); cv2.putText(im,'%s %d'%(s,i),(4,13),0,.42,(0,0,0),3); cv2.putText(im,'%s %d'%(s,i),(4,13),0,.42,(255,255,255),1); o.append(im); i+=1
k=0; per=n*int(1690//h)
for a in range(0,len(o),per):
    p=o[a:a+per]; p+=[np.zeros_like(o[0])]*(-len(p)%n); cv2.imwrite(out.replace('.jpg','_%d.jpg'%k),np.vstack([np.hstack(p[j:j+n]) for j in range(0,len(p),n)]),[1,88]); k+=1
print(k,'sheets',len(o),'frames')
