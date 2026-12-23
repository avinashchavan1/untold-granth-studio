"""Frames of the realistic figures -> the finished reel. reel3.py <module with CUTS, e.g. m22r> <frames root> <reel dir> <out.mp4> [--smooth rife.onnx] [--only 03b,03c] [--platform youtube] [--rough]
Each cut: hair edges cleaned, its place behind (a plate from sets3.py in <root>/plates, else our palace; a sun halo behind a sun god), in-between frames to 30 fps, one slow push toward the eyes. Then: straight cuts inside a place, soft
dissolves between day, night and a dream, the last half second melts into the first picture (loop), the words (render.js overlay) and the sound mix on top. Finished cuts are kept, so only what changed is made again."""
import sys, os, glob, json, math, subprocess, argparse, importlib
A = argparse.ArgumentParser(); A.add_argument('mod'); A.add_argument('root'); A.add_argument('reel'); A.add_argument('out'); A.add_argument('--smooth'); A.add_argument('--only'); A.add_argument('--platform', default='instagram'); A.add_argument('--rough', action='store_true'); A.add_argument('--size', default='1080x1920'); a = A.parse_args(); sys.argv = sys.argv[:1]
import cv2, numpy as np; from concurrent.futures import ThreadPoolExecutor
M = importlib.import_module(a.mod); CUTS, SH, TL, SRC = M.CUTS, M.SH, M.TL, M.FPS; FPS = 30; W, H = map(int, a.size.split('x')); R = os.path.abspath(a.reel); OUTD = a.root + '/film'; os.makedirs(OUTD, exist_ok=True)
import look3; from look3 import palace, film
BG = dict(day=dict(ev=.5, blur=.012), gift=dict(ev=.46, blur=.012), night=dict(ev=.62, blur=.012, night=True, lamp=3.0), glow=dict(ev=.62, blur=.012, night=True, lamp=3.0))
def tidy(im):   # as in cut3.py: few light samples leave thin hair speckled along the outline
    b = im.astype('f') / 65535; al = b[..., 3:]; p = np.dstack([b[..., :3] * al, al]); n = np.abs(al[..., 0] - cv2.medianBlur(al[..., 0], 3)); n = np.clip(cv2.GaussianBlur(n, (0, 0), 3) * 14, 0, 1)[..., None]; q = cv2.GaussianBlur(p, (0, 0), 1.15); p = p * (1 - n) + q * n; al = p[..., 3:]; return np.dstack([p[..., :3] / np.maximum(al, 1e-4), al])
def headof(im):   # middle of the head in the picture, from the figure's own outline
    al = im[..., 3] > 30000; r = np.where(al.sum(1) > 4)[0]; h = im.shape[0]; top = r[0] if len(r) else 0; band = al[top + int(.10 * h): top + int(.26 * h)]; x = np.where(band)[1]; return (float(x.mean()) if len(x) else im.shape[1] / 2, top)
def halo(bg, x, y, r):   # the sun behind him: a soft disc, short and long rays, warm air
    h, w = bg.shape[:2]; yy, xx = np.mgrid[0:h, 0:w].astype('f'); d = np.hypot(xx - x, yy - y) / r; t = np.arctan2(yy - y, xx - x); ray = (.5 + .5 * np.cos(t * 24)) ** 3 * .55 + (.5 + .5 * np.cos(t * 12 + .4)) ** 5 * .45; L = 1.0 / (1 + np.exp((d - 1) * 26)) * .80 + np.exp(-np.maximum(d - .95, 0) * 2.6) * (.30 + .42 * ray) + np.exp(-(d / 2.9) ** 2) * .26
    L = cv2.GaussianBlur(L.astype('f'), (0, 0), h * .004)[..., None] * np.array([.30, .68, 1.0], 'f'); return 1 - (1 - bg) * (1 - np.clip(L, 0, 1))
