"""Does a film shimmer because its pictures come from different code or machines? (Dec 24 2026, M22R: the 30 fps pictures had Karna's old hairline, the in-between ones the new)
  evenodd.py <folder of joined shots> [shot ...]     every frame against the mean of its two neighbours, in small blocks; a share that differs shows as a steady offset on its own frames.
Look at every shot printed with <-- : join frame k-1, k, k+1 side by side at the block it names (the picture is 64 rows x 36 columns). Fast motion and rippling water also give numbers, so look before rendering again."""
import cv2, numpy as np, sys, glob, os
from multiprocessing import Pool
def look(p):
    cv2.setNumThreads(1); c = cv2.VideoCapture(p); X = []
    while True:
        ok, x = c.read()
        if not ok: break
        X.append(cv2.resize(x, (36, 64), interpolation=cv2.INTER_AREA).astype('f').mean(2))
    X = np.array(X); d = X[1:-1] - (X[:-2] + X[2:]) / 2; k = np.arange(1, len(X) - 1); o = np.array([np.median(d[k % 10 == r], 0) for r in range(10)]); e = np.median(d[k % 2 == 0], 0) - np.median(d[k % 2 == 1], 0)
    r, i, j = np.unravel_index(np.abs(o).argmax(), o.shape); a, b = np.unravel_index(np.abs(e).argmax(), e.shape)
    return '%s  even against odd %5.1f at row %d col %d   one share (k%%10=%d) %5.1f at row %d col %d   whole picture %.2f%s' % (os.path.basename(p)[:-4], e[a, b], a, b, r, o[r, i, j], i, j, np.abs(o.mean((1, 2))).max(), '   <--' if abs(e[a, b]) > 5 or abs(o[r, i, j]) > 9 else '')
if __name__ == '__main__':
    P = [p for p in sorted(glob.glob(sys.argv[1] + '/*.mp4')) if not sys.argv[2:] or os.path.basename(p)[:-4] in sys.argv[2:]]
    for r in Pool(4).imap(look, P): print(r, flush=True)
