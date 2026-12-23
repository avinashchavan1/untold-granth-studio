"""Surya Dev, realistic version (Dec 23 2026), in exactly Karna's finish; his approved look (surya_a): golden skin, red and gold, the crown of sun rays, pearls, a curled moustache.
A face of his own (owner, Dec 23 2026: "arjuna and surya dev looking same"): a father and a king, broad and full, a square jaw, large open honey-coloured eyes under high arched brows, a wide nose, full lips, a great curled moustache, long warm-brown hair."""
import os
from real import *
from look3 import *
FACE = [
    ('LR:eyes/{}-eye-scale-incr', 1), ('LR:eyes/{}-eye-trans-in', 0.4), ('LR:eyes/{}-eye-trans-out', 0.28), ('LR:eyes/{}-eye-push1-out', 1), ('LR:eyes/{}-eye-push2-out', 0.75), ('LR:eyes/{}-eye-height1-incr', 0.35), ('LR:eyes/{}-eye-height2-incr', 0.71),
    ('LR:eyes/{}-eye-height3-incr', 0.59), ('LR:eyes/{}-eye-corner1-down', 0.05), ('LR:eyes/{}-eye-corner2-up', 0.16), ('nose/nose-greek-incr', 0.29), ('nose/nose-width3-incr', 0.21), ('nose/nose-nostrils-width-incr', 0.22), ('nose/nose-point-down', 0.4),
    ('nose/nose-scale-depth-incr', 0.16), ('nose/nose-scale-vert-decr', 0.07), ('nose/nose-trans-forward', 0.18), ('nose/nose-septumangle-incr', 0.14), ('nose/nose-base-up', 0.09), ('eyebrows/eyebrows-trans-forward', 0.26), ('mouth/mouth-scale-horiz-decr', 0.14),
    ('mouth/mouth-trans-up', 0.16), ('mouth/mouth-trans-forward', 0.04), ('head/head-scale-horiz-decr', 0.03), ('chin/chin-height-incr', 0.18), ('chin/chin-prominent-incr', 0.27), ('chin/chin-prognathism-incr', 0.21), ('head/head-square', 0.45),
    ('LR:cheek/{}-cheek-volume-incr', 0.35), ('head/head-fat-incr', 0.2), ('neck/neck-scale-horiz-incr', 0.45), ('mouth/mouth-lowerlip-volume-incr', 0.4), ('mouth/mouth-upperlip-volume-incr', 0.25)]
def surya_real():
    s = Body(dict(gender=1.0, age=.72, muscle=.92, weight=.60, proportions=.95, height=.64, cupsize=.5, firmness=.5, race=dict(asian=0.0, caucasian=.80, african=.20)), FACE + [('torso/torso-vshape-incr', .5), ('LR:arms/{}-upperarm-shoulder-muscle-incr', .6), ('LR:arms/{}-upperarm-muscle-incr', .45), ('LR:arms/{}-lowerarm-muscle-incr', .35), ('torso/torso-muscle-pectoral-incr', .6), ('torso/torso-muscle-dorsi-incr', .4), ('stomach/stomach-tone-incr', .8)], tone='#c98f52', keep=.75, hair='long01', brow='eyebrow006', stubble=0.0)
    s.browfit = dict(arch=1.25, wide=1.15); s.crownz = .053; s.fuller = 1.10; slim(s, .0030); e = s.co[13360]; soften(s, [(e.x + .004, e.y, e.z - .011), (e.x + .012, e.y, e.z - .014)], r=.008); muscles(s, 2.1, cap=.0085); seat(s); fold(s); fit(s); aperture(s); facemm(s)
    s.facecfg = dict(brow=dict(n=1050), stache=dict(n=2000, thick=1.55, reach=.0265, lift=.0130, curl=1.35, groove=.2), beard=dict(n=9000, lo=.0003, hi=.0008, k=.30), hair=dict(wave=2.4, n=160), haircol=(.90, .30, .28), beardcol=(.92, .28, .30), iris=dict(dark=(.016, .0060, .0020), mid=(.120, .050, .0100), warm=(.330, .150, .030)), look=dict(eyeBlink=.14, eyeSquint=.16, browDown=.04, browOuterUp=.04, mouthSmile=.50, cheekSquint=.12))
    tuck(s); skin(s, tone='#a06a33', red=.06, body=.95, oil=.30, lipc=(.74, .48, .46)); detail(s, age=.62, shade=.55); deepen(s); eyes(s); kit(s); kajal(s); wet(s); jewels(s)
    if not os.environ.get('HEAD'): rings(s); dhoti(s, '#a81812', '#e0a82c', .2); waist(s, '#f0a51e', low=.009); drape3(s, '#a60c16', zw=.046)
    garland(s, 'pearls', .03, .0046, s.kit['pearl'], .07, gem=s.kit['ruby']); garland(s, 'chain', .13, .0044, s.kit['gold'], .09, gem=s.kit['amber'])
    if os.environ.get('HEAD') != '2': crown(s, 'sun3')
    earrings(s, 'drop'); tilak_sun(s); moustache_real(s); brows(s); temple(s); s.eyebrows.hide_render = True; locks(s); s.cams = {'half': ((-.90, -3.00, 1.56), (0, -.02, 1.510), 60, .8), 'face': ((-.62, -1.95, 1.76), (0, -.05, 1.745), 92, .8)}; s.light = dict(k=.72, cards=.35, rim=.95); return finish(s, 1.0)
if __name__ == '__main__': run3(surya_real)
