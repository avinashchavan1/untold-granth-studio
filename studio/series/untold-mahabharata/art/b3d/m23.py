"""M23: Arjuna never shot a fish's eye (Dec 26 2026). 69.7 s, 14 shots, one slow camera move each (SHOTPLAN.md in the reel's folder). Place: sets3.rangabhumi; the archer stands at (0, 0), the device and the golden target lie on his line toward +y.
People: arjuna = in armour (what everybody believes), arjunav = the same man dressed as a brahmin, vipra = the old brahmin who doubts, dhrishtadyumna = Draupadi's brother. `at` = seconds in the film. RATE=10 = the rough moving preview."""
import os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); REEL = os.path.join(HERE, '../../reels/M23'); A_ = REEL + '/audio/proc/'; FPS = int(os.environ.get('RATE') or (60 if os.environ.get('FPS60') else 30)); TOTAL = 69.7
CALM = True   # joining: the shine on hair is held still between pictures (engine/b3d/calm3.py)
PEOPLE = {'arjunav': os.environ.get('ARJUNA', 'arjuna'), 'vipra': 'vipra', 'dhrishtadyumna': 'dhrishtadyumna'}   # name in the film -> person of the 3D cast library (people_real.person); 'arjuna' in armour has his own builder
import json
def _lines():
    T = json.load(open(REEL + '/src/timeline.json'))['shots']; return [(c['voice'], os.path.basename(c['audio']), 0, c['speech'], c['aStart'], c['hi'], c['en']) for c in T]
LINES = _lines()
LIGHT = dict(gold=dict(k=.50, key=1.05, rim=1.9, cards=.32, fill=1.05), close=dict(k=.55, key=1.25, rim=1.7, cards=.30, fill=1.05))
from m22f import voice as _v; import m22f as F
def voice(SP, q): F.LINES, F.A_ = LINES, A_; return _v(SP, q)
HOLE, GOAL = (0, 7.0, 6.1), (0, 9.0, 7.42); FISH = (1.00, -.30, 3.20); BOWL = (0, -.95, .80)
VP, DP = (7.6, .10), (.42, 1.2)   # where the old brahmin and Draupadi's brother stand
RELEASE, FLY = 3.30, .42   # shot 12: when the string goes, how long the arrows are in the air
def motions():
    from mocap3 import Motion; import bow3; H = bow3.heading; wait = lambda a, amp=.6: [dict(clip='137_41', a=a, at=-1.5, rate=.8, hold=True, amp=amp)]; talk = lambda a, rate=.5: [dict(clip='18_08', a=a, at=-1.5, rate=rate, hold=True, amp=.9)]
    stand = lambda x, y, h, takes, **k: Motion(takes, anchor=(1.5, x, y, h), T=(-2, 10), **k)
    return dict(a1=stand(0, 0, H((0, 0), FISH), wait(4.0, .4)), a3=stand(0, 0, 0, wait(4.0, .4)), d6=stand(*DP, -6, talk(6.7, .50)), a9=Motion([dict(clip='142_13', a=11.9, at=-.6, rate=.85)], anchor=(2.0, 7.4, 0, -90), T=(-1.5, 6), track=.07),
        v10=stand(*VP, -90, talk(2.9, .52), over=-.02), a11=stand(0, 0, 0, wait(4.0)), a12=stand(0, 0, H((0, 0), HOLE), wait(4.0, .4)), a13=stand(.80, 1.9, -8, wait(4.0)), a14=stand(0, 0, -6, talk(2.9, .48)))
