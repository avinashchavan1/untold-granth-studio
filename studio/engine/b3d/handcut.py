"""Does an arm run out of the picture and look cut off? handcut.py <poses folder> <tag> [shot_who ...]: reads posedump.py's poses (no rendering).
HAND CUT = the elbow is in the picture, the hand is not, and the arm is not simply hanging down (M24 shot 07, Dec 26 2026: the forearm looked like a stump for two seconds; nobody saw it before the full-quality render)."""
import sys, os, glob, numpy as np
P, tag = sys.argv[1:3]; N = sys.argv[3:] or sorted(os.path.basename(f)[:-len(tag) - 5] for f in glob.glob('%s/*_%s.npz' % (P, tag))); bad = 0
for n in N:
    z = np.load('%s/%s_%s.npz' % (P, n, tag)); bn = [str(b) for b in z['bn']]; V, W, PV, B = z['V'], z['W'], z['PV'], z['B']; o = []
    def at(names):   # middle of the skin that follows these bones, in every picture: in the world and in the picture (0..1)
        k = np.flatnonzero(W[:, [bn.index(b) for b in names if b in bn]].sum(1) > .5)[:40]; p = np.array([(np.tensordot(W[k], b, 1) @ V[k][:, :, None])[:, :, 0].mean(0) for b in B]); q = np.einsum('nij,nj->ni', PV, np.c_[p, np.ones(len(p))]); return p, q[:, 0] / q[:, 3] / 2 + .5, .5 - q[:, 1] / q[:, 3] / 2
    for s in 'LR':
        e, ex, ey = at(['lowerarm01.' + s]); h, hx, hy = at(['wrist.' + s]); d = (h - e) / np.linalg.norm(h - e, axis=1, keepdims=True); inn = lambda x, y, m: (x > m) & (x < 1 - m) & (y > m) & (y < 1 - m)
        cut = inn(ex, ey, .0) & ~inn(hx, hy, .015) & (d[:, 2] > -.80); k = np.flatnonzero(cut)
        if len(k) > 12: o.append('%s HAND CUT pictures %d-%d (%d of %d)' % (s, k[0], k[-1], len(k), len(B)))
    bad += bool(o); print('%-14s' % n, ', '.join(o) or 'hands fine')
sys.exit(bad > 0)
