"""Shri Krishna, realistic version (Dec 23 2026), in exactly Karna's finish; his approved look (krishna_a): deep blue skin, yellow pitambara, red silk over the chest, gold crown with a peacock feather, a garland of forest flowers, the flute.
A young face solved from measurements of Indian men (facefit.py): a soft oval, long lotus eyes half lowered, high thin brows, a small nose, full lips; clean-shaven, a quiet smile. Calm above all (owner, Dec 23 2026: "does not have the calm and divine feeling"): even, softly lit skin without patches, no hard shine."""
import os
from real import *
from look3 import *
from props3 import *
FACE = [
    ('LR:eyes/{}-eye-scale-incr', 1), ('LR:eyes/{}-eye-trans-in', 0.21), ('LR:eyes/{}-eye-trans-out', 0.5), ('LR:eyes/{}-eye-push1-out', 1), ('LR:eyes/{}-eye-push2-out', 0.75), ('LR:eyes/{}-eye-height1-incr', 0.22), ('LR:eyes/{}-eye-height2-incr', 0.29),
    ('LR:eyes/{}-eye-height3-incr', 0.11), ('LR:eyes/{}-eye-corner1-up', 0.14), ('LR:eyes/{}-eye-corner2-down', .22), ('nose/nose-hump-incr', 0.29), ('nose/nose-width3-decr', 0.17), ('nose/nose-nostrils-width-decr', 0.16), ('nose/nose-point-down', 0.18),
    ('nose/nose-scale-depth-incr', .26), ('nose/nose-scale-vert-decr', 0.25), ('nose/nose-trans-down', 0.33), ('nose/nose-septumangle-decr', 0.06), ('nose/nose-base-up', 0.16), ('mouth/mouth-scale-horiz-decr', .58), ('mouth/mouth-trans-up', 0.28),
    ('head/head-scale-horiz-decr', 0.3), ('head/head-fat-decr', 0.3), ('chin/chin-height-decr', 0.13), ('chin/chin-prominent-incr', 0.24), ('chin/chin-prognathism-incr', 0.19), ('head/head-oval', 0.55), ('head/head-round', 0.15),
    ('LR:cheek/{}-cheek-volume-incr', 0.4), ('mouth/mouth-lowerlip-volume-incr', .36), ('mouth/mouth-upperlip-volume-incr', 0.22), ('mouth/mouth-cupidsbow-incr', 0.3), ('mouth/mouth-angles-up', 0.22), ('nose/nose-point-width-decr', 0.45)]
OLD = os.environ.get('KRISHNA_BODY') == 'old'   # lean and natural since Dec 26 2026 (the owner wanted the same for Arjuna); the face is untouched
def krishna_real():
    s = Body(dict(gender=.90, age=.45, muscle=.74, weight=.54, proportions=.97, height=.60, cupsize=.5, firmness=.5, race=dict(asian=0.0, caucasian=.80, african=.20)), FACE + ([('torso/torso-vshape-incr', .45), ('LR:arms/{}-upperarm-shoulder-muscle-incr', .35), ('torso/torso-muscle-pectoral-incr', .35), ('stomach/stomach-tone-incr', .5)] if OLD else [('torso/torso-vshape-incr', .12), ('LR:arms/{}-upperarm-muscle-decr', .30), ('torso/torso-muscle-pectoral-decr', .15), ('stomach/stomach-tone-incr', .15)]), tone='#4a78c0', keep=.6, hair='long01', brow='eyebrow006', stubble=0.0)
    s.browfit = dict(arch=1.10, tilt=-.0016, wide=.80); s.crownz = .047; s.fuller = 1.12; slim(s, .0025); e = s.co[13360]; soften(s, [(e.x + .004, e.y, e.z - .011), (e.x + .012, e.y, e.z - .014)], r=.008); muscles(s, 1.5 if OLD else .4); seat(s); fold(s); fit(s); aperture(s); facemm(s)
    s.facecfg = dict(brow=dict(n=1200, thick=1.12), stache=None, beard=None, hair=dict(wave=2.6, wisps=18), haircol=(1.0, .06, .24), beardcol=(1.0, .06, .24), iris=dict(dark=(.010, .0036, .0015), mid=(.070, .0225, .0056), warm=(.170, .060, .015)), look=dict(eyeBlink=.10, eyeSquint=.03, mouthSmile=.50, cheekSquint=.03, browDown=0, browInnerUp=.16))
    tuck(s); skin(s, tone='#3e64a6', keep=.20, red=.05, oil=.12, lipc=(5.2, .46, .17)); p = s.skinmat.node_tree.nodes['Principled BSDF']; p.inputs['Subsurface Radius'].default_value = (.42, .50, 1.0)   # light under blue skin stays blue
    detail(s, age=0, shade=.12); deepen(s, red=(.12, .13, .34)); eyes(s); kit(s); kajal(s, k=.92, wide=.85); wet(s); jewels(s)
    if not os.environ.get('HEAD'): rings(s); dhoti(s, '#ffc41c', '#b3101c', .12); waist(s, '#b3101c', belt=True, low=.009); drape3(s, '#b00e1c', zw=.030, w=.150); bansuri(s, c=(-.120, .070))
    garland(s, 'pearls', .02, .0046, s.kit['pearl'], .07, gem=s.kit['ruby']); garland(s, 'chain', .10, .0044, s.kit['gold'], .09, gem=s.kit['green']); vanamala(s, R=.0200)
    if os.environ.get('HEAD') != '2': crown(s); feather3(s)
    earrings(s); urdhva3(s); brows(s); temple(s); s.eyebrows.hide_render = True; locks(s); s.cams = {'half': ((-.90, -3.00, 1.60), (0, -.02, 1.560), 58, .8), 'face': ((-.62, -1.95, 1.76), (0, -.05, 1.735), 90, .8)}; s.light = dict(k=.80, key=1.3, cards=.50); return finish(s, 1.0)   # these cameras leave room for the feather
if __name__ == '__main__': run3(krishna_real)