def shots():
    F.shots() if not getattr(F, 'SHOTS', None) else None; import acting
    acting.G.update(up=((.30, -.55, -.60), (-.02, -.80, .62), (.02, -.75, .75), (-.35, -.2, .8), 9), tell=((.12, -.40, -.93), (-.34, -1, .06), (-.24, -1, .10), (-.10, -.05, 1), 14), hangbow=((.26, -.10, -1), (.02, -.30, -1), (0, -.30, -1), (-1, -.1, 0), 62))
    M = motions(); wind = ((0, (-.12, .10)), (2.5, (.06, .16)), (6, (-.08, .10))); W = lambda who, **k: dict(who=who, wind=wind, gust=.3, **k)
    cam = lambda loc, at, lens, focus=None, **k: dict(loc=loc, at=at, lens=lens, flow=1, **({'focus': focus} if focus else {}), **k)
    S = [
    # 1 the claim: the picture everybody knows, a golden fish above, the bow drawn
    dict(id='01', at=0.0, set='rangabhumi', extra='fish', stop=5.6, cam=cam([(0, (.16, -3.55, 1.25)), (3.4, (.10, -3.25, 1.30))], [(0, (.42, 0, 2.10)), (3.4, (.42, 0, 2.12))], [(0, 25), (3.4, 25)], (0, 0, 1.6)),
        who=[W('arjuna', route=M['a1'], mood=[(0, 'resolve', .7)], look=[(0, FISH)], arms={}, bow=dict(aim=FISH, up=((0, 1),), pull=((0, .86), (2.6, 1))), side_=((0, -9),), follow=1.0, head=[(0, (-14, 0, -14))], blinks=(1.3,), seed=3)]),
    # 2 not a fish: a golden disc, and five arrows
    dict(id='02', at=3.4, set='rangabhumi', extra='swap', stop=5.6, cam=cam([(0, (.55, -3.4, 1.35)), (4.5, (.10, -3.1, 1.40))], [(0, (0, 0, 1.62)), (4.5, (0, 0, 1.58))], [(0, 27), (4.5, 27)], (0, 0, 1.6)), who=[]),
    # 3 what everybody has heard: the fish in the water
    dict(id='03', at=7.9, set='rangabhumi', extra='bowl', stop=5.6, cam=cam([(0, (-.42, -2.72, 1.98)), (7.3, (-.10, -2.52, 1.92))], [(0, (0, -.52, .98)), (7.3, (0, -.52, .99))], [(0, 20.5), (7.3, 20.5)], (0, -.3, 1.4)),
        who=[W('arjuna', route=M['a3'], floor=0, mood=[(0, 'calm'), (2, 'resolve', .5)], look=[(0, (0, -.95, .85))], arms={'R': [(0, 'hangbow')], 'L': [(0, 'hangbow')]}, bow=dict(aim=FISH, up=((0, 0),), pull=((0, 0),), arrows=0), follow=.72, lean=((0, 4),), blinks=(1.6, 4.6), seed=5)]),
    # 4 the text: open ground, the device high in the air, no fish, no water
    dict(id='04', at=15.23, set='rangabhumi', stop=8, cam=cam([(0, (3.4, -9.6, 1.5)), (5.3, (2.5, -8.8, 1.9))], [(0, (0, 7, 3.9)), (5.3, (0, 7, 4.2))], [(0, 25), (5.3, 25)], (0, 7, 5)), who=[]),
    # 5 the device, its hole, the golden target
    dict(id='05', at=20.55, set='rangabhumi', stop=5.6, cam=cam([(0, (2.3, 2.6, 3.7)), (5.55, (-.05, 2.2, 3.1))], [(0, (0, 7.0, 6.0)), (5.55, (0, 7.6, 6.45))], [(0, 40), (5.55, 46)], (0, 7, 6.1)), who=[]),
    # 6 Draupadi's brother announces the test
    dict(id='06', at=26.1, set='rangabhumi', extra='stand', stop=4.0, cam=cam([(0, (-.62, -2.75, 1.25)), (5.1, (-.40, -2.45, 1.30))], [(0, (.10, 1.2, 1.62)), (5.1, (.10, 1.2, 1.64))], [(0, 34), (5.1, 34)], (.42, 1.2, 1.6)),
        who=[W('dhrishtadyumna', route=M['d6'], lips=(4, 26.1), mood=[(0, 'calm'), (2.6, 'resolve', .6), (4.2, 'pride', .5)], look=[(0, (-.6, -6, 1.7)), (3.3, (-.6, -6, 1.7)), (4.4, (-2.2, -6, 2.6))], arms={'R': [(0, 'cap'), (.7, 'cap'), (2.5, 'tell'), (3.3, 'tell'), (4.8, 'up')]}, head=[(0, (0, 0, 0)), (3.4, (2, 0, 0)), (4.6, (-3, 0, 0))], blinks=(1.1, 3.4), seed=7)]),
    # 7 along the archer's line: through the hole
    dict(id='07', at=31.2, set='rangabhumi', stop=8, cam=cam([(0, (0, -.2, 1.35)), (2.4, (0, .75, 1.98))], [(0, (0, 7.0, 6.1)), (2.4, (0, 7.0, 6.12))], [(0, 50), (2.4, 62)], (0, 7, 6.1)), who=[]),
    # 8 the bow nobody could string
    dict(id='08', at=33.6, set='rangabhumi', extra='stand2', stop=2.0, cam=cam([(0, (-.95, 5.9, 1.12)), (4.6, (-.35, 6.0, 1.16))], [(0, (0, 8.2, 1.02)), (4.6, (0, 8.2, 1.05))], [(0, 28), (4.6, 28)], (0, 8.2, .9)), who=[]),
    # 9 a young man comes from among the brahmins
    dict(id='09', at=38.2, set='rangabhumi', stop=3.2, cam=cam([(0, (2.75, -.42, 1.22)), (4.25, (2.45, -.32, 1.30))], [(0, (7.4, 0, 1.12)), (4.25, (7.0, 0, 1.22))], [(0, 38), (4.25, 38)], (6.8, 0, 1.4)),
        who=[W('arjunav', route=M['a9'], lit=-90, mood=[(0, 'calm'), (2.4, 'resolve', .4)], look=[(0, (-6, 0, 2.4))], arms={}, wide=.03, curl=22, drape=2.0, fan=.5, blinks=(1.0, 3.1), seed=9)]),
    # 10 the old brahmin doubts
    dict(id='10', at=42.46, set='rangabhumi', light='close', stop=2.4, near=0, cam=cam([(0, (5.35, -.50, 1.50)), (4.75, (5.55, -.36, 1.52))], [(0, (VP[0], VP[1], 1.47)), (4.75, (VP[0], VP[1], 1.49))], [(0, 46), (4.75, 46)], (VP[0], VP[1], 1.55)),
        who=[W('vipra', route=M['v10'], lit=-90, floor=0, lips=(7, 42.46), mood=[(0, 'doubt', .6), (3.6, 'doubt', .7)], look=[(0, (4.0, 1.6, 1.6)), (2.2, (4.0, 1.6, 1.6)), (3.2, (5.2, -.9, 1.5))], arms={'R': [(0, 'cap'), (1.0, 'cap'), (2.8, 'tell'), (4.7, 'tell')]}, wide=.03, curl=22, head=[(0, (0, 0, 0)), (2.6, (2, 3, 0)), (4.3, (3, -2, 0))], blinks=(1.2, 3.3), seed=11)]),
    # 11 he was Arjuna
    dict(id='11', at=47.23, set='rangabhumi', light='close', stop=2.0, near=0, cam=cam([(0, (-.50, -2.25, 1.55)), (3.0, (-.34, -2.02, 1.58))], [(0, (0, 0, 1.56)), (3.0, (0, 0, 1.59))], [(0, 44), (3.0, 44)], (0, -.08, 1.7)),
        who=[W('arjunav', route=M['a11'], wide=.03, curl=22, mood=[(0, 'resolve', .4), (1.0, 'knowing', .5), (2.2, 'resolve', .6)], look=[(0, (-.45, -3, 1.66)), (1.1, (-.45, -3, 1.66)), (2.6, (2.6, -4.5, 3.6))], arms={}, blinks=(.6, 1.75), seed=13)]),
    # 12 strung, drawn, five arrows, the target falls
    dict(id='12', at=50.2, dense=((RELEASE - .02, 9),), set='rangabhumi', extra='volley', stop=5.6, cam=cam([(0, (2.50, 1.62, 1.30)), (3.4, (2.14, 1.44, 1.36))], [(0, (0, .29, 1.72)), (3.4, (0, .29, 1.84))], [(0, 23), (3.4, 23)], (0, 0, 1.6)),
        who=[W('arjunav', route=M['a12'], lit=90, follow=1.0, head=[(0, (-4, 0, 6))], mood=[(0, 'resolve', .7)], look=[(0, HOLE)], arms={}, bow=dict(aim=HOLE, up=((-.5, 0), (1.5, 1)), pull=((1.75, 0), (3.05, 1)), loose=RELEASE), side_=((-.5, 0), (1.7, -9)), blinks=(.5,), seed=15)]),
    # 12b beside the device, slower than life: five arrows go through the hole and strike, the target falls (owner's preview, Dec 26 2026: from the archer's place all this was too small to see)
    dict(id='12b', at=53.62, each=1, set='rangabhumi', extra='volley', rel=-.55, fly=1.35, grav=3.8, fat=2.6, stop=2.0, cam=cam([(0, (-3.55, 4.35, 5.65)), (2.2, (-3.48, 4.33, 5.58))], [(0, (-.23, 7.67, 6.20)), (.5, (-.23, 7.67, 6.20)), (2.2, (-.30, 7.73, 5.92))], [(0, 27), (2.2, 27)], (0, 8, 6.7)), who=[]),
    # 13 the golden disc on the ground, five arrows in it
    dict(id='13', at=55.83, set='rangabhumi', extra='fallen', stop=5.6, cam=cam([(0, (.34, -2.05, .86)), (5.5, (.16, -1.80, .92))], [(0, (.27, .6, .80)), (5.5, (.27, .6, .84))], [(0, 23.5), (5.5, 23.5)], (0, 0, .3)),
        who=[W('arjunav', route=M['a13'], wide=.03, curl=22, mood=[(0, 'calm'), (2.5, 'smile', .25)], look=[(0, (0, 0, .3)), (2.6, (0, 0, .3)), (4.2, (-.5, -3, 1.5))], arms={'L': [(0, 'hangbow')]}, bow=dict(aim=HOLE, up=((0, 0),), pull=((0, 0),), arrows=0), blinks=(1.4, 3.6), seed=17)]),
    # 14 the question
    dict(id='14', at=61.33, set='rangabhumi', light='close', stop=2.0, near=0, cam=cam([(0, (-.52, -2.35, 1.55)), (8.3, (-.28, -1.95, 1.60))], [(0, (0, 0, 1.52)), (8.3, (0, 0, 1.56))], [(0, 44), (8.3, 44)], (0, -.08, 1.7)),
        who=[W('arjunav', route=M['a14'], wide=.03, curl=22, mood=[(0, 'knowing', .3), (1.2, 'doubt', .3), (4.0, 'smile', .5)], look=[(0, (2.6, -6, 1.9)), (.7, (2.6, -6, 1.9)), (2.0, (-.42, -3, 1.66)), (8.3, (-.40, -3, 1.66))], arms={}, head=[(0, (0, 0, 0)), (2.4, (0, 3, 0)), (5.4, (3, 1, 0)), (6.6, (0, 1, 0))], blinks=(.8, 2.9, 5.0, 7.1), seed=19)])]
    for a, b in zip(S, S[1:] + [None]): a['dur'] = round((b['at'] if b else TOTAL) - a['at'], 3)
    return S
