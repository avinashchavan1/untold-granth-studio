"""Places of M24 (Dec 26 2026). sabha = the assembly of Yudhishthira's royal sacrifice (Sabha 2.31-2.42): a pillared court open to the sky, kings on stepped tiers, the seat of the first honour, the fire altar.
Shri Krishna stands at KP looking toward -y, Shishupala at SP looking toward +y. The guests are real people of the 3D cast library (sets3.guest)."""
from sets3 import *; import sets3
KP, SP, FIRE = (0, 1.5), (0, -2.9), (-3.9, 3.9)
ROWS = (['raja07', 'raja12', 'shalya', 'raja19', 'raja05', 'raja24', 'raja02', 'raja15', 'raja09', 'virata', 'raja20', 'raja21'], ['raja10', 'jayadratha', 'raja23', 'raja22', 'raja18', 'sudakshina', 'raja17', 'raja16'],
        ['shakuni', 'raja01', 'duryodhana', 'raja03', 'raja04', 'raja06', 'raja08', 'bhagadatta', 'raja11', 'raja13', 'raja14'], ['vipra%02d' % i for i in (1, 6, 4, 13, 9, 25, 16, 5, 22, 15)])   # behind Krishna, his left, behind Shishupala, the priests by the fire; nobody twice
def throne(x, y, turn, g, red, k=1.0):   # a broad golden seat on lion-less turned legs, high back with a round sun, cushions
    had = set(bpy.data.objects); P.box('seat', (-.62, -.42, .40), (.62, .42, .52), g); P.box('seatr', (-.56, -.36, .52), (.56, .36, .55), red); cushion((0, 0, .60), .52, .33, .09, red, g, e=.3)
    [P.lathe('leg', (i, j, 0), [(0, .09), (.05, .10), (.12, .05), (.22, .085), (.32, .05), (.40, .08)], g, 24) for i in (-.52, .52) for j in (-.32, .32)]
    P.box('back', (-.56, .34, .55), (.56, .42, 1.45), red); [P.box('backg', a, b, g) for a, b in (((-.62, .33, .52), (-.54, .44, 1.44)), ((.54, .33, .52), (.62, .44, 1.44)), ((-.40, .325, .72), (-.375, .34, 1.32)), ((.375, .325, .72), (.40, .34, 1.32)), ((-.40, .325, 1.32), (.40, .34, 1.345)), ((-.40, .325, .695), (.40, .34, .72)), ((-.62, .33, 1.44), (.62, .44, 1.54)))]
    [P.lathe('knob', (q * .58, .385, 1.54), [(0, .05), (.03, .07), (.07, .04), (.12, .065), (.19, .045), (.26, 0)], g, 24) for q in (-1, 1)]
    o = P.lathe('sun', (0, 0, 0), [(-.02, 0), (-.02, .10), (0, .13), (.02, .10), (.04, .05), (.05, 0)], g, 48); o.matrix_world = Matrix.Translation((0, .385, 1.67)) @ Matrix.Rotation(math.pi / 2, 4, 'X')
    for a in range(16): t = a / 16 * math.tau; A('ray', [(.135 * math.cos(t - .10), .385, 1.67 + .135 * math.sin(t - .10)), (.135 * math.cos(t + .10), .385, 1.67 + .135 * math.sin(t + .10)), (.20 * math.cos(t), .385, 1.67 + .20 * math.sin(t))], [[0, 1, 2]], g, False)
    [P.box('arm', (q * .58 - .05, -.36, .74), (q * .58 + .05, .36, .80), g) for q in (-1, 1)]; [P.lathe('armp', (q * .58, -.32, .52), [(0, .045), (.1, .03), (.22, .05)], g, 18) for q in (-1, 1)]
    W = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(math.radians(turn), 4, 'Z') @ Matrix.Scale(k, 4); [setattr(o, 'matrix_world', W @ o.matrix_world) for o in bpy.data.objects if o not in had]
def altar(x, y, brick, g):   # the square fire altar in three steps, ghee ladles beside it, the fire burning
    for r, a, b in ((1.05, 0, .18), (.82, .18, .36), (.60, .36, .56)): P.box('altar', (x - r, y - r, a), (x + r, y + r, b), brick); P.box('altarg', (x - r - .012, y - r - .012, b - .035), (x + r + .012, y + r + .012, b - .010), g)
    f1, f2 = glow('fireo', '#ff5a10', 2.6), glow('firey', '#ff9a2c', 4.5); R = random.Random(4); P.box('pit', (x - .46, y - .46, .555), (x + .46, y + .46, .565), mat('ash', '#1a0f0a', 1.0))
    for i in range(34): a = R.uniform(0, math.tau); d = R.uniform(0, .34); h = R.uniform(.25, .85) * (1.15 - d * 2.2); r = R.uniform(.025, .07); P.lathe('fire', (x + d * math.cos(a), y + d * math.sin(a), .56), [(0, r * .6), (h * .18, r), (h * .45, r * .72), (h * .75, r * .32), (h, 0)], f2 if i % 3 else f1, 12)
    l = light('POINT', (x, y, 1.35), 160, .3, '#ffa050'); l.data.shadow_soft_size = .35