class Between:
    def __init__(s, f): import onnxruntime as o; k = o.SessionOptions(); k.intra_op_num_threads = 4; s.s = o.InferenceSession(f, k, providers=['CPUExecutionProvider']); s.n = [i.name for i in s.s.get_inputs()]
    def __call__(s, x, y, t=.5):
        h, w = x.shape[:2]; H_, W_ = -(-h // 64) * 64, -(-w // 64) * 64; f = lambda z: cv2.copyMakeBorder(z, 0, H_ - h, 0, W_ - w, cv2.BORDER_REPLICATE)[..., ::-1].transpose(2, 0, 1)[None].astype('f').copy(); i = {s.n[0]: f(x), s.n[1]: f(y)}
        if len(s.n) > 2: i[s.n[2]] = np.array([t], 'f')
        return np.clip(s.s.run(None, i)[0][0].transpose(1, 2, 0)[:h, :w, ::-1], 0, 1).copy()
B = Between(a.smooth) if a.smooth and not a.rough else None
def cut(c):   # -> list of files, one per film frame of this cut
    d = '%s/%s' % (a.root, c['id']); F = {int(os.path.basename(f)[:4]): f for f in glob.glob(d + '/[0-9][0-9][0-9][0-9].png')}
    if not F: return None
    n = c['n']; near = lambda i: min(F, key=lambda k: abs(k - i)); key = json.dumps([sorted((k, os.path.getmtime(f)) for k, f in F.items()), str(c.get('bg')), c.get('push', 1.05), bool(B), a.size, os.path.getmtime('%s/plates/%s.png' % (a.root, c['id'])) if os.path.exists('%s/plates/%s.png' % (a.root, c['id'])) else 0]); o = '%s/%s%s' % (OUTD, c['id'], '' if B else '_rough'); os.makedirs(o, exist_ok=True); m = int(round((c['t1'] - c['t0']) * FPS)) + 16   # half a second more than needed: for dissolves
    L = ['%s/%04d.jpg' % (o, i) for i in range(m)]
    if os.path.exists(o + '/KEY') and open(o + '/KEY').read() == key and all(map(os.path.exists, L)): return L
    f0 = cv2.imread(F[near(n // 2)], -1); h, w = f0.shape[:2]; PL = '%s/plates/%s.png' % (a.root, c['id']); bg = cv2.resize(cv2.imread(PL), (w, h), interpolation=cv2.INTER_AREA).astype('f') / 255 if os.path.exists(PL) else palace(w, h, x=c['bg'], **BG[c['light']]); hx, top = headof(f0)
    if c['light'] == 'glow': k_ = {'half': .150, 'chest': .185, 'face': .25, 'hook': .172, 'hookface': .212}[c['cam']]; bg = halo(bg, hx, top + h * k_ * .72, h * k_)
    def one(k): t = '%s/t%04d.png' % (o, k); q = '%s/c%04d.png' % (o, k); cv2.imwrite(t, (np.clip(tidy(cv2.imread(F[k], -1)), 0, 1) * 65535 + .5).astype('u2')); film(t, q, bg, grain=0, vig=.10 if c['light'] in ('day', 'gift') else .25); z = cv2.imread(q).astype('f') / 255; os.remove(t); os.remove(q); return z
    P = dict(zip(sorted(F), ThreadPoolExecutor(3).map(one, sorted(F)))); q = sorted(P); eye = (hx / w, (top + h * .20) / h)
    for i in range(m):
        x = min(i / FPS * c.get('fps', SRC), n - 1); lo = max([k for k in q if k <= x + 1e-6] or [q[0]]); hi = min([k for k in q if k >= x - 1e-6] or [q[-1]]); u = i / max(1, m - 1)
        if lo == hi or not B: im = P[near(x)]
        else: im = B(P[lo], P[hi], .5) if hi - lo <= 1 else B(P[lo], P[hi], (x - lo) / (hi - lo))
        z = 1 + (c.get('push', 1.05) - 1) * (u * u * (3 - 2 * u)); k = W / w * z; X = np.array([[k, 0, W * eye[0] - w * eye[0] * k], [0, k, H * eye[1] - h * eye[1] * k]], 'f'); im = cv2.warpAffine(im, X, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT); im = im + .35 * (im - cv2.GaussianBlur(im, (0, 0), 1.3)); cv2.imwrite(L[i], (np.clip(im, 0, 1) * 255 + .5).astype('u1'), [cv2.IMWRITE_JPEG_QUALITY, 96])
    open(o + '/KEY', 'w').write(key); print('cut', c['id'], len(F), 'of', n, flush=True); return L
E_ = [dict(c, at=SH[c['shot']]['start'] + c['t0'], to=SH[c['shot']]['start'] + c['t1']) for c in sorted(CUTS, key=lambda c: (c['shot'], c['t0'])) if not a.only or c['id'] in a.only.split(',')]
for e in E_: e['f'] = cut(e)
if a.only: sys.exit()
last = None
for e in E_: e['f'] = e['f'] or last; last = e['f'] or last
N = int(round(TL['total'] * FPS)); night = lambda e: {'night': 1, 'glow': 2}.get(e['light'], 0); rd = lambda e, t: cv2.imread(e['f'][min(len(e['f']) - 1, max(0, int(round((t - e['at']) * FPS))))]).astype('f')
ov = '%s/overlay_%s.mov' % (OUTD, a.platform); mix = R + ('/audio/mix_short_youtube.wav' if a.platform == 'youtube' else '/audio/mix_short.wav'); have = os.path.exists(ov)
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', a.size, '-r', str(FPS), '-i', '-'] + (['-i', ov] if have else []) + (['-i', mix] if os.path.exists(mix) else []) + (['-filter_complex', '[1:v]scale=%d:%d[o];[0:v][o]overlay=0:0:format=auto[v]' % (W, H), '-map', '[v]'] if have else ['-map', '0:v']) + (['-map', '%d:a' % (2 if have else 1), '-c:a', 'aac', '-b:a', '320k', '-ar', '48000'] if os.path.exists(mix) else []) + ['-c:v', 'libx264', '-crf', '20' if a.rough else '13', '-preset', 'veryfast' if a.rough else 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-movflags', '+faststart', '-t', '%.3f' % TL['total'], a.out]; P_ = subprocess.Popen(cmd, stdin=subprocess.PIPE); D, LOOP = .40, .5
for i in range(N):
    t = i / FPS; k = max([j for j, e in enumerate(E_) if e['at'] <= t + 1e-6] or [0]); e = E_[k]; im = rd(e, t)
    if k and night(e) != night(E_[k - 1]) and t - e['at'] < D: u = (t - e['at']) / D; u = u * u * (3 - 2 * u); im = rd(E_[k - 1], t) * (1 - u) + im * u
    if t > TL['total'] - LOOP: u = (t - TL['total'] + LOOP) / LOOP; im = im * (1 - u) + rd(E_[0], 0) * u
    P_.stdin.write((np.clip(im, 0, 255) + .5).astype('u1').tobytes())
P_.stdin.close(); P_.wait(); print('film', a.out, N, 'frames')