# ---- people
def before(cast_, who):
    if who == 'arjuna': import functools, props3; cast_.gandiva3 = functools.partial(props3.gandiva3, bow=False)   # the quiver stays on his back, the bow is in his hands
def after(s, who, A):
    if not s.b.modifiers.get('underdhoti'):   # knees and thighs are never seen: hidden, so none comes through the dhoti in a step
        g_ = s.b.vertex_groups.new(name='underdhoti'); g_.add([i for i, p in enumerate(s.co) if .38 < p.z < s.top - .10 and s.isb[i] and abs(p.x) < .30 and s.kit['arm'](i) < .05], 1, 'REPLACE'); m_ = s.b.modifiers.new('underdhoti', 'MASK'); m_.vertex_group = 'underdhoti'; m_.invert_vertex_group = True; s.b.modifiers.move(len(s.b.modifiers) - 1, 0)
    if who in ('arjuna', 'arjunav'):
        import bow3; from look3 import mat; from props3 import woodmat; s.bow = bow3.Bow(woodmat('handbow'), mat('hgold', '#d9a03c', .24, 1.0), mat('hstr', '#efe6cc', .6), mat('hvane', '#f1ead9', .8), 5, mat('hvane2', '#a5151e', .7)); s.bow.show(False)
def moment(s, who, c, q, t):
    from look3 import bpy; from cine3 import frame_of; o = bpy.data.objects.get('bowlhold')
    if c.get('extra') == 'bowl' and not o:   # the bowl stands before him: where it is, he is not seen
        from bow3 import _new, _rings; import math; pr = [(0, .36), (.40, .14), (.56, .16), (.64, .34), (.72, .56), (BOWL[2] + .03, .705), (BOWL[2] + .035, .69), (BOWL[2] + .03, .0)]; o = _new('bowlhold', [(r * math.cos(a / 48 * math.tau), r * math.sin(a / 48 * math.tau), z) for z, r in pr for a in range(48)], _rings(len(pr), 48), s.kit['gold']); o.is_holdout = True
    if o:
        o.hide_render = c.get('extra') != 'bowl'
        if not o.hide_render: o.location = tuple(frame_of(q, q['route'], t)[3]((BOWL[0], BOWL[1], 0)))
    b = getattr(s, 'bow', None)
    if not b: return
    k = q.get('bow'); b.show(bool(k), bool(k) and bool(k.get('arrows', 1)))
    if not k: return
    import bow3; from acting import track; loc = frame_of(q, q['route'], t)[3]; r = k.get('loose'); go = 0 if r is None else max(0, min(1, (t - r) / .07))
    bow3.draw(s, b, loc(k['aim']), track(k['up'], t), track(k['pull'], t), go, arrows=k.get('arrows', 1) and not (r is not None and t > r))   # once loosed the arrows belong to the place (props_at)
