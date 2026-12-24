"""Check every walk and stand of a 3D film in seconds, before anything is rendered: movecheck.py <film module>
For each person in each shot: how far his feet turn away from the way he faces (more than 45 degrees, or faster than 200 degrees a second = a knee will flip and drag the skirt), how wide and long his steps are
(side 10-20 cm; under 8 cm = he walks on one line). FAULT marks what must be looked at (feet may turn far in a real turn on the spot)."""
import sys, math, importlib, numpy as np
A_ = sys.argv[1:]; sys.argv = sys.argv[:1]; M = importlib.import_module(A_[0]); bad = 0
for c in M.SHOTS:
    for q in c['who']:
        R = q['route']; T = np.arange(0, c['n'] / M.FPS, 1 / 60)
        if not getattr(R, 'cap', 0): continue
        for S_ in 'LR':
            y = np.array([R.foot(S_, t)[1] - R.place(t)[1] for t in T]); y = (y + 180) % 360 - 180; v = np.abs(np.diff(y)) * 60; f = np.abs(y).max() > 45 or v.max() > 200; bad += f
            print('%-4s%-9s %s foot %4.0f to %3.0f deg, fastest %4.0f deg/s at %.2f s %s' % (c['id'], q['who'], S_, y.min(), y.max(), v.max(), T[v.argmax()], 'FAULT?' if f else ''))
        ev = sorted((x[0], S_, x[2]) for S_ in 'LR' for x in R.F[S_]['rest'] if 0 <= x[0] <= T[-1])
        for (t0, a, p0), (t1, b, p1) in zip(ev, ev[1:]):
            if a == b: continue
            h = math.radians(R.at(t1)[1]); d = np.array(p1) - p0; side = abs(d @ [math.cos(h), math.sin(h)]) * 100; print('     step at %.2f s: %.0f cm forward, %.0f cm apart, %.2f s long %s' % (t1, d @ [math.sin(h), -math.cos(h)] * 100, side, t1 - t0, 'FAULT? on one line' if side < 8 else ''))
print('to look at:', bad)
