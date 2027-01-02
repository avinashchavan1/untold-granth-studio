"""Calm hair and skin in the moving film (owner, Dec 26 2026: "hair flickers"). With few light samples the shine on glossy hair is guessed anew in every picture.
calm(d, i) = picture i of one person (folder d, 16-bit, transparent), averaged with its neighbours along his own movement. Only what really is the same spot is averaged:
hair (dark, no strong colour) and gold (strong yellow: crown, armour; its engraving sparkled, M23) take a lot from their neighbours, skin and cloth a little, and whatever moves on its own (bowstring, eyelid, arrow) nothing."""
import os, functools, cv2, numpy as np
K, TS, GOLD = 5, 2.6, .20   # pictures before and after, how fast their share falls
B = lambda x, s: cv2.GaussianBlur(x, (0, 0), s)
@functools.lru_cache(maxsize=40)
def load(f, prep):   # -> premultiplied colour + alpha, 0..1
    im = cv2.imread(f, -1); im = prep(im) if prep else im; b = im.astype('f') / 65535; b[..., :3] *= b[..., 3:]; return b
def grey(p): return np.clip((p[..., :3] @ np.array([.11, .59, .30], 'f') + .5 * (1 - p[..., 3])) ** .6 * 255, 0, 255).astype('u1')
def flow(ga, gb, al):
    d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f = d.calc(ga, gb, None); w = np.clip(al, 0, 1) + 1e-3; return np.dstack([B(f[..., k] * w, 5) / B(w, 5) for k in (0, 1)])   # a head moves as one piece: a smooth flow does not run after the flickering shine
def calm(d, i, prep=None, k=K, rim=0):   # rim=.2 (on the person in the shot): the sunlit OUTER edge of beard and hair, coloured like skin, is steadied too (M27 shots 1 and 13); not for a mouth seen from the side
    f = lambda j: '%s/%04d.png' % (d, j)
    if not os.path.exists(f(i)): return None
    P = load(f(i), prep); al = P[..., 3]; ys, xs = np.where(al > .02)
    if not len(ys): return P.copy()
    H, W = al.shape; m = 24; y0, y1, x0, x1 = max(0, ys.min() - m), min(H, ys.max() + m), max(0, xs.min() - m), min(W, xs.max() + m); C = P[y0:y1, x0:x1]; g = grey(C); h, w = g.shape; yy, xx = np.mgrid[0:h, 0:w].astype('f'); N = []
    for j in range(i - k, i + k + 1):
        if j == i or j < 0 or not os.path.exists(f(j)): continue
        Q = load(f(j), prep)[y0:y1, x0:x1]; fl = flow(g, grey(Q), C[..., 3]); N.append((j, cv2.remap(Q, xx + fl[..., 0], yy + fl[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)))
    if not N: return P.copy()
    lum = lambda p: B(p[..., :3] @ np.array([.11, .59, .30], 'f'), 3) / (B(p[..., 3], 3) + .02); mean = np.mean([q for _, q in N] + [C], 0); c = B(mean[..., :3], 3) / (B(mean[..., 3], 3) + .02)[..., None]; dark = np.clip((.30 - c.max(2)) / .12, 0, 1) * np.clip((.17 - (c.max(2) - c.min(2))) / .06, 0, 1)   # hair
    near_ = B(cv2.dilate((dark > .5).astype('f'), np.ones((3, 3), 'u1'), iterations=9), 3); dark = np.maximum(dark, near_ * np.clip((.17 - (c.max(2) - c.min(2))) / .06, 0, 1))   # the bright rim of the hair belongs to the hair (grey, right beside dark hair); skin is coloured and stays out
    r_ = c[..., 2] + 1e-3; gold = np.clip(((r_ - c[..., 0]) / r_ - .58) / .12, 0, 1) * np.clip((r_ - .10) / .10, 0, 1) * np.clip((c[..., 1] / r_ - .42) / .10, 0, 1); gold = np.clip(B(cv2.dilate(gold, np.ones((5, 5), "u1"), iterations=2), 2) * 1.2, 0, 1) * (1 - dark)   # white highlights inside gold belong to the gold
    if rim:
        hair = B((dark > .5).astype('f'), 7); edge = np.clip(1.25 - cv2.distanceTransform((C[..., 3] > .5).astype('u1'), cv2.DIST_L2, 5) / 24, 0, 1); sat = B((c.max(2) - c.min(2)) / (c.max(2) + .02), 1.5); lit = np.clip((.56 - sat) / .12, 0, 1) * np.clip(B((dark > .5).astype('f'), 22) / .12, 0, 1)   # lit: a beard in full light, paler than skin, with dark hair around it
        rm = B(np.maximum(np.clip(hair / .18, 0, 1) * edge, lit), 1.5) * (1 - dark) * (1 - gold)
    else: rm = 0
    sg = .035 + .26 * dark + GOLD * gold + rim * rm; S, T = C.copy(), np.ones((h, w), 'f')
    for j, q in N:
        e = B(np.abs(q[..., :3] - C[..., :3]).max(2), 1.0); ea = B(np.abs(q[..., 3] - C[..., 3]), 1.2); u = np.exp(-.5 * ((j - i) / TS) ** 2) * np.exp(-.5 * (e / sg) ** 2) * np.exp(-.5 * (ea / (.10 + .16 * dark + (.12 * rm if rim else 0))) ** 2); S += q * u[..., None]; T += u
    O = P.copy(); O[y0:y1, x0:x1] = np.clip(S / T[..., None], 0, 1); return O
def as16(p):   # back to a 16-bit picture with straight colour
    a = p[..., 3:]; return (np.dstack([np.clip(p[..., :3] / np.maximum(a, 1e-4), 0, 1), a]) * 65535 + .5).astype('u2')
