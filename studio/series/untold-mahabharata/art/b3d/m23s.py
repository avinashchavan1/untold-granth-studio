"""M23, the 10 s scene the owner checks before the full film: he is Arjuna, the bow is drawn, five arrows go through the hole, the target falls (47.23 to 57.23 s of the film)."""
from m23 import *
import m23 as _F
SHOTS = [c for c in _F.SHOTS if c['id'] in ('11', '12', '12b', '13')]; TOTAL = 57.23
for c in SHOTS: c['n'] = min(c['n'], int(round((TOTAL - c['at']) * FPS)) + 1)   # the last shot is cut off where the scene ends: no picture is made that nobody sees
