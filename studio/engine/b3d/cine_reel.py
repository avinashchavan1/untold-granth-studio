"""Layers -> film (Dec 23 2026). cine_reel.py <module with SHOTS> <root> <out.mp4> [--audio mix.wav] [--overlay words.mov] [--at .1,.7,1.3 sheet.jpg]
Every frame: the place, then the people from back to front (each softened by its own distance), the light of the place creeping round their edges, a veil of golden sun, petals on the wind, a little glow; 720 -> 1080, sharpened."""
import sys, os, glob, math, subprocess, importlib, argparse
A = argparse.ArgumentParser(); A.add_argument('mod'); A.add_argument('root'); A.add_argument('out'); A.add_argument('--audio'); A.add_argument('--overlay'); A.add_argument('--at'); A.add_argument('--seg'); A.add_argument('--only'); A.add_argument('--start', type=float); A.add_argument('--end', type=float); A.add_argument('--workers', type=int, default=4); A.add_argument('--size', default='1080x1920'); a = A.parse_args(); sys.argv = sys.argv[:1]
import functools, cv2, numpy as np; from concurrent.futures import ThreadPoolExecutor; import cine3, unwash, calm3; from cine3 import cam_at
M = importlib.import_module(a.mod); W, H = map(int, a.size.split('x')); FPS = M.FPS
def near(d, i):
    for k in range(0, 40):
        for j in (i - k, i + k):
            f = '%s/%04d.png' % (d, j)
            if j >= 0 and os.path.exists(f): return f
