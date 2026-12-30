"""M25: the arrows did not take Bhishma's life (Dec 27 2026). 70.5 s, 17 shots, one slow camera move each (SHOTPLAN.md in the reel's folder). Place: sets5 (the plain of Kurukshetra at dusk, at night, at dawn).
He lies on his back, hips at BED, head toward +y; everybody who stands by him is on his left (+x), so every camera from -x sees him in front of them. No blood, no wound shown close.
The arrows belong to HIM (after/moment): `up` = the feathered ends above his chest and legs, `down` = the shafts that hold him, points in the earth. let=(t0, t1) = they turn to golden light from his feet to his head (Anushasana 13.154.3-4)."""
import os, sys, json, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); REEL = os.path.join(HERE, '../../reels/M25'); A_ = REEL + '/audio/proc/'; FPS = int(os.environ.get('RATE') or (60 if os.environ.get('FPS60') else 30))
CALM = True; ART = HERE
PEOPLE = {'bhishma': 'bhishma', 'yudhishthira': 'yudhishthira'}   # Shri Krishna and Arjuna (in armour) have their own builders
T_ = json.load(open(REEL + '/src/timeline.json')); TOTAL = T_['total']; LINES = [(c['voice'], os.path.basename(c['audio']), 0, c['speech'], c['aStart'], c['hi'], c['en']) for c in T_['shots']]
L_ = {c['id']: c['start'] for c in T_['shots']}
LIGHT = dict(dusk=dict(k=.46, key=1.05, rim=2.0, cards=.28, fill=.95, back='#ffb070', front='#ffdcb8'), dawn=dict(k=.55, key=1.10, rim=1.7, cards=.36, fill=1.05, back='#ffe0b0'), close=dict(k=.60, key=1.18, rim=1.5, cards=.40, fill=1.10, back='#ffe0b0'), dclose=dict(k=.50, key=1.15, rim=1.8, cards=.32, fill=1.0, back='#ffb878', front='#ffe2c4'), night=dict(k=.24, key=.95, rim=1.7, cards=.19, fill=2.2, back='#a9c0ff', front='#ffd2a0'))
from m22f import voice as _v; import m22f as F
def voice(SP, q): F.LINES, F.A_ = LINES, A_; return _v(SP, q)
BED, LOW = (0, 0, .86), (0, 0, .115); LIE = -82
FACE = (0, .90, 1.08); KP, YP, AP = (1.05, .60), (1.00, -.02), (1.28, -.62)   # Shri Krishna at his head, Yudhishthira at his side, Arjuna by his knees
FREE = (1.5, 5.3)   # shot 10: the arrows leave him
def motions():
    from mocap3 import Motion; wait = lambda a, amp=.5: [dict(clip='137_41', a=a, at=-1.5, rate=.8, hold=True, amp=amp)]; talk = lambda a, rate=.5: [dict(clip='18_08', a=a, at=-1.5, rate=rate, hold=True, amp=.9)]; m = lambda p, h, takes, **q: Motion(takes, anchor=(1.5, *p, h), T=(-2, 11), **q)
    import bow3; return dict(a2=m((0, 0), bow3.heading((0, 0), AIM), wait(4.0, .4)), b3=m((0, 0), 0, wait(4.0)), k8=m(KP, -90, wait(4.0)), y8=m(YP, -88, wait(2.4)), a8=m(AP, -84, wait(5.6)), k9=m(KP, -90, talk(2.9, .45)), y10=m(YP, -88, wait(2.4)), a10=m(AP, -84, wait(5.6)), y13=m((.98, .10), -90, wait(2.4)))
