"""Gate 7 of the make-3d-reel skill: a new face is judged INSIDE the film's own light beside an approved person, before the owner sees it (Arjuna looked fine in the studio light and too dark in the film, Dec 26 2026).
One full-size picture per light, new person left, approved person right, on the real place:
  LOOK=ashwatthama python3 engine/b3d/cine3.py lookcheck ashwatthama <out>      LOOK=ashwatthama python3 engine/b3d/cine3.py lookcheck karna <out>      (who stands beside him: BESIDE=karna)
  LOOK=ashwatthama python3 engine/b3d/cine_set.py lookcheck <out>               then cine_still.py lookcheck <out> <stills> 0,1,2   (second 0 = dusk, 1 = night, 2 = dawn)"""
import os, importlib.util
from m25 import LIGHT
FPS, TOTAL, LINES, CALM = 30, 3.0, [], False; NEW, OLD = os.environ.get('LOOK', 'ashwatthama'), os.environ.get('BESIDE', 'karna')
OWN = ('karna', 'krishna', 'arjuna', 'surya', 'brahmana', 'gandhari'); PEOPLE = {w: w for w in (NEW, OLD) if w not in OWN}   # OWN = people with a builder file of their own
def shots():
    import acting; from cine3 import Route
    acting.G.update(side=((.22, -.05, -1), (.05, -.10, -1), (0, -.12, -1), (-1, -.1, 0), 24)); arms = {'R': [(0, 'side')], 'L': [(0, 'side')]}
    W = lambda who, x, m: dict(who=who, route=Route([(0, (x, 0))], head=((0, 0),), T=(-2, 4)), arms=arms, mood=[(0, m)], look=[(0, (.1, -3.2, 1.66))], blinks=(9,), seed=5, wide=.03, curl=20)
    return [dict(id=i, at=float(k), dur=1.0, n=1, every=1, set=p, light=l, stop=2.6, cam=dict(loc=[(0, (.05, -3.3, 1.62))], at=[(0, (.0, 0, 1.52))], lens=[(0, 44)], focus=(0, -.1, 1.6)), who=[W(NEW, -.27, 'calm'), W(OLD, .30, 'calm')]) for k, (i, p, l) in enumerate((('dusk', 'kuru_dusk', 'dusk'), ('night', 'kuru_night', 'night'), ('dawn', 'kuru_dawn', 'dawn')))]
def moment(s, who, c, q, t):
    import real; real.tophair(s, getattr(s, 'knotted', 0) == 0); real.stick(s)
if importlib.util.find_spec('bpy'): SHOTS = shots()
