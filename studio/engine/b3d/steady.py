"""Takes the trembling out of FINISHED pictures of a figure, without rendering again: steady.py <poses folder> <shot_who> <pictures in> <pictures out> [first-last] [every]
posedump.py wrote the exact pose of every picture twice: _raw (as rendered) and _still (as it should be). Every pixel moves by the difference of the skin below it (a soft field, nearest skin first); up to ~30 px it cannot be told from a new render."""
import sys, os, re, numpy as np, cv2
cv2.setNumThreads(1); P, NAME, SRC, DST = sys.argv[1:5]; rg = sys.argv[5] if len(sys.argv) > 5 else ''; ev = int(sys.argv[6]) if len(sys.argv) > 6 else 1; k0 = int(os.environ.get('K', 0)); kn = int(os.environ.get('N', 1)); os.makedirs(DST, exist_ok=True)
a, b = np.load('%s/%s_raw.npz' % (P, NAME)), np.load('%s/%s_still.npz' % (P, NAME)); V, W = a['V'], a['W'].astype('d'); BA, BB, PA, PB = a['B'], b['B'], a['PV'], b['PV']; w, h, Q = 720, 1280, 8
def px(B, PV):
    M = np.tensordot(W, B.astype('d'), 1); X = np.einsum('nij,nj->ni', M, V); c = np.c_[X, np.ones(len(X))] @ PV.T; return np.c_[(c[:, 0] / c[:, 3] * .5 + .5) * w, (.5 - c[:, 1] / c[:, 3] * .5) * h], c[:, 3]
def field(i):   # how far the picture moves at every place, in pixels of 720x1280
    p, z = px(BA[i], PA[i]); q, z2 = px(BB[i], PB[i]); ok = (z > .05) & (z2 > .05) & (p[:, 0] > -200) & (p[:, 0] < w + 200) & (p[:, 1] > -200) & (p[:, 1] < h + 200); p, z, d = p[ok], z[ok], (q - p)[ok]; pad = 26
    if len(p) < 20: return None, p, np.zeros((1, 2))   # not in the picture yet
    gx = np.clip((p[:, 0] / Q + pad).astype(int), 0, w // Q + 2 * pad - 1); gy = np.clip((p[:, 1] / Q + pad).astype(int), 0, h // Q + 2 * pad - 1); G = (h // Q + 2 * pad, w // Q + 2 * pad); near = np.full(G, 1e9); np.minimum.at(near, (gy, gx), z); near = cv2.erode(near.astype('f'), np.ones((5, 5))); k = z < near[gy, gx] + .10
    n_ = np.zeros(G + (3,), 'f'); np.add.at(n_, (gy[k], gx[k]), np.c_[d[k], np.ones(k.sum())]); n_ /= np.maximum(n_[..., 2:], 1); f = None   # every spot counts once: fingers have fifty times more points than a skirt and dragged the cloth along
    for s in (30, 12, 5, 2.2):
        m = cv2.GaussianBlur(n_, (0, 0), s, borderType=cv2.BORDER_CONSTANT); g = m[..., :2] / np.maximum(m[..., 2:], 1e-9); t = m[..., 2:] / m[..., 2].max(); f = g if f is None else f + (g - f) * np.clip(t * 12, 0, 1)
    f = cv2.GaussianBlur(f, (0, 0), 1.2); y, x = np.mgrid[0:h, 0:w].astype('f'); return cv2.remap(f, (x + .5) / Q + pad - .5, (y + .5) / Q + pad - .5, cv2.INTER_CUBIC), p[k], d[k]
def warp(I, D):   # I = float rgba, colours not multiplied
    h_, w_ = I.shape[:2]; c = np.dstack([I[..., :3] * I[..., 3:], I[..., 3:]]).astype('f'); y, x = np.mgrid[0:h_, 0:w_].astype('f'); r = w_ / w; D = D if r == 1 else cv2.resize(D, (w_, h_), interpolation=cv2.INTER_CUBIC) * r; E = D
    for _ in range(3): E = cv2.remap(D, x - E[..., 0], y - E[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    o = cv2.remap(c, x - E[..., 0], y - E[..., 1], cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE); al = np.clip(o[..., 3:], 0, 1); return np.dstack([np.clip(o[..., :3] / np.maximum(al, 1e-4), 0, 1) * (al > 1e-4), al])
if __name__ == '__main__':
    F = sorted(x for x in os.listdir(SRC) if re.match(r'\d{4}\.png$', x)); lo, hi = map(int, rg.split('-')) if rg else (0, 9999); mx = 0
    for x in F:
        i = int(x[:4])
        if i < lo or i > hi or i % ev or (i // ev) % kn != k0 or i >= len(BA) or os.path.exists(DST + '/' + x): continue
        D, p, d = field(i); mx = max(mx, float(np.abs(d).max())); 
        if np.abs(d).max() < .06: os.symlink(os.path.realpath(SRC + '/' + x), DST + '/' + x); continue   # nothing to move
        I = cv2.imread(SRC + '/' + x, -1); t = I.dtype; m = 65535. if t == np.uint16 else 255.; o = warp(I.astype('f') / m, D); cv2.imwrite(DST + '/x%d_%s' % (k0, x), np.round(o * m).astype(t), [cv2.IMWRITE_PNG_COMPRESSION, 1]); os.replace(DST + '/x%d_%s' % (k0, x), DST + '/' + x)
    print(NAME, 'largest move %.1f px' % mx)
