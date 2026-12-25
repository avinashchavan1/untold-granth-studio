"""Clean full-size pictures of a joined film (no words, no logo) for the cover: cine_still.py <film module> <layers folder> <out dir> 45,51.5   -> clean_<picture number at 30 a second>.png, the name engine/py/thumbnail.py looks for."""
import sys, os
mod, root, out, ts = sys.argv[1:5]; H = os.path.dirname(os.path.abspath(__file__)); src = open(H + '/cine_reel.py').read(); sys.argv = ['cine_reel.py', mod, root, out + '/x.mp4']
exec(compile(src[:src.index('\ndef encode(')], 'cine_reel.py', 'exec'))
for t_ in ts.split(','): k = int(round(float(t_) * FPS)); f = '%s/clean_%04d.png' % (out, round(float(t_) * 30)); cv2.imwrite(f, big(frame(*J[k]))); print(f)
