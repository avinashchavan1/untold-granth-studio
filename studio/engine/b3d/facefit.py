"""Finds the mix of MakeHuman face shapes that gives a face the measurements you ask for (owner, Dec 23 2026: Karna "looks like chinese, make it indian looking").
Why: by eye the first Karna had 24 mm eyes standing 43 mm apart; real Indian men have about 31 mm eyes, 33 mm apart. Never tune a face by eye alone: solve it, then look.
usage: B3D_HOME=... python3 facefit.py ['{"noseW": [35, 0.6]}'] ['{"race": {...}, "age": 0.6}']   -> prints the table and the FACE list for <who>_real.py
Goals are in mm (or degrees) at the raw mesh points, which sit a little inside the finished skin: raw eyeW 37.5 / gap 28.4 finish as 31 / 33 mm (check with sculpt3.facemm).
Sources: palpebral fissure of South Indian adults (PMC3482776), facial proportions of 100 men of North Indian origin (PMC4927427), facial anthropometry in Kerala (PMC10332907)."""
import sys, json, gzip
A_ = sys.argv[1:]; sys.argv = sys.argv[:1]
from base import *
from wear import *
PT = dict(en=13360, ex=7833, up=13352, lo=13370, n=132, g=234, prn=297, sn=343, ls=455, st=523, li=492, pg=5162, gn=5296, al=11673, ch=7302)   # landmarks: vertices of the MakeHuman base mesh
MAN = dict(eyeW=(37.5, .4), gap=(28.4, .5), eyeH=(12.4, .5), pupils=(63.5, .6), tilt=(3.6, 1.), bridge=(15.5, .8), brow=(5., 1.), tip=(19., .8), noseH=(53., 1.), noseW=(36., .6), nasolab=(101., 4.), mouthW=(52., 1.), faceW=(136., 1.), jawW=(106., 1.5), faceH=(122., 1.5), lipH=(19., 1.), chin=(49., 1.5), chinF=(7., 1.5))   # goal, and how many mm count as one step away from it
EYE = ['eye-scale-incr', 'eye-trans-in', 'eye-trans-out', 'eye-push1-in', 'eye-push1-out', 'eye-push2-in', 'eye-push2-out', 'eye-height1-incr', 'eye-height2-incr', 'eye-height3-incr', 'eye-corner1-down', 'eye-corner1-up', 'eye-corner2-up', 'eye-corner2-down', 'eye-epicanthus-out', 'eye-epicanthus-in']
NOSE = 'hump-incr greek-incr width1-decr width2-decr width3-decr width3-incr nostrils-width-decr nostrils-width-incr point-down point-up scale-depth-incr scale-vert-decr scale-vert-incr trans-forward trans-up trans-down volume-incr septumangle-decr septumangle-incr curve-convex base-up base-down'.split()
REST = ['eyebrows/eyebrows-trans-forward', 'eyebrows/eyebrows-trans-down'] + ['mouth/mouth-' + x for x in ('scale-horiz-decr', 'trans-up', 'trans-down', 'trans-forward')] + ['head/head-' + x for x in ('scale-horiz-decr', 'oval', 'invertedtriangular', 'diamond', 'rectangular', 'fat-decr')] + ['chin/chin-' + x for x in ('width-decr', 'width-incr', 'height-incr', 'height-decr', 'prominent-incr', 'bones-incr', 'prognathism-incr')] + ['LR:cheek/{}-cheek-bones-incr']
CAP = {'head/head-scale-horiz-decr': .30, 'head/head-invertedtriangular': .45, 'head/head-diamond': .35, 'head/head-fat-decr': .30, 'LR:eyes/{}-eye-trans-in': .4, 'LR:eyes/{}-eye-trans-out': .5, 'LR:eyes/{}-eye-push2-out': .75}   # beyond these a face turns gaunt or the lid leaves the ball
def delta(t, n):   # one MakeHuman shape as moves in Blender metres
    d = np.zeros((n, 3))
    for f in ([t[3:].format('l'), t[3:].format('r')] if t.startswith('LR:') else [t]):
        for l in gzip.open(os.path.join(CORE, 'targets', f + '.target.gz'), 'rt'):
            if l[0] != '#' and l.strip(): a = l.split(); d[int(a[0])] += (float(a[1]) * .1, -float(a[3]) * .1, float(a[2]) * .1)
    return d