# ---- things of one shot only
def _mats(S3): g = S3.mat('pgold', '#d9a03c', .22, 1.0); return g, S3.mat('pwood', '#3a1a0b', .4), S3.mat('pstr', '#efe6cc', .6), S3.mat('pvane', '#f1ead9', .8), S3.mat('pvane2', '#a5151e', .7)
def _fish(S3, g, L=.62):   # a golden fish made of the lathe's ellipses: body, tail, fins, eye
    n = set(S3.bpy.data.objects); m = S3.math; P = S3.P; V = []; N = 40; K = 20
    for i in range(N + 1): u = i / N; h = .30 * L * (m.sin(m.pi * min(1, u ** .72)) ** .85) * (1 - .10 * u) + .018 * L; V += [(h * .48 * m.cos(a), (u - .5) * L, h * .62 * m.sin(a)) for a in (j / K * m.tau for j in range(K))]
    P.add('fish', V, [[K * i + j, K * i + (j + 1) % K, K * (i + 1) + (j + 1) % K, K * (i + 1) + j] for i in range(N) for j in range(K)], g, True); y = .47 * L
    P.add('fish', [(0, y, 0), (.006, y + .30 * L, .24 * L), (0, y + .17 * L, 0), (-.006, y + .30 * L, -.24 * L)], [[0, 1, 2], [0, 2, 3]], g, False); P.add('fish', [(0, -.18 * L, .17 * L), (0, .02 * L, .34 * L), (0, .22 * L, .24 * L), (0, .20 * L, .12 * L)], [[0, 1, 2, 3]], g, False); P.add('fish', [(0, -.06 * L, -.17 * L), (0, .10 * L, -.30 * L), (0, .12 * L, -.15 * L)], [[0, 1, 2]], g, False)
    e = S3.mat('fisheye', '#140a06', .1)
    for q in (-1, 1): o = P.lathe('fish', (0, 0, 0), [(-.03 * L, 0), (0, .030 * L), (.012 * L, .018 * L), (.016 * L, 0)], e, 20); o.data.transform(S3.Matrix.Translation((q * .072 * L, -.36 * L, .035 * L)) @ S3.Matrix.Rotation(q * m.pi / 2, 4, 'Y'))
    return [o for o in S3.bpy.data.objects if o not in n]
