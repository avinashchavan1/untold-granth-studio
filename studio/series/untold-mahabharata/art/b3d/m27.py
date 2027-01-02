"""M27: Ashwatthama's curse was not forever (Jan 1 2027). ~76 s, 15 shots, one slow camera move each (SHOTPLAN.md in the reel's folder). Places: sets5 (the plain at dusk, night, morning) and kuru_river (the same morning with the river behind it).
No blood, no wound, no killing: the night attack is a shadow on tents and five lamps that go out. The gem is there in 03, 04, 06, 08, 09 and gone in 01, 02, 07, 10, 13 (`gem` on the person; one figure for the whole film, NOGEM is not needed).
Every time inside a shot is written for its planned length (`was`) and stretched to the length the voices really have (fit). Without src/timeline.json the planned times are used, so cameras and bodies can be checked before the voices exist."""
import os, sys, json, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); REEL = os.path.join(HERE, '../../reels/M27'); A_ = REEL + '/audio/proc/'; FPS = int(os.environ.get('RATE') or (60 if os.environ.get('FPS60') else 30))
CALM = True; ART = HERE
PEOPLE = {'ashwatthama': 'ashwatthama', 'yudhishthira': 'yudhishthira'}   # Shri Krishna has his own builder
PLAN = {1: 0, 2: 7, 3: 12, 4: 23, 5: 28.5, 6: 32, 7: 35, 8: 41, 9: 45.5, 10: 52, 11: 58, 12: 62, 13: 69}; SPLIT = {(1, 1): 4.0, (3, 1): 15.0, (4, 1): 27.0, (10, 1): 55.0}
_f = REEL + '/src/timeline.json'; DRAFT = not os.path.exists(_f)
if DRAFT: L_, TOTAL, LINES, sub = dict(PLAN), 76.0, [], (lambda i, k: SPLIT[i, k])
else:
    T_ = json.load(open(_f)); TOTAL = T_['total']; LINES = [(c['voice'], os.path.basename(c['audio']), 0, c['speech'], c['aStart'], c['hi'], c['en']) for c in T_['shots']]; L_ = {c['id']: c['start'] for c in T_['shots']}; C_ = {c['id']: c for c in T_['shots']}
    def sub(i, k):   # where the second sentence of a line begins; a line kept as one sentence is cut where the plan cuts it
        s = C_[i].get('sent') or [0]; a = PLAN[i]; b = PLAN.get(i + 1, 76); return round(C_[i]['vStart'] + s[k] - .08 if len(s) > k else L_[i] + C_[i]['dur'] * (SPLIT[i, k] - a) / (b - a), 3)
from m25 import LIGHT as _L; LIGHT = dict(_L, dusk=dict(_L['dusk'], back='#ffcfa6', front='#fff0dc'), dclose=dict(_L['dclose'], back='#ffd2ac', front='#fff3e6'), night=dict(_L['night'], front='#fff4e4'), morning=_L['dawn'], river=_L['dawn'], moon=dict(k=.20, key=.50, rim=1.5, cards=.12, fill=2.0, face=.5, back='#a9c0ff', front='#aebfee'))
from m22f import voice as _v; import m22f as F
def voice(SP, q): F.LINES, F.A_ = LINES, A_; return _v(SP, q)
AR, YR, HAND = (0, .46), (0, -.58), (.087, -.105, 1.288)   # shot 09 on the river bank: he looks toward -y, Yudhishthira toward him; HAND = where the gem goes from one to the other
def motions():
    from mocap3 import Motion; wait = lambda a, amp=.5: [dict(clip='137_41', a=a, at=-1.5, rate=.8, hold=True, amp=amp)]; talk = lambda a, rate=.45: [dict(clip='18_08', a=a, at=-1.5, rate=rate, hold=True, amp=.7)]; m = lambda p, h, takes, **q: Motion(takes, anchor=(1.5, *p, h), T=(-2, 12), **q)
    walk = lambda a, at, p, h, rate: Motion([dict(clip='142_13', a=a, at=at, rate=rate)], anchor=(0, *p, h), T=(-1.5, 8), track=.07)
    return dict(a1=m((0, 0), 0, wait(4.0, .35)), a3=m((0, 0), -16, wait(2.4, .35)), a4=m((0, 0), 6, wait(5.6, .35)), a6=m((0, 0), 0, wait(2.4, .35)), a7=m((0, 0), 10, wait(4.0, .4)), a8=m((0, 0), 0, talk(2.9)), a9=m(AR, 0, wait(4.0, .35)), y9=m(YR, 180, wait(2.4, .35)), k1=m((0, 0), -4, wait(4.0)), k5=m((0, 0), 4, wait(4.0)),
        a2=walk(11.9, -.6, (0, .2), 180, .78), a10=walk(11.9, -.6, (.1, .4), 180, .72))
def fit(c, was):   # planned seconds -> real seconds, for everything that is written as (time, ...)
    k = c['dur'] / was; T = lambda L: type(L)((x[0] * k, *x[1:]) for x in L); c['cam'] = {n: T(v) if n in ('loc', 'at', 'lens') else v for n, v in c['cam'].items()}; c['k'] = k
    for q in c['who']:
        for n in ('mood', 'look', 'head', 'lean', 'chest', 'finger', 'side_'): q[n] = T(q[n]) if n in q else None
        [q.pop(n) for n in [n for n, v in q.items() if v is None]]
        if q.get('arms'): q['arms'] = {S_: T(v) for S_, v in q['arms'].items()}
        q['blinks'] = tuple(b * k for b in q.get('blinks', ()))
    return c
