"""Arjuna, realistic version (Dec 23 2026), in exactly Karna's finish; his approved look (arjuna_b, picture A): darker skin, carved gold armour, royal blue silk with a broad gold border, the tall crown with a toothed fan,
a full straight moustache, the Gandiva. The great sun on the plate is Karna's alone: Arjuna's armour carries leaf-work. A face of his own (owner, Dec 23 2026: "arjuna and surya dev looking same"): young, lean and long, hollow cheeks under high bones, a long straight nose, narrow deep-set eyes under low straight brows, short curls."""
import os
from real import *
from look3 import *
from props3 import *
FACE = [
    ('LR:eyes/{}-eye-scale-incr', 1), ('LR:eyes/{}-eye-trans-in', 0.11), ('LR:eyes/{}-eye-trans-out', 0.31), ('LR:eyes/{}-eye-push1-out', 1), ('LR:eyes/{}-eye-push2-out', 0.75), ('LR:eyes/{}-eye-height1-incr', 0.15), ('LR:eyes/{}-eye-height2-incr', 0.2),
    ('LR:eyes/{}-eye-height3-incr', 0.06), ('LR:eyes/{}-eye-corner1-up', 0.1), ('LR:eyes/{}-eye-corner2-down', 0.65), ('nose/nose-greek-incr', 0.39), ('nose/nose-width3-decr', 0.13), ('nose/nose-nostrils-width-decr', 0.13), ('nose/nose-point-down', 0.55),
    ('nose/nose-scale-depth-incr', 0.48), ('nose/nose-scale-vert-incr', 0.18), ('nose/nose-trans-forward', 0.28), ('nose/nose-trans-up', 0.1), ('nose/nose-volume-incr', 0.18), ('nose/nose-septumangle-incr', 0.12), ('nose/nose-curve-convex', 0.03),
    ('nose/nose-base-down', 0.18), ('eyebrows/eyebrows-trans-forward', 0.86), ('mouth/mouth-scale-horiz-decr', 0.71), ('mouth/mouth-trans-down', 0.14), ('head/head-scale-horiz-decr', 0.3), ('head/head-diamond', 0.35), ('head/head-fat-decr', 0.3),
    ('chin/chin-height-incr', 0.43), ('chin/chin-prominent-incr', 0.4), ('chin/chin-prognathism-incr', 0.31), ('head/head-rectangular', 0.35), ('LR:cheek/{}-cheek-volume-decr', 0.45), ('LR:cheek/{}-cheek-bones-incr', 0.45), ('chin/chin-bones-incr', 0.4),
    ('neck/neck-scale-horiz-incr', 0.25), ('mouth/mouth-lowerlip-volume-incr', 0.22), ('nose/nose-point-width-decr', 0.55)]
def arjuna_real():
    s = Body(dict(gender=1.0, age=.54, muscle=.95, weight=.44, proportions=.95, height=.64, cupsize=.5, firmness=.5, race=dict(asian=0.0, caucasian=.76, african=.24)), FACE + [('torso/torso-vshape-incr', .55), ('LR:arms/{}-upperarm-shoulder-muscle-incr', .5)], tone='#8a5a3c', keep=.75, hair='long01', brow='eyebrow006', stubble=.20)
    s.browfit = dict(arch=.35, tilt=.0050, wide=1.15); s.crownz = .053; s.zsolid = True; s.engrave = {'plate': (.86, .0020), 'yoke': (.70, .0015)}; s.padstep = .0014; s.fuller = 1.10; slim(s, .0025); e = s.co[13360]; soften(s, [(e.x + .004, e.y, e.z - .011), (e.x + .012, e.y, e.z - .014)], r=.008); seat(s); fold(s); fit(s); aperture(s); facemm(s)
    s.facecfg = dict(brow=dict(n=1500), stache=dict(n=1500, thick=1.32, reach=.0110, lift=-.0008, curl=0, groove=.4), beard=dict(n=40000, lo=.0006, hi=.0020, k=.6), hair=dict(wave=1.9, long=.72, wisps=14), haircol=(1.0, .06, .24), beardcol=(1.0, .08, .26), iris=dict(dark=(.010, .0036, .0015), mid=(.060, .0190, .0050), warm=(.150, .052, .013)), look=dict(eyeBlink=.12, eyeSquint=.30, browDown=.42, mouthSmile=.10))
    tuck(s); skin(s, tone='#6d4a34', red=.06, oil=.26, lipc=(.74, .48, .48)); detail(s, age=.45, shade=.60); deepen(s); eyes(s); kit(s); kajal(s); wet(s); jewels(s)
    if not os.environ.get('HEAD'):
        kavacha(s, '#14307e', None, 'scroll'); print('collar under the plate:', under(s)); rings(s, armlet=False, wrists=()); dhoti(s, '#1b45b4', '#e0a82c', .2); waist(s, '#d9a02a', low=.009)
        drape3(s, '#1d4fd2', w=.235, zw=.050, off=.017, on=('plate', 'yoke', 'pad', 'rim', 'curl', 'boss', 'lame', 'belt1', 'rivet')); gandiva3(s)
    if os.environ.get('HEAD') != '2': crown(s, 'mukut')
    earrings(s, 'drop'); tilak_real(s, r=.0058); moustache_real(s); brows(s); temple(s); s.eyebrows.hide_render = True; locks(s); s.cams = {'half': ((-.90, -3.00, 1.56), (0, -.02, 1.510), 60, .8), 'face': ((-.62, -1.95, 1.77), (0, -.05, 1.755), 92, .8)}; return finish(s, 1.0)
if __name__ == '__main__': run3(arjuna_real)