def sabha():
    st = pbr('stone', 'marble_01', 2.2, '#fbf1e2', .55, .28, bump=.001, gain=1.22, sat=.35); rs = pbr('stone2', 'red_sandstone_pavement', 1.8, '#b8603c', .55, .55, bump=.004, gain=1.25, sat=.8); fl = pbr('floor', 'marble_01', 2.4, '#f0dfc6', .6, .16, bump=.001, gain=1.1, sat=.5); ink = pbr('inlay', 'marble_01', 1.4, '#1f5a5c', -.8, .20, bump=.001)
    wood = pbr('wood', 'rosewood_veneer1', 1.0, '#a86a48', .5, .32, bump=.001); red = pbr('red', 'velour_velvet', .8, '#a01024', -.92, .75, bump=.001, sat=1.2); thr = pbr('thr', 'quatrefoil_jacquard_fabric', .34, '#5a0614', -.80, .85, bump=.002, gain=.5); thb = pbr('thb', 'quatrefoil_jacquard_fabric', .34, '#06323c', -.80, .85, bump=.002, gain=.5); pea = pbr('pea', 'crepe_satin', .7, '#0a4a54', -.93, .38, bump=.001); saf = pbr('saf', 'crepe_satin', .7, '#f0941c', -.86, .40, bump=.001); mag = pbr('mag', 'crepe_satin', .7, '#8c1c58', -.86, .40, bump=.001); brick = pbr('brick', 'red_sandstone_pavement', .9, '#c06a3c', .6, .8, bump=.006, gain=1.3)
    rug = pbr('rug', 'quatrefoil_jacquard_fabric', .55, '#5c0711', -.84, 1.0, bump=.002, gain=.55); [setattr(x.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'], 'default_value', .08) for x in (rug, thr, thb)]; g = mat('gold', '#d9a03c', .26, 1.0); m = dict(stone=st, stone2=rs, gold=g, wall=rs); R = random.Random(24); lm = dict(gold=g, fire=glow('lampf', '#ffb648', 16))
    P.box('ground', (-22, -22, -.12), (22, 22, 0), fl); [P.box('inl', a, b, ink) for a, b in (((-6.2, -6.6, 0), (6.2, -6.35, .004)), ((-6.2, 6.35, 0), (6.2, 6.6, .004)), ((-6.2, -6.6, 0), (-5.95, 6.6, .004)), ((5.95, -6.6, 0), (6.2, 6.6, .004)))]
    P.box('rug', (-1.35, -6.3, 0), (1.35, 6.3, .012), rug); [P.box('rugg', (x - .05, -6.3, .012), (x + .05, 6.3, .016), g) for x in (-1.2, 1.2)]
    for turn in range(4):
        Q = Matrix.Rotation(turn * math.pi / 2, 4, 'Z'); had = set(bpy.data.objects); Y = 8.6; P.TOP = 5.6; n = 7
        for j in range(3): P.box('step', (-8.9, Y - 1.2 + j * 1.05, 0), (8.9, Y + 5, .42 * (j + 1)), st if j % 2 else rs); P.box('stepg', (-8.9, Y - 1.215 + j * 1.05, .42 * (j + 1) - .05), (8.9, Y - 1.19 + j * 1.05, .42 * (j + 1) - .01), g)
        for i in range(n + 1): P.pillar((i - n / 2) * 2.3, Y + 2.5, m, .21)
        for i in range(n):
            x = (i - (n - 1) / 2) * 2.3; P.arch('arc', (x, Y + 2.5, 0), V3((1, 0, 0)), .86, 3.7, .85, 5.55, rs, g, .24, .28); drape(x - .92, x + .92, Y + 4.3, 1.27, 5.2, (pea, red, saf, mag)[(i + turn) % 4], 9, .06, g)
        P.box('roof', (-9.4, Y + 2.0, 5.5), (9.4, Y + 5, 5.85), rs); P.box('roofg', (-9.4, Y + 1.96, 5.58), (9.4, Y + 2.0, 5.68), g); P.box('eave', (-9.4, Y + 1.5, 5.85), (9.4, Y + 5, 5.95), st); [kiosk((i * 4.6, Y + 3.4, 5.95), .85, 1.5, rs, g, st) for i in (-1, 0, 1)]
        P.garland((-8, Y + 2.2, 5.3), (0, Y + 2.2, 5.3), .6, 140, [mat('mg1', '#f09a1c', .7), mat('mg3', '#c8242c', .7)]); P.garland((0, Y + 2.2, 5.3), (8, Y + 2.2, 5.3), .6, 140, [mat('mg1', '#f09a1c', .7), mat('mg2', '#f6e6c8', .7)])
        side = ROWS[turn]
        for k, who in enumerate(side): j = k % 2; i = k // 2 - (len(side) // 2 - 1) / 2; guest(i * 2.1 + (.52 if j else -.52) + R.uniform(-.12, .12), Y - .55 + j * 1.05, .42 * (j + 1), who, R.random() < .5)
        [P.standing(q * 5.6, Y - 1.9, lm, 1.6) for q in (-1, 1)]
        [setattr(o, 'matrix_world', Q @ o.matrix_world) for o in bpy.data.objects if o not in had]
    P.FL.clear(); throne(KP[0] + .05, KP[1] + 2.55, 0, g, thr, 1.05); throne(SP[0] + .1, SP[1] - 2.55, 180, g, thb, .95); altar(*FIRE, brick, g)
    P.lathe('arghya', (1.05, KP[1] + 2.1, 0), [(0, .20), (.04, .20), (.08, .06), (.5, .05), (.56, .17), (.60, .19), (.60, 0)], g, 36); P.lathe('arghyab', (1.05, KP[1] + 2.1, .60), [(0, .06), (.05, .12), (.11, .14), (.16, .10), (.2, .12), (.2, .10), (.12, 0)], g, 32)   # the water of the first honour
    sky('kloofendal_48d_partly_cloudy_puresky', 200, 1.0, 1.0); s = light('SUN', (-7, -9, 13), 4.0, 1, '#ffeed2', (0, 0, 0)); s.data.angle = .02; return .42