def shots():
    F.shots() if not getattr(F, 'SHOTS', None) else None; import acting
    acting.G.update(calm=((.30, -.06, -1), (.02, -.42, -1), (0, -.35, -1), (-1, .1, 0), 20), rest=((.24, -.08, -1), (-.10, -.52, -.90), (-.05, -.40, -1), (-1, .1, -.1), 15), raised=((.38, -.40, -.84), (.06, -.56, 1), (.02, -.12, 1), (-.45, -.9, .05), 66), earth=((.34, -.38, -.86), (.04, -1, .06), (.08, -1, -.10), (0, -.15, -1), 8), reed=((.34, -.34, -.88), (-.10, -1, .12), (-.10, -.70, .70), (-.80, -.10, .30), 58),
        fore=((.30, -.45, -.85), (.02, -1, .05), (-.05, -.95, .20), (-.95, .10, .10), 18), gem=((.36, -.87, -.22), (.02, .16, .98), (-.02, .10, .99), (-.85, .50, -.05), 14), give=((.20, -.52, -.84), (-.14, -1, .16), (-.06, -1, -.20), (0, .25, -1), 34), take=((.26, -.58, -.78), (-.60, -.82, .04), (-.34, -.94, .0), (0, .1, 1), 14), wrap=((.34, -.32, -.90), (-.94, -.46, .22), (-1, -.16, .08), (0, 1, .1), 30), low=((.20, -.06, -1), (.02, -.28, -1), (0, -.24, -1), (-1, .1, 0), 22))
    M = motions(); wind = ((0, (-.08, .06)), (2.5, (.05, .10)), (6, (-.06, .06))); calm = [(0, 'calm')]; low = [(0, 'low')]; W = lambda who, **k: dict(who=who, wind=wind, gust=.22, wide=.03, curl=20, **k); cam = lambda loc, at, lens, focus=None: dict(loc=loc, at=at, lens=lens, flow=1, **({'focus': focus} if focus else {})); As = lambda **k: W('ashwatthama', **k)
    f = (0, -.10, 1.85); b3, b4, b10 = sub(3, 1), sub(4, 1), sub(10, 1)
    S = [
    # 1 the claim: his face, no gem, alone on the empty plain
    (4.0, dict(id='01', at=0.0, set='kuru_dusk', light='dclose', near=0, stop=2.4, cam=cam([(0, (-.50, -2.00, 1.62)), (4, (-.34, -1.62, 1.68))], [(0, (0, 0, 1.67)), (4, (0, 0, 1.72))], [(0, 37), (4, 37)], f),
        who=[As(rim=.15, route=M['a1'], floor=0, mood=[(0, 'sad', .5), (2.4, 'resolve', .5)], look=[(0, (.5, -2.2, 1.05)), (1.6, (.5, -2.2, 1.05)), (2.7, (-.36, -1.75, 1.67)), (4, (-.34, -1.62, 1.68))], head=[(0, (4, 0, 0)), (1.6, (4, 0, 0)), (2.9, (0, 0, 0))], arms={'R': low, 'L': low}, blinks=(1.5,), seed=3)])),
    # 1b the stake: the curse had a number; one finger goes up
    (3.0, dict(id='01b', at=sub(1, 1), set='kuru_morning', light='close', near=0, stop=2.4, cam=cam([(0, (.34, -2.04, 1.50)), (3, (.24, -1.84, 1.52))], [(0, (-.13, 0, 1.49)), (3, (-.13, 0, 1.51))], [(0, 34), (3, 34)], (0, -.08, 1.65)),
        who=[W('krishna', route=M['k1'], floor=0, mood=[(0, 'calm'), (1.4, 'resolve', .5)], look=[(0, (.5, -2.6, 1.55))], arms={'R': [(0, 'calm'), (.2, 'calm'), (1.9, 'raised')], 'L': calm}, finger=((.6, 0), (1.9, 1)), blinks=(.9,), seed=5)])),
    # 2 what people believe: a lone walker in the night mist, far away, from behind
    (5.0, dict(id='02', at=L_[2], set='kuru_night', light='moon', extra='veil', stop=4.5, ev=.15, hide=[('cloth_', 0, 0), ('clothb', 0, 0)], cam=cam([(0, (-1.10, -5.4, 1.42)), (5, (-.95, -4.7, 1.46))], [(0, (0, 1.0, 1.05)), (5, (0, 3.0, 1.12))], [(0, 33), (5, 33)]),
        who=[As(route=M['a2'], lit=0, tuck=1, mood=[(0, 'calm')], look=[(0, (0, 14, .9))], head=[(0, (6, 0, 0))], arms={}, blinks=(), seed=7)])),
    # 3 who he is: he turns to the lamp, the gem shines
    (3.0, dict(id='03', at=L_[3], set='kuru_night', light='night', extra='lamp', near=0, stop=2.4, ev=.10, cam=cam([(0, (-.62, -1.95, 1.60)), (3, (-.46, -1.66, 1.66))], [(0, (0, 0, 1.66)), (3, (0, 0, 1.71))], [(0, 37), (3, 37)], f),
        who=[As(route=M['a3'], floor=0, gem=((0, .8), (1.2, .9), (2.2, 2.4)), mood=[(0, 'resolve', .6), (2, 'pride', .5)], look=[(0, (1.5, -2.2, 1.35)), (.7, (1.5, -2.2, 1.35)), (2.0, (-.9, -2.0, 1.64))], arms={'R': low, 'L': low}, blinks=(.8,), seed=9)])),
    # 3b the sleeping camp: his shadow falls over the tents, five lamps go out one by one
    (8.0, dict(id='03b', each=1, at=b3, set='kuru_night', extra='camp', stop=5.0, ev=.12, cam=cam([(0, (-.9, -3.4, 1.55)), (8, (-.5, -2.5, 1.60))], [(0, (0, 6.5, 1.35)), (8, (0, 6.5, 1.40))], [(0, 30), (8, 30)], (0, 5.6, 1.0)), who=[])),
    # 4 a blade of reed in his left hand; it burns with light, the light leaves his hand
    (4.0, dict(id='04', at=L_[4], set='kuru_river', light='close', stop=2.6, cam=cam([(0, (.62, -2.35, 1.44)), (4, (.50, -2.10, 1.48))], [(0, (.08, 0, 1.52)), (4, (.10, 0, 1.54))], [(0, 32), (4, 32)], (.1, -.3, 1.4)),
        who=[As(route=M['a4'], gem=((0, .8),), reed=(1.0, 3.0), orb=1, mood=[(0, 'anger', .5), (1.8, 'rage', .45), (3.2, 'anger', .6)], look=[(0, (.50, -.62, 1.74)), (1.0, (.50, -.62, 1.74)), (2.4, (.52, -.62, 1.92)), (3.6, (1.8, -2.4, 1.7))], arms={'L': [(0, 'reed')], 'R': low}, life=.2, blinks=(1.2,), seed=11)])),
    # 5 Shri Krishna speaks the curse; his hand opens over the earth
    (5.0, dict(id='05', at=b4, set='kuru_morning', light='close', near=0, stop=2.2, cam=cam([(0, (-.50, -2.05, 1.50)), (5, (-.36, -1.84, 1.52))], [(0, (-.05, 0, 1.38)), (5, (-.06, 0, 1.39))], [(0, 33), (5, 33)], (0, -.08, 1.65)),
        who=[W('krishna', route=M['k5'], floor=0, lips=(4, b4), mood=[(0, 'calm'), (1.4, 'resolve', .7)], look=[(0, (.3, -3, 1.6))], arms={'R': [(0, 'calm'), (2.1, 'calm'), (3.8, 'earth')], 'L': calm}, head=[(0, (0, 0, 0)), (2.0, (0, 0, 0)), (2.8, (3, 0, 0)), (4.2, (0, 0, 0))], blinks=(1.0, 4.3), seed=13)])),
    # 6 he understands the number; his eyes fall
    (3.0, dict(id='06', at=L_[6], set='kuru_river', light='close', near=0, stop=2.2, cam=cam([(0, (.44, -1.66, 1.68)), (3, (.34, -1.48, 1.70))], [(0, (0, 0, 1.71)), (3, (0, 0, 1.71))], [(0, 35), (3, 35)], f),
        who=[As(route=M['a6'], floor=0, gem=((0, .8),), mood=[(0, 'surprise', .45), (1.5, 'sad', .8)], look=[(0, (.1, -3, 1.80)), (1.3, (.1, -3, 1.80)), (2.5, (.25, -1.7, .95))], head=[(0, (0, 0, 0)), (1.3, (0, 0, 0)), (2.6, (5, 0, 0))], arms={'R': low, 'L': low}, blinks=(1.35,), seed=15)])),
    # 7 the life he will have: he looks back, nobody is there; he draws the shawl round himself
    (6.0, dict(id='07', at=L_[7], set='kuru_dusk', stop=3.4, cam=cam([(0, (-.95, -3.20, 1.46)), (6, (-.70, -2.65, 1.52))], [(0, (0, 0, 1.36)), (6, (0, 0, 1.45))], [(0, 39), (6, 39)], (0, -.1, 1.5)),
        who=[As(route=M['a7'], neck=70, mood=[(0, 'sad', .6), (3.4, 'sad', .9)], look=[(0, (.3, -3.5, 1.4)), (.6, (.3, -3.5, 1.4)), (2.2, (3.4, .5, 1.5)), (3.1, (3.4, .5, 1.5)), (4.6, (.1, -2.2, .9))], arms={'R': [(0, 'low'), (3.4, 'low'), (5.0, 'wrap')], 'L': low}, head=[(0, (0, 0, 0)), (3.4, (0, 0, 0)), (5.0, (7, 0, 0))], blinks=(1.4, 3.3, 5.2), seed=17)])),
    # 8 the gem he was born with; he speaks, his fingers go to it
    (11.0, dict(id='08', at=L_[8], set='kuru_river', light='close', near=0, stop=2.2, cam=cam([(0, (.60, -2.10, 1.62)), (4.5, (.50, -1.92, 1.66)), (11, (.38, -1.68, 1.68))], [(0, (-.02, 0, 1.66)), (11, (-.06, 0, 1.72))], [(0, 36), (11, 36)], f),
        who=[As(route=M['a8'], floor=0, lips=(8, L_[8]), gem=((0, .5), (1.2, .5), (2.8, 2.6), (8, 1.6)), mood=[(0, 'calm'), (4.2, 'pride', .7), (8.5, 'pride', .9)], look=[(0, (-.5, -3, 1.5)), (3.5, (-.5, -3, 1.5)), (4.6, (.45, -2.6, 1.74))], arms={'R': [(0, 'low'), (4.0, 'low'), (6.5, 'gem', 'fore'), (8.8, 'gem'), (11.0, 'low', 'fore')], 'L': low}, head=[(0, (0, 0, 0)), (4.5, (0, 0, 0)), (6.0, (-3, 0, 0))], life=.2, touch=(5.9, 7.1, 8.3, 9.4), blinks=(1.6, 4.3, 7.4, 9.9), seed=19)])),
    # 9 he gives the gem
    (3.0, dict(id='09', at=L_[10], set='kuru_river', stop=3.2, cam=cam([(0, (-3.55, -.20, 1.48)), (3, (-3.20, -.12, 1.46))], [(0, (0, -.02, 1.27)), (3, (0, -.02, 1.26))], [(0, 30), (3, 30)], (0, 0, 1.3)),
        who=[As(route=M['a9'], lit=0, gem='hand', pass_=(1.5, 2.1), mood=[(0, 'sad', .8)], look=[(0, (0, -.05, 1.15))], head=[(0, (4, 0, 0))], arms={'R': [(0, 'give'), (3.5, 'give')], 'L': low}, life=.12, blinks=(1.0,), seed=21), W('yudhishthira', route=M['y9'], lit=180, pass_=(1.5, 2.1), mood=[(0, 'calm'), (1.8, 'respect', .7)], look=[(0, (0, .05, 1.15))], head=[(0, (3, 0, 0))], arms={'R': [(0, 'take')], 'L': calm}, life=.12, blinks=(.7, 2.4), seed=22)])),
    # 10 he goes, head low, into the mist
    (3.0, dict(id='10', at=b10, set='kuru_morning', extra='veil', stop=4.5, cam=cam([(0, (.95, -4.6, 1.45)), (3, (.85, -4.2, 1.46))], [(0, (.05, 1.0, 1.05)), (3, (.05, 2.0, 1.08))], [(0, 33), (3, 33)]),
        who=[As(route=M['a10'], lit=0, tuck=1, mood=[(0, 'sad', .7)], look=[(0, (0, 12, .6))], head=[(0, (9, 0, 0))], arms={}, blinks=(), seed=23)])),
    # 11 his footprints; the wind covers the last one
    (4.0, dict(id='11', each=1, at=L_[11], set='kuru_morning', extra='prints', stop=5.0, cam=cam([(0, (-.55, -2.30, 1.30)), (4, (-.40, -1.80, 1.22))], [(0, (0, .55, .05)), (4, (0, .95, .05))], [(0, 30), (4, 30)], (0, .5, 0)), who=[])),
    # 12 seven lights, the seven great sages of a future age; the seventh wakes on his name
    (7.0, dict(id='12', each=1, at=L_[12], set='kuru_night', extra='seven', stop=8.0, ev=.10, cam=cam([(0, (0, -6.0, 1.50)), (7, (0, -5.2, 1.60))], [(0, (0, 20, 6.2)), (7, (0, 20, 8.0))], [(0, 25), (7, 25)], (0, 20, 8)), who=[])),
    # 13 the question goes to us; loops into the hook
    (7.0, dict(id='13', at=L_[13], set='kuru_dusk', light='dclose', near=0, stop=2.4, cam=cam([(0, (-.30, -1.55, 1.68)), (7, (-.50, -2.00, 1.62))], [(0, (0, 0, 1.72)), (7, (0, 0, 1.67))], [(0, 37), (7, 37)], f),
        who=[As(rim=.15, route=M['a1'], floor=0, mood=[(0, 'sad', .6), (1.6, 'knowing', .4), (5.2, 'sad', .5)], look=[(0, (.5, -2.2, 1.1)), (.5, (.5, -2.2, 1.1)), (1.6, (-.34, -1.6, 1.68)), (5.2, (-.45, -1.9, 1.63)), (6.9, (.5, -2.2, 1.05))], head=[(0, (4, 0, 0)), (.5, (4, 0, 0)), (1.8, (0, 0, 0)), (5.2, (0, 0, 0)), (6.9, (4, 0, 0))], arms={'R': low, 'L': low}, blinks=(1.1, 3.4, 5.4), seed=25)]))]
    for (w, a), b in zip(S, S[1:] + [None]): a.setdefault('light', a['set'].split('_')[1]); a['dur'] = round((b[1]['at'] if b else TOTAL) - a['at'], 3); fit(a, w)
    return [a for _, a in S]
