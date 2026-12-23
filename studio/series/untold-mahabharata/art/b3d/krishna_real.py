"""Shri Krishna, realistic version (Dec 23 2026), in exactly Karna's finish; his approved look (krishna_a): deep blue skin, yellow pitambara, red silk over the chest, gold crown with a peacock feather, a garland of forest flowers, the flute.
A young face solved from measurements of Indian men (facefit.py): large eyes, a finer nose, fuller lips, a soft chin; clean-shaven, a quiet smile."""
import os
from real import *
from look3 import *
from props3 import *
FACE = [
    ('LR:eyes/{}-eye-scale-incr', 1), ('LR:eyes/{}-eye-trans-in', .36), ('LR:eyes/{}-eye-trans-out', .50), ('LR:eyes/{}-eye-push1-out', 1), ('LR:eyes/{}-eye-push2-out', .75), ('LR:eyes/{}-eye-height1-incr', .35), ('LR:eyes/{}-eye-height2-incr', .59), ('LR:eyes/{}-eye-height3-incr', .39), ('LR:eyes/{}-eye-corner1-up', .09), ('LR:eyes/{}-eye-corner2-down', .56),
    ('nose/nose-hump-incr', .10), ('nose/nose-width3-decr', .07), ('nose/nose-nostrils-width-decr', .07), ('nose/nose-point-down', .33), ('nose/nose-scale-depth-incr', .35), ('nose/nose-scale-vert-decr', .26), ('nose/nose-trans-forward', .15), ('nose/nose-trans-down', .24), ('nose/nose-septumangle-incr', .12), ('nose/nose-base-up', .22),
    ('eyebrows/eyebrows-trans-forward', .25), ('mouth/mouth-scale-horiz-decr', .70), ('mouth/mouth-trans-up', .37), ('head/head-scale-horiz-decr', .30), ('head/head-diamond', .15), ('head/head-fat-incr', .15), ('chin/chin-height-decr', .50), ('chin/chin-prominent-incr', .05), ('chin/chin-prognathism-incr', .19),
    ('mouth/mouth-lowerlip-volume-incr', .18), ('mouth/mouth-angles-up', .45), ('mouth/mouth-upperlip-volume-incr', .08), ('mouth/mouth-cupidsbow-incr', .25), ('nose/nose-point-width-decr', .55), ('nose/nose-volume-decr', .10), ('LR:cheek/{}-cheek-bones-incr', .10), ('LR:cheek/{}-cheek-volume-incr', .60), ('head/head-oval', .35), ('head/head-round', .30)]
def krishna_real():
    s = Body(dict(gender=1.0, age=.50, muscle=.78, weight=.52, proportions=.97, height=.60, cupsize=.5, firmness=.5, race=dict(asian=0.0, caucasian=.80, african=.20)), FACE + [('torso/torso-vshape-incr', .45), ('LR:arms/{}-upperarm-shoulder-muscle-incr', .35), ('torso/torso-muscle-pectoral-incr', .35), ('stomach/stomach-tone-incr', .5)], tone='#4a78c0', keep=.6, hair='long01', brow='eyebrow006', stubble=0.0)
    s.crownz = .047; s.fuller = 1.12; slim(s, .0025); e = s.co[13360]; soften(s, [(e.x + .004, e.y, e.z - .011), (e.x + .012, e.y, e.z - .014)], r=.008); muscles(s, 1.5); seat(s); fold(s); fit(s); aperture(s); facemm(s)
    s.facecfg = dict(brow=dict(n=1200, thick=1.12), stache=None, beard=None, hair=dict(wave=2.0), haircol=(1.0, .06, .24), beardcol=(1.0, .06, .24), iris=dict(dark=(.010, .0036, .0015), mid=(.070, .0225, .0056), warm=(.170, .060, .015)), look=dict(eyeBlink=0, eyeSquint=.12, mouthSmile=.95, browDown=0, cheekSquint=.20, browInnerUp=.10))
    tuck(s); skin(s, tone='#28437a', red=.24, oil=.26, lipc=(4.6, .52, .50)); p = s.skinmat.node_tree.nodes['Principled BSDF']; p.inputs['Subsurface Radius'].default_value = (.42, .50, 1.0)   # light under blue skin stays blue
    detail(s, age=.05, shade=.45); deepen(s, red=(.12, .13, .34)); eyes(s); kit(s); kajal(s, k=.92, wide=.85); wet(s); jewels(s)
    if not os.environ.get('HEAD'): rings(s); dhoti(s, '#ffc41c', '#b3101c', .12); waist(s, '#b3101c', belt=True, low=.009); drape3(s, '#b00e1c', zw=.030, w=.150); bansuri(s, c=(-.120, .070))
    garland(s, 'pearls', .02, .0046, s.kit['pearl'], .07, gem=s.kit['ruby']); garland(s, 'chain', .10, .0044, s.kit['gold'], .09, gem=s.kit['green']); vanamala(s, R=.0200)
    if os.environ.get('HEAD') != '2': crown(s); feather3(s)
    earrings(s); urdhva3(s); brows(s); temple(s); s.eyebrows.hide_render = True; locks(s); s.cams = {'half': ((-.90, -3.00, 1.60), (0, -.02, 1.560), 58, .8), 'face': ((-.62, -1.95, 1.76), (0, -.05, 1.735), 90, .8)}; return finish(s, 1.0)   # these cameras leave room for the feather
if __name__ == '__main__': run3(krishna_real)
