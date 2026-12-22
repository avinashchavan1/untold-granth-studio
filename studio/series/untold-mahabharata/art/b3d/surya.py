"""Surya Dev in 3D, from his approved look (surya_a): golden skin, red and gold, sun crown, pearls, curled moustache."""
from outfit import *
def surya():
    s = Body(dict(gender=1.0, age=0.6, muscle=0.8, weight=0.52, proportions=0.95, height=0.64, cupsize=0.5, firmness=0.5, race=dict(asian=0.14, caucasian=0.68, african=0.18)),
        [('head/head-fat-decr', 0.45), ('head/head-oval', 0.25), ('chin/chin-width-incr', 0.2), ('mouth/mouth-cupidsbow-incr', 0.3), ('chin/chin-prominent-incr', 0.3), ('chin/chin-bones-incr', 0.35), ('LR:cheek/{}-cheek-bones-incr', 0.35), ('LR:cheek/{}-cheek-volume-decr', 0.25), ('nose/nose-hump-incr', 0.3), ('nose/nose-greek-incr', 0.25), ('nose/nose-width1-decr', 0.2),
         ('LR:eyes/{}-eye-scale-incr', 1.0), ('LR:eyes/{}-eye-height2-incr', 0.6), ('LR:eyes/{}-eye-corner2-up', 0.3), ('mouth/mouth-lowerlip-volume-incr', 0.3), ('torso/torso-vshape-incr', 0.5), ('LR:arms/{}-upperarm-shoulder-muscle-incr', 0.5), ('neck/neck-scale-horiz-incr', 0.25)],
        tone='#d8a066', keep=0.75, hair='long01', brow='eyebrow006', stubble=0.0, eyes='#7a3c0c', haircol='#22110a'); tuck(s); kit(s, hair='#22110a')
    rings(s); dhoti(s, '#b8261a', '#e0a82c', 0.2); waist(s, '#e6b22e'); drape(s, '#ecc244', '#c8861c'); garland(s, 'pearls', 0.03, 0.0062, s.kit['pearl'], 0.07, gem=s.kit['ruby']); garland(s, 'chain', 0.13, 0.0052, s.kit['gold'], 0.09, gem=s.kit['amber'])
    crown(s, 'sun'); earrings(s, 'drop'); tilak(s); moustache(s, 3.2, 1.15); eyes_brows(s); locks(s, wave=1.5); return finish(s)

if __name__ == '__main__': run(surya, {}, 0.5)