AIM = (-1.15, -9, 1.95)
def shots():
    F.shots() if not getattr(F, 'SHOTS', None) else None; import acting
    from cine3 import Route
    acting.G.update(side=((.22, -.05, -1), (.05, -.10, -1), (0, -.12, -1), (-1, -.1, 0), 24), rest=((.30, -.14, -.95), (-.55, -.50, -.62), (-.6, -.5, -.6), (0, 1, .1), 20), bless=((.42, -.30, -.85), (.10, -.80, .60), (.05, -.60, .80), (0, -1, .2), 8), calm=((.30, -.06, -1), (.02, -.42, -1), (0, -.35, -1), (-1, .1, 0), 20), heart=((.44, -.30, -.85), (-.90, -.52, .30), (-1, -.16, .10), (0, 1, .1), 12), offer=((.30, -.45, -.85), (-.10, -1, .05), (-.05, -1, .05), (0, .1, 1), 12), hangbow=((.26, -.10, -1), (.02, -.30, -1), (0, -.30, -1), (-1, -.1, 0), 62))
    M = motions(); wind = ((0, (-.08, .06)), (2.5, (.05, .10)), (6, (-.06, .06))); side = {'R': [(0, 'side')], 'L': [(0, 'side')]}; still = lambda h=0: Route([(0, (0, 0))], head=((0, h),), T=(-2, 12))
    B = lambda **k: {**dict(who='bhishma', route=still(), tilt=((0, LIE),), bed=((0, BED),), floor=0, arms=side, arrows=1, lit=0, gust=.02, look=[(0, (-.6, -3, 5.5))]), **k}   # he lies on the arrows
    W = lambda who, **k: dict(who=who, wind=wind, gust=.25, wide=.03, curl=20, **k); cam = lambda loc, at, lens, focus=None, **k: dict(loc=loc, at=at, lens=lens, flow=1, **({'focus': focus} if focus else {}), **k)
    low = [(0, 'calm')]; f = FACE; lk = [(0, (0, .90, 1.08))]
    S = [
    # 1 the claim: he lies on the arrows
    dict(id='01', at=0.0, set='kuru_dawn', extra='lying', stop=4.5, cam=cam([(0, (-4.05, -1.75, 1.95)), (3.7, (-3.80, -1.45, 1.82))], [(0, (0, -.03, .92)), (3.7, (0, -.03, .94))], [(0, 28.5), (3.7, 28)], (0, .4, .98)),
        who=[B(mood=[(0, 'calm')], blinks=(1.4,), seed=3)]),
    # 1b not one arrow remained
    dict(id='01b', at=3.70, set='kuru_dawn', extra='lying', light='close', stop=2.4, cam=cam([(0, (-1.28, -.30, 1.84)), (3.9, (-1.08, -.06, 1.76))], [(0, (0, .64, 1.06)), (3.9, (0, .72, 1.07))], [(0, 35), (3.9, 37)], (0, .85, 1.08)),
        who=[B(let=(.9, 2.7), mood=[(0, 'calm'), (2.2, 'devotion', .8)], look=[(0, (-.5, -2.2, 3.2))], blinks=(.6,), seed=5)]),
    # 2 what everybody believes: Arjuna's bow
    dict(id='02', at=L_[2], set='kuru_dusk', stop=3.2, cam=cam([(0, (.72, -2.75, 1.32)), (4.1, (.50, -2.45, 1.38))], [(0, (-.10, 0, 1.55)), (4.1, (-.10, 0, 1.62))], [(0, 31), (4.1, 31)], (0, -.1, 1.6)),
        who=[W('arjuna', route=M['a2'], light=dict(rim=1.2), mood=[(0, 'resolve', .6)], look=[(0, AIM)], arms={}, bow=dict(aim=AIM, up=((0, 1),), pull=((0, .35), (2.5, 1)), loose=3.05), side_=((0, -4),), follow=1.0, blinks=(.8,), seed=7)]),
    # 3 the war: he stands before his chariot, the arrows come
    dict(id='03', at=L_[3], set='kuru_dusk', extra='volley', stop=3.0, cam=cam([(0, (-.70, -2.95, 1.22)), (3.3, (-.52, -2.55, 1.30))], [(0, (0, 0, 1.46)), (3.3, (0, 0, 1.50))], [(0, 33), (3.3, 34)], (0, -.1, 1.6)),
        who=[W('bhishma', route=M['b3'], arrows=2, mood=[(0, 'resolve', .8), (2.2, 'pride', .5)], look=[(0, (.6, -8, 1.75))], arms={'R': low, 'L': low}, head=[(0, (0, 0, 0)), (2.0, (0, 0, 0)), (3.2, (-4, 0, 0))], blinks=(1.1, 2.8), seed=9)]),
    # 3b he falls, slowly, and never touches the ground
    dict(id='03b', at=L_[3] + 3.30, set='kuru_dusk', extra='falling', stop=4.0, cam=cam([(0, (-4.45, -.70, 1.25)), (3.9, (-4.15, -.35, 1.22))], [(0, (0, .08, 1.16)), (2.6, (0, .16, .98)), (3.9, (0, .16, .96))], [(0, 25), (3.9, 25)], (0, .2, 1.0)),
        who=[B(tilt=((-.2, -30), (2.5, LIE), (3.9, LIE)), bed=((-.2, (0, -.10, .98)), (2.5, BED), (3.9, BED)), light=dict(rim=1.4), mood=[(0, 'resolve', .5), (2.0, 'calm')], look=[(0, (-.6, -6, 4)), (3.9, (-.6, -3, 5.5))], blinks=(1.7,), seed=11)]),
    # 4 his father's boon
    dict(id='04', at=L_[4], set='kuru_dusk', extra='lying', light='dclose', near=0, stop=2.0, cam=cam([(0, (-1.00, .42, 1.66)), (4.7, (-.80, .54, 1.56))], [(0, (0, .85, 1.10)), (4.7, (0, .87, 1.11))], [(0, 40), (4.7, 42)], f),
        who=[B(mood=[(0, 'calm'), (2.0, 'knowing', .3)], look=[(0, (-3.5, -1.5, 3.2)), (1.4, (-3.5, -1.5, 3.2)), (3.2, (-.8, -2.5, 5))], blinks=(.9, 3.0), seed=13)]),
    # 5 "I will not go yet"
    dict(id='05', at=L_[5], set='kuru_dusk', extra='lying', light='dclose', near=0, stop=2.0, cam=cam([(0, (-.72, .02, 1.86)), (5.1, (-.60, .16, 1.78))], [(0, (0, .87, 1.10)), (5.1, (0, .90, 1.11))], [(0, 43), (5.1, 45)], f),
        who=[B(lips=(4, L_[5]), mood=[(0, 'resolve', .6), (2.2, 'resolve', .9), (3.4, 'knowing', .4)], look=[(0, (-.55, -1.6, 3.4)), (1.8, (-.55, -1.6, 3.4)), (2.8, (-3.0, -1.5, 3.4))], head=[(0, (0, 0, 0)), (.6, (0, 0, 0)), (1.3, (3, 0, 0)), (2.2, (0, 0, 0))], blinks=(1.9, 4.2), seed=15)]),
    # 6 fifty-eight nights
    dict(id='06', at=L_[6], set='kuru_night', extra='lying', light='night', stop=4.0, ev=.10, cam=cam([(0, (-3.85, -2.05, 2.20)), (3.7, (-3.60, -1.75, 2.06))], [(0, (.05, -.03, .96)), (3.7, (.05, -.03, .97))], [(0, 28.5), (3.7, 28)], (0, .4, .98)),
        who=[B(mood=[(0, 'calm')], look=[(0, (-.5, -1.5, 6))], blinks=(1.2, 3.0), seed=17)]),
    # 7 "like a hundred years"
    dict(id='07', at=L_[7], set='kuru_night', extra='lying', light='night', near=0, stop=2.0, ev=.10, cam=cam([(0, (-.80, .30, 1.76)), (4.4, (-.68, .42, 1.69))], [(0, (0, .90, 1.11)), (4.4, (0, .92, 1.11))], [(0, 43), (4.4, 45)], f),
        who=[B(lips=(6, L_[7]), mood=[(0, 'sad', .35), (2.4, 'weep', .45)], look=[(0, (-.3, -1.2, 5)), (2.0, (-.3, -1.2, 5)), (3.4, (-.8, -1.8, 3.4))], blinks=(.8, 2.9), seed=19)]),
    # 8 the sun has turned; the family is back
    dict(id='08', at=L_[8], set='kuru_dawn', extra='lying', stop=5.0, cam=cam([(0, (-4.15, -.70, 1.80)), (3.2, (-3.92, -.55, 1.74))], [(0, (.35, .10, 1.17)), (3.2, (.35, .11, 1.18))], [(0, 26), (3.2, 26)], (.3, 0, 1.2)),
        who=[B(mood=[(0, 'calm'), (1.4, 'smile', .4)], look=[(0, (-.6, -3, 5.5)), (.8, (-.6, -3, 5.5)), (2.4, (1.0, -.1, 2.2))], blinks=(1.0,), seed=21), W('krishna', route=M['k8'], lit=90, floor=0, mood=[(0, 'calm'), (1, 'smile', .3)], look=lk, arms={'R': low, 'L': low}, blinks=(1.6,), seed=22), W('yudhishthira', route=M['y8'], lit=90, floor=0, mood=[(0, 'sad', .4)], look=lk, arms={}, namaste=(-1, -.5), life=.05, blinks=(.9, 2.7), seed=23), W('arjuna', route=M['a8'], lit=90, floor=0, mood=[(0, 'sad', .5)], look=lk, arms={'R': low, 'L': low}, blinks=(2.1,), seed=24)]),
    # 8b he asks Shri Krishna for leave
    dict(id='08b', at=L_[8] + 3.15, set='kuru_dawn', extra='lying', light='close', near=0, stop=2.4, cam=cam([(0, (-.86, .16, 1.76)), (2.8, (-.76, .25, 1.71))], [(0, (.03, .87, 1.11)), (2.8, (.04, .88, 1.11))], [(0, 38), (2.8, 39)], f),
        who=[B(mood=[(0, 'respect', .7), (1.6, 'ask', .5)], look=[(0, (.9, .30, 2.4))], arms={'L': [(0, 'side')], 'R': [(0, 'side'), (.2, 'side'), (1.8, 'heart')]}, blinks=(1.1,), seed=25)]),
    # 9 "death stands bowed before you"
    dict(id='09', at=L_[9], set='kuru_dawn', extra='lying', light='close', near=0, stop=2.4, cam=cam([(0, (-.62, .02, 1.42)), (5.2, (-.42, .12, 1.48))], [(0, (1.05, .52, 1.58)), (5.2, (1.05, .52, 1.62))], [(0, 42), (5.2, 44)], (1.0, .5, 1.65)),
        who=[W('krishna', route=M['k9'], lit=90, floor=0, lips=(8, L_[9]), mood=[(0, 'respect', .6), (2.0, 'give', .6), (4.2, 'smile', .4)], look=[(0, (-.25, .40, 1.12))], light=dict(rim=.8, back='#fff4e6', front='#fff6ea'), follow=.92, arms={'R': [(0, 'calm'), (.6, 'calm'), (2.2, 'bless'), (4.6, 'bless')], 'L': low}, head=[(0, (0, 0, 0)), (2.0, (0, 2, 0)), (3.0, (4, 1, 0)), (4.0, (0, 1, 0))], blinks=(1.0, 3.4), seed=27)]),
    # 10 he draws his breath up: the arrows leave every limb
    dict(id='10', at=L_[10], set='kuru_dawn', extra='free', stop=3.6, cam=cam([(0, (-2.10, -1.70, 1.62)), (1.4, (-2.05, -1.50, 1.60)), (5.8, (-1.55, .10, 1.62))], [(0, (0, -.62, .94)), (1.4, (0, -.52, .94)), (5.8, (0, .66, 1.02))], [(0, 33), (5.8, 35)], (0, .2, .98)),
        who=[B(let=FREE, mood=[(0, 'calm'), (1.2, 'devotion', .9)], chest=((0, 0), (1.4, 0), (3.4, -5), (5.8, -3)), look=[(0, (-.6, -3, 5.5))], blinks=(), seed=29)]),
    # 10b in a moment not one is left; the light lays him down on the flowers
    dict(id='10b', at=L_[10] + 5.80, set='kuru_dawn', extra='sink', stop=4.5, cam=cam([(0, (-4.20, -.75, 1.85)), (3.3, (-3.95, -.60, 1.72))], [(0, (.15, .08, 1.10)), (3.3, (.15, .08, .94))], [(0, 27), (3.3, 27)], (0, .2, .7)),
        who=[B(arrows=0, tilt=((0, LIE), (2.9, -88)), bed=((0, BED), (.25, BED), (2.9, LOW)), mood=[(0, 'devotion', .9)], blinks=(), seed=31), W('yudhishthira', route=M['y10'], lit=90, floor=0, mood=[(0, 'surprise', .7), (2.0, 'respect', .7)], look=[(0, (0, .3, .95)), (2.9, (0, .4, .40))], arms={}, namaste=(-1, -.5), life=.05, blinks=(1.9,), seed=32), W('arjuna', route=M['a10'], lit=90, floor=0, mood=[(0, 'surprise', .8)], look=[(0, (0, .3, .95)), (2.9, (0, .4, .40))], arms={'R': low, 'L': low}, blinks=(1.5,), seed=33)]),
    # 11 his life goes up like a great meteor
    dict(id='11', at=L_[11], set='kuru_dawn', extra='meteor', stop=5.0, cam=cam([(0, (-3.3, -1.7, 1.50)), (4.2, (-3.2, -1.6, 1.38))], [(0, (0, .40, .75)), (.7, (0, .45, .85)), (4.2, (.45, 1.2, 3.35))], [(0, 30), (4.2, 27)], (0, .8, .7)),
        who=[B(arrows=0, tilt=((0, -88),), bed=((0, LOW),), sleep=1, mood=[(0, 'calm')], blinks=(), seed=35)]),
    # 12 he went by his own wish
    dict(id='12', at=L_[12], set='kuru_dawn', extra='laid', light='close', near=0, stop=2.4, cam=cam([(0, (-1.04, .12, 1.20)), (4.3, (-.86, .28, 1.08))], [(0, (0, .84, .30)), (4.3, (0, .88, .31))], [(0, 42), (4.3, 44)], (0, .92, .36)),
        who=[B(arrows=0, tilt=((0, -88),), bed=((0, LOW),), sleep=1, mood=[(0, 'smile', .35)], look=[(0, (0, -1, 6))], arms={'L': [(0, 'side')], 'R': [(0, 'heart')]}, blinks=(), seed=37)]),
    # 13 the question goes to us
    dict(id='13', at=L_[13], set='kuru_dawn', extra='laid', light='close', near=0, stop=2.6, cam=cam([(0, (-.95, -.62, 1.42)), (5.5, (-.70, -.42, 1.50))], [(0, (.96, .10, 1.42)), (5.5, (.96, .10, 1.52))], [(0, 35), (5.5, 37)], (.9, .1, 1.6)),
        who=[W('yudhishthira', route=M['y13'], lit=90, floor=0, mood=[(0, 'devotion', .7), (1.6, 'respect', .6), (3.4, 'smile', .4)], look=[(0, (0, .5, .5)), (1.4, (0, .5, .5)), (2.8, (-.72, -.42, 1.50)), (5.5, (-.70, -.42, 1.50))], arms={}, namaste=(-1, -.5), life=.05, head=[(0, (5, 0, 0)), (1.4, (5, 0, 0)), (2.8, (0, 1, 0))], blinks=(2.0, 4.1), seed=39)])]
    for a in S: a.setdefault('light', a['set'].split('_')[1])
    for a, b in zip(S, S[1:] + [None]): a['dur'] = round((b['at'] if b else TOTAL) - a['at'], 3)
    return S
