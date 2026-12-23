import cv2,numpy as np,glob,os,sys   # sheet2.py <root> <out prefix> <shots,comma> [who]: every frame of these shots, 10 a row, 50 a sheet
r,out,sh=sys.argv[1:4]; who=sys.argv[4].split(',') if len(sys.argv)>4 else ('karna','surya','brahmana'); fs=[]
for s in sh.split(','):
    for w in who: fs+=sorted(glob.glob('%s/%s_%s/????.png'%(r,s,w)))
print(len(fs)); W=300
def one(f):
    im=cv2.imread(f,-1); im=cv2.resize(im,(W,W*16//9),interpolation=cv2.INTER_AREA).astype('f4'); im/=65535. if im.max()>255 else 255.
    if im.shape[2]==4: im=im[...,:3]+(1-im[...,3:])*.4
    im=(np.clip(im,0,1)*255).astype('u1').copy(); cv2.putText(im,f.split('/')[-2][:5]+' '+f[-8:-4],(5,16),0,.45,(255,255,255),1); return im
for k in range(0,len(fs),40):
    o=[one(f) for f in fs[k:k+40]]
    while len(o)%10: o.append(np.zeros_like(o[0]))
    cv2.imwrite('%s%d.jpg'%(out,k//40),np.vstack([np.hstack(o[i:i+10]) for i in range(0,len(o),10)]))
