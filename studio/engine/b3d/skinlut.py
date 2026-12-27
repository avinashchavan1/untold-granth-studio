"""Skin that came out too orange in a coloured light (M25, Dec 27 2026): a soft colour table for joined shots, nothing rendered again.
python3 skinlut.py make out.cube [target strength .66] [keep .50]          python3 skinlut.py apply table.cube <folder of joined shots> <new folder> [shots]
Only skin tones move (hue 8-31 degrees) and only as far as their colour is stronger than the approved faces (Karna, Krishna: .55-.64); gold, red cloth, sky and words stay.
cine_reel.py writes its shots without a colour label (bt601 numbers); the new files are proper bt709 with the label, so a phone shows what we checked.
Measure first: a cheek and a shoulder, strength = 1 - min / max of R, G, B."""
import sys, os, subprocess, numpy as np
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def table(c, target=.66, keep=.50):
    mx = c.max(-1); mn = c.min(-1); d = np.maximum(mx - mn, 1e-6); r, g, b = c[..., 0], c[..., 1], c[..., 2]
    hue = np.where(mx == r, 60 * (g - b) / d, np.where(mx == g, 120 + 60 * (b - r) / d, 240 + 60 * (r - g) / d)); sat = d / np.maximum(mx, 1e-6)
    w = ss(7, 14, hue) * (1 - ss(26, 31, hue)); over = np.maximum(sat - target, 0); knee = over * over / (over + .06)   # starts softly at the target
    ns = sat - w * knee * (1 - keep); L0 = c @ np.array([.30, .59, .11]); o = mx[..., None] - (mx[..., None] - c) * (ns / np.maximum(sat, 1e-6))[..., None]
    L1 = o @ np.array([.30, .59, .11]); return np.clip(o * (L0 / np.maximum(L1, 1e-6))[..., None], 0, 1)   # as light as before
if __name__ == '__main__':
    if sys.argv[1] == 'make':
        n = 65; x = np.linspace(0, 1, n); b, g, r = np.meshgrid(x, x, x, indexing='ij'); t = table(np.stack([r, g, b], -1), *map(float, sys.argv[3:])).reshape(-1, 3)
        open(sys.argv[2], 'w').write('LUT_3D_SIZE %d\n' % n + '\n'.join('%.5f %.5f %.5f' % tuple(v) for v in t) + '\n')
    else:
        cube, src, dst = sys.argv[2:5]; os.makedirs(dst, exist_ok=True); only = sys.argv[5].split(',') if len(sys.argv) > 5 else None
        for f in sorted(os.listdir(src)):
            sh = f[:-4]
            if not f.endswith('.mp4') or 'tmp' in f or (only and sh not in only) or os.path.exists(dst + '/' + f): continue
            t = dst + '/.' + f; subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-i', src + '/' + f, '-vf', 'scale=in_color_matrix=bt601:in_range=tv:flags=accurate_rnd+full_chroma_int,format=gbrp,lut3d=file=%s:interp=tetrahedral,scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p' % cube, '-an', '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'medium', '-crf', '10', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv', '-movflags', '+faststart', t]); os.replace(t, dst + '/' + f); print('skin', sh, flush=True)