def _disc(S3, g): return S3.P.lathe('goldisc', (0, 0, 0), [(-.03, 0), (-.03, .06), (-.02, .09), (-.02, .20), (-.035, .23), (-.02, .26), (-.02, .33), (0, .345), (.02, .33), (.02, 0)], g, 64)
def _stand(S3, x, y, z, turn, B, pot=(.0, -.30)):   # the great bow lying in two forked rests, five arrows before it
    import bow3; g, w = _mats(S3)[:2]; M = S3.Matrix; T = M.Translation((x, y, 0)) @ M.Rotation(S3.math.radians(turn), 4, 'Z')
    for q in (-1, 1):
        for pr, mm in (([(0, .13), (.03, .13), (.05, .05), (z - .10, .032), (z - .06, .055), (z - .02, .030)], g),): o = S3.P.lathe('rest', (0, 0, 0), pr, mm, 24); o.matrix_world = T @ M.Translation((q * .42, 0, 0))
        for e in (-1, 1): o = S3.P.lathe('rest', (0, 0, 0), [(0, .014), (.13, .010), (.14, .016), (.155, 0)], g, 14); o.matrix_world = T @ M.Translation((q * .42, 0, z - .04)) @ M.Rotation(e * .45, 4, 'X')
    B.show(True, True); B.pose(T @ M.Translation((0, 0, z + .02)) @ M.Rotation(S3.math.pi / 2, 4, 'Y') @ M.Rotation(-S3.math.pi / 2, 4, 'Z'), arrows=1); B.str.hide_render = True   # not strung: that is what nobody could do
    q = T @ M.Translation((pot[0], pot[1], 0)); o = S3.P.lathe('pot', (0, 0, 0), [(0, 0), (0, .10), (.04, .11), (.08, .05), (.14, .045), (.22, .075), (.46, .088), (.49, .10), (.51, .10), (.50, .08), (.30, .07), (.30, 0)], g, 40); o.matrix_world = q   # the five arrows, points down, in a golden quiver
    for j, A in enumerate(B.arrows): a = j / 5 * S3.math.tau; R = q @ M.Rotation(a, 4, 'Z') @ M.Translation((.045, 0, .30)) @ M.Rotation(.10, 4, 'Y') @ M.Rotation(-S3.math.pi / 2, 4, 'X') @ M.Translation((0, -bow3.SHAFT, 0)); [setattr(k, 'matrix_world', R) for k in A]
