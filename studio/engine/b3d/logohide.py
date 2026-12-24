"""Hides the logo while the opening title is on screen (they overlapped in M22R): run in the folder with words2.mov (30 fps words from render.js overlay); writes logo_head.mov (first 4 s). Then: ffmpeg -ss 4 -i words2.mov -c copy tail.mov and join both with -f concat -c copy."""
import subprocess,numpy as np
F='words2.mov'; W,H=1080,1920; N=120
r=subprocess.Popen(['ffmpeg','-loglevel','error','-i',F,'-frames:v',str(N),'-f','rawvideo','-pix_fmt','rgba','-'],stdout=subprocess.PIPE); P=[np.frombuffer(r.stdout.read(W*H*4),'u1').reshape(H,W,4) for _ in range(N)]
card=[int((p[170:400,:,3]>40).sum()) for p in P]; end=max(i for i,c in enumerate(card) if c>50); y=P[-1][...,3]>8; ys,xs=np.nonzero(y[:300]); print('card ends at picture',end,'| logo box',xs.min(),ys.min(),xs.max(),ys.max()); B=(xs.min()-4,ys.min()-4,xs.max()+5,ys.max()+5)
K=P[0][...,3]; ref=P[-1].copy()
w=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','30','-i','-','-c:v','png','-pix_fmt','rgba','logo_head.mov'],stdin=subprocess.PIPE)
for i,p in enumerate(P):
    q=p.copy(); k=min(1,max(0,(i-end-3)/12)); x0,y0,x1,y1=B
    if k<1:
        a=q[y0:y1,x0:x1,3].astype('f'); l=ref[y0:y1,x0:x1,3].astype('f')     # only the logo's own dots go, the title's shadow stays
        left=np.clip((a-l)/np.maximum(255-l,1)*255,0,255) if i<=end+2 else a*0; q[y0:y1,x0:x1,3]=np.where(l>8,left*(1-k)+a*k,a).astype('u1')
    w.stdin.write(q.tobytes())
w.stdin.close(); w.wait()