# ---- people
def before(cast_, who):
    if who == 'krishna': cast_.bansuri = lambda *a, **k: None
def after(s, who, A):
    if not s.b.modifiers.get('underdhoti'):
        g_ = s.b.vertex_groups.new(name='underdhoti'); g_.add([i for i, p in enumerate(s.co) if .38 < p.z < s.top - .10 and s.isb[i] and abs(p.x) < .30 and s.kit['arm'](i) < .05], 1, 'REPLACE'); m_ = s.b.modifiers.new('underdhoti', 'MASK'); m_.vertex_group = 'underdhoti'; m_.invert_vertex_group = True; s.b.modifiers.move(len(s.b.modifiers) - 1, 0)
    import bpy, sudarshana as U; from look3 import mat
    if who in ('ashwatthama', 'yudhishthira'):   # the same stone in a hand
        s.stone = _stone(); s.stone.hide_render = True; s.stoneglow = U.halo('stoneglow', '#8fc0ff', 1.3, .0, 2.4); s.stoneglow.hide_render = True
    if who == 'ashwatthama':
        s.gemobj = [o for o in bpy.data.objects if o.type == 'MESH' and o.name.split('.')[0] == 'mani']; print('gem on the forehead:', len(s.gemobj), flush=True)
        if not s.gemobj: raise SystemExit('M27: he was built without the gem (NOGEM is set?)')
        s.reedo = _reed(mat('reed', '#8c9a3e', .6)); s.orb = U.halo('orb', '#ffe6a0', 7, .0, 3.2, rays=.75); s.orb2 = U.halo('orb2', '#ffb03a', .50, .0, 2.2, rays=.5); [setattr(o, 'hide_render', True) for o in (s.reedo, s.orb, s.orb2)]
