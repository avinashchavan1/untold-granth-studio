"""Only the heads of finished pictures again (Dec 24 2026), when hair, crown or face changed after a film was made. The rest of every picture stays as it is.
  headfix.py make <module> <who> <root> <list>     renders the head boxes (HEADBOX=mouth: only lips and chin); list = "01:0-58 08:3,5,7-9" (PART=k/N shares it)
  headfix.py lay <boxes root> <old root> <new root> [step]   lays them into the finished pictures (step 2: 30 fps numbers into a 60 fps folder)"""
import os, sys, glob
def pics(t): return {a.split(':')[0]: [k for q in a.split(':')[1].split(',') for k in range(int(q.split('-')[0]), int(q.split('-')[-1]) + 1)] for a in open(t).read().split()}
if __name__ == '__main__':
    A = sys.argv[1:]
    if A[0] == 'make':
        import runpy, importlib; mod, who, root, L = A[1], A[2], A[3], pics(A[4]); os.environ.setdefault('HEADBOX', '1'); here = os.path.dirname(os.path.abspath(__file__))
        for c, K in L.items():
            d = '%s/%s_%s' % (root, c, who); os.makedirs(d, exist_ok=True); [open('%s/%04d.lock' % (d, i), 'a').close() for i in range(400) if i not in K]   # a locked picture is left alone
        sys.argv = ['cine3.py', mod, who, root, ','.join(L)]; runpy.run_path(here + '/cine3.py', run_name='__main__')
    else:
        import cv2, numpy as np; cv2.setNumThreads(1); box, old, new, step = A[1], A[2], A[3], int(A[4]) if len(A) > 4 else 1; n = 0
        for p in sorted(glob.glob(box + '/*/[0-9]???.png')):
            d, k = os.path.basename(os.path.dirname(p)), int(os.path.basename(p)[:4]) * step; f = '%s/%s/%04d.png' % (old, d, k); g = '%s/%s/%04d.png' % (new, d, k); a, b = cv2.imread(f, -1).astype('f'), cv2.imread(p, -1).astype('f'); B = {int(q.split()[0]): [int(v) for v in q.split()[1:]] for q in open(os.path.dirname(p) + '/box.txt')}; x0, x1, y0, y1 = B[int(os.path.basename(p)[:4])]
            h, w = a.shape[:2]; m = np.zeros((h, w), 'f'); e = 14   # the outer pixels of a box lack their neighbours: they fade into the old picture
            Y = np.minimum(np.arange(h) - y0 + 1 if y0 > 0 else np.full(h, 99), y1 - np.arange(h) if y1 < h else np.full(h, 99)); X = np.minimum(np.arange(w) - x0 + 1 if x0 > 0 else np.full(w, 99), x1 - np.arange(w) if x1 < w else np.full(w, 99)); m = np.clip((np.minimum.outer(Y, X) - 6) / e, 0, 1)[..., None]
            pa, pb = a.copy(), b.copy(); pa[..., :3] *= a[..., 3:] / 65535; pb[..., :3] *= b[..., 3:] / 65535; q = pa * (1 - m) + pb * m; q[..., :3] /= np.maximum(q[..., 3:] / 65535, 1e-6); r = np.where(m > 0, q, a); os.makedirs(os.path.dirname(g), exist_ok=True); t = g + '.t.png'; cv2.imwrite(t, np.clip(r + .5, 0, 65535).astype('u2')); os.replace(t, g); n += 1   # a new file: a linked old picture keeps its content
        print('laid', n)