# ---- people
def before(cast_, who):
    if who == 'krishna': cast_.bansuri = lambda *a, **k: None
    if who == 'arjuna': import functools, props3; cast_.gandiva3 = functools.partial(props3.gandiva3, bow=False)
UP = [(-.13, 1.46, 5, -4), (.12, 1.49, -6, 5), (-.05, 1.37, 3, 8), (.07, 1.30, -4, -6), (-.14, 1.25, 8, 3), (.15, 1.21, -7, -2), (.01, 1.18, 2, -7), (-.09, 1.11, 6, 5), (.10, 1.09, -3, 7), (-.12, 0.81, 4, -6), (.11, 0.76, -5, 4), (-.10, 0.56, 7, 6), (.12, 0.50, -6, -5), (-.11, 0.30, 3, 7), (.10, 0.26, -4, -7)]   # places on his front in his own space: x, height, lean sideways, lean along him
def after(s, who, A):
    if not s.b.modifiers.get('underdhoti'):
        g_ = s.b.vertex_groups.new(name='underdhoti'); g_.add([i for i, p in enumerate(s.co) if .38 < p.z < s.top - .10 and s.isb[i] and abs(p.x) < .30 and s.kit['arm'](i) < .05], 1, 'REPLACE'); m_ = s.b.modifiers.new('underdhoti', 'MASK'); m_.vertex_group = 'underdhoti'; m_.invert_vertex_group = True; s.b.modifiers.move(len(s.b.modifiers) - 1, 0)
    if who == 'arjuna':
        import bow3; from look3 import mat; from props3 import woodmat; s.bow = bow3.Bow(woodmat('handbow'), mat('hgold', '#d9a03c', .24, 1.0), mat('hstr', '#efe6cc', .6), mat('hvane', '#f1ead9', .8), 1, mat('hvane2', '#a5151e', .7)); s.bow.show(False)
    if who == 'bhishma': _arrows(s)
