"""Background jerks in a joined film (owner, Dec 24 2026: "don't forget the background jerks"): jerk.py film.mp4 x0,y0,x1,y1 [first last]      the box (0..1 of the picture) = a strip where nobody stands and no words are.
Prints how much the step from picture to picture changes, in pixels of 1080: under .5 nobody sees it; 2-3 px at regular distances = too few background pictures (a new real one comes in there)."""
import sys, cv2, numpy as np
f, b = sys.argv[1], [float(x) for x in sys.argv[2].split(',')]; a0, a1 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 10 ** 9); v = cv2.VideoCapture(f); v.set(cv2.CAP_PROP_POS_FRAMES, a0); P = []; i = a0
while i <= a1:
    ok, p = v.read()
    if not ok: break
    h, w = p.shape[:2]; g = cv2.cvtColor(p[int(b[1] * h):int(b[3] * h), int(b[0] * w):int(b[2] * w)], 6); P.append(cv2.GaussianBlur(g, (0, 0), 1.5).astype('f')); i += 1
win = cv2.createHanningWindow(P[0].shape[::-1], cv2.CV_32F); S = np.array([cv2.phaseCorrelate(x, y, win)[0] for x, y in zip(P, P[1:])]); j = np.linalg.norm(np.diff(S, axis=0), axis=1); o = np.argsort(-j)[:10]
print(len(P), 'pictures; usual change %.2f px, largest' % np.median(j), ' '.join('%d:%.2f' % (a0 + k + 1, j[k]) for k in sorted(o)), '| over .8 px: %d' % (j > .8).sum())