def _stone(r=.0085):   # long rounded crystal, lit from inside (same colours as props3.mani3)
    from look3 import mat; from base import srgb; from bow3 import _new, _rings; m = mat('stone', '#7db4f2', .05); p = m.node_tree.nodes['Principled BSDF']; p.inputs['Coat Weight'].default_value = 1; p.inputs['Emission Color'].default_value = (*srgb('#3f8cff')[:3], 1); p.inputs['Emission Strength'].default_value = .8
    n, k = 9, 24; V = [(r * math.sin(math.pi * i / (n - 1)) * math.cos(a / k * math.tau) + 0, r * math.sin(math.pi * i / (n - 1)) * math.sin(a / k * math.tau), -1.35 * r * math.cos(math.pi * i / (n - 1))) for i in range(n) for a in range(k)]; return _new('stone', V, _rings(n, k), m)
def _reed(m, L=.46, n=22):   # a blade of reed: folded along its middle, thin to the tip, a little bent
    from bow3 import _new; V = []
    for i in range(n): u = i / (n - 1); w = .0055 * (1 - u) ** .6 * min(1, .35 + 6 * u) + .0002; x = .050 * u ** 2.2; V += [(x - w, 0, L * u), (x, w * .55, L * u), (x + w, 0, L * u)]
    o = _new('reed', V, [[3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3] for i in range(n - 1) for j in (0, 1)], m); d = o.modifiers.new('thick', 'SOLIDIFY'); d.thickness = .0008; return o
def _palm(s, S_, up=.016):   # the middle of an open hand, a little above the skin (the actor's own space)
    from mathutils import Vector; pb = s.rig.pose.bones; w, f = pb['wrist.' + S_].head.copy(), pb['finger3-1.' + S_].head.copy(); return w.lerp(f, .78) + (pb['wrist.' + S_].matrix.to_3x3() @ s._pn[S_]).normalized() * (.018 + up)