def _shaft(P_, D, L, m, vanes, r=.0050):   # one arrow as one object, from P_ along D; its glow is the colour of the object (red channel), so each one can turn to light by itself
    from mathutils import Vector; import bpy, numpy as np; V, Fc, Mi = [], [], []; k = 8
    def ring(z, q): V.extend([(q * math.cos(a / k * math.tau), q * math.sin(a / k * math.tau), z) for a in range(k)])
    for z, q in ((0, r), (L, r), (L + .012, r * 1.35), (L + .022, r * .5)): ring(z, q)
    for a in range(3): Fc += [[a * k + b, a * k + (b + 1) % k, (a + 1) * k + (b + 1) % k, (a + 1) * k + b] for b in range(k)]; Mi += [0] * k
    if vanes:
        for j in range(3): t = j * math.tau / 3; c, s_ = math.cos(t), math.sin(t); n = len(V); V.extend([(c * r, s_ * r, L - .17), (c * .027, s_ * .027, L - .13), (c * .027, s_ * .027, L - .03), (c * r, s_ * r, L - .015)]); Fc.append([n, n + 1, n + 2, n + 3]); Mi.append(1 if j else 2)
    me = bpy.data.meshes.new('harr'); me.from_pydata(V, [], Fc); [me.materials.append(x) for x in m]
    for p, i in zip(me.polygons, Mi): p.material_index = i; p.use_smooth = i == 0
    o = bpy.data.objects.new('harr', me); bpy.context.collection.objects.link(o); o['base'] = [x for row in (__import__('mathutils').Matrix.Translation(Vector(P_)) @ Vector(D).normalized().to_track_quat('Z', 'Y').to_matrix().to_4x4()) for x in row]; o['z'] = float(P_[2]); o['len'] = L; return o
