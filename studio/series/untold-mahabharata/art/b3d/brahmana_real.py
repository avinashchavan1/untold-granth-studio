"""The old brahmin of M22 (Indra Dev in disguise), realistic version (Dec 23 2026), in exactly Karna's finish: white hair combed into a topknot, long white beard, saffron cloth without gold, rudraksha beads, three lines of ash on the forehead.
An old man's face solved from measurements of Indian men (facefit.py): long nose, narrower tired eyes, deep lines."""
import os
from real import *
from look3 import *
from props3 import *
FACE = [
    ('LR:eyes/{}-eye-scale-incr', 1), ('LR:eyes/{}-eye-trans-in', .40), ('LR:eyes/{}-eye-trans-out', .50), ('LR:eyes/{}-eye-push1-out', 1), ('LR:eyes/{}-eye-push2-out', .75), ('LR:eyes/{}-eye-height1-incr', .09), ('LR:eyes/{}-eye-height2-incr', .21), ('LR:eyes/{}-eye-height3-incr', .20), ('LR:eyes/{}-eye-corner1-down', .07), ('LR:eyes/{}-eye-corner2-up', .26),
    ('nose/nose-greek-incr', .45), ('nose/nose-hump-incr', .25), ('nose/nose-width3-incr', .22), ('nose/nose-nostrils-width-incr', .23), ('nose/nose-point-down', .66), ('nose/nose-scale-depth-incr', .16), ('nose/nose-scale-vert-incr', .10), ('nose/nose-trans-forward', .35), ('nose/nose-trans-up', .37), ('nose/nose-septumangle-incr', .17), ('nose/nose-base-down', .17),
    ('eyebrows/eyebrows-trans-forward', .66), ('mouth/mouth-scale-horiz-decr', .61), ('mouth/mouth-trans-down', .42), ('mouth/mouth-trans-forward', .15), ('head/head-scale-horiz-decr', .05), ('head/head-fat-decr', .10), ('chin/chin-height-incr', .57), ('chin/chin-prominent-incr', .30), ('chin/chin-prognathism-incr', .23),
    ('LR:cheek/{}-cheek-bones-incr', .45), ('LR:cheek/{}-cheek-volume-decr', .35), ('head/head-age-incr', .45)]
def brahmana_real():
    s = Body(dict(gender=1.0, age=.86, muscle=.55, weight=.44, proportions=.75, height=.50, cupsize=.5, firmness=.5, race=dict(asian=0.0, caucasian=.80, african=.20)), FACE, tone='#a8704a', keep=.9, brow='eyebrow006', stubble=0.0)
    s.fuller = 1.04; s.crownz = .062; e = s.co[13360]; soften(s, [(e.x + .004, e.y, e.z - .011), (e.x + .012, e.y, e.z - .014)], r=.008); muscles(s, 1.7, cap=.006); seat(s); fold(s, hang=.0018, down=.0020); fit(s); aperture(s); facemm(s)
    white = (.030, .05, .30); s.facecfg = dict(brow=dict(n=900, thick=1.15), stache=dict(n=1700, thick=1.25, reach=.0200, lift=-.0200, curl=0, groove=.25), beard=dict(n=46000, lo=.0030, hi=.0078, lift=.45), hair=None, haircol=white, beardcol=white, iris=dict(dark=(.012, .0050, .0024), mid=(.055, .022, .0085), warm=(.135, .058, .022)), look=dict(eyeBlink=.20, eyeSquint=.22, mouthSmile=.16))
    skin(s, tone='#8a5f42', red=.12, oil=.16, lipc=(.80, .52, .50)); detail(s, age=1.45, shade=.85); deepen(s); eyes(s); kit(s, hair='#e8e2d6'); wet(s); jewels(s)
    dhoti(s, '#e06a10', '#a83e08', .09, False); waist(s, '#b8480c', belt=False, tails=False); s.zw = {'fan': 0, 'tail': 0}; drape3(s, '#ee7a12', zw=0, w=.24); seed = rudraksha()
    garland(s, 'mala', .09, .0078, seed, .085, 1.8); garland(s, 'mala2', .20, .0090, seed, .10, 1.8, gem=s.kit['ruby']); seedbands(s, seed)
    elder3(s); tripundra3(s); moustache_real(s); brows(s); s.eyebrows.hide_render = True; s.cams = {'half': ((-.90, -3.00, 1.40), (0, -.02, 1.345), 66, .8), 'face': ((-.62, -1.95, 1.64), (0, -.05, 1.605), 98, .8)}; return finish(s, 1.0)
if __name__ == '__main__': run3(brahmana_real)
