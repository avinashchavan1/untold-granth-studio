"""Something grey or skin-coloured shows through red cloth for a few pictures (Dec 24 2026: Karna's thigh while he walks): closed from the cloth around it, no new render.
patchhole.py <folder/shot_who> "73:442,867 80:440,879 88:426,887 95:416,884"      where the spot is at some pictures; between them its path is worked out. Every picture from the first to the last is mended; originals go to <folder>/holes/.
M22R shot G1: patchhole.py W2/G1_karna "72:442,866 73:442,867 80:440,879 88:426,887 95:416,884 96:415,884" """
import sys, os, shutil, cv2, numpy as np
d = sys.argv[1].rstrip('/'); P = {int(a): tuple(map(int, b.split(','))) for a, b in (x.split(':') for x in sys.argv[2].split())}; K = sorted(P); o = os.path.join(os.path.dirname(d), 'holes', os.path.basename(d)); os.makedirs(o, exist_ok=True); n = 0
for i in range(K[0], K[-1] + 1):
    f = '%s/%04d.png' % (d, i)
    if not os.path.exists(f): print('missing', f); continue
    p = cv2.imread(f, -1); X, Y = (int(np.interp(i, K, [P[k][z] for k in K])) for z in (0, 1)); s = (slice(Y - 24, Y + 24), slice(X - 24, X + 24)); c = p[s]; q = c.astype(float) * 255 / np.iinfo(p.dtype).max
    m = ((q[..., 1] - q[..., 0] >= 9) & (q[..., 1] > .42 * q[..., 2])).astype('u1'); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), 'u1')); y, x = np.mgrid[:48, :48]; m[np.hypot(y - 24, x - 24) > 17] = 0
    k, l, st, ce = cv2.connectedComponentsWithStats(m, connectivity=4); h = np.zeros_like(m)
    for j in range(1, k):
        if st[j][4] >= 8 and np.hypot(*(ce[j] - 24)) < 11: h[l == j] = 1
    if not h.any(): continue
    os.path.exists('%s/%04d.png' % (o, i)) or shutil.copy(f, o); h = cv2.dilate(h, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))); r = c.copy()
    for z in range(3): r[..., z] = cv2.inpaint(c[..., z].copy(), h, 5, cv2.INPAINT_TELEA)
    p[s] = r; cv2.imwrite(f, p); n += 1
print('mended', n)