def _glowmat(name, col, rough):
    from look3 import mat; m = mat(name, col, rough); nt = m.node_tree; p = nt.nodes['Principled BSDF']; i = nt.nodes.new('ShaderNodeObjectInfo'); q = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(i.outputs['Color'], q.inputs[0]); mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = .95; nt.links.new(q.outputs[0], mu.inputs[0]); nt.links.new(mu.outputs[0], p.inputs['Emission Strength']); from base import srgb; p.inputs['Emission Color'].default_value = (*srgb('#ffa21c')[:3], 1); mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; old = p.inputs['Base Color']; src = old.links[0].from_socket if old.links else None; mix.inputs[6].default_value = tuple(old.default_value); nt.links.new(src, mix.inputs[6]) if src else None; mix.inputs[7].default_value = (*srgb('#7a3a04')[:3], 1); nt.links.new(q.outputs[0], mix.inputs[0]); nt.links.new(mix.outputs[2], old); return m
def _arrows(s):   # worked out once on the resting body (never on a posed one: every machine must get the same places)
    import random; from mathutils import Vector; from cine3 import rx; import numpy as np; R = random.Random(25); m = [_glowmat('hwood', '#8a5a2a', .5), _glowmat('hvane', '#f2ead8', .8), _glowmat('hvane2', '#c0202c', .8)]; s.up, s.down = [], []
    for x, z, a, b in UP:
        h, _ = s.cast((x, -.9, z), (0, 1, 0)); h = h if h else Vector((x, -.08, z)); d = Vector((math.tan(math.radians(a)), -1, math.tan(math.radians(b)))).normalized(); s.up.append(_shaft(h - d * .03, d, R.uniform(.36, .46), m, True))
    Q = rx(-LIE); hip = np.array([0, 0, .95]); loc = lambda X: Vector(hip + Q @ (np.asarray(X, 'd') - np.array(BED)))
    for i in range(-3, 4):
        for j in range(-12, 13):
            x, y = i * .066 + R.uniform(-.016, .016), j * .080 + R.uniform(-.022, .022); g = np.array([x + R.uniform(-.09, .09) + x * .4, y + R.uniform(-.09, .09), -.03]); a = loc(g); b = loc((x, y, BED[2])); d = (b - a).normalized(); h, _ = s.cast(a, d, 0, 1.6)
            if h is None or (h - a).length < .45: continue
            s.down.append(_shaft(h + d * .02, -d, (h - a).length + .02, m, False, .0054))
    print('arrows: above', len(s.up), 'below', len(s.down), flush=True)
