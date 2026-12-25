"""Shri Krishna in 3D, from his approved look (krishna_a): deep blue skin, yellow pitambara with a red border, red sash, gold crown with a peacock feather, forest-flower garland."""
from outfit import *
def feather(s, x=0.012):   # the peacock feather, standing in the crown behind its front leaf, leaning a little
    z0 = s.zb + 0.055; b = Vector((x, -0.13, z0)); tip = b + Vector((0.05, 0.035, 0.2)); ax = (tip - b).normalized(); sd = Vector((1, 0.12, 0)); sd = (sd - ax * sd.dot(ax)).normalized(); fr = ax.cross(sd); fr = fr if fr.y < 0 else -fr
    P = lambda u, v, o=0.0: b + ax * u + sd * v + fr * o; col = lambda n, c, ro=.45, me=.25: mat(n, c, ro, me)
    s.strands('quill', [[P(0.2 * k / 10, 0.004 * math.sin(k / 3)) for k in range(11)]], 0.0022, col('q', '#d8c070'), 'head'); B = []; random.seed(8)
    for i in range(150):   # barbs, longer towards the eye
        u = 0.035 + 0.165 * i / 150; q = 1 if i % 2 else -1; L = 0.018 + 0.030 * math.sin(math.pi * min(1, u / 0.21)) ** 1.2; B.append([P(u + 0.030 * a, q * L * math.sin(a * 1.5), 0.004 * math.sin(a * 3) * random.random()) for a in [k / 6 for k in range(7)]])
    s.strands('barb', B[::3], 0.0011, col('b1', '#1f8a4a'), 'head'); s.strands('barb', B[1::3], 0.0011, col('b2', '#4aa83a'), 'head'); s.strands('barb', B[2::3], 0.0011, col('b3', '#128078'), 'head')
    for r, c, o in ((0.031, '#2f9a4a', 0.003), (0.025, '#d8982a', 0.0055), (0.0185, '#18a0a8', 0.008), (0.0115, '#1a2a98', 0.0105)):   # the eye
        n = 26; V = [P(0.172, 0, o)] + [P(0.172 + r * 1.2 * math.cos(t) + r * 0.12, r * math.sin(t) * (1 - 0.18 * math.cos(t)), o) for t in [i / n * math.tau for i in range(n)]]; s.add('eyef', V, [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)], col('e' + c, c, .35, .3), 'head', False)
def flowers(s, drop=0.36, r=0.0125):   # vanamala: a long garland of forest flowers and tulsi
    m = [mat('f%d' % i, c, .7) for i, c in enumerate(('#f4ead8', '#e8486a', '#f2b030', '#3f8a3a'))]; n0 = len(s.parts); garland(s, 'mala', drop, r, m[0], 0.11, 1.35); o = s.parts[-1]; k = len(o.data.polygons); N = 10 * 5   # one bead = 50 faces
    for c in m[1:]: o.data.materials.append(c)
    slot = [0, 3, 1, 0, 3, 2]; o.data.polygons.foreach_set('material_index', [slot[(i // N) % 6] for i in range(k)])
    for i, v in enumerate(o.data.vertices): v.co += v.normal * 0.0018 * math.sin(i * 2.4)   # petals, not beads
def krishna():
    s = Body(dict(gender=1.0, age=0.45, muscle=0.72, weight=0.5, proportions=0.97, height=0.6, cupsize=0.5, firmness=0.5, race=dict(asian=0.24, caucasian=0.6, african=0.16)),
        [('head/head-oval', 0.45), ('head/head-fat-decr', 0.15), ('chin/chin-width-decr', 0.15), ('chin/chin-prominent-incr', 0.15), ('LR:cheek/{}-cheek-bones-incr', 0.2), ('nose/nose-width1-decr', 0.35), ('nose/nose-greek-incr', 0.2), ('mouth/mouth-cupidsbow-incr', 0.4), ('mouth/mouth-lowerlip-volume-incr', 0.4), ('mouth/mouth-upperlip-volume-incr', 0.25),
         ('LR:eyes/{}-eye-scale-incr', 1.0), ('LR:eyes/{}-eye-height2-incr', 0.7), ('LR:eyes/{}-eye-corner2-up', 0.35), ('torso/torso-vshape-incr', 0.4), ('LR:arms/{}-upperarm-shoulder-muscle-incr', 0.3)],
        tone='#4a78c0', keep=0.6, hair='long01', brow='eyebrow006', stubble=0.0, eyes='#3a2010', haircol='#0a080c'); tuck(s); kit(s)
    rings(s); dhoti(s, '#f0b71e', '#b81e2a', 0.12); waist(s, '#b01a2c'); drape(s, '#f2c02c', '#b81e2a'); garland(s, 'pearls', 0.02, 0.006, s.kit['pearl'], 0.07, gem=s.kit['ruby']); garland(s, 'chain', 0.11, 0.0055, s.kit['gold'], 0.09, gem=s.kit['ruby']); flowers(s)
    crown(s); feather(s); earrings(s); eyes_brows(s, burns=False); locks(s, wave=1.7); urdhva(s); return finish(s)
def urdhva(s):   # Vaishnava tilak: a white U with a red line
    e = kit(s)['eye']; at = lambda x, z: s.cast((x, -0.6, z), (0, 1, 0), 0.0004)[0]; U_ = [(-0.0075, 0.05), (-0.0072, 0.04), (-0.006, 0.032), (0, 0.027), (0.006, 0.032), (0.0072, 0.04), (0.0075, 0.05)]
    s.strands('tilak', [[at(x, e.z + z) for x, z in U_]], 0.0014, mat('tw', '#f6efe0', .5)); s.strands('tilak2', [[at(0, e.z + 0.033 + 0.018 * k / 6) for k in range(7)]], 0.0015, mat('tr', '#d01e2a', .5))
if __name__ == '__main__': run(krishna, {}, 0.55)
