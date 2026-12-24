"""Background jerks of the PLACE alone (no people, petals or words): placejerk.py <folder of pictures W2/G2_set>. Same measure as jerk.py on six strips, in pixels of 1080; under .8 = nobody sees it."""
import sys, os, re, cv2, numpy as np
cv2.setNumThreads(1); d = sys.argv[1]; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cine_reel.py')).read(); import functools
ns = dict(cv2=cv2, np=np, os=os, functools=functools); exec(src[src.index('def near('):src.index('def dust(')], ns)
n = max(int(x[:-4]) for x in os.listdir(d) if re.match(r'\d{4}\.png$', x)); B = [(.0, .02, .25, .30), (.75, .02, 1, .30), (.35, .02, .65, .25), (.0, .35, .25, .60), (.75, .35, 1, .60), (.0, .75, .3, .98), (.7, .75, 1, .98)]; P = [[] for _ in B]
for i in range(n + 1):
    g = cv2.resize(cv2.cvtColor((ns['place_at'](d, i) * 255).astype('f'), 6), (540, 960), interpolation=cv2.INTER_AREA)
    for b, q in zip(B, P): q.append(cv2.GaussianBlur(g[int(b[1] * 960):int(b[3] * 960), int(b[0] * 540):int(b[2] * 540)], (0, 0), .8))
w = []
for b, q in zip(B, P):
    if np.mean([x.std() for x in q[::10]]) < 2: continue      # an empty strip (plain sky) says nothing
    win = cv2.createHanningWindow(q[0].shape[::-1], cv2.CV_32F); s = np.array([cv2.phaseCorrelate(x, y, win)[0] for x, y in zip(q, q[1:])]) * 2; j = np.linalg.norm(np.diff(s, axis=0), axis=1); k = int(j.argmax()); w.append((j[k], k + 1, int((j > .8).sum()), b, np.median(j), np.abs(np.linalg.norm(s, axis=1)).max()))
print(os.path.basename(d), n + 1, 'pictures | ' + ' | '.join('%s worst %.2f at %d, over .8: %d' % (','.join('%g' % v for v in b[:2]), j, k, o) for j, k, o, b, m, v in w))