def _place(s, q, t):   # how far each arrow is on its way into light
    from mathutils import Matrix; k = q.get('arrows', 0); fr = q.get('let')
    for L, on in ((s.up, k in (1, 2)), (s.down, k == 1)):
        for o in L:
            u = 0.0
            if fr: z = max(0, min(1, o['z'] / 1.75)); u = max(0, min(1, (t - fr[0] - z * (fr[1] - fr[0] - .55)) / .55))
            if k == 2 and L is s.up: on = t > .55 + 1.9 * ((s.up.index(o) * 7 % 15) / 15)   # shot 3: they come one after the other
            o.hide_render = not on or u >= 1; b = o['base']; B_ = Matrix([list(b)[i * 4:i * 4 + 4] for i in range(4)]); w = 1 - u ** 3; o.color = (min(1, u * 2.2), 0, 0, 1); o.matrix_world = B_ @ Matrix.Diagonal((w, w, 1 - .25 * u, 1))
def moment(s, who, c, q, t):
    import real; real.tophair(s, True); real.stick(s); from m24 import _together; [_together(s, S_, 1) for S_ in ('R', 'L')] if not q.get('namaste') and not q.get('bow') else None
    if q.get('namaste') and getattr(s, 'hm', None): import look3; look3.armhair(s, s.hm)   # the down of the arms goes with them
    if who == 'bhishma':
        _place(s, q, t); [setattr(o, 'hide_render', bool(q.get('sleep'))) for o in getattr(s, 'eyeparts', [])]
        if q.get('sleep'): _lids(s, q)
    b = getattr(s, 'bow', None)
    if b:
        k = q.get('bow'); b.show(bool(k), bool(k) and bool(k.get('arrows', 1)))
        if k: import bow3; from cine3 import frame_of; from acting import track; loc = frame_of(q, q['route'], t)[3]; r = k.get('loose'); go = 0 if r is None else max(0, min(1, (t - r) / .07)); bow3.draw(s, b, loc(k['aim']), track(k['up'], t), track(k['pull'], t), go, arrows=k.get('arrows', 1) and not (r is not None and t > r))