def _reach(s, S_, tip, T, w):   # the last centimetres of a gesture: shoulder and elbow bring `tip` (a place on the hand) exactly to T; the hand keeps its own direction. w 0..1
    from mathutils import Vector as V, Matrix as X; import bpy; pb = s.rig.pose.bones; up = bpy.context.view_layer.update; up(); p = lambda n, e='head': getattr(pb[n + '.' + S_], e).copy()
    def swing(n, a, b): b_ = pb[n + '.' + S_]; h = b_.head.copy(); b_.matrix = X.Translation(h) @ a.rotation_difference(b).to_matrix().to_4x4() @ X.Translation(-h) @ b_.matrix; up()
    for _ in range(3):
        H, E, W, d = p('upperarm01'), p('lowerarm01'), p('wrist'), (p('wrist', 'tail') - p('wrist')).normalized(); v = W + (V(T) - tip()) * w - H; a, b = (E - H).length, (W - E).length; l = min(v.length, .995 * (a + b)); v.normalize(); o = (E - H) - v * (E - H).dot(v); ca = max(-1, min(1, (a * a + l * l - b * b) / (2 * a * l))); K = H + v * a * ca + o.normalized() * a * math.sqrt(1 - ca * ca)
        swing('upperarm01', E - H, K - H); swing('lowerarm01', p('wrist') - p('lowerarm01'), H + v * l - p('lowerarm01')); swing('wrist', p('wrist', 'tail') - p('wrist'), d)
        if w < 1: break
    return (V(T) - tip()).length
def _two(s, S_, w):   # first and middle finger straight, the others folded under the thumb: two fingertips at the stone, the face stays free
    import bpy; pb = s.rig.pose.bones
    for f, c in ((2, 5), (3, 8), (4, 62), (5, 66)):
        for j in (1, 2, 3): b = pb['finger%d-%d.%s' % (f, j, S_)]; b.rotation_mode = 'XYZ'; x = b.rotation_euler.copy(); b.rotation_euler = (x[0] * (1 - w) + math.radians(c * (.8 + .12 * f)) * w, x[1] * (1 - w), x[2] * (1 - w))
    bpy.context.view_layer.update(); T_ = pb['finger4-2.' + S_].head + (pb['wrist.' + S_].matrix.to_3x3() @ s._pn[S_]).normalized() * .014
    for n in ('finger1-2.', 'finger1-3.'): h = pb[n + S_]; d = (h.tail - h.head).normalized(); s.aim(n + S_, tuple(d * (1 - w) + (T_ - h.head).normalized() * w))
def _hand(s, S_, u, l, h, n, w):   # arm, forearm, hand and palm set outright (his own space): acting.palm lets the forearm take part of the twist, and then the hand points elsewhere (M27: a goose neck at the wrist)
    import bpy; from mathutils import Vector as V, Matrix as X; pb = s.rig.pose.bones
    for b, d in (('upperarm01.', u), ('lowerarm01.', l), ('wrist.', h)): x = pb[b + S_]; c = (x.tail - x.head).normalized(); s.aim(b + S_, tuple(c * (1 - w) + V(d).normalized() * w)); bpy.context.view_layer.update()
    x = pb['wrist.' + S_]; ax = (x.tail - x.head).normalized(); a, b = [(v - ax * v.dot(ax)).normalized() for v in ((x.matrix.to_3x3() @ s._pn[S_]).normalized(), V(n).normalized())]; g = math.atan2(ax.dot(a.cross(b)), a.dot(b)) * w; o = x.head.copy(); x.matrix = X.Translation(o) @ X.Rotation(g, 4, ax) @ X.Translation(-o) @ x.matrix; bpy.context.view_layer.update()
def _tips(s, S_, up=0.0): from mathutils import Vector; pb = s.rig.pose.bones; return sum((pb['finger%d-3.%s' % (i, S_)].tail for i in (2, 3)), Vector()) / 2 + Vector((0, 0, up))
def _gemat(s):   # where the stone on his forehead is now
    import numpy as np; from mathutils import Vector as V
    if not hasattr(s, 'gem0'): o = s.gemobj[0]; a = np.array([v.co[:] for v in o.data.vertices]).mean(0); s.gem0 = o.matrix_world @ V(a)
    return s.rig.pose.bones['head'].matrix @ s.rig.data.bones['head'].matrix_local.inverted() @ s.gem0
