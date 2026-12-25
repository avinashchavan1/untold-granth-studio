"""Karna, realistic version (owner, Dec 22 2026). Same costume as karna.py; face with natural proportions, real skin, eyes and hair.
Dec 23 2026 ("make it indian looking, his eyes and face"): the face is solved from measurements of real Indian men (eye 31 mm wide, 33 mm between the eyes, high bridge);
kajal, thick black brows, a full moustache with lifted ends and the round sun tilak come from the owner's own Karna picture."""
import os; os.environ.setdefault('KARNA', 'red')
from real import *
from karna import *
from look3 import *
FACE = [
        ('LR:eyes/{}-eye-scale-incr', 1), ('LR:eyes/{}-eye-trans-in', .40), ('LR:eyes/{}-eye-trans-out', .49), ('LR:eyes/{}-eye-push1-out', 1), ('LR:eyes/{}-eye-push2-out', .75),
        ('LR:eyes/{}-eye-height1-incr', .24), ('LR:eyes/{}-eye-height2-incr', .44), ('LR:eyes/{}-eye-height3-incr', .32), ('LR:eyes/{}-eye-corner1-up', .03), ('LR:eyes/{}-eye-corner2-down', .22),
        ('nose/nose-hump-incr', .09), ('nose/nose-greek-incr', .22), ('nose/nose-width3-incr', .04), ('nose/nose-nostrils-width-incr', .04), ('nose/nose-point-down', .34), ('nose/nose-scale-depth-incr', .32),
        ('nose/nose-scale-vert-decr', .15), ('nose/nose-trans-forward', .21), ('nose/nose-trans-down', .08), ('nose/nose-septumangle-incr', .14), ('nose/nose-base-up', .14),
        ('eyebrows/eyebrows-trans-forward', .43), ('mouth/mouth-scale-horiz-decr', .63), ('mouth/mouth-trans-up', .24), ('head/head-scale-horiz-decr', .30), ('head/head-diamond', .35),
        ('head/head-fat-decr', .30), ('chin/chin-height-incr', .12), ('chin/chin-prominent-incr', .25), ('chin/chin-prognathism-incr', .19), ('neck/neck-scale-horiz-incr', .20),
        ('mouth/mouth-lowerlip-volume-incr', .30), ('mouth/mouth-upperlip-volume-incr', .20), ('nose/nose-point-width-decr', .60), ('nose/nose-volume-decr', .15), ('LR:cheek/{}-cheek-bones-incr', .25), ('LR:cheek/{}-cheek-volume-decr', .08)]   # found by the solver, see sculpt3.INDIAN_MAN
def karna_real():
    s = Body(dict(gender=1.0, age=0.585, muscle=0.8, weight=0.52, proportions=0.9, height=0.62, cupsize=0.5, firmness=0.5, race=dict(asian=0.0, caucasian=0.80, african=0.20)),
        FACE + [('torso/torso-vshape-incr', 0.4), ('LR:arms/{}-upperarm-shoulder-muscle-incr', 0.4)], tone='#b5825a', keep=0.75, hair='long01', brow='eyebrow006', stubble=0.42)
    s.plain = 1; s.crownz = 0.053; s.padstep = .0014; s.drape = 1; s.fuller = 1.10; slim(s, .0035); e = s.co[13360]; soften(s, [(e.x + .004, e.y, e.z - .011), (e.x + .012, e.y, e.z - .014)], r=.008); seat(s); fold(s); fit(s); aperture(s); facemm(s)
    s.facecfg = dict(brow=dict(n=1000), stache=dict(n=950, thick=1.06, reach=.0150, lift=.0050, curl=1.25), beard=dict(n=56000, lo=.0020, hi=.0058), hair=dict(wave=1.7), haircol=(1.0, .06, .24), beardcol=(.97, .12, .28),
        iris=dict(dark=(.010, .0036, .0015), mid=(.072, .0225, .0056), warm=(.175, .060, .015)), look=dict(eyeBlink=.14, eyeSquint=.12))
    tuck(s); skin(s, tone='#815d44', red=.07, oil=.22, lipc=(.76, .50, .50)); detail(s, age=.38, shade=.62); deepen(s); eyes(s); kit(s); kajal(s); wet(s); jewels(s)
    if not os.environ.get('HEAD'): kavacha(s); print('collar under the plate:', under(s)); rings(s, armlet=False, wrists=()); dhoti(s, '#9c1626', '#6c0c18'); waist(s, '#a01626'); cape(s, '#9c1424')
    if os.environ.get('HEAD') != '2': crown(s)
    earrings(s); tilak_sun(s); moustache_real(s); brows(s); temple(s); s.eyebrows.hide_render = True; locks(s); return finish(s, 1.0)
if __name__ == '__main__': run3(karna_real)
