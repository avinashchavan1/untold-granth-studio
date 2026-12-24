"""Fades the logo out before the closing title comes back (the loop): logotail.py words_in.mov words_out.mov. 30 fps words; only the last 2 s are written again, the rest is copied."""
import subprocess,numpy as np,sys,os
F,O=sys.argv[1:3]; W,H=1080,1920
n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',F]).decode().strip().strip(',')); s=n-60
r=subprocess.Popen(['ffmpeg','-loglevel','error','-ss',str(s/30),'-i',F,'-f','rawvideo','-pix_fmt','rgba','-'],stdout=subprocess.PIPE); P=[]
while 1:
    b=r.stdout.read(W*H*4)
    if len(b)<W*H*4: break
    P.append(np.frombuffer(b,'u1').reshape(H,W,4))
card=[int((p[170:400,:,3]>20).sum()) for p in P]; st=min(i for i,c in enumerate(card) if c>50); ref=P[0]; ys,xs=np.nonzero(ref[:300,:,3]>8); print(n,'pictures, tail',len(P),'title comes at',s+st,'| logo box',xs.min(),ys.min(),xs.max(),ys.max())
assert len(P)==60 and st>11; y0,x0,y1,x1=ys.min()-4,xs.min()-4,ys.max()+5,xs.max()+5; l=ref[y0:y1,x0:x1,3].astype('f')
w=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','30','-i','-','-c:v','png','-pix_fmt','rgba',O+'.tail.mov'],stdin=subprocess.PIPE)
for i,p in enumerate(P):
    k=min(1,max(0,(i-(st-11))/10)); q=p.copy(); a=q[y0:y1,x0:x1,3].astype('f'); rest=np.clip((a-l)/np.maximum(255-l,1)*255,0,255)
    q[y0:y1,x0:x1,3]=np.where(l>0,a*(1-k)+rest*k,a).astype('u1'); w.stdin.write(q.tobytes())
w.stdin.close(); w.wait()
subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i',F,'-frames:v',str(s),'-c','copy',O+'.head.mov']); open(O+'.txt','w').write("file '%s'\nfile '%s'\n"%(os.path.abspath(O+'.head.mov'),os.path.abspath(O+'.tail.mov')))
subprocess.check_call(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',O+'.txt','-c','copy',O])
