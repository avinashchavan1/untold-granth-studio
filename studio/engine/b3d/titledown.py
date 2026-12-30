"""Opening title moved down, off a face or crown: titledown.py words_in.mov words_out.mov <pixels down> [seconds=4] (30 fps words; the title stands in rows 185-480, the logo above and the captions from ~1365 stay). M26, Dec 27 2026"""
import subprocess, numpy as np, sys
F, O, D = sys.argv[1], sys.argv[2], int(sys.argv[3]); n = int(float(sys.argv[4]) * 30) if len(sys.argv) > 4 else 120; W, H = 1080, 1920
b = subprocess.check_output(['ffmpeg', '-loglevel', 'error', '-i', F, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgba', '-']); P = np.frombuffer(b, 'u1').reshape(-1, H, W, 4).copy(); assert len(P) == n
T = P[:, 185:480].copy(); assert T[-1, ..., 3].max() == 0, 'the title is still there at the end of the time given'; assert P[:, 185 + D:480 + D, :, 3][T[..., 3] > 0].max() == 0, 'something else stands there'
P[:, 185:480] = 0; m = T[..., 3:] > 0; P[:, 185 + D:480 + D] = np.where(m, T, P[:, 185 + D:480 + D]); print('title in', int((T[..., 3].reshape(n, -1).max(1) > 0).sum()), 'pictures, now rows', 185 + D, '-', 480 + D)
w = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'png', '-pix_fmt', 'rgba', 'hd.mov'], stdin=subprocess.PIPE); w.communicate(P.tobytes())
subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '%.4f' % ((n - .4) / 30), '-i', F, '-c:v', 'png', '-pix_fmt', 'rgba', '-r', '30', 'tl.mov']); open('hl.txt', 'w').write("file 'hd.mov'\nfile 'tl.mov'\n"); subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'hl.txt', '-c', 'copy', O])
print(subprocess.check_output(['ffprobe', '-v', 'error', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', O]).decode().strip(), 'pictures')
