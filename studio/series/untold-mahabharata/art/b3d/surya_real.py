"""Surya Dev, realistic version (Dec 23 2026), in exactly Karna's finish; his approved look (surya_a): golden skin, red and gold, the crown of sun rays, pearls, a curled moustache.
A father's face: solved like Karna's from measurements of Indian men (facefit.py), a little broader and longer, older, clean-shaven under a fuller moustache."""
import os
from real import *
from look3 import *
FACE = [
    ('LR:eyes/{}-eye-scale-incr', 1), ('LR:eyes/{}-eye-trans-in', .40), ('LR:eyes/{}-eye-trans-out', .39), ('LR:eyes/{}-eye-push1-out', 1), ('LR:eyes/{}-eye-push2-out', .75), ('LR:eyes/{}-eye-height1-incr', .26), ('LR:eyes/{}-eye-height2-incr', .47), ('LR:eyes/{}-eye-height3-incr', .35), ('LR:eyes/{}-eye-corner1-up', .03), ('LR:eyes/{}-eye-corner2-down', .20),
    ('nose/nose-greek-incr', .38), ('nose/nose-width3-incr', .08), ('nose/nose-nostrils-width-incr', .08), ('nose/nose-point-down', .48), ('nose/nose-scale-depth-incr', .30), ('nose/nose-scale-vert-decr', .04), ('nose/nose-trans-forward', .29), ('nose/nose-septumangle-incr', .16), ('nose/nose-base-up', .06),
    ('eyebrows/eyebrows-trans-forward', .49), ('mouth/mouth-scale-horiz-decr', .58), ('mouth/mouth-trans-up', .18), ('mouth/mouth-trans-forward', .04), ('head/head-scale-horiz-decr', .26), ('head/head-diamond', .35), ('head/head-fat-decr', .30), ('chin/chin-height-incr', .25), ('chin/chin-prominent-incr', .28), ('chin/chin-prognathism-incr', .21), ('neck/neck-scale-horiz-incr', .25),
    ('mouth/mouth-lowerlip-volume-incr', .30), ('mouth/mouth-upperlip-volume-incr', .20), ('nose/nose-point-width-decr', .55), ('nose/nose-volume-decr', .10), ('LR:cheek/{}-cheek-bones-incr', .30)]
def surya_real():
    s = Body(dict(gender=1.0, age=.66, muscle=.95, weight=.52, proportions=.95, height=.64, cupsize=.5, firmness=.5, race=dict(asian=0.0, caucasian=.80, african=.20)), FACE + [('torso/torso-vshape-incr', .5), ('LR:arms/{}-upperarm-shoulder-muscle-incr', .6), ('LR:arms/{}-upperarm-muscle-incr', .45), ('LR:arms/{}-lowerarm-muscle-incr', .35), ('torso/torso-muscle-pectoral-incr', .6), ('torso/torso-muscle-dorsi-incr', .4), ('stomach/stomach-tone-incr', .8)], tone='#c98f52', keep=.75, hair='long01', brow='eyebrow006', stubble=0.0)
    s.crownz = .053; s.fuller = 1.10; slim(s, .0030); e = s.co[13360]; soften(s, [(e.x + .004, e.y, e.z - .011), (e.x + .012, e.y, e.z - .014)], r=.008); muscles(s, 2.1, cap=.0085); seat(s); fold(s); fit(s); aperture(s); facemm(s)
    s.facecfg = dict(brow=dict(n=1050), stache=dict(n=1250, thick=1.10, reach=.0225, lift=.0165, curl=.55, groove=.3), beard=dict(n=9000, lo=.0003, hi=.0008, k=.30), hair=dict(wave=2.2), haircol=(1.0, .06, .24), beardcol=(1.0, .08, .26), iris=dict(dark=(.016, .0060, .0020), mid=(.088, .031, .0072), warm=(.215, .083, .018)), look=dict(eyeBlink=.10, eyeSquint=.12))
    tuck(s); skin(s, tone='#a06a33', red=.06, body=.95, oil=.30, lipc=(.74, .48, .46)); detail(s, age=.62, shade=.55); deepen(s); eyes(s); kit(s); kajal(s); wet(s); jewels(s)
    if not os.environ.get('HEAD'): rings(s); dhoti(s, '#a81812', '#e0a82c', .2); waist(s, '#f0a51e', low=.009); drape3(s, '#a60c16', zw=.046)
    garland(s, 'pearls', .03, .0046, s.kit['pearl'], .07, gem=s.kit['ruby']); garland(s, 'chain', .13, .0044, s.kit['gold'], .09, gem=s.kit['amber'])
    if os.environ.get('HEAD') != '2': crown(s, 'sun3')
    earrings(s, 'drop'); tilak_sun(s); moustache_real(s); brows(s); temple(s); s.eyebrows.hide_render = True; locks(s); s.cams = {'half': ((-.90, -3.00, 1.56), (0, -.02, 1.510), 60, .8), 'face': ((-.62, -1.95, 1.76), (0, -.05, 1.745), 92, .8)}; return finish(s, 1.0)
if __name__ == '__main__': run3(surya_real)