def _lids(s, q):   # closed for ever, peaceful: the lashes go down with the lids
    import bpy, real; from look3 import expr; expr(s, eyeBlink=1, eyeSquint=.08, mouthSmile=.22, browInnerUp=.05, browDown=0); bpy.context.view_layer.update(); real.hairs(s, s.hm)
# ---- things of one shot only
class _P(list):
    def __init__(p, X): super().__init__(X['all']); p.X = X
GH = ((.20, .36, .11), (0, .42, .0)), ((.11, .14, .10), (0, .93, .07)), ((.17, .54, .08), (0, -.42, -.02)), ((.07, .36, .06), (.29, .30, -.03)), ((.07, .36, .06), (-.29, .30, -.03))
def props_of(S3, c, old):
    import sudarshana as U, sets5; bpy = S3.bpy; [bpy.data.objects.remove(o) for o in old] if old else None; n = set(bpy.data.objects); X = {}; e = c.get('extra')
    if e:   # his shadow and the shadows of the arrows on the cloth: forms the camera does not see (he is his own layer)
        if e in ('lying', 'free', 'sink', 'meteor', 'laid', 'falling'):
            m = S3.mat('ghost', '#808080', .9); X['g'] = []
            for (a, b, h), d in GH: o = S3.P.lathe('ghost', (0, 0, 0), [(-S3.math.cos(i / 12 * S3.math.pi), S3.math.sin(i / 12 * S3.math.pi)) for i in range(13)], m, 24); o.scale = (a, b, h); X['g'].append((o, d))
        if e in ('lying', 'free'):
            h = set(bpy.data.objects); sets5.bedarrows(); X['b'] = [o for o in bpy.data.objects if o not in h]
        for o in [o for o in bpy.data.objects if o not in n]: o.visible_camera = False; o.visible_glossy = False
    if e == 'volley':   # arrows in flight past him
        X['v'] = [(sets5._arrow((0, 0, 0), (0, -1, 0), .86, sets5.arrowmats(), 'fly', .0060), x, z, t0) for x, z, t0 in ((-.95, 1.9, .1), (.80, 1.5, .5), (-.60, 2.25, .9), (1.10, 2.0, 1.2), (-1.2, 1.3, 1.6), (.62, 2.35, 2.0), (-.85, 1.6, 2.4), (.95, 1.7, 2.8))]
    if e in ('free', 'sink', 'meteor'): X['glow'] = U.halo('bodyglow', '#ffcb80', 2.6, .0, 2.4); X['l'] = S3.light('POINT', (0, 0, 1), 0, .1, '#ffd890'); X['l'].data.shadow_soft_size = .4
    if e == 'meteor': X['orb'] = U.halo('orb', '#fff0c8', 8, .0, 2.0); X['aura'] = _thin(U.halo('aura', '#ffb23c', 2.2, .0, 2.0), .75); X['tr'] = [_thin(U.halo('trail%d' % i, '#ffdc94' if i < 14 else '#ffc766' if i < 32 else '#ffb44a', 3.4 - 1.7 * i / 64, .0, 2.4), .42 * (1 - i / 66) ** 1.3) for i in range(64)]; bpy.context.scene.cycles.transparent_max_bounces = 128
    X['all'] = [o for o in bpy.data.objects if o not in n]; return _P(X)
def _thin(o, k):   # a halo that lets more of the sky through
    nt = o.data.materials[0].node_tree; x = next(n for n in nt.nodes if n.type == 'MIX_SHADER'); src = x.inputs[0].links[0].from_socket; m = nt.nodes.new('ShaderNodeMath'); m.operation = 'MULTIPLY'; m.inputs[1].default_value = k; nt.links.new(src, m.inputs[0]); nt.links.new(m.outputs[0], x.inputs[0]); return o
