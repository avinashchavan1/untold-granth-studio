"""Do people who stand stand still? wobble.py <poses folder> <tag> [shot_who ...]: reads posedump.py's poses (no rendering), counts for head, chest and hands how often they change direction and how far (pixels of 720x1280).
A calm gesture turns round once or twice; trembling = many small turns. Over 1.2 turns a second of more than .8 px = SHAKES (M22R, Dec 24 2026: "standing characters are just shaking for no reason")."""
import sys, os, glob, numpy as np
P, tag = sys.argv[1:3]; N = sys.argv[3:] or sorted(os.path.basename(f)[:-len(tag) - 5] for f in glob.glob('%s/*_%s.npz' % (P, tag))); bad = 0
def turns(x, th):   # direction changes bigger than th
    n = 0; d = 0; e = x[0]
    for v in x:
        if d >= 0 and v > e or d <= 0 and v < e: e = v; d = d or (1 if v > x[0] + th else -1 if v < x[0] - th else 0)
        elif abs(v - e) > th: n += d != 0; d = 1 if v > e else -1; e = v
    return n
for n in N:
    z = np.load('%s/%s_%s.npz' % (P, n, tag)); W, V, bn = z['W'], z['V'], list(z['bn']); o = []
    ft = [np.array([(np.tensordot(W[k], B, 1) @ V[k][:, :, None])[:, :, 0].mean(0) for B in z['B']]) for k in (np.flatnonzero(W[:, bn.index('foot.' + S)] > .4)[:20] for S in 'LR') if len(k)]
    mv = np.max([np.linalg.norm(np.gradient(a, axis=0), axis=1) * 60 for a in ft], 0) if ft else np.zeros(len(z['B'])); go = np.flatnonzero(mv > .06); a0 = go[-1] + 40 if len(go) and go[-1] < len(mv) - 80 else 0; T = (len(mv) - a0) / 60   # only from where the feet have stopped
    if len(go) and not a0: print('%-14s walks to the end' % n); continue
    for b in ('head', 'spine02', 'wrist.L', 'wrist.R'):
        k = np.flatnonzero(W[:, bn.index(b)] > .5)[:30]
        if not len(k): continue
        p = np.array([(np.tensordot(W[k], B, 1) @ V[k][:, :, None])[:, :, 0].mean(0) for B in z['B'][a0:]]); q = np.einsum('nij,nj->ni', z['PV'][a0:], np.c_[p, np.ones(len(p))]); x = (q[:, 0] / q[:, 3]) * 360; y = (q[:, 1] / q[:, 3]) * 640; r = max(turns(x, .8), turns(y, .8)) / T; o.append((b, r if r * T > 2 else 0.0))   # one or two turns are a gesture
    f = [b for b, r in o if r > 1.2]; bad += bool(f); print('%-14s' % n, '  '.join('%s %.1f' % (b, r) for b, r in o), 'turns a second (standing %.1f s)' % T, '  <- SHAKES' if f else 'calm')
sys.exit(bad > 0)
