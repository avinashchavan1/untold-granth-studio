"""Takes the closing title out of the last second of the words when it lies over a face or crown: tailclean.py words_in.mov words_out.mov (30 fps words)"""
import subprocess,numpy as np,os,sys
F,O=sys.argv[1:3]; W,H=1080,1920
n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',F]).decode().strip().strip(',')); s=n-60
b=subprocess.check_output(['ffmpeg','-loglevel','error','-ss',str(s/30),'-i',F,'-f','rawvideo','-pix_fmt','rgba','-']); P=np.frombuffer(b,'u1').reshape(-1,H,W,4).copy(); print(n,len(P)); assert len(P)==60
c=[int((p[170:420,:,3]>8).sum()) for p in P]; st=min(i for i,v in enumerate(c) if v>30); print('title from',s+st,c[-1]); P[st:,185:480,:,3]=0   # 185: the logo (120-171) stays whole; 480: the shadow under the title too (a thin line stayed at 430-450, M25 Dec 27 2026)
w=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','30','-i','-','-c:v','png','-pix_fmt','rgba','t5.mov'],stdin=subprocess.PIPE); w.communicate(P.tobytes())
subprocess.check_call(['ffmpeg','-y','-loglevel','error','-i',F,'-frames:v',str(s),'-c','copy','h5.mov']); open('l5.txt','w').write("file 'h5.mov'\nfile 't5.mov'\n"); subprocess.check_call(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','l5.txt','-c','copy',O])