def measure(p):
    L = lambda a, b: np.linalg.norm(p[a] - p[b]); u = p['prn'] - p['sn']; v = p['ls'] - p['sn']
    return dict(eyeW=L('en', 'ex'), gap=2 * p['en'][0], eyeH=p['up'][2] - p['lo'][2], pupils=2 * p['eye'][0], tilt=np.degrees(np.arctan2(p['ex'][2] - p['en'][2], p['ex'][0] - p['en'][0])), bridge=p['en'][1] - p['n'][1], brow=p['n'][1] - p['g'][1], tip=p['sn'][1] - p['prn'][1], noseH=p['n'][2] - p['sn'][2], noseW=2 * p['al'][0], nasolab=np.degrees(np.arccos(np.clip(u @ v / np.linalg.norm(u) / np.linalg.norm(v), -1, 1))),
        mouthW=2 * p['ch'][0], faceW=2 * p['zy'][0], jawW=2 * p['go'][0], faceH=p['n'][2] - p['gn'][2], lipH=p['sn'][2] - p['st'][2], chin=p['st'][2] - p['gn'][2], chinF=p['pg'][1] - p['ls'][1])
def solve(goal={}, macro={}, base={}, lam=.5, show=True, cap={}):   # cap = {shape: most of it allowed}. THE SAME 15 SHAPES STOOD AT FULL FOR EVERYBODY (owner, Jan 2 2027: "you still re used karna face"): a lead takes the common ones away with cap
    """returns the list for Body(targets=...). base = shapes that give this person a character of their own (head-square, cheek-volume...): they stay as given and the measurements are solved around them.
    Two people must never share one set of goals: Arjuna and Surya Dev once did, and the owner saw one face in two colours"""
    s = Body({**dict(gender=1.0, age=.585, muscle=.8, weight=.52, proportions=.9, height=.62, cupsize=.5, firmness=.5, race=dict(asian=0.0, caucasian=.80, african=.20)), **macro}, [], hair=None); C = np.array([tuple(v) for v in s.co]); n = len(C); G = {**MAN, **{k: tuple(v) for k, v in goal.items()}}; ez = C[PT['up'], 2]; ear = {i for i, w in enumerate(s.W) if s.gi['ears'] in w}
    pick = lambda f: max((i for i in s.bidx if i not in ear and C[i, 0] > 0 and f(C[i])), key=lambda i: C[i, 0]); P = {**PT, 'zy': pick(lambda p: abs(p[2] - ez + .030) < .012 and -.085 < p[1] < -.055), 'go': pick(lambda p: abs(p[2] - ez + .085) < .007 and p[1] < -.045)}
    T = ['LR:eyes/{}-' + e for e in EYE] + ['nose/nose-' + e for e in NOSE] + REST; hel = [i for i, w in enumerate(s.W) if s.gi['helper-l-eye'] in w]; K = list(P); at = lambda M: np.vstack([M[[P[k] for k in K]], M[hel].mean(0)[None]]) * 1000; X = at(C + sum((delta(t, n) * w for t, w in base.items()), np.zeros((n, 3)))); D = np.array([at(delta(t, n)) for t in T]); ks = list(G); M_ = lambda w: measure(dict(zip(K + ['eye'], X + np.tensordot(w, D, 1))))
    res = lambda w: (lambda m: np.array([(m[k] - G[k][0]) / G[k][1] for k in ks]))(M_(w)); ub = np.array([cap.get(t, CAP.get(t, 1.0)) for t in T]); w = np.minimum(np.full(len(T), .05), ub); E_ = np.eye(len(T)) * 1e-4
    for _ in range(400):   # least squares with every shape between 0 and its cap, as little of each as possible
        r = res(w); J = np.array([(res(w + e) - r) / 1e-4 for e in E_]).T; H = J.T @ J + np.eye(len(T)) * (lam + 1e-3); g = J.T @ r + lam * w; free = ~(((w <= 0) & (g > 0)) | ((w >= ub) & (g < 0))); st = np.zeros_like(w); st[free] = -np.linalg.solve(H[np.ix_(free, free)], g[free]); nw = np.clip(w + .5 * st, 0, ub); done = abs(nw - w).max() < 1e-5; w = nw
        if done: break
    solve.last = {k: float(v) for k, v in M_(w).items()}
    if show: a, b = M_(w * 0), M_(w); print('%-9s %8s %8s %8s' % ('', 'plain', 'goal', 'solved')); [print('%-9s %8.1f %8.1f %8.1f' % (k, a[k], G[k][0], b[k])) for k in ks]
    out = {t: round(float(v), 2) for t, v in zip(T, w) if v > .03}; [out.__setitem__(t, round(min(1.0, out.get(t, 0) + v), 2)) for t, v in base.items()]; return list(out.items())
if __name__ == '__main__': clear(); print('FACE =', solve(*[json.loads(a) for a in A_[:3]]))
