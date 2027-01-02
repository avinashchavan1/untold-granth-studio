"""The rough moving preview of a 3D film: small pictures of the places and the people laid over each other, with the real voices, the words under them (gate 1 of the make-3d-reel skill).
preview3.py <film module> <folder> <audio.mp3> <out.mp4>     the folder holds <shot>_set/ and <shot>_<who>/ rendered with RATE=10; pictures that are missing are taken from their nearest neighbour and counted"""
import sys, os, glob, subprocess, textwrap; ARG = sys.argv[1:]; sys.argv = sys.argv[:1]
import cv2, numpy as np, importlib
from PIL import Image, ImageDraw, ImageFont
M = importlib.import_module(ARG[0]); root, audio, out = ARG[1:4]; W, H = 540, 960
FONT = next(f for f in ('/System/Library/Fonts/Supplemental/Arial Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', *glob.glob('/usr/share/fonts/**/Liberation*Sans-Bold.ttf', recursive=True), *glob.glob('/usr/local/lib/python3*/*-packages/matplotlib/mpl-data/fonts/ttf/DejaVuSans-Bold.ttf')) if os.path.exists(f)); F1, F2 = ImageFont.truetype(FONT, 25), ImageFont.truetype(FONT, 15)
def load(d, n):
    have = {int(os.path.basename(f)[:4]): f for f in glob.glob(d + '/[0-9][0-9][0-9][0-9].png')}
    if not have: return None, n
    return (lambda i: cv2.imread(have[min(have, key=lambda k: abs(k - i))], -1)), n - len([k for k in have if k < n])
def unit(i): i = i.astype('f'); return i / (65535 if i.max() > 300 else 255)
def words(im, t, name):
    P = Image.fromarray(im[..., ::-1]); d = ImageDraw.Draw(P); l = next((l for l in M.LINES if l[4] <= t < l[4] + l[3] + .15), None)
    if l:
        L = textwrap.wrap(l[6], 34); k = int(len(L) * (t - l[4]) / (l[3] + .15)) // 2 * 2
        for j, x in enumerate(L[k:k + 2]): d.text((W / 2, 770 + 32 * j), x, font=F1, fill='white', stroke_width=3, stroke_fill='black', anchor='mm')
    d.text((10, 10), name, font=F2, fill='white', stroke_width=2, stroke_fill='black'); return np.asarray(P)[..., ::-1]
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '%dx%d' % (W, H), '-r', str(M.FPS), '-i', '-', '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
k = 0; gone = []
for c in M.SHOTS:
    N = c['n']; bg, m0 = load('%s/%s_set' % (root, c['id']), N); L = [(q['who'], *load('%s/%s_%s' % (root, c['id'], q['who']), N)) for q in reversed(c['who'])]; gone += [(c['id'], w, m) for w, m in [('place', m0)] + [(w, m) for w, _, m in L] if m]
    while k / M.FPS < c['at'] + c['dur'] - 1e-6:
        i = min(N - 1, int(round((k / M.FPS - c['at']) * M.FPS))); im = cv2.resize(unit(bg(i))[..., :3], (W, H), interpolation=cv2.INTER_AREA if bg(i).shape[0] > H else cv2.INTER_CUBIC) if bg else np.full((H, W, 3), .5, 'f')
        for w, f, _ in L:
            if f: a = unit(f(i)); a[..., :3] *= a[..., 3:]; a = cv2.resize(a, (W, H), interpolation=cv2.INTER_CUBIC); im = im * (1 - np.clip(a[..., 3:], 0, 1)) + a[..., :3]
        p.stdin.write(words((np.clip(im, 0, 1) * 255 + .5).astype('u1'), k / M.FPS, 'ROUGH PREVIEW  shot %s' % c['id']).tobytes()); k += 1
p.stdin.close(); p.wait(); print('%s: %d pictures, %.1f s; missing: %s' % (out, k, k / M.FPS, gone or 'none'))