def moment(s, who, c, q, t):
    import bpy, real, sudarshana as U; from acting import track; from mathutils import Vector as V, Matrix as X; from m24 import _together, _finger; from cine3 import frame_of; sm = lambda a, b: (lambda x: x * x * (3 - 2 * x))(max(0, min(1, (t - a) / (b - a)))); k = c.get('k', 1)
    if not getattr(s, 'knotted', 0): real.tophair(s, True)   # Ashwatthama has his own hair there
    real.stick(s); [_together(s, S_, .35 if q.get('finger') and S_ == 'R' else 1) for S_ in 'RL']; q.get('finger') and _finger(s, track(q['finger'], t)); bpy.context.view_layer.update()
    if q.get('touch'):   # his fingertips rest at the edge of the stone and do not cover it
        a, b, e, f_ = [x * k for x in q['touch']]; w = sm(a, b) * (1 - sm(e, f_)); w > 0 and _two(s, 'R', w); w > 0 and _hand(s, 'R', (-.05, -.29, .02), (.155, .04, .245), (.55, .60, .58), (.10, .80, -.60), w); w > 0 and _reach(s, 'R', lambda: _tips(s, 'R'), _gemat(s) + V((-.016, -.012, -.010)), w)
    if q.get('pass_') and who == 'ashwatthama':   # he lowers the stone into the open palm, then draws his hand back
        a, b = [x * k for x in q['pass_']]; H = V(frame_of(q, q['route'], t)[3](HAND)); w = 1.0; z_ = sm(b - .15 * k, b + .55 * k);   # first back, then down: the hand once fell straight through the other one
        u = 1 - sm(a - .9 * k, a); w > 0 and _reach(s, 'R', lambda: _tips(s, 'R'), H + V((0, .03 * u + .12 * z_, .022 + .075 * u + .05 * sm(a, b))), w)
    if q.get('touch') or q.get('pass_'): import look3; look3.armhair(s, s.hm)
    g = q.get('gem')
    if who == 'ashwatthama':
        [setattr(o, 'hide_render', not g or g == 'hand') for o in s.gemobj]
        if g and g != 'hand': e = track(tuple((a * k, b) for a, b in g), t); s.mani.inputs['To Min'].default_value = .10 + .30 * max(0, e - .5); s.mani.inputs['To Max'].default_value = .34 * e; gm_ = s.gemobj[0].data.materials[0].node_tree.nodes['Principled BSDF']; gm_.inputs['Base Color'].default_value = (.10, .30, .80, 1); gm_.inputs['Roughness'].default_value = .04; gm_.inputs['Subsurface Weight'].default_value = .15   # a deep blue stone, brighter toward its rim: lit flat it looked like a sticker
        for o_, f_ in ((s.orb, 3.6), (s.orb2, 1.35)): next(n for n in o_.data.materials[0].node_tree.nodes if n.type == 'EMISSION').inputs[1].default_value = f_   # 7 burned out to a white star
        if not hasattr(s, 'gemglow'): s.gemglow = U.halo('gemglow', '#5f9cff', 1.0, .0, 2.8, add=True)   # light ADDED to the skin: the covering kind hid the stone and fogged his forehead
        s.gemglow.hide_render = not g or g == 'hand' or e < .4
        if not s.gemglow.hide_render: u_ = max(0, min(1, (e - .8) / 1.6)); U.face_camera(s.gemglow, _gemat(s) + V((0, -.012, 0)), .017 + .021 * u_); [setattr(n.inputs[1], 'default_value', .45 + .45 * u_) for n in s.gemglow.data.materials[0].node_tree.nodes if n.type == 'MATH' and n.operation == 'MULTIPLY' and not n.inputs[1].is_linked]
        r = q.get('reed'); s.reedo.hide_render = not r; on = bool(q.get('orb')) and t > r[0] * k; [setattr(o, 'hide_render', not on) for o in (s.orb, s.orb2)]; l = bpy.data.objects.get('orblight')
        if r:   # it stands in the left fist; light runs up the blade, gathers at its tip and leaves
            pb = s.rig.pose.bones; nL = (pb['wrist.L'].matrix.to_3x3() @ s._pn['L']).normalized(); T_ = (pb['finger2-2.L'].head + pb['finger3-2.L'].head) / 2 + nL * .016
            for b_ in ('finger1-2.L', 'finger1-3.L'): s.aim(b_, tuple((T_ - pb[b_].head).normalized()))   # the thumb closes over the fingers instead of standing up
            bpy.context.view_layer.update(); h = _palm(s, 'L', .004); ac = (pb['finger2-1.L'].head - pb['finger5-1.L'].head).normalized(); z = (ac + V((0, -.10, .9)) * .8).normalized(); x = z.orthogonal().normalized(); R_ = X((x, z.cross(x), z)).transposed().to_4x4(); R_.translation = h - z * .07; s.reedo.matrix_world = R_; tip = R_ @ V((.05, 0, .46))
            if on:
                if not l: from look3 import light; l = light('POINT', (0, -1, 1), 0, .1, '#ffd890'); l.name = 'orblight'; l.data.shadow_soft_size = .10
                a, b = sm(r[0] * k, (r[0] + .9) * k), max(0, t - r[1] * k); p = (h + z * .05).lerp(tip, a) + V((1.5, -1.9, .55)) * (.35 * b + 1.5 * b * b); z_ = a * (1 + .05 * math.sin(7 * t)); U.face_camera(s.orb, p, .17 * z_ + .001); U.face_camera(s.orb2, p + V((0, .02, 0)), .36 * z_ + .001); l.location = p; l.data.energy = 7 * a * max(0, 1 - 1.2 * b)
        elif l: l.data.energy = 0
    if hasattr(s, 'stone'):   # from hand to hand: both figures know the same place HAND in the world, so the stone never jumps when it changes picture
        P = q.get('pass_'); a, b = [x * k for x in P] if P else (0, 0); mine = bool(P) and (t <= a if who == 'ashwatthama' else t > a); s.stone.hide_render = s.stoneglow.hide_render = not mine
        if mine: p = _tips(s, 'R', -.014) if who == 'ashwatthama' else _palm(s, 'R', .0); s.stone.matrix_world = X.Translation(p) @ X.Rotation(math.pi / 2, 4, 'X'); U.face_camera(s.stoneglow, p, .060)
# ---- things of one shot only
class _P(list):
    def __init__(p, X): super().__init__(X['all']); p.X = X
TENTS = ((-3.3, 7.4, 1.5, 2.7), (.0, 8.8, 2.0, 4.0), (3.4, 7.6, 1.5, 2.8)); LAMPS = ((-1.52, 4.9), (-.82, 5.25), (-.10, 4.95), (.62, 5.3), (1.30, 4.9)); OUT = (4.9, 5.5, 6.05, 6.6, 7.15)   # planned seconds at which a lamp dies
STARS = ((-3.4, 6.6), (-2.3, 8.4), (-1.05, 9.5), (.25, 9.9), (1.55, 9.4), (2.7, 8.2), (3.5, 6.4)); WAKE = 5.0
STEPS = [(.11 * (-1) ** i + .03 * math.sin(i * 1.7), -.55 + .52 * i, (-1) ** i) for i in range(9)]
def _flat(S3, name, col, strength=0.0):   # a material whose strength is the clearness (alpha) of the object's own colour
    m = S3.bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; i = N('ShaderNodeObjectInfo'); q = N('ShaderNodeSeparateColor'); L(i.outputs['Color'], q.inputs[0]); x = N('ShaderNodeMixShader'); L(q.outputs[0], x.inputs[0]); L(N('ShaderNodeBsdfTransparent').outputs[0], x.inputs[1])
    b = N('ShaderNodeEmission') if strength else N('ShaderNodeBsdfDiffuse'); b.inputs[0].default_value = (*S3.srgb(col)[:3], 1)
    if strength: b.inputs[1].default_value = strength
    L(b.outputs[0], x.inputs[2]); L(x.outputs[0], N('ShaderNodeOutputMaterial').inputs[0]); return m