def props_of(S3, c, old):
    import bow3; bpy = S3.bpy; M = S3.Matrix; [bpy.data.objects.remove(o) for o in old] if old else None; n = set(bpy.data.objects); e = c.get('extra'); g, w, st, v, v2 = _mats(S3); X = {}
    if e in ('fish', 'swap'):
        X['fish'] = _fish(S3, g, .62 if e == 'fish' else .70)
        if e == 'fish':   # it hangs from a pole of its own, a little wheel turning under it
            x, y, z = FISH; S3.P.lathe('pole', (x, y + .02, z + .38), [(0, .012), (3.2, .012)], g, 10); S3.P.lathe('pole', (x, y + .02, z + .34), [(0, 0), (.01, .10), (.03, .12), (.05, .03), (.07, 0)], g, 40); S3.P.lathe('pole', (x, y + .02, z + .12), [(0, .008), (.24, .008)], g, 8)
    if e == 'swap': X['disc'] = [_disc(S3, g)]; X['bow'] = bow3.Bow(w, g, st, v, 5, v2); X['bow'].show(False, True)
    if e == 'bowl':
        x, y, z = BOWL; mar = bpy.data.materials.get('stone'); S3.P.lathe('bowl', (x, y, 0), [(0, .36), (.06, .36), (.09, .24), (.16, .15), (.40, .12), (.56, .16), (.64, .34), (.72, .56), (z + .01, .66), (z + .03, .69), (z + .015, .64), (z - .10, .56), (z - .16, 0)], mar, 72); S3.P.lathe('bowl', (x, y, 0), [(z + .012, .655), (z + .036, .695), (z + .012, .715)], g, 72)
        wm = S3.mat('water', '#7fa3b4', .012, .85); p = wm.node_tree.nodes['Principled BSDF']; p.inputs['Specular IOR Level'].default_value = 1.0; p.inputs['IOR'].default_value = 2.2; nt = wm.node_tree; no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 5; bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .05; bu.inputs['Distance'].default_value = .02; nt.links.new(no.outputs[0], bu.inputs['Height']); nt.links.new(bu.outputs[0], p.inputs['Normal'])
        S3.P.lathe('water', (x, y, 0), [(z - .035, .622), (z - .035, 0)], wm, 72); X['fish'] = _fish(S3, g, 1.05)
    if e in ('stand', 'stand2'): B = bow3.Bow(w, g, st, v, 5, v2); _stand(S3, *((-.50, 1.05, .98, 12) if e == 'stand' else (0, 8.2, .92, 0)), B)
    if e == 'volley': X['bow'] = bow3.Bow(w, g, st, v, 5, v2); X['bow'].show(False, False)
    if e == 'fallen':
        o = _disc(S3, g); T = M.Translation((-.02, 0, .115)) @ M.Rotation(S3.math.radians(15), 4, 'X') @ M.Rotation(.4, 4, 'Z'); o.matrix_world = T; B = bow3.Bow(w, g, st, v, 5, v2); B.show(False, True)
        for A, (px, py, a, b) in zip(B.arrows, ((0, .02, 4, -5), (.10, .07, -7, 6), (-.09, .08, 6, 9), (.06, -.10, -10, -7), (-.08, -.07, 9, -10))):
            R = T @ M.Translation((px, py, .02)) @ M.Rotation(S3.math.radians(a), 4, 'X') @ M.Rotation(S3.math.radians(b), 4, 'Y') @ M.Rotation(-S3.math.pi / 2, 4, 'X') @ M.Translation((0, -bow3.SHAFT + .02, 0)); [setattr(k, 'matrix_world', R) for k in A]
    for o in bpy.data.objects:   # the hanging target is gone from its place once it has fallen
        k = o.name.split('.')[0]
        if k in ('mast', 'beam', 'cord', 'wheel', 'rimg', 'boss', 'target'): o.hide_render = e in ('fish', 'swap', 'bowl')   # the picture everybody has in mind: only the fish
        if k == 'target': o.hide_render = o.hide_render or e == 'fallen'; o.matrix_world = M.Translation(GOAL) @ M.Rotation(S3.math.pi / 2, 4, 'X')
    X['all'] = [o for o in bpy.data.objects if o not in n]; return _P(X)
