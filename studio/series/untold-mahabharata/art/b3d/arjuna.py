"""Arjuna in 3D, from his approved look (arjuna_b): darker skin, royal blue and gold, crowned, the Gandiva bow and arrows on his back."""
from outfit import *
def gandiva(s):   # the great bow slung across the back, and a quiver over the right shoulder
    g = kit(s); sh = g['sh']; y = s.cast((0, 0.6, sh.z - 0.12), (0, -1, 0))[0].y + 0.05; C = Vector((0.0, y, sh.z - 0.12)); a = Vector((0.62, 0.06, 0.78)).normalized(); b = a.cross(Vector((0, 1, 0))).normalized(); L = 0.72; K = 60
    def q(u): x = abs(u); return C + a * (u * L) + b * (0.13 * math.cos(u * math.pi * 0.62) - 0.055 * max(0, x - 0.78) / 0.22) + Vector((0, 0.02, 0))
    pts = [q(-1 + 2 * k / K) for k in range(K + 1)]
    def limb(name, i0, i1, r, m):
        V = []; F = []; n = 12
        for i in range(i0, i1 + 1):
            d = (pts[min(K, i + 1)] - pts[max(0, i - 1)]).normalized(); u_ = d.orthogonal().normalized(); v_ = d.cross(u_); w = r * (1 - 0.55 * abs(i / K - 0.5) * 2); V += [pts[i] + (u_ * math.cos(t) + v_ * math.sin(t)) * w for t in [k / n * math.tau for k in range(n)]]
        s.add(name, V, [[k * n + t, k * n + (t + 1) % n, (k + 1) * n + (t + 1) % n, (k + 1) * n + t] for k in range(i1 - i0) for t in range(n)], m, 'spine01')
    limb('bow', 0, K, 0.017, mat('bowm', '#7a4a1e', .35)); [limb('bowg', i, j, 0.0205, g['gold']) for i, j in ((0, 5), (13, 15), (26, 34), (45, 47), (55, 60))]
    s.strands('string', [[pts[1].lerp(pts[-2], k / 10) for k in range(11)]], 0.002, mat('str', '#f0e8d0', .6), 'spine01')
    c = Vector((-0.13, y + 0.02, sh.z - 0.26)); d = Vector((-0.16, 0.02, 1)).normalized(); u_ = Vector((1, 0, 0.16)).normalized(); v_ = d.cross(u_); n = 24; prof = [(0, 0), (0, .036), (.02, .04), (.36, .05), (.37, .054), (.39, .054), (.39, .044), (.3, .04)]
    s.add('quiver', [c + d * z + (u_ * math.cos(t / n * math.tau) + v_ * math.sin(t / n * math.tau)) * r for z, r in prof for t in range(n)], [[k * n + t, k * n + (t + 1) % n, (k + 1) * n + (t + 1) % n, (k + 1) * n + t] for k in range(len(prof) - 1) for t in range(n)], mat('quiv', '#1c3c94', .45), 'spine01')
    for z in (.03, .2, .37): s.trim('rim', [c + d * z + (u_ * math.cos(t / 40 * math.tau) + v_ * math.sin(t / 40 * math.tau)) * (.042 + z * .032) for t in range(40)], .0045, g['gold'], .0035, 'spine01')
    A = []; Fv = []; Ff = []; random.seed(2)
    for i in range(9):
        t = i * 2.4; r = .032 * math.sqrt((i + .5) / 9); p = c + d * .3 + (u_ * math.cos(t) + v_ * math.sin(t)) * r; e = p + d * (.2 + .03 * random.random()); A.append([p.lerp(e, k / 4) for k in range(5)])
        for w in (u_, v_, -u_, -v_): k = len(Fv); Fv += [e, e - d * .012 + w * .014, e - d * .06 + w * .014, e - d * .072]; Ff.append([k, k + 1, k + 2, k + 3])
    s.strands('arrow', A, .0028, mat('arr', '#caa060', .5), 'spine01'); s.add('fletch', Fv, Ff, mat('fl', '#f2efe6', .7), 'spine01', False)
def arjuna():
    s = Body(dict(gender=1.0, age=0.5, muscle=0.9, weight=0.5, proportions=0.97, height=0.63, cupsize=0.5, firmness=0.5, race=dict(asian=0.16, caucasian=0.6, african=0.24)),
        [('head/head-fat-decr', 0.4), ('head/head-oval', 0.15), ('chin/chin-width-incr', 0.05), ('chin/chin-prominent-incr', 0.35), ('chin/chin-bones-incr', 0.45), ('LR:cheek/{}-cheek-bones-incr', 0.45), ('LR:cheek/{}-cheek-volume-decr', 0.3), ('nose/nose-greek-incr', 0.3), ('nose/nose-width1-decr', 0.3),
         ('LR:eyes/{}-eye-scale-incr', 0.95), ('LR:eyes/{}-eye-height2-incr', 0.5), ('LR:eyes/{}-eye-corner2-up', 0.4), ('mouth/mouth-lowerlip-volume-incr', 0.25), ('torso/torso-vshape-incr', 0.6), ('LR:arms/{}-upperarm-shoulder-muscle-incr', 0.6), ('neck/neck-scale-horiz-incr', 0.2)],
        tone='#8a5a3c', keep=0.75, hair='long01', brow='eyebrow006', stubble=0.22, eyes='#2e1a0e'); tuck(s); g = kit(s)
    rings(s, wrists=()); dhoti(s, '#2148b0', '#e0a82c', 0.16); waist(s, '#e0a830'); drape(s, '#2a5ad0', '#e6b030', 0.15); garland(s, 'chain', 0.03, 0.0062, g['gold'], 0.075, gem=g['ruby']); garland(s, 'pearls', 0.10, 0.0055, g['pearl'], 0.09, gem=g['green'])
    for S_ in 'LR': e, h = s.j(S_.lower() + '-elbow'), s.j(S_.lower() + '-hand'); sleeve(s, 'vamb', e, h, 0.34, 0.93, g['gold'], mat('bronze', '#7d4a1c', 0.4, 1.0), 'lowerarm02.' + S_, peak=0.03, gem=g['green'])
    gandiva(s); crown(s); earrings(s, 'drop'); tilak(s); moustache(s, 0.6, 0.85); eyes_brows(s, 1.1); locks(s, wave=0.8); return finish(s)
if __name__ == '__main__': run(arjuna, {}, 0.3)
