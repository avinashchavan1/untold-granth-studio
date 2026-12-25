"""Does the PLACE glide or jerk? motionline.py <folder of pictures J/G9_set> out.png [.15,.35,.6]: the same rows of the picture stacked over time (time runs down). Smooth curves = it glides; steps, breaks, combs = jerks.
Look at this whenever placejerk.py shows big numbers: repeating patterns (window lattice), near posts and plain cloth fool the number (shot 9 of m22g: 40 px measured, perfectly smooth here)."""
import sys, os, re, cv2, numpy as np, functools
d, out = sys.argv[1:3]; rows = [float(v) for v in (sys.argv[3] if len(sys.argv) > 3 else '.15,.35,.6').split(',')]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cine_reel.py')).read(); ns = dict(cv2=cv2, np=np, os=os, functools=functools); exec(src[src.index('def near('):src.index('def dust(')], ns)
n = max(int(x[:-4]) for x in os.listdir(d) if re.match(r'\d{4}\.png$', x)) + 1; S = [[] for _ in rows]
for i in range(n):
    p = (np.clip(ns['place_at'](d, i), 0, 1) * 255).astype('u1')
    for s, r in zip(S, rows): s.append(p[int(r * p.shape[0])])
cv2.imwrite(out, np.hstack([np.array(s) for s in S]))
