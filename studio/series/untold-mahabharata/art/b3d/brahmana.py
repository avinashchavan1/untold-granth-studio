"""The old brahmin of M22 (Indra Dev in disguise) in 3D, from his drawn look: white topknot and beard, saffron cloth, rudraksha beads."""
from outfit import *
def brahmana():
    s = Body(dict(gender=1.0, age=0.82, muscle=0.5, weight=0.44, proportions=0.7, height=0.5, cupsize=0.5, firmness=0.5, race=dict(asian=0.15, caucasian=0.7, african=0.15)),
        [('LR:cheek/{}-cheek-bones-incr', 0.4), ('nose/nose-hump-incr', 0.35), ('LR:eyes/{}-eye-scale-incr', 0.8), ('LR:eyes/{}-eye-height2-incr', 0.4), ('head/head-age-incr', 0.4)],
        tone='#a8704a', keep=0.9, brow='eyebrow006', eyes='#3c2414', haircol='#2a2018'); kit(s, hair='#e8e2d6')
    dhoti(s, '#e07a18', '#a84c10', 0.09, False); waist(s, '#c8641a', belt=False, tails=False); drape(s, '#ec8a22', '#a84c10', 0.19); seed = mat('seed', '#5a2c18', 0.5)
    garland(s, 'mala', 0.09, 0.0085, seed, 0.085, 1.8); garland(s, 'mala2', 0.2, 0.0095, seed, 0.1, 1.8, gem=s.kit['ruby'])
    for q in 'lr':   # bead bands on the arms and wrists
        a, e, h = s.j(q + '-shoulder'), s.j(q + '-elbow'), s.j(q + '-hand')
        for c, ax, r in ((a.lerp(e, 0.6), e - a, 0.0065), (e.lerp(h, 0.93), h - e, 0.006)):
            ax = ax.normalized(); u = ax.orthogonal().normalized(); v = ax.cross(u); L = [s.cast(c + (u * math.cos(t) + v * math.sin(t)) * 0.08, -(u * math.cos(t) + v * math.sin(t)), r * 0.6)[0] for t in [k / 40 * math.tau for k in range(40)]]; s.trim('band', [p for p in L if p], r, seed, r * 1.85, 'one', seg=10)
    topknot(s); tilak(s, 'tripundra'); beard(s); moustache(s, 0.0, 1.5, 1.7, 0.0007); eyes_brows(s, 1.5, False); return finish(s)

if __name__ == '__main__': run(brahmana, {}, 0.25)
