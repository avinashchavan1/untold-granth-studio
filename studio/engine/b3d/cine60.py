"""cine60.py <30 fps frames folder> <60 fps frames folder>: picture k of the 30 fps film becomes picture 2k of the 60 fps one (hard links), so FPS60=1 renders only the pictures in between"""
import os, sys, glob
a, b = sys.argv[1:3]; n = 0
for f in glob.glob(a + '/*_*/[0-9][0-9][0-9][0-9].png'):
    d = os.path.basename(os.path.dirname(f))
    if d.endswith('_at'): continue
    os.makedirs(os.path.join(b, d), exist_ok=True); g = os.path.join(b, d, '%04d.png' % (2 * int(os.path.basename(f)[:4])))
    if not os.path.exists(g): os.link(f, g); n += 1
print('linked', n)
