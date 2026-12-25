"""Frames of a realistic figure -> a finished film: hair edges cleaned, our own palace behind him, in-between frames for smooth motion, one slow push toward the face, the voice.
python3 cut3.py <frames folder> out.mp4 --fps 15 [--wav voice.wav] [--bg '{"x":[250,560],"ev":0.5,"blur":0.012}'] [--push 1.05] [--smooth rife.onnx --out-fps 30|60] [--size 1080x1920]
A frame that is not rendered yet borrows its neighbour, so a rough film can be watched at any time."""
import sys, os, math, json, glob, subprocess, argparse
A = argparse.ArgumentParser(); A.add_argument('src'); A.add_argument('out'); A.add_argument('--fps', type=float, default=15); A.add_argument('--wav'); A.add_argument('--bg', default='{"x":[250,560],"ev":0.5,"blur":0.012}'); A.add_argument('--push', type=float, default=1.05); A.add_argument('--eye', default='.5,.24'); A.add_argument('--smooth'); A.add_argument('--out-fps', type=float, default=30); A.add_argument('--size', default='1080x1920'); A.add_argument('--n', type=int, default=0); a = A.parse_args(); sys.argv = sys.argv[:1]
import cv2, numpy as np
from look3 import palace, film
def tidy(im):
    """few light samples leave thin hair speckled along the outline; only there, colour and edge are smoothed together"""
    b = im.astype('f') / 65535 if im.dtype == np.uint16 else im.astype('f') / 255; al = b[..., 3:]; p = np.dstack([b[..., :3] * al, al]); n = np.abs(al[..., 0] - cv2.medianBlur(al[..., 0], 3)); n = np.clip(cv2.GaussianBlur(n, (0, 0), 3) * 14, 0, 1)[..., None]; q = cv2.GaussianBlur(p, (0, 0), 1.15); p = p * (1 - n) + q * n; al = p[..., 3:]; return np.dstack([p[..., :3] / np.maximum(al, 1e-4), al])
class Between:   # the frame half-way between two frames (RIFE network, MIT)
    def __init__(s, f): import onnxruntime as o; k = o.SessionOptions(); k.intra_op_num_threads = 4; s.s = o.InferenceSession(f, k, providers=['CPUExecutionProvider']); s.n = [i.name for i in s.s.get_inputs()]
    def __call__(s, x, y, t=.5):
        h, w = x.shape[:2]; H, W = -(-h // 64) * 64, -(-w // 64) * 64; f = lambda z: cv2.copyMakeBorder(z, 0, H - h, 0, W - w, cv2.BORDER_REPLICATE)[..., ::-1].transpose(2, 0, 1)[None].astype('f').copy(); i = {s.n[0]: f(x), s.n[1]: f(y)}
        if len(s.n) > 2: i[s.n[2]] = np.array([t], 'f')
        return np.clip(s.s.run(None, i)[0][0].transpose(1, 2, 0)[:h, :w, ::-1], 0, 1).copy()
F = {int(os.path.basename(f)[:4]): f for f in glob.glob(a.src + '/[0-9][0-9][0-9][0-9].png')}; n = a.n or max(F) + 1; near = [min(F, key=lambda k: abs(k - i)) for i in range(n)]; h, w = cv2.imread(F[near[0]], -1).shape[:2]; bg = palace(w, h, **json.loads(a.bg)); os.makedirs(a.src + '/cut', exist_ok=True); C = []
for i in range(n):
    f = F[near[i]]; o = '%s/cut/%04d.png' % (a.src, near[i])
    if not os.path.exists(o) or os.path.getmtime(o) < os.path.getmtime(f): t = a.src + '/cut/t.png'; cv2.imwrite(t, (np.clip(tidy(cv2.imread(f, -1)), 0, 1) * 65535 + .5).astype('u2')); film(t, o, bg, grain=0, vig=0); os.remove(t)
    C.append(cv2.imread(o).astype('f') / 255)
fps = a.fps
if a.smooth:   # a frame that is still missing is drawn from its two neighbours; then the space between frames is halved until --out-fps is reached
    B = Between(a.smooth); K = sorted(k for k in F if k < n); os.makedirs(a.src + '/cut/between', exist_ok=True); st = lambda k: os.path.getmtime(F[k])
    def frame(x, lo, hi, cl, ch):   # the picture at time x, half-way between lo and hi (kept on disk, so the next cut only draws what is new)
        o = '%s/cut/between/%08.3f_%08.3f.png' % (a.src, lo, hi); new = max(st(k) for k in (max(q for q in K if q <= lo + 1e-6), min(q for q in K if q >= hi - 1e-6)))
        if not os.path.exists(o) or os.path.getmtime(o) < new: cv2.imwrite(o, (B(cl, ch) * 255 + .5).astype('u1'))
        return cv2.imread(o).astype('f') / 255
    T = {float(k): C[k] for k in K}; want = fps / a.out_fps
    while True:
        q = sorted(T); gaps = [(x, y) for x, y in zip(q, q[1:]) if y - x > want + 1e-6]
        if not gaps: break
        for x, y in gaps: T[(x + y) / 2] = frame((x + y) / 2, x, y, T[x], T[y])
    q = sorted(T); m = int(round((n - 1) / want)) + 1; C = [T[min(q, key=lambda z: abs(z - i * want))] for i in range(m)]; fps = a.out_fps
W, H = map(int, a.size.split('x')); ex, ey = map(float, a.eye.split(',')); N = len(C)
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', a.size, '-r', str(fps), '-i', '-'] + (['-i', a.wav] if a.wav else []) + ['-map', '0:v'] + (['-map', '1:a', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k'] if a.wav else []) + ['-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-shortest', a.out]; P = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for i, c in enumerate(C):   # one calm push, aimed at the eyes
    u = i / max(1, N - 1); z = 1 + (a.push - 1) * (u * u * (3 - 2 * u)); k = W / w * z; M = np.array([[k, 0, W * ex - w * ex * k], [0, k, H * ey - h * ey * k]], 'f'); x = cv2.warpAffine(c, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT); x = x + .35 * (x - cv2.GaussianBlur(x, (0, 0), 1.3)); P.stdin.write((np.clip(x, 0, 1) * 255 + .5).astype('u1').tobytes())
P.stdin.close(); P.wait(); print('film', a.out, '%d frames at %g' % (N, fps), 'from', len(F), 'of', n)
