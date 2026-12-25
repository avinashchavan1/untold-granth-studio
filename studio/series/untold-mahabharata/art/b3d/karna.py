"""Karna in 3D. Approved colours kept: wheat skin, golden kavacha + sun kundala, yellow dhoti, crimson sash/cloth, moustache + light stubble (option A)."""
from outfit import *
def karna():
    s = Body(dict(gender=1.0, age=0.53, muscle=0.86, weight=0.52, proportions=0.95, height=0.64, cupsize=0.5, firmness=0.5, race=dict(asian=0.14, caucasian=0.68, african=0.18)),
        [('head/head-fat-decr', 0.45), ('head/head-oval', 0.25), ('chin/chin-width-incr', 0.12), ('chin/chin-prominent-incr', 0.3), ('chin/chin-bones-incr', 0.35), ('LR:cheek/{}-cheek-bones-incr', 0.35), ('LR:cheek/{}-cheek-volume-decr', 0.25), ('nose/nose-hump-incr', 0.3), ('nose/nose-greek-incr', 0.25), ('nose/nose-width1-decr', 0.2),
         ('LR:eyes/{}-eye-scale-incr', 1.0), ('LR:eyes/{}-eye-height2-incr', 0.6), ('LR:eyes/{}-eye-corner2-up', 0.3), ('mouth/mouth-lowerlip-volume-incr', 0.3), ('torso/torso-vshape-incr', 0.5), ('LR:arms/{}-upperarm-shoulder-muscle-incr', 0.5), ('neck/neck-scale-horiz-incr', 0.25)],
        tone='#b5825a', keep=0.75, hair='long01', brow='eyebrow006', stubble=0.3); tuck(s)
    kavacha(s); rings(s, armlet=False, wrists=()); dhoti(s, *(('#9c1626', '#6c0c18') if RED else ('#e0a21c', '#8c1220'))); waist(s, '#a01626'); cape(s, '#9c1424')
    crown(s); (loose(s) if LOOSE else None); earrings(s); tilak(s); moustache(s); eyes_brows(s); locks(s, wave=1.3 if LOOSE else 1.0); return finish(s)
RED = os.environ.get('KARNA') in ('red', 'loose'); LOOSE = os.environ.get('KARNA') == 'loose'   # crimson dhoti / and no crown (hair not finished), after the owner's reference
def loose(s):   # no crown: hair swept back from the forehead
    for o in [o for o in s.parts if o.name.startswith('cr') and not o.name.startswith('cur')]: s.parts.remove(o); bpy.data.objects.remove(o)
    flow(s)

def act1(s, t):   # M22 shot 1: he looks away, turns to us with a knowing smile, and lays a hand near his golden armour
    reset(s); br = math.sin(t * 1.9); k = sm(t, 0.5, 1.5); g = sm(t, 2.0, 3.1); nod = sm(t, 3.2, 3.6) - sm(t, 3.6, 4.1)
    s.turn('spine02', 0.5 * br, 0, 5 * (1 - k)); s.turn('spine01', 0.6 * br, 1.2 * k, 0)
    for q, S_ in ((1, 'L'), (-1, 'R')):
        s.aim('upperleg01.' + S_, (-q * 0.03, -0.02, -1)); s.aim('lowerleg01.' + S_, (q * 0.02, 0.05, -1)); s.aim('foot.' + S_, (q * 0.25, -1, -0.45)); h = g if q < 0 else 0; L = lambda a, b: Vector(a).lerp(Vector(b), h)
        s.aim('upperarm01.' + S_, L((q * (0.33 + 0.01 * br), 0.05, -1), (q * 0.42, -0.42, -0.9))); s.aim('lowerarm01.' + S_, L((q * 0.13, -0.32, -1), (-q * 0.95, -0.42, 0.42))); s.aim('wrist.' + S_, L((q * 0.03, -0.25, -1), (-q * 1, -0.05, 0.12))); curl(s, S_, 16 - 6 * h)
    s.turn('neck02', 2 * nod, 0, 14 * (1 - k)); s.turn('head', 7 + 5 * nod, 4 * k, 20 * (1 - k) + 3 * k)
    gz = 10 * (1 - sm(t, 0.35, 0.8)) - 15 * k
    for e in ('eye.L', 'eye.R'): s.turn(e, 0, 0, gz)
    bl = max(0, *[1 - abs(t - c) / 0.11 for c in (0.62, 2.7, 4.5)]); expr(s, eyeBlink=max(-0.14, min(1, bl * 1.25)), mouthSmile=0.18 + 0.5 * sm(t, 1.2, 2.2), cheekSquint=0.15 * sm(t, 1.2, 2.2), browOuterUp=0.1 + 0.3 * k, browInnerUp=0.12 * nod)
if __name__ == '__main__': run(karna, dict(act1=act1))