def _life(t): u = max(0, min(1, (t - .55) / 3.2)); u = u * u * (1.6 - .6 * u); return (.02 + .75 * u, 1.10 + 1.0 * u + 2.0 * u * u, .34 + 1.0 * u + 7.5 * u * u)   # from the crown of his head into the sky
def props_at(S3, c, p, t):
    import sudarshana as U; from acting import track; X = p.X; e = c.get('extra'); V = S3.Vector; sm = lambda a, b: (lambda x: x * x * (3 - 2 * x))(max(0, min(1, (t - a) / (b - a)))); M = S3.Matrix
    who = next((q for q in c['who'] if q['who'] == 'bhishma' and q.get('bed')), None); b = track(who['bed'], t) if who else LOW
    if 'g' in X:
        T = track(who['tilt'], t) if who else -88; k = max(0, min(1, (-T - 30) / 52))
        for o, d in X['g']: o.location = (b[0] + d[0], b[1] + d[1] * k, b[2] + d[2] + (1 - k) * d[1] * .8)
    if 'b' in X:
        for o in X['b']:
            y = o.matrix_world.translation.y
            if e == 'free': z = max(0, min(1, (y + .95) / 1.75)); o.hide_render = t > FREE[0] + z * (FREE[1] - FREE[0] - .55) + .4
    for A_L, x, z, t0 in X.get('v', ()):
        u = t - t0; W = M.Translation((x, -14 + 34 * u, z + .25 - .5 * 2.2 * (u - .4) ** 2)) @ M.Rotation(S3.math.pi / 2, 4, 'X')
        for o in A_L: o.matrix_world = W; o.hide_render = not 0 < u < .9
    if 'glow' in X:
        g = {'free': .55 * sm(FREE[0], FREE[0] + 1), 'sink': 1 - .55 * sm(1.6, 3.2), 'meteor': .45 * (1 - sm(1.0, 2.2))}[e]; y = {'free': -.7 + 1.35 * sm(FREE[0], FREE[1])}.get(e, .1); U.face_camera(X['glow'], V((.25, y, b[2] + .05)), 1.25 * g + .001); X['l'].location = (0, y, b[2] + .55); X['l'].data.energy = 42 * g
    if 'orb' in X:
        at = V(_life(t)); g = sm(.05, .7); U.face_camera(X['orb'], at, .22 * g * (1 + .05 * S3.math.sin(6 * t)) + .001); U.face_camera(X['aura'], at + (at - V(S3.bpy.context.scene.camera.matrix_world.translation)).normalized() * .06, .62 * g * (1 + .04 * S3.math.sin(4 * t)) + .001)
        for i, o in enumerate(X['tr']): q = t - .60 * ((i + 1) / 64) ** .75; U.face_camera(o, V(_life(q)), (.15 * (1 - .82 * i / 64) * g if q > .55 else 0) + .0001)
        X['l'].location = at; X['l'].data.energy = 60 * g
SOUND = dict(voice=[(A_ + (l[1].replace('s13.', 's13y.') if os.environ.get('PLATFORM') == 'youtube' else l[1]), l[4], 0) for l in LINES], music=(REEL + '/audio/score.mp3', 0, 0), bed=[], hush=[(L_[10] + 5.35, L_[10] + 5.75, .30)],
    fx=[('shimmer', 4.6, -15, 0, 2.4), ('bowdraw', L_[2] + .9, -13, 0, 1.6), ('bowshot', L_[2] + 3.01, -7, 0, 1.2), ('arrowsfly', L_[3] + .3, -10, 0, 1.2), ('arrowsfly', L_[3] + 1.7, -12, 0, 1.2), ('drum', L_[3] + 5.6, -8, 0, 1.6), ('night', L_[6], -16, 0, 7.9), ('bell', L_[8] + .1, -17, 0, 3.0), ('shimmer', L_[10] + FREE[0], -13, 0, 2.5), ('shimmer', L_[10] + 3.9, -11, 0, 2.5), ('rise', L_[11] + .4, -11, 0, 3.4)])
import importlib.util
if importlib.util.find_spec('bpy'):
    SHOTS = shots()
    for c in SHOTS: c['n'] = int(round(c['dur'] * FPS)) + 1; c['every'] = 1 if FPS < 30 else c.get('each') or 2 * FPS // 30
