"""Finds cloth, knees, hair or hands that pop in or out for a moment (audit after rendering, people pictures): jumps.py <frames folder> G1_karna G2_karna ...      (~5 s a shot)
Compares each outline with the ones 5, 8 and 12 pictures before and after: what is there before and after but not now (or only now) is counted. At 60 fps a real fault lasts ~10 pictures, so comparing next neighbours finds nothing.
Known fault (M22R shot 3, knee flipped, skirt caved in): 834 at 5; the repaired shot 29; a good walk ~100. Look at everything over 150 at 5. Prints score@picture(place x, y from 0 to 1)."""
import sys, glob, cv2, numpy as np; from concurrent.futures import ThreadPoolExecutor
def load(d):
    L = sorted(glob.glob(d + '/????.png')); cv2.setNumThreads(1)
    def f(p): a = cv2.imread(p, -1); k = 65535 if a.dtype == np.uint16 else 255; return cv2.resize(a[..., 3], (180, 320), interpolation=cv2.INTER_AREA).astype('f') / k
    with ThreadPoolExecutor(2) as E: return dict(zip([int(p[-8:-4]) for p in L], E.map(f, L)))
for d in sys.argv[2:]:
    X = load('%s/%s' % (sys.argv[1], d)); out = []; w = 0
    for lag in (5, 8, 12):
        r = []
        for i in X:
            if i - lag in X and i + lag in X: a, b, c = X[i - lag], X[i], X[i + lag]; e = np.maximum(np.minimum(a, c) - b, 0) + np.maximum(b - np.maximum(a, c), 0); e = cv2.blur(e, (7, 7)); r.append((int((e > .35).sum()), i, np.unravel_index(e.argmax(), e.shape)))
        r.sort(key=lambda q: -q[0]); keep = []
        for q in r:
            if q[0] > 20 and all(abs(q[1] - p[1]) > 12 for p in keep) and len(keep) < 3: keep.append(q)
        w = max(w, r[0][0]) if lag == 5 and r else w; out.append('at %d: %s' % (lag, ' '.join('%d@%d(x%.2f,y%.2f)' % (v, i, p[1] / 180, p[0] / 320) for v, i, p in keep) or '-'))
    print('LOOK' if w > 150 else 'ok  ', d, '|', ' | '.join(out), flush=True)