class _P(list):   # cine_set removes the objects of the last shot by walking through this list
    def __init__(p, X): super().__init__(X['all']); p.X = X
def props_at(S3, c, p, t):
    X = p.X; M = S3.Matrix; m = S3.math; e = c.get('extra'); set_ = lambda L, W: [setattr(o, 'matrix_world', W) for o in L]; sm = lambda a, b: (lambda x: x * x * (3 - 2 * x))(max(0, min(1, (t - a) / (b - a))))
    if e == 'fish': set_(X['fish'], M.Translation(FISH) @ M.Rotation(m.radians(62 + 26 * m.sin(t * .9)), 4, 'Z'))
    if e == 'bowl':   # the fish hangs where the camera finds it in the water: over the bowl, out of the picture itself
        set_(X['fish'], M.Translation((BOWL[0] + .45, BOWL[1] + 3.45, BOWL[2] + 2.40)) @ M.Rotation(m.radians(80 + 40 * m.sin(t * .6)), 4, 'Z') @ M.Rotation(m.radians(-38), 4, 'Y'))
    if e == 'swap':
        k = sm(.55, 1.35); a = sm(.75, 1.75); set_(X['fish'], M.Translation((0, 0, 2.12)) @ M.Rotation(m.radians(70 + 200 * k), 4, 'Z') @ M.Scale(max(.001, 1 - k), 4)); set_(X['disc'], M.Translation((0, 0, 2.12)) @ M.Rotation(m.radians(-120 * (1 - a) + 10 * m.sin(t)), 4, 'Z') @ M.Rotation(m.pi / 2, 4, 'X') @ M.Scale(max(.001, a) * 1.15, 4))
        for j, A in enumerate(X['bow'].arrows): h = sm(2.2 + .25 * j, 2.95 + .25 * j); set_(A, M.Translation(((j - 2) * .21, -.15, -1.3 + 1.72 * h)) @ M.Rotation(m.pi / 2, 4, 'X') @ M.Rotation(.3 * j, 4, 'Y'))
    if e == 'volley':
        import bow3; V = S3.Vector; a = V((0, .62, 1.80)); hole = V(HOLE); goal = V(GOAL); d = (goal - a).normalized(); L = (goal - a).length; up = d.to_track_quat('Y', 'Z').to_matrix().to_4x4(); rel, fly, gr = c.get('rel', RELEASE), c.get('fly', FLY), c.get('grav', 9.0); hit = rel + fly; fall = max(0, t - hit - .10)
        z = -.5 * gr * fall * fall; y = .55 * fall; ground = .36 - goal.z
        if z < ground: b = m.sqrt(2 * -ground / gr); u = t - hit - .10 - b; z = ground + max(0, .42 * m.sin(min(m.pi, u * 7))) * m.exp(-u * 2.5); y = .55 * b
        T = M.Translation((goal.x, goal.y + y, goal.z + z)) @ M.Rotation(-min(fall * 1.3, 1.1), 4, 'X') @ M.Rotation(m.pi / 2, 4, 'X')
        for o in S3.bpy.data.objects:
            if o.name.split('.')[0] == 'target': o.matrix_world = T
            if o.name.split('.')[0] == 'cord' and abs(o.matrix_world.translation.y - goal.y) < .1 or o.get('tcord'): o['tcord'] = 1; o.hide_render = fall > 0
        T0 = M.Translation(goal) @ M.Rotation(m.pi / 2, 4, 'X')
        for j, A in enumerate(X['bow'].arrows):
            s_ = (t - rel - .022 * j * fly / FLY) / fly; off = V(((j - 2) * .045, 0, (.03, -.03, .05, -.04, .02)[j])); end = L - bow3.SHAFT + .06; W = M.Translation(a + d * (end * min(1, max(0, s_))) + off * min(1, max(0, s_))) @ up
            if s_ >= 1: W = T @ T0.inverted() @ M.Translation(a + d * end + off) @ up
            f_ = c.get('fat', 1); set_(A, W @ M.Diagonal((f_, 1, f_, 1))); [setattr(o, 'hide_render', s_ <= 0) for o in A]   # fat: thicker arrows for a far camera, or they are hairlines on a phone
_hit = 53.62 - .55 + 1.35   # shot 12b: when the five arrows strike
SOUND = dict(voice=[(A_ + (l[1].replace('s11.', 's11y.') if os.environ.get('PLATFORM') == 'youtube' else l[1]), l[4], 0) for l in LINES], music=(REEL + '/audio/score.mp3', 0, 0), bed=[], hush=[(53.30, 53.52, .25)],
    fx=[('bowdraw', 51.85, -13, 0, 1.6), ('bowshot', 50.2 + RELEASE - .04, -5, 0, 1.4), ('arrowsfly', 53.70, -10, 0, 1.2), ('arrowhit', _hit - .03, -5, 0, 1.6), ('discfall', 55.80, -6, 0, 2.4)])
import importlib.util
if importlib.util.find_spec('bpy'):
    SHOTS = shots()
    for c in SHOTS: c['n'] = int(round(c['dur'] * FPS)) + 1; c['every'] = 1 if FPS < 30 else c.get('each') or 2 * FPS // 30
