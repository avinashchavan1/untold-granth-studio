"""Karna, realistic version (owner, Dec 22 2026). Same costume as karna.py; face with natural proportions, real skin, eyes and hair."""
import os; os.environ.setdefault('KARNA', 'red')
from real import *
from karna import *
from look3 import *
def karna_real():
    s = Body(dict(gender=1.0, age=0.585, muscle=0.8, weight=0.52, proportions=0.9, height=0.62, cupsize=0.5, firmness=0.5, race=dict(asian=0.12, caucasian=0.74, african=0.14)),
        [('head/head-fat-decr', 0.35), ('head/head-oval', 0.2), ('chin/chin-prominent-incr', 0.15), ('chin/chin-bones-incr', 0.25), ('LR:cheek/{}-cheek-bones-incr', 0.3), ('LR:cheek/{}-cheek-volume-decr', 0.3), ('nose/nose-hump-incr', 0.35), ('nose/nose-greek-incr', 0.15), ('nose/nose-width1-incr', 0.1),
         ('LR:eyes/{}-eye-scale-incr', 0.25), ('mouth/mouth-lowerlip-volume-incr', 0.25), ('torso/torso-vshape-incr', 0.4), ('LR:arms/{}-upperarm-shoulder-muscle-incr', 0.4), ('neck/neck-scale-horiz-incr', 0.2)],
        tone='#b5825a', keep=0.75, hair='long01', brow='eyebrow006', stubble=0.42); s.crownz = 0.053; s.padstep = .0014; s.drape = 1; tuck(s); skin(s, red=.27); detail(s); deepen(s); eyes(s); kit(s); wet(s); jewels(s)
    if not os.environ.get('HEAD'): kavacha(s); print('collar under the plate:', under(s)); rings(s, armlet=False, wrists=()); dhoti(s, '#9c1626', '#6c0c18'); waist(s, '#a01626'); cape(s, '#9c1424')
    if os.environ.get('HEAD') != '2': crown(s)
    earrings(s); tilak_real(s); moustache_real(s); brows(s); temple(s); s.eyebrows.hide_render = True; locks(s); return finish(s, 1.0)
if __name__ == '__main__': run3(karna_real)
