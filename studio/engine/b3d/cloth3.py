"""Grey blotches on pale cloth that come and go while somebody walks (legs shading the cloth from inside): cloth3.py <people pictures> <copy> [strength .8] [test: 60,150,207]
Evens the middle-sized shade on pale, colourless cloth; fine pleats, borders, skin and gold stay as they are. The originals are not touched."""
import cv2, numpy as np, os, sys
from concurrent.futures import ThreadPoolExecutor as P
src, out = sys.argv[1:3]; K = float(sys.argv[3]) if len(sys.argv) > 3 else .8; cv2.setNumThreads(1)
if os.path.islink(out): os.unlink(out)
os.makedirs(out, exist_ok=True); F = sorted(f for f in os.listdir(src) if f.endswith(".png") and "tmp" not in f)
if len(sys.argv) > 4: F = [F[int(k)] for k in sys.argv[4].split(",")]
sm = lambda v, a, b: np.clip((v - a) / (b - a), 0, 1)
def one(f):
    a = cv2.imread(src + "/" + f, -1); im = a[..., :3].astype("f4") / 65535; al = a[..., 3].astype("f4") / 65535
    mx = im.max(2); m = sm(im.min(2) / np.maximum(mx, .02), .62, .74) * sm(mx, .22, .32) * (al > .98)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), "u1")); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), "u1")) * (al > .98)
    big = cv2.GaussianBlur(m, (0, 0), 9); m = m * sm(big, .35, .6); L = np.log(np.maximum(im.mean(2), .02))
    B = lambda s: cv2.GaussianBlur(L * m, (0, 0), s) / np.maximum(cv2.GaussianBlur(m, (0, 0), s), .02)
    g = np.exp(np.clip(B(34) - B(5), -.5, .5) * K * cv2.GaussianBlur(m, (0, 0), 1.2))
    a[..., :3] = (im * g[..., None] * 65535).clip(0, 65535).astype("u2"); cv2.imwrite(out + "/" + f, a, [cv2.IMWRITE_PNG_COMPRESSION, 1])
with P(3) as e: list(e.map(one, F))