def _bank(S3, name, col, y, h, lo=.55, wide=3.2, skew=0.0):   # skew: the sheet runs slantwise across the plain (straight ones looked like stripes)   # a low bank of mist across the plain: uneven, clear at the earth and at the top, so nothing shows where it meets the ground. o.color = (how thick 0..1, drift, -, -)
    import math; m = S3.bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new
    def ma(op, *v):
        n = N('ShaderNodeMath'); n.operation = op; n.use_clamp = op == 'MULTIPLY'
        for i, x in enumerate(v): L(x, n.inputs[i]) if hasattr(x, 'links') else setattr(n.inputs[i], 'default_value', x)
        return n.outputs[0]
    def ramp(x, a, b, c=0, d=1): n = N('ShaderNodeMapRange'); n.interpolation_type = 'SMOOTHSTEP'; L(x, n.inputs[0]); [setattr(n.inputs[k], 'default_value', v) for k, v in (('From Min', a), ('From Max', b), ('To Min', c), ('To Max', d))]; return n.outputs[0]
    g = N('ShaderNodeNewGeometry'); s = N('ShaderNodeSeparateXYZ'); L(g.outputs['Position'], s.inputs[0]); i = N('ShaderNodeObjectInfo'); q = N('ShaderNodeSeparateColor'); L(i.outputs['Color'], q.inputs[0]); v = N('ShaderNodeCombineXYZ'); L(ma('ADD', ma('DIVIDE', s.outputs[0], wide), ma('MULTIPLY_ADD', q.outputs[1], 9.0, y)), v.inputs[0]); L(ma('DIVIDE', s.outputs[2], wide * .47), v.inputs[1]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.0; n.inputs['Detail'].default_value = 2; L(v.outputs[0], n.inputs['Vector'])
    a = ma('MULTIPLY', ma('MULTIPLY', ramp(s.outputs[2], .0, lo), ramp(s.outputs[2], lo * .64, h, 1, 0)), ma('MULTIPLY', ramp(n.outputs[0], .25, .75, .25, 1), q.outputs[0])); x = N('ShaderNodeMixShader'); L(a, x.inputs[0]); L(N('ShaderNodeBsdfTransparent').outputs[0], x.inputs[1]); b = N('ShaderNodeEmission'); b.inputs[0].default_value = (*S3.srgb(col)[:3], 1); b.inputs[1].default_value = .30 if col == '#8fa0c8' else .8; L(b.outputs[0], x.inputs[2]); L(x.outputs[0], N('ShaderNodeOutputMaterial').inputs[0])
    o = S3.A(name, [(-60, y - 60 * skew, 0), (60, y + 60 * skew, 0), (60, y + 60 * skew, h), (-60, y - 60 * skew, h)], [[0, 1, 2, 3]], m, False); o.visible_shadow = False; return o
AWAY = {'03': ((6.2, 13),), '07': ((6.2, 13),), '10': ((-5.4, 9.5),), '12': ((-5.4, 9.5),), '01': ((6.2, 13),), '13': ((6.2, 13),), '01b': ((-5.4, 9.5),), '05': ((-5.4, 9.5),)}   # banners whose pole or cloth would hang cut off at the edge of the picture
def props_of(S3, c, old):
    import sudarshana as U, sets5; bpy = S3.bpy; [bpy.data.objects.remove(o) for o in old] if old else None; n = set(bpy.data.objects); X = {}; e = c.get('extra')
    for o in bpy.data.objects:
        if o.name.split('.')[0] in ('pole', 'flag'): a = o.matrix_world @ o.data.vertices[0].co; o.hide_render = any(math.hypot(a.x - x, a.y - y) < .3 for x, y in AWAY.get(c['id'], ()))
    if c['set'] == 'kuru_night':   # Bhishma's cloth, flowers and lamps are not of this story
        for o in bpy.data.objects:
            if o.name.split('.')[0] in ('cloth_', 'clothb', 'flower', 'petal', 'lamp', 'flame') or o.type == 'LIGHT' and o.data.type == 'POINT': o.hide_render = True
    S3.bpy.context.scene.cycles.transparent_max_bounces = 40   # mist behind mist behind tents: with 8 the far plain turned into dark blocks
    if e == 'veil': X['veil'] = [_bank(S3, 'veil%d' % i, '#8fa0c8' if c['set'] == 'kuru_night' else '#fff0dc', y, 2.1 + .35 * i) for i, y in enumerate((5.0, 6.6, 8.6, 11.5, 15.5))]
    if e == 'lamp': X['l'] = S3.light('POINT', (-1.3, -1.2, 1.25), 26, .1, '#ffb070')
    if e == 'camp':
        g = S3.gold_(); cols = [S3.mat('tentc%d' % i, x, .75) for i, x in enumerate(('#e6dcc6', '#c9782a', '#8e2030'))]; [sets5.tent(x, y, r, h, cols[i], g) for i, (x, y, r, h) in enumerate(TENTS)]; X['lamps'] = []
        for i, (x, y) in enumerate(LAMPS):
            fm = S3.glow('campfire%d' % i, '#ffb648', 14); h = set(bpy.data.objects); S3.P.standing(x, y, dict(gold=g, fire=fm), .85); l = S3.light('POINT', (x, y, 1.05), 16, .1, '#ffb070'); l.data.shadow_soft_size = .06; X['lamps'].append((fm, l, U.halo('lampglow%d' % i, '#ffb050', .9, .0, 2.6, add=True)))
        # his shadow: a man of plain forms the camera does not see, close to a low moon-blue light
        m = S3.mat('ghost', '#101010', .9); X['g'] = []
        for (a, b, h), d in (((.088, .10, .13), (0, 0, 1.66)), ((.045, .05, .05), (0, .05, 1.81)), ((.055, .06, .12), (0, 0, 1.52)), ((.235, .12, .075), (0, 0, 1.435)), ((.20, .13, .27), (0, 0, 1.22)), ((.165, .13, .22), (0, 0, .95)), ((.20, .14, .52), (0, 0, .58)), ((.055, .07, .20), (.235, 0, 1.26)), ((.055, .07, .20), (-.235, 0, 1.26)), ((.045, .06, .20), (.275, 0, .98)), ((.045, .06, .20), (-.275, 0, .98))):
            o = S3.P.lathe('ghost', (0, 0, 0), [(-math.cos(i / 12 * math.pi), math.sin(i / 12 * math.pi)) for i in range(13)], m, 24); o.scale = (a, b, h); o.visible_camera = False; o.visible_glossy = False; X['g'].append((o, d))
        X['moon'] = S3.light('POINT', (-3.1, -9.0, 1.97), 1500, .1, '#a8c2ff'); X['moon'].data.shadow_soft_size = .05
    if e == 'prints':
        m = _flat(S3, 'print', '#5d4029'); X['p'] = []
        for x, y, sd in STEPS:
            V = [(0, 0, 0)]; K = 40
            for i in range(K): a = i / K * math.tau; v = math.sin(a) * .135; w = .046 * (1 - .28 * math.exp(-((v + .025) / .05) ** 2)) * (.86 if v < 0 else 1.06); V.append((w * math.cos(a) + sd * .010 * (v / .135) ** 2, v, 0))
            F = [[0, i + 1, (i + 1) % K + 1] for i in range(K)]
            for j, (tx, ty, tr) in enumerate(((.030, .168, .0165), (.006, .176, .0115), (-.014, .170, .0105), (-.031, .158, .0095), (-.045, .142, .0085))): q0 = len(V); V += [(-sd * tx, ty, 0)] + [(-sd * tx + tr * math.cos(i / 14 * math.tau), ty + 1.2 * tr * math.sin(i / 14 * math.tau), 0) for i in range(14)]; F += [[q0, q0 + 1 + i, q0 + 1 + (i + 1) % 14] for i in range(14)]   # five toes, the big one inside
            o = S3.A('print', V, F, m, False); o.location = (x, y, .004); o.rotation_euler = (0, 0, -sd * .10); o.visible_shadow = False; X['p'].append(o)
        X['dust'] = [_bank(S3, 'dust%d' % i, '#f0d8b4', -.3 + .62 * i, .34 + .06 * i, .16, .8, (.55, -.40, .28, -.62, .45, -.30, .60)[i]) for i in range(7)]
    if e == 'seven': X['s'] = [(U.halo('sage%d' % i, '#fff2cc' if i < 6 else '#ffe09a', 6, .0, 3.0, rays=.6, add=True), U.halo('sageglow%d' % i, '#ffc468', .6, .0, 2.4, add=True)) for i in range(7)]
    X['all'] = [o for o in bpy.data.objects if o not in n]; return _P(X)
def props_at(S3, c, p, t):
    import sudarshana as U; X = p.X; e = c.get('extra'); V = S3.Vector; k = c.get('k', 1); sm = lambda a, b: (lambda x: x * x * (3 - 2 * x))(max(0, min(1, (t - a * k) / ((b - a) * k)))); sin = math.sin
    if e == 'veil':   # low banks of mist between him and us drift together behind him
        far = c['id'] == '02'
        for i, o in enumerate(X['veil']): o.color = ((.16 + (.30 if far else .34) * sm(0, 5 if far else 3)) * (1 if i else .7), (.5 + .035 * t * (-1) ** i + .17 * i) % 1, 0, 1)
    if e == 'camp':
        for (fm, l, h), (x, y), t0 in zip(X['lamps'], LAMPS, OUT):
            u = (1 - sm(t0, t0 + .30)) * (1 + .05 * sin(9 * t + 5 * x)); fm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 14 * u; l.data.energy = 16 * u; U.face_camera(h, V((x, y - .05, 1.0)), .42 * u + .001)
        y = .6; x = -3.1 + .600 * (-4.9 + 5.2 * sm(.3, 4.4) + 3.1)   # on the line from the low light to the tent's wall (y 6.9): 1.67 times his size there, head and shoulders on the wall, the rest on the earth; from the left edge to the middle
        for o, d in X['g']: o.location = (x + d[0], y + d[1], d[2])
    if e == 'prints':   # the wind comes from the left and lays dust over the prints, the nearest first, the last one at the end
        for i, o in enumerate(X['p']): a = .9 + 2.5 * i / len(X['p']); o.color = (.50 * (1 - sm(a, a + .55)), 0, 0, 1)
        for i, o in enumerate(X['dust']): o.color = (.26 * sm(.5, 1.5) * (1 - .5 * sm(3.2, 4)), (.1 + .23 * i - .075 * t) % 1, 0, 1)
    if e == 'seven':
        for i, ((a, b), (x, z)) in enumerate(zip(X['s'], STARS)): g = (sm(.25 + .5 * i, 1.0 + .5 * i) * .8 if i < 6 else .14 * sm(1.5, 2.5) + 1.25 * sm(WAKE, WAKE + .9)) * (1 + .05 * sin(3 * t + 2 * i)); U.face_camera(a, V((x, 20, z)), .42 * g + .001); U.face_camera(b, V((x, 20.1, z)), 1.05 * g + .001)
SOUND = dict(voice=[(A_ + (l[1].replace('s13.', 's13y.') if os.environ.get('PLATFORM') == 'youtube' else l[1]), l[4], 0) for l in LINES], music=(REEL + '/audio/score.mp3', 0, 0), bed=[], hush=[(L_[12] + 4.5, L_[12] + 4.9, .30)],
    fx=[('drum', sub(1, 1) + .1, -10, 0, 1.6), ('night', L_[2], -16, 0, 7.5), ('steps', L_[2] + .2, -17, 0, 3.0), ('drum', sub(3, 1) + 2.0, -9, 0, 1.6), ('rise', L_[4] + .9, -13, 0, 2.2), ('bell', sub(4, 1) + .2, -17, 0, 3.0), ('river', L_[6], -20, 0, 3.0), ('shimmer', L_[8] + 1.3, -14, 0, 2.4), ('shimmer', L_[10] + 1.5, -15, 0, 2.0), ('steps', sub(10, 1) + .2, -16, 0, 2.6), ('shimmer', L_[12] + WAKE, -11, 0, 2.5)])
import importlib.util
if importlib.util.find_spec('bpy'):
    SHOTS = shots()
    for c in SHOTS: c['n'] = int(round(c['dur'] * FPS)) + 1; c['every'] = 1 if FPS < 30 else c.get('each') or 2 * FPS // 30