DIS = None
@functools.lru_cache(maxsize=10)
def flows(pa, pb):   # one pair of real pictures serves every picture between them
    a_, b_ = cv2.imread(pa), cv2.imread(pb)
    d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(0); g = lambda p: cv2.cvtColor(p, 6); ga, gb = g(a_), g(b_); f, r = d.calc(ga, gb, None), d.calc(gb, ga, None); h, w = ga.shape; y, x = np.mgrid[0:h, 0:w].astype('f')
    def mend(f, r):
        X, Y = x + f[..., 0], y + f[..., 1]; c = cv2.remap(r, X, Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(1e4, 1e4)); bad = np.hypot(*(np.moveaxis(f + c, 2, 0))) > 1.5
        s = np.zeros((h, w), bool); s[4::12, 4::12] = 1; s &= ~bad; p = np.dstack([x, y])[s]
        if len(p) < 60: return f
        H, _ = cv2.findHomography(p, p + f[s], cv2.RANSAC, 2.5)
        if H is None: return f
        z = H[2, 0] * x + H[2, 1] * y + H[2, 2]; q = np.dstack([(H[0, 0] * x + H[0, 1] * y + H[0, 2]) / z - x, (H[1, 0] * x + H[1, 1] * y + H[1, 2]) / z - y]).astype('f')
        # only the strip at the edge that the other picture does not show (plus a soft rim), never the middle
        rim = np.minimum.reduce([x + q[..., 0], y + q[..., 1], w - 1 - x - q[..., 0], h - 1 - y - q[..., 1]]); ok = ((rim > 14) & ~bad).astype('f'); S = (0, 0); B = lambda p: cv2.resize(cv2.GaussianBlur(cv2.resize(p, (w // 4, h // 4), interpolation=cv2.INTER_AREA), S, w / 80), (w, h)); q = q + B((f - q) * ok[..., None]) / (B(ok) + .02)[..., None]   # things close to the camera move more than the plane: carry on what the good flow beside the edge does
        X, Y = x + q[..., 0], y + q[..., 1]; o = np.minimum.reduce([X, Y, w - 1 - X, h - 1 - Y]); m = np.clip((14 - o) / 14, 0, 1)[..., None]
        return f * (1 - m) + q * m
    return a_.astype('f'), b_.astype('f'), mend(f, r), mend(r, f)
def between(pa, pb, k):
    """the picture between two pictures of the place, moved along the camera's own flow. Near an edge where new scenery comes in the flow has nothing to follow:
    there the camera's own movement (one plane fitted to the good flow) takes over, and only the picture that really shows that spot is used."""
    a_, b_, f, r = flows(pa, pb); h, w = f.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype('f')
    W_ = lambda p, q, s: cv2.remap(p, x + q[..., 0] * s, y + q[..., 1] * s, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    f2, r2 = W_(f, f, -k), W_(r, r, k - 1)
    def inside(q, s): X, Y = x + q[..., 0] * s, y + q[..., 1] * s; return np.clip(np.minimum.reduce([X, Y, w - 1 - X, h - 1 - Y]) / 4 + 1, 0, 1)[..., None]
    wa, wb = (1 - k) * inside(f2, -k) + 1e-4 * (1 - k), k * inside(r2, k - 1) + 1e-4 * k
    return (W_(a_, f2, -k) * wa + W_(b_, r2, k - 1) * wb) / (wa + wb)
def place_at(d, i):
    f = '%s/%04d.png' % (d, i)
    if os.path.exists(f): return cv2.imread(f).astype('f') / 255
    lo = next((j for j in range(i - 1, max(-1, i - 9), -1) if os.path.exists('%s/%04d.png' % (d, j))), None); hi = next((j for j in range(i + 1, i + 9) if os.path.exists('%s/%04d.png' % (d, j))), None)
    if lo is None or hi is None: f = near(d, i); return cv2.imread(f).astype('f') / 255 if f else None
    return np.clip(between('%s/%04d.png' % (d, lo), '%s/%04d.png' % (d, hi), (i - lo) / (hi - lo)) / 255, 0, 1)
def dust(im):   # tiny hairs of the neck that turned with the head hang in the air as loose specks: whatever is that thin goes, beard and hair stay
    al = im[..., 3].astype('f') / 65535; d = cv2.GaussianBlur(al, (0, 0), 3.2 * im.shape[0] / 1280); k = np.clip((d - .21) / .16, 0, 1); im[..., 3] = im[..., 3] * (k * k * (3 - 2 * k)); return im
def specks(im):   # loose dots in the air (ends of tiny hairs): small islands apart from the person go; a bowstring or an arrow is long and stays
    n, L_, st, _ = cv2.connectedComponentsWithStats((im[..., 3] > 1500).astype('u1'), connectivity=8); m = 9 * im.shape[0] / 1280; bad = np.flatnonzero((st[:, 2] <= m) & (st[:, 3] <= m)); bad = bad[bad > 0]
    if len(bad): k = cv2.dilate(np.isin(L_, bad).astype('u1'), np.ones((3, 3), 'u1')) > 0; big_ = np.isin(L_, bad, invert=True) & (L_ > 0); im[..., 3][k & ~big_] = 0
    return im
def tidy(im):   # few light samples leave thin hair speckled along the outline (as in reel3.py); -> premultiplied
    b = im.astype('f') / 65535; al = b[..., 3:]; p = np.dstack([b[..., :3] * al, al]); n = np.abs(al[..., 0] - cv2.medianBlur(al[..., 0], 3)); n = np.clip(cv2.GaussianBlur(n, (0, 0), 3) * 14, 0, 1)[..., None]; q = cv2.GaussianBlur(p, (0, 0), 1.15); p = p * (1 - n) + q * n; s = cv2.GaussianBlur(p[..., 3], (0, 0), 1.6); e = np.clip((.5 - np.abs(s - .5)) * 5, 0, 1)[..., None] * .85; p = p * (1 - e) + cv2.GaussianBlur(p, (0, 0), .95) * e; k = np.clip((p[..., 3:] - .06) / .94, 0, 1) / np.maximum(p[..., 3:], 1e-4); return p * k   # smooth, clean outlines
def shine(p, k=2.6):   # a light that floats beside a person ('orb' in his dict) is stored half clear, so it was bright over the body and nearly gone right beside it, cut along his outline: beside him it now shines as strongly as over him. Outlines and hair stay: only wide half-clear areas change
    a_ = p[..., 3]; h = p.shape[0] / 1280; part = ((a_ > .004) & (a_ < .985)).astype('f'); free = (a_ < .985).astype('f'); B = lambda x: cv2.GaussianBlur(x, (0, 0), 7 * h); n = np.clip((B(part) / (B(free) + 1e-3) - .45) / .35, 0, 1) * np.clip((B(free) - .06) / .12, 0, 1); n = n * n * (3 - 2 * n)
    q = 1 - (1 - np.clip(a_, 0, 1)) ** (1 + (k - 1) * n); return p * np.where(a_ > 1e-4, q / np.maximum(a_, 1e-4), 1)[..., None]
def disc(p, r):   # out of focus the way a lens does it: every point becomes a small disc
    k = int(math.ceil(r)); y, x = np.mgrid[-k:k + 1, -k:k + 1]; m = np.clip(r + .5 - np.hypot(x, y), 0, 1).astype('f'); return cv2.filter2D(p, -1, m / m.sum(), borderType=cv2.BORDER_REPLICATE)
R_ = np.random.default_rng(7); PET = [dict(p=R_.uniform((-3.5, -5.5, .3), (3.5, 2.5, 3.2)), v=R_.uniform((-.5, -.9, -.32), (.1, -.3, -.10)), s=R_.uniform(.016, .028), f=R_.uniform(0, 6.28, 3), w=R_.uniform(1.5, 4, 3), c=((60, 150, 245), (70, 190, 255), (110, 60, 220))[i % 3]) for i in range(276)]   # a shot uses 46 x its `petals` (1 = a few on the wind, 5 = a rain of flowers)
def petals(im, c, t, T):   # a few marigold and rose petals, real points in the same world
    l, at, lens, fo, ro = cam_at(c, t); f = np.array(at) - l; f /= np.linalg.norm(f); r = np.cross(f, (0, 0, 1)); r /= np.linalg.norm(r); u = np.cross(r, f); h, w = im.shape[:2]; k = lens / 24 * h
    for q in PET[:int(46 * float(c.get('petals', 1)))]:
        p = q['p'] + q['v'] * T + .10 * np.sin(q['w'] * T + q['f']); p = (p - (-3.5, -5.5, .3)) % (7, 8, 2.9) + (-3.5, -5.5, .3); d = p - l; z = d @ f
        if z < (.55 if c.get('near', 1) else fo + .25): continue
        x, y = w / 2 + d @ r / z * k, h / 2 - d @ u / z * k; s = q['s'] / z * k; b = abs(1 / z - 1 / fo) * k * .010
        if not (-60 < x < w + 60 and -60 < y < h + 60) or s < 1.2 or s > 30: continue
        n = int(s * 1.4 + 3 * b + 4); x0, y0 = int(x) - n, int(y) - n; g = np.zeros((2 * n, 2 * n), 'f'); an = math.degrees(T * q['w'][0] + q['f'][0]); cv2.ellipse(g, (int((x - x0) * 8), int((y - y0) * 8)), (int(s * 8), max(4, int(s * 8 * (.25 + .5 * abs(math.sin(T * q['w'][1] + q['f'][1])))))), an, 0, 360, 1.0, -1, cv2.LINE_AA, 3); g = cv2.GaussianBlur(g, (0, 0), .5 + b) if b > .1 else g
        X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(w, x0 + 2 * n), min(h, y0 + 2 * n)
        if X1 <= X0 or Y1 <= Y0: continue
        m = g[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, None] * .92; im[Y0:Y1, X0:X1] = im[Y0:Y1, X0:X1] * (1 - m) + np.array(q['c'], 'f') / 255 * m
    return im
_S = np.random.default_rng(23); SNOW = dict(p=_S.uniform((-10, -7, 0), (10, 15, 7), (900, 3)), v=_S.uniform((-.28, -.16, -.62), (.10, .10, -.34), (900, 3)), s=_S.uniform(.0055, .0125, 900), f=_S.uniform(0, 6.28, (900, 3)), w=_S.uniform(.5, 1.4, (900, 3)))
def snowfall(im, c, t, T):   # quiet snow, real points in the same world, soft by their distance; c['snow'] = how much of it (1 = all)
    l, at, lens, fo, ro = cam_at(c, t); f = np.array(at) - l; f /= np.linalg.norm(f); r = np.cross(f, (0, 0, 1)); r /= np.linalg.norm(r); u = np.cross(r, f); h, w = im.shape[:2]; k = lens / 24 * h; n = int(900 * min(1, c['snow'])); lo, sz = np.array((-10, -7, 0)), np.array((20, 22, 7.0)); q = {a: b[:n] for a, b in SNOW.items()}
    p = (q['p'] + q['v'] * T + .16 * np.sin(q['w'] * T + q['f']) - lo) % sz + lo; d = p - l; z = d @ f; ok = z > (1.1 if c.get('near', 1) else fo + .25); d, z, s = d[ok], z[ok], q['s'][ok]; x, y = w / 2 + d @ r / z * k, h / 2 - d @ u / z * k; G = np.zeros((h, w), 'f')
    for X, Y, R, b in zip(x, y, s / z * k, np.abs(1 / z - 1 / fo) * k * .007):
        if not (-20 < X < w + 20 and -20 < Y < h + 20): continue
        rr = max(.55, R) + b; e = min(.85, (max(.55, R) / rr) ** 2 * 1.25 * min(1, R / .55)); cv2.circle(G, (int(X * 16), int(Y * 16)), int(rr * 16), float(max(e, G[min(h - 1, max(0, int(Y))), min(w - 1, max(0, int(X)))])), -1, cv2.LINE_AA, 4)
    G = cv2.GaussianBlur(G, (0, 0), 1.0)[..., None]; col = np.array(c.get('snowcol', (1.0, .98, .96)), 'f'); return im * (1 - G * .8) + col * G * .8
@functools.lru_cache(maxsize=1)
def puffs():   # eight soft pieces of cloud, lit from above: (colour BGR, thickness)
    R = np.random.default_rng(11); n = 256; y, x = np.mgrid[0:n, 0:n].astype('f') / n * 2 - 1; o = []
    for k in range(8):
        z = sum(cv2.GaussianBlur(R.normal(size=(n, n)).astype('f'), (0, 0), s_) * s_ * w_ for s_, w_ in ((34, 1.0), (17, .62), (8, .36), (4, .18))); z = z / z.std()
        e = np.hypot(x, y * 1.25); m = np.clip((.62 - e + z * .13) / .42, 0, 1); m = m * m * (3 - 2 * m) * np.clip((.97 - np.hypot(x, y)) / .2, 0, 1); lit = np.clip(.62 - .45 * y + .10 * z, 0, 1)[..., None]; o.append((np.array([.60, .75, .90], 'f') * (1 - lit) + np.array([.86, .95, 1.0], 'f') * lit, m[..., None]))
    return o
def cloudbed(im, c, t, T, front):
    """a bed of cloud under the feet of people who stand in the sky: 'bed': [(x, y, z of the feet, half width), ...]; each piece is a real point in the world, half of them behind the feet, half before them"""
    l, at, lens, fo, ro = cam_at(c, t); f = np.array(at) - l; f /= np.linalg.norm(f); r = np.cross(f, (0, 0, 1)); r /= np.linalg.norm(r); u = np.cross(r, f); h, w = im.shape[:2]; k = lens / 24 * h; R = np.random.default_rng(5); g = np.array([f[0], f[1], 0]) / np.hypot(f[0], f[1]); Q = []
    for bx, by, bz, bw in c['bed']:
        for j in range(44):
            s, d, e, z, n, v = R.uniform(-1, 1), R.uniform(.05, .5), R.uniform(.20, .38), R.uniform(-.13, .0), int(R.integers(8)), R.uniform(.010, .035); front_ = j % 2 == 0
            p = np.array([bx, by, bz]) + r * (s * bw + v * T) + g * (-d if front_ else d) + np.array([0, 0, z - e * (.52 if front_ else .30) - .25 * bw * abs(s) ** 3 * .5]); Q.append((front_, p, e, n, .92 * (1 - abs(s) ** 4)))
    for fr, p, e, n, al in sorted(Q, key=lambda q: -((q[1] - l) @ f)):
        if fr != front: continue
        d = p - l; z = d @ f; q = e / z * k; x, y = w / 2 + d @ r / z * k, h / 2 - d @ u / z * k; col, m = puffs()[n]; A_ = np.float32([[q / 128, 0, x - q], [0, q / 128 * .72, y - q * .72]]); X0, Y0, X1, Y1 = max(0, int(x - q)), max(0, int(y - q)), min(w, int(x + q) + 1), min(h, int(y + q) + 1)
        if X1 <= X0 or Y1 <= Y0: continue
        A_[:, 2] -= (X0, Y0); B = lambda p_: cv2.warpAffine(p_, A_, (X1 - X0, Y1 - Y0), flags=cv2.INTER_LINEAR); m = B(m)[..., None] * al; im[Y0:Y1, X0:X1] = im[Y0:Y1, X0:X1] * (1 - m) + B(col) * m
    return im
@functools.lru_cache(None)
def _order(cid):   # who is farther from the camera is laid first, whatever the list says (M25 shot 8: three men behind the bed were laid over Bhishma); people about equally far (0.3 m) keep the order of the list; over=1 on a person: always last
    c = next(x for x in M.SHOTS if x['id'] == cid); t = c['dur'] / 2; W = list(range(len(c['who'])))
    try: l, at = [np.array(v, float) for v in cam_at(c, t)[:2]]; f = (at - l) / np.linalg.norm(at - l); D = [float((np.r_[np.array(q['route'].at(t)[0], float)[:2], 1.0] - l) @ f) for q in c['who']]
    except Exception: return tuple(W)
    for _ in W:
        for k in range(len(W) - 1):
            if D[W[k + 1]] - D[W[k]] > .3: W[k], W[k + 1] = W[k + 1], W[k]
    return tuple(sorted(W, key=lambda k: bool(c['who'][k].get('over'))))
def order(c): return [c['who'][k] for k in _order(c['id'])] if len(c['who']) > 1 else c['who']
def frame(c, i, t, T, suf=''):
    bg = place_at('%s/%s_set%s' % (a.root, c['id'], suf), i); bg = np.full((640, 360, 3), .5, 'f') if bg is None else bg; L = []
    for q in order(c):
        f = near('%s/%s_%s%s' % (a.root, c['id'], q['who'], suf), i)
        if not f: continue
        prep = dust if q['who'] == 'brahmana' else specks; k = None if suf or not getattr(M, 'CALM', False) else calm3.calm(os.path.dirname(f), i, prep, rim=q.get('rim', 0)); L.append((q, (lambda p: shine(p) if q.get('orb') else p)(tidy(calm3.as16(k) if k is not None else prep(cv2.imread(f, -1))))))   # CALM = True in the film's module: the shine on hair no longer flickers (calm3.py)
    h, w = (L[0][1] if L else bg).shape[:2]; im = cv2.resize(bg, (w, h), interpolation=cv2.INTER_LANCZOS4 if bg.shape[0] < h else cv2.INTER_AREA); amb = cv2.GaussianBlur(im, (0, 0), h * .02)
    if c.get('halo'):   # the sun behind Surya Dev's head: a soft disc and slow rays, a real point in the same world
        l, at, lens, fo, ro = cam_at(c, t); f = np.array(at) - l; f /= np.linalg.norm(f); r_ = np.cross(f, (0, 0, 1)); r_ /= np.linalg.norm(r_); u = np.cross(r_, f); d = (np.array(c['halo']) if c['halo'] != 1 else np.array(M.SE) + (0, .25, .04)) - l; soft_ = min(1, z / 3.0) if (z := d @ f) else 1; k = lens / 24 * h; cx, cy, R0 = w / 2 + d @ r_ / z * k, h / 2 - d @ u / z * k, .30 / z * k; y_, x_ = np.mgrid[0:h, 0:w].astype('f'); rr = np.hypot(x_ - cx, y_ - cy) / R0; an = np.arctan2(y_ - cy, x_ - cx)
        g = .85 / (1 + np.exp((rr - 1) * 14)) + .55 * np.exp(-rr / 1.5) + .26 * np.exp(-rr / 2.6) * (.5 + .5 * np.sin(an * 22 + T * .5) * np.sin(an * 9 - T * .3)); im = 1 - (1 - im) * (1 - np.clip(g * (.42 + .50 * soft_), 0, 1)[..., None] * np.array([.62, .86, 1.0], 'f'))
    im = snowfall(im, c, t, T) if c.get('snow') else im
    im = petals(im, c, t, T) if c.get('petals', c['set'] == 'ghat') else im   # always behind the people: a soft petal in front of a face looks like a smudge on the skin
    if 'bed' in c: im = cloudbed(np.ascontiguousarray(im, 'f'), c, t, T, False)
    for q, p in L:
        r = q.get('blur', 0) * h / 1280
        if r > .6: p = disc(p, r)
        al = p[..., 3:]; ed = cv2.GaussianBlur(1 - al[..., 0], (0, 0), h * .010)[..., None]; col = p[..., :3] / np.maximum(al, 1e-4); col = unwash.unwash(np.clip(col, 0, 1), al, **q['unwash']) if 'unwash' in q else col; col = 1 - (1 - col) * (1 - .14 * ed * amb); im = col * al + im * (1 - al)
    if 'bed' in c: im = cloudbed(im, c, t, T, True)
    yy, xx = np.mgrid[0:h, 0:w].astype('f'); sx, sy = c.get('sun', (.86, .02)); d = np.hypot((xx / w - sx) * w / h, yy / h - sy); veil = (np.exp(-(d / .42) ** 1.5) * .20 * c.get('veil', 1 if c['set'] == 'ghat' else 0))[..., None] * np.array([.62, .84, 1.0], 'f'); im = 1 - (1 - np.clip(im, 0, 1)) * (1 - veil)
    br = np.clip(im - .78, 0, 1) * 2.0; im = 1 - (1 - im) * (1 - .13 * (cv2.GaussianBlur(br, (0, 0), h * .005) + cv2.GaussianBlur(br, (0, 0), h * .022))); rr = np.hypot((xx - w / 2) / (w * .75), (yy - h * .46) / (h * .75)); im = im * (1 - .16 * np.clip(rr - .35, 0, 1) ** 1.6)[..., None]; im = np.clip(im, 0, 1); im = im * .80 + (im * im * (3 - 2 * im)) * .20; L_ = im @ np.array([.11, .59, .30], 'f'); im = L_[..., None] + (im - L_[..., None]) * 1.06; return np.clip(im, 0, 1)   # true colours (owner, Dec 23 2026): no colour is pushed; skin, hair, gold and cloth stay as in the approved pictures
def big(im): im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4); return (np.clip(im + .38 * (im - cv2.GaussianBlur(im, (0, 0), 1.3)), 0, 1) * 255 + .5).astype('u1')
if a.at:
    TT = [float(x) for x in a.at.split(',')]; rows = [np.hstack([cv2.resize(frame(c, i, t, c['at'] + t, '_at'), (270, 480), interpolation=cv2.INTER_AREA) for i, t in enumerate(TT)] + [np.zeros((480, 12, 3), 'f')]) for c in M.SHOTS]; n = -(-len(rows) // 2); rows += [np.zeros_like(rows[0])] * (2 * n - len(rows)); cv2.imwrite(a.out, (np.vstack([np.hstack(rows[2 * k:2 * k + 2]) for k in range(n)]) * 255).astype('u1')); sys.exit()
N0 = int(round((M.SHOTS[0]['at'] if a.start is None else a.start) * FPS)); N = int(round((a.end or M.TOTAL) * FPS)); J = {}   # halves always go up: round() goes to the even number, so a shot that starts on half a frame showed pictures twice and left others out (stutter)
for k in range(N0, N): t = k / FPS; c = [c for c in M.SHOTS if c['at'] <= t + 1e-4][-1]; J[k] = (c, min(c['n'] - 1, int((t - c['at']) * FPS + .5 + 1e-6)), t - c['at'], t)   # a scene of a film (its first shot does not start at 0) is joined alone, with its own piece of the words and sound
def encode(ks, out, audio=None):   # film pictures ks (one stretch) -> a file; the words start at the same moment
    sk = ['-ss', '%.5f' % (ks[0] / FPS)] if ks[0] else []; cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', a.size, '-r', str(FPS), '-i', '-'] + (sk + ['-i', a.overlay] if a.overlay else []) + ((sk + ['-i', audio]) if audio else []) + (['-filter_complex', '[1:v]setpts=PTS-STARTPTS,scale=%d:%d[o];[0:v][o]overlay=0:0:format=auto:eof_action=repeat[v]' % (W, H), '-map', '[v]'] if a.overlay else ['-map', '0:v']) + (['-map', '%d:a' % (2 if a.overlay else 1), '-c:a', 'aac', '-b:a', '320k', '-ar', '48000'] if audio else []) + ['-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-frames:v', str(len(ks)), out]
    P = subprocess.Popen(cmd, stdin=subprocess.PIPE); cv2.setNumThreads(1)
    with ThreadPoolExecutor(a.workers) as E:
        for b in range(0, len(ks), 16):
            for im in E.map(lambda k: big(frame(*J[k])), ks[b:b + 16]): P.stdin.write(im.tobytes())
    P.stdin.close(); assert P.wait() == 0, out
if a.seg:   # one file per shot in the folder --seg: only shots without a file are made (--only 04,09 = just these), so a corrected shot does not cost the whole film again; without --only everything is joined
    os.makedirs(a.seg, exist_ok=True); L = []
    for c in M.SHOTS:
        ks = [k for k in range(N0, N) if J[k][0] is c]; f = '%s/%s.mp4' % (a.seg, c['id']); L.append(f)
        if (a.only and c['id'] not in a.only.split(',')) or os.path.exists(f): continue
        t = '%s.%d.tmp.mp4' % (f, os.getpid()); encode(ks, t); os.replace(t, f); print('shot', c['id'], len(ks), flush=True)
    if not a.only:
        open(a.seg + '/list.txt', 'w').write(''.join("file '%s'\n" % os.path.abspath(f) for f in L)); subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', a.seg + '/list.txt'] + (['-ss', '%.5f' % (N0 / FPS), '-i', a.audio, '-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000'] if a.audio else []) + ['-c:v', 'copy', '-movflags', '+faststart', '-t', '%.3f' % ((N - N0) / FPS), a.out]); print('film', a.out, N - N0, 'frames')
else: encode(list(range(N0, N)), a.out, a.audio); print('film', a.out, N - N0, 'frames')
