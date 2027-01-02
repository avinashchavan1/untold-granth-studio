"""A hard dark crease and a white spot at a bent wrist (M27 shot 09, Jan 2 2027: the hand looked stuck on): smoothed in the finished pictures, nothing is drawn again.
wristfix.py <layer folder in> <layer folder out> <first picture> x y [rx ry]     x y = middle of the crease in that picture (720 x 1280), rx ry = half size of the patch. The place is followed from picture to picture; the outline (alpha) stays."""
import sys, os, glob, cv2, numpy as np; from concurrent.futures import ThreadPoolExecutor
I, O, n0, x, y = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]); rx, ry = [float(v) for v in sys.argv[6:8]] if len(sys.argv) > 7 else (13, 13); os.makedirs(O, exist_ok=True)
F = sorted(glob.glob(I + '/????.png')); N = [int(f[-8:-4]) for f in F]
with ThreadPoolExecutor(4) as E: P = list(E.map(lambda f: cv2.imread(f, -1), F))
g = [np.clip((p[..., :3].astype('f') * (p[..., 3:] / 65535.)).mean(2) / 65535, 0, 1) ** .45 * 255 for p in P]; g = [a.astype('f') for a in g]; C = {n0: (x, y)}; R = 15
def step(a, b, c):   # where the patch of picture a (middle c) lies in picture b, finer than a pixel
    t = cv2.getRectSubPix(g[a], (2 * R + 1, 2 * R + 1), c); w = cv2.getRectSubPix(g[b], (2 * R + 17, 2 * R + 17), c); m = cv2.matchTemplate(w, t, cv2.TM_CCOEFF_NORMED); _, v, _, (i, j) = cv2.minMaxLoc(m); q = lambda l, o, r: 0 if abs(l + r - 2 * o) < 1e-6 else .5 * (l - r) / (l + r - 2 * o)
    i2 = i + (q(m[j, i - 1], m[j, i], m[j, i + 1]) if 0 < i < 16 else 0); j2 = j + (q(m[j - 1, i], m[j, i], m[j + 1, i]) if 0 < j < 16 else 0); return (c[0] + i2 - 8, c[1] + j2 - 8), v
k0 = N.index(n0); low = 1
for rng in (range(k0, len(N) - 1), range(k0, 0, -1)):
    for k in rng: d = 1 if rng.step > 0 else -1; C[N[k + d]], v = step(k, k + d, C[N[k]]); low = min(low, v)
X = np.array([C[n] for n in N]); S = np.array([[np.convolve(np.pad(X[:, c], 4, 'edge'), np.ones(9) / 9, 'valid')] for c in (0, 1)])[:, 0].T
def fix(k):
    p = P[k].copy(); cx, cy = S[k]; h, w = p.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; d = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2; a = p[..., 3] > 60000; x0, x1, y0, y1 = int(cx - 45), int(cx + 45), int(cy - 45), int(cy + 45); c = p[y0:y1, x0:x1, :3].astype('f') / 65535; m = (d <= 1)[y0:y1, x0:x1]; al = a[y0:y1, x0:x1]; use = (al & ~m).astype('f')
    num = sum(cv2.GaussianBlur(c * use[..., None], (0, 0), s) * q for s, q in ((4, 1), (9, .05))); den = sum(cv2.GaussianBlur(use, (0, 0), s) * q for s, q in ((4, 1), (9, .05))); fill = num / (den[..., None] + 1e-6); b = cv2.GaussianBlur(m.astype('f'), (0, 0), 2.2)[..., None] * al[..., None]; grain = c - cv2.GaussianBlur(c, (0, 0), 1.2)
    p[y0:y1, x0:x1, :3] = (np.clip(c * (1 - b) + (fill + .5 * np.clip(grain, -.01, .01)) * b, 0, 1) * 65535 + .5).astype('u2'); cv2.imwrite('%s/%04d.png' % (O, N[k]), p)
with ThreadPoolExecutor(4) as E: list(E.map(fix, range(len(N))))
print(len(N), 'pictures; worst match %.2f; path' % low, [tuple(np.round(S[k], 1)) for k in range(0, len(N), max(1, len(N) // 8))])
