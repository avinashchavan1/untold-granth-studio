"""M24: Draupadi never tied a sari on Krishna's finger (Dec 26 2026). ~77 s, 15 shots, one slow camera move each (SHOTPLAN.md in the reel's folder). Place: sets4.sabha; Shri Krishna stands at KP looking toward -y, Shishupala at SP looking toward +y.
No blood and no body on the ground: the discus flies, golden light, his crown on the carpet, then the light rises (Sabha 2.42.21-23). `at` = seconds in the film. RATE=10 = the rough moving preview."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); REEL = os.path.join(HERE, '../../reels/M24'); A_ = REEL + '/audio/proc/'; FPS = int(os.environ.get('RATE') or (60 if os.environ.get('FPS60') else 30))
CALM = True   # joining: the shine on hair is held still between pictures (engine/b3d/calm3.py)
PEOPLE = {'shishupala': 'shishupala'}   # Shri Krishna has his own builder (krishna_real.py)
T_ = json.load(open(REEL + '/src/timeline.json')); TOTAL = T_['total']; LINES = [(c['voice'], os.path.basename(c['audio']), 0, c['speech'], c['aStart'], c['hi'], c['en']) for c in T_['shots']]
L_ = {c['id']: c['start'] for c in T_['shots']}   # when each line of the script begins
LIGHT = dict(gold=dict(k=.55, key=1.10, rim=1.7, cards=.36, fill=1.05), close=dict(k=.62, key=1.20, rim=1.5, cards=.40, fill=1.10))
from m22f import voice as _v; import m22f as F
class _Laugh:   # Shishupala's line opens with a real laugh that has no letters: the jaw goes with its beats until his first word
    def __init__(h, L): h.L = L
    def __getattr__(h, n): return getattr(h.L, n)
    def __call__(h, t):
        import math; o = h.L(t); k = max(0, min(1, t / .12)) * max(0, min(1, (1.02 - t) / .15)); b = .5 + .5 * math.sin(2 * math.pi * 4.6 * t)
        if k > 0: o['jawOpen'] = max(o.get('jawOpen', 0), k * (.30 + .30 * b)); o['viseme_aa'] = max(o.get('viseme_aa', 0), k * (.35 + .30 * b))
        return o
def voice(SP, q):
    F.LINES, F.A_ = LINES, A_; (L, ev), off = _v(SP, q); return (_Laugh(L) if q[0] == 7 else L, ev), off
KP, SP = (0, 1.5), (0, -2.9); CROWN = (.10, -2.25)   # where the two men stand; where the crown comes to rest
UNTIE, WIND, THROW = 4.8, (5.2, 7.9), 1.70   # shot 01: the strip comes loose; shot 02: it winds round the finger; shot 09: the discus leaves
def motions():
    from mocap3 import Motion; wait = lambda a, amp=.5: [dict(clip='137_41', a=a, at=-1.5, rate=.8, hold=True, amp=amp)]; talk = lambda a, rate=.5: [dict(clip='18_08', a=a, at=-1.5, rate=rate, hold=True, amp=.9)]
    k = lambda takes, h=0, **q: Motion(takes, anchor=(1.5, *KP, h), T=(-2, 11), **q); s = lambda takes, h=180, **q: Motion(takes, anchor=(1.5, *SP, h), T=(-2, 11), **q)
    return dict(k1=k(wait(4.0), -4), k3=k(wait(4.0), 6), k4=k(wait(4.0)), k5=k(wait(4.0), -5), k6=k(wait(4.0)), k9=k(wait(4.0), -8), k10=k(wait(4.0)), k11=k(talk(2.9, .42)), k12=k(wait(4.0), -5), s4=s(talk(6.7, .5), 172), s7=s(talk(2.9, .5), 176), s9=s(wait(4.0), 180))
def shots():
    F.shots() if not getattr(F, 'SHOTS', None) else None; import acting
    acting.G.update(raised=((.46, -.46, -.62), (.10, -.46, 1), (.02, -.12, 1), (-.45, -.9, .05), 66), abhaya=((.40, -.10, -.91), (.16, -.62, .77), (.05, -.12, 1), (0, -1, .10), 7), mirth2=((.45, -.16, -.87), (-.82, -.56, .10), (-1, -.14, .05), (0, 1, .1), 14), mirth=((.46, -.10, -.88), (-.80, -.60, -.04), (-1, -.14, .02), (0, 1, .1), 14), heart=((.44, -.30, -.85), (-.90, -.52, .30), (-1, -.16, .10), (0, 1, .1), 12), fling=((.10, -.95, -.20), (-.08, -1, .34), (-.05, -1, .12), (-.6, -.5, -.6), 40),
        point=((.20, -.90, -.46), (-.06, -1, .06), (-.04, -1, .02), (-.75, -.1, -.65), 70), scoff=((.40, -.40, -.86), (.22, -1, .16), (.24, -1, .02), (.10, -.1, 1), 10), calm=((.30, -.06, -1), (.02, -.42, -1), (0, -.35, -1), (-1, .1, 0), 20))
    M = motions(); wind = ((0, (-.08, .06)), (2.5, (.05, .10)), (6, (-.06, .06))); W = lambda who, **k: dict(who=who, wind=wind, gust=.25, wide=.03, curl=20, **k); K = lambda **k: W('krishna', **k); B = lambda **k: W('shishupala', lit=180, **{**dict(light=dict(rim=.2)), **k})   # little light from behind: more of it lay on his cheeks as white stripes, hard as face paint (tested Dec 26 2026)
    cam = lambda loc, at, lens, focus=None, **k: dict(loc=loc, at=at, lens=lens, flow=1, **({'focus': focus} if focus else {}), **k); f = (0, 1.42, 1.65); g = (0, -2.82, 1.68); low = [(0, 'calm')]
    S = [
    # 1 the claim: a strip of the sari on his finger, and it comes loose
    dict(id='01', at=0.0, set='sabha', stop=2.8, cam=cam([(0, (.10, -1.75, 1.42)), (8.8, (.02, -1.30, 1.50))], [(0, (-.19, 1.5, 1.56)), (8.8, (-.15, 1.5, 1.58))], [(0, 52), (8.8, 51)], f),
        who=[K(route=M['k1'], mood=[(0, 'calm'), (5.0, 'knowing', .4), (7.0, 'smile', .3)], look=[(0, (-.45, 1.0, 1.85)), (3.0, (-.45, .9, 1.85)), (4.3, (.02, -1.5, 1.6)), (8.8, (.02, -1.5, 1.6))], arms={'R': [(0, 'raised')], 'L': low}, finger=((0, 1),), strip='untie', blinks=(1.6, 4.2, 7.2), seed=3)]),
    # 2 what everybody has heard: the discus on the finger, then the strip is wound round it
    dict(id='02', at=L_[2], set='sabha', light='close', near=0, stop=2.0, cam=cam([(0, (-.86, -.16, 1.60)), (8.4, (-.62, -.04, 1.63))], [(0, (-.29, 1.12, 1.62)), (8.4, (-.25, 1.12, 1.61))], [(0, 42), (8.4, 43)], (-.36, 1.12, 1.6)),
        who=[K(route=M['k1'], floor=0, mood=[(0, 'resolve', .5), (4.6, 'calm')], look=[(0, (.4, -4, 1.6)), (4.0, (.4, -4, 1.6)), (5.4, (-.45, 1.0, 1.85))], arms={'R': [(0, 'raised')], 'L': low}, finger=((0, 1),), disc=dict(gone=4.6), strip='wind', blinks=(2.0, 5.0), seed=5)]),
    # 3 the text: no cut, no torn sari; the clean hand
    dict(id='03', at=L_[3], set='sabha', stop=2.4, cam=cam([(0, (.62, -.95, 1.50)), (4.7, (.40, -.80, 1.54))], [(0, (-.08, 1.5, 1.56)), (4.7, (-.06, 1.5, 1.57))], [(0, 40), (4.7, 40)], f),
        who=[K(route=M['k3'], mood=[(0, 'calm'), (2.2, 'knowing', .35)], look=[(0, (-.62, .35, 1.62)), (1.3, (-.62, .35, 1.62)), (2.4, (.5, -1.2, 1.6))], arms={'R': [(0, 'abhaya'), (3.0, 'abhaya')], 'L': low}, blinks=(1.5, 3.6), seed=7)]),
    # 4 the royal sacrifice: the first honour goes to him
    dict(id='04', at=L_[4], set='sabha', stop=5.6, cam=cam([(0, (2.55, -3.5, 1.75)), (4.9, (1.75, -3.2, 1.68))], [(0, (-.42, 1.7, 1.42)), (4.9, (-.28, 1.7, 1.42))], [(0, 33), (4.9, 33)], f),
        who=[K(route=M['k4'], mood=[(0, 'calm'), (1.5, 'smile', .3)], look=[(0, (2.5, -5, 1.6))], arms={'R': [(0, 'calm'), (.8, 'calm'), (2.4, 'abhaya')], 'L': low}, blinks=(1.2, 3.7), seed=9)]),
    # 4b Shishupala's anger
    dict(id='04b', at=L_[4] + 4.85, set='sabha', stop=2.8, cam=cam([(0, (1.30, .30, 1.45)), (4.7, (1.02, .05, 1.50))], [(0, (.10, -2.9, 1.54)), (4.7, (.10, -2.9, 1.56))], [(0, 38), (4.7, 38)], g),
        who=[B(route=M['s4'], mood=[(0, 'anger', .5), (1.4, 'anger', .9)], look=[(0, (0, 1.5, 1.65))], arms={'R': [(0, 'cap'), (.5, 'cap'), (1.9, 'point'), (4.7, 'point')]}, finger=((.6, 0), (1.8, 1)), blinks=(1.3, 3.5), seed=11)]),
    # 5 the promise: a hundred offences forgiven
    dict(id='05', at=L_[5], set='sabha', light='close', near=0, stop=2.0, cam=cam([(0, (.55, -.85, 1.62)), (7.2, (.36, -.42, 1.64))], [(0, (0, 1.5, 1.62)), (7.2, (0, 1.5, 1.64))], [(0, 46), (7.2, 46)], f),
        who=[K(route=M['k5'], floor=0, mood=[(0, 'calm'), (3.8, 'calm'), (5.6, 'resolve', .5)], look=[(0, (1.4, -2.6, 1.1)), (2.4, (1.4, -2.6, 1.1)), (5.0, (.10, -2.9, 1.68))], arms={'R': low, 'L': low}, head=[(0, (3, 0, 0)), (4.4, (3, 0, 0)), (5.8, (0, 0, 0))], blinks=(1.0, 3.2, 5.1), seed=13)]),
    # 6 he says it
    dict(id='06', at=L_[6], set='sabha', light='close', near=0, stop=2.0, cam=cam([(0, (-.30, -.42, 1.62)), (3.1, (-.20, -.30, 1.63))], [(0, (0, 1.5, 1.60)), (3.1, (0, 1.5, 1.61))], [(0, 50), (3.1, 50)], f),
        who=[K(route=M['k6'], floor=0, lips=(5, L_[6]), mood=[(0, 'resolve', .6), (1.4, 'resolve', .9)], look=[(0, (.05, -2.9, 1.68))], arms={'R': low, 'L': low}, head=[(0, (0, 0, 0)), (1.2, (0, 0, 0)), (1.9, (3, 0, 0)), (2.8, (0, 0, 0))], blinks=(.9,), seed=15)]),
    # 7 Shishupala laughs and mocks
    dict(id='07', at=L_[7], set='sabha', stop=2.6, near=0, cam=cam([(0, (.66, -.72, 1.52)), (8.5, (.40, -.98, 1.56))], [(0, (0, -2.9, 1.57)), (8.5, (0, -2.9, 1.61))], [(0, 37), (8.5, 37)], g),
        who=[B(route=M['s7'], lips=(7, L_[7]), mood=[(0, 'pride', .6), (.8, 'laugh', .95), (3.6, 'laugh', .9), (4.6, 'knowing', .8), (6.2, 'pride', .7)], look=[(0, (0, 1.5, 1.65)), (1.0, (.6, 1.5, 2.2)), (3.2, (0, 1.5, 1.66))], arms={'R': [(0, 'mirth'), (4.6, 'mirth'), (7.0, 'mirth2')], 'L': low}, head=[(0, (0, 0, 0)), (1.2, (-5, 3, 0)), (3.4, (0, 0, 0)), (6.8, (-3, -2, 0))], blinks=(.6, 3.3, 5.9), seed=17)]),
    # 9 the discus goes
    dict(id='09', at=L_[9], set='sabha', stop=2.8, cam=cam([(0, (.42, -1.45, 1.30)), (2.3, (.34, -1.30, 1.32))], [(0, (-.14, 1.5, 1.60)), (2.3, (-.14, 1.5, 1.61))], [(0, 38), (2.3, 38)], f),
        who=[K(route=M['k9'], mood=[(0, 'resolve', .9)], look=[(0, (.05, -2.9, 1.68))], arms={'R': [(0, 'raised'), (1.15, 'raised'), (1.80, 'fling')], 'L': low}, finger=((0, 1),), disc=dict(loose=THROW), blinks=(), seed=19)]),
    # 9b golden light on his face
    dict(id='09b', at=L_[9] + 2.3, set='sabha', stop=2.6, near=0, light='close', cam=cam([(0, (-.24, -.95, 1.60)), (1.3, (-.18, -1.15, 1.62))], [(0, (0, -2.9, 1.62)), (1.3, (0, -2.9, 1.63))], [(0, 39), (1.3, 39)], g),
        who=[B(route=M['s9'], floor=0, mood=[(0, 'pride', .5), (.15, 'surprise', .9)], look=[(0, (0, 1.5, 1.66)), (.6, (-.1, .4, 1.8))], arms={}, light=dict(rim=.12), flood=((0, 0), (.25, .2), (1.2, 1.5)), blinks=(), seed=21)]),
    # 9c his crown on the carpet
    dict(id='09c', each=1, at=L_[9] + 3.5, set='sabha', extra='crown', stop=4.0, cam=cam([(0, (.62, -.98, 1.25)), (1.7, (.55, -1.10, 1.16))], [(0, (.08, -2.25, .20)), (1.7, (.09, -2.25, .13))], [(0, 38), (1.7, 40)], (*CROWN, .12)), who=[]),
    # 10 light like the sun rises
    dict(id='10', each=1, at=L_[10], set='sabha', extra='rise', stop=4.0, cam=cam([(0, (.55, .15, .95)), (3.5, (.40, .45, 1.35))], [(0, (.06, -2.4, .55)), (3.5, (.02, -2.6, 1.75))], [(0, 32), (3.5, 32)], (*CROWN, .9)), who=[]),
    # 10b it bows to him and enters him
    dict(id='10b', at=L_[10] + 3.5, set='sabha', stop=2.8, cam=cam([(0, (-.42, -1.35, 1.45)), (3.9, (-.24, -1.10, 1.48))], [(0, (.02, 1.5, 1.44)), (3.9, (.01, 1.5, 1.48))], [(0, 36), (3.9, 36)], f),
        who=[K(route=M['k10'], mood=[(0, 'calm'), (1.8, 'respect', .7), (3.0, 'devotion', .8)], look=[(0, (.35, .2, 1.4)), (1.2, (.20, .5, 1.2)), (2.4, (.02, .2, 1.3))], arms={'R': [(0, 'calm'), (1.9, 'calm'), (3.3, 'heart')], 'L': low}, orb=1, blinks=(1.0,), seed=23)]),
    # 11 neither the cut finger nor the sari
    dict(id='11', at=L_[11], set='sabha', stop=2.4, cam=cam([(0, (-.62, -1.00, 1.50)), (6.6, (-.40, -.70, 1.54))], [(0, (-.05, 1.5, 1.54)), (6.6, (-.03, 1.5, 1.57))], [(0, 40), (6.6, 40)], f),
        who=[K(route=M['k11'], mood=[(0, 'calm'), (2.6, 'respect', .6), (4.6, 'smile', .35)], look=[(0, (-.10, .60, 1.30)), (.9, (-.10, .60, 1.30)), (2.2, (-.35, -1.3, 1.58))], arms={'R': [(0, 'heart'), (3.4, 'heart'), (5.4, 'calm')], 'L': low}, blinks=(1.5, 4.0, 5.9), seed=25)]),
    # 12 the question
    dict(id='12', at=L_[12], set='sabha', light='close', near=0, stop=2.0, cam=cam([(0, (.40, -.85, 1.58)), (7.9, (.22, -.45, 1.61))], [(0, (0, 1.5, 1.58)), (7.9, (0, 1.5, 1.61))], [(0, 44), (7.9, 44)], f),
        who=[K(route=M['k12'], floor=0, mood=[(0, 'knowing', .3), (2.0, 'ask', .4), (5.0, 'smile', .45)], look=[(0, (2.0, -5, 1.7)), (.6, (2.0, -5, 1.7)), (1.8, (.24, -.8, 1.60)), (7.9, (.22, -.8, 1.60))], arms={'R': low, 'L': low}, head=[(0, (0, 0, 0)), (2.4, (0, 3, 0)), (5.2, (3, 1, 0)), (6.6, (0, 1, 0))], blinks=(.8, 2.9, 5.2, 7.0), seed=27)])]
    for a, b in zip(S, S[1:] + [None]): a['dur'] = round((b['at'] if b else TOTAL) - a['at'], 3)
    return S
# ---- people
def before(cast_, who):
    if who == 'krishna': cast_.bansuri = lambda *a, **k: None   # no flute here: he holds the discus
def after(s, who, A):
    if not s.b.modifiers.get('underdhoti'):   # knees and thighs are never seen: hidden, so none comes through the dhoti
        g_ = s.b.vertex_groups.new(name='underdhoti'); g_.add([i for i, p in enumerate(s.co) if .38 < p.z < s.top - .10 and s.isb[i] and abs(p.x) < .30 and s.kit['arm'](i) < .05], 1, 'REPLACE'); m_ = s.b.modifiers.new('underdhoti', 'MASK'); m_.vertex_group = 'underdhoti'; m_.invert_vertex_group = True; s.b.modifiers.move(len(s.b.modifiers) - 1, 0)
    if who == 'krishna':
        import sudarshana as U; from look3 import mat; s.disc = U.chakra(mat('cgold', '#e2a93a', .22, 1.0), mat('cdark', '#7a2a10', .35, .8)); s.dglow = U.halo('discglow', '#ffc860', .9, .0, 1.6); s.strip = U.Strip(mat('sari', '#a00820', .55), mat('sarigold', '#e0a838', .28, 1.0)); s.orb = U.halo('orb', '#ffe6a0', 7, .0, 3.2, rays=.75); s.orb2 = U.halo('orb2', '#ffb03a', .50, .0, 2.2, rays=.5)
def _finger(s, w, S_='R'):   # the first finger straight, the others stay curled
    from look3 import bpy; import numpy as np
    if w <= 0: return
    pb = s.rig.pose.bones; bpy.context.view_layer.update(); h = pb['wrist.' + S_]; d = np.array((h.tail - h.head).normalized())
    for j in (1, 2, 3): b = pb['finger2-%d.%s' % (j, S_)]; c = np.array((b.tail - b.head).normalized()); s.aim('finger2-%d.%s' % (j, S_), tuple(c * (1 - w) + d * w))
    bpy.context.view_layer.update()
def _together(s, S_, w):   # the four fingers side by side with a small natural fan, the thumb a little closer: the resting hand of the model is spread wide (owner, Dec 26 2026)
    from look3 import bpy; import numpy as np; un = lambda v: v / np.linalg.norm(v)
    pb = s.rig.pose.bones; bpy.context.view_layer.update(); B = lambda f: pb['finger%d-1.%s' % (f, S_)]; H = np.array(pb['wrist.' + S_].head); d = un(np.array(B(3).head) - H); a = np.array(B(5).head) - np.array(B(2).head); side = un(a - d * (a @ d))
    for f, fan in ((1, -.62), (2, -.07), (3, -.01), (4, .05), (5, .12)):
        c = un(np.array(B(f).tail) - np.array(B(f).head)); l = c @ side
        if f == 1 and l > fan: continue
        r = un(c - side * l); s.aim('finger%d-1.%s' % (f, S_), tuple(un(r * (1 - fan * fan) ** .5 + side * (fan * w + l * (1 - w)))))
    bpy.context.view_layer.update()
def moment(s, who, c, q, t):
    from acting import track; from look3 import bpy, light; import math; from mathutils import Vector as V, Matrix as X; import sudarshana as U; sm = lambda a, b: (lambda x: x * x * (3 - 2 * x))(max(0, min(1, (t - a) / (b - a))))
    import real; real.tophair(s, True); real.stick(s)   # the crown is open at the top: hair under it, never bare skin
    [_together(s, S_, .35 if q.get('finger') and S_ == 'R' else 1) for S_ in 'RL']
    if q.get('finger'): _finger(s, track(q['finger'], t))
    if who != 'krishna': return
    pb = s.rig.pose.bones; tip = pb['finger2-3.R'].tail.copy(); mid = pb['finger2-2.R'].head.copy(); up = (tip - mid).normalized(); hide = lambda L, on: [setattr(o, 'hide_render', not on) for o in L]
    k = q.get('disc'); on = bool(k) and t < k.get('gone', 99); hide([*s.disc, s.dglow], on)
    if on:
        r = k.get('loose'); u = max(0, t - r) if r is not None else 0
        if r is not None and u <= 0: s.last_ = tip.copy()
        p0 = getattr(s, 'last_', tip) if u > 0 else tip; at = p0 + up * .012 + V((.10, -1, .02)) * (7.5 * u) if u > 0 else p0 + up * .012; sz = 1 if 'gone' not in k else max(.001, 1 - sm(k['gone'] - .4, k['gone']))
        T = X.Translation(at) @ X.Rotation(math.radians(48 * (1 - min(1, u * 3))), 4, 'X') @ X.Rotation(-11 * t, 4, 'Z') @ X.Scale(sz, 4); [setattr(o, 'matrix_world', T) for o in s.disc]; U.face_camera(s.dglow, at + (at - bpy.context.scene.camera.location).normalized() * .17, .24 * sz)
    m = q.get('strip'); s.strip.show(bool(m))
    if m == 'untie': e = max(0, t - UNTIE); s.strip.pose(mid.lerp(tip, .25), mid.lerp(tip, .75), .0100, 1.0, None, t, off=(-.10 * e - .30 * e * e, -.10 * e, .10 * e + .05 * e * e), wind=(-.45 - 1.2 * min(1, e), -.25, -1), tail=.40, k=1.7)
    if m == 'wind':   # it flies in from outside the picture (never pops up), is wound round the finger, and its far end lets go little by little (never from one picture to the next)
        w = sm(*WIND); T1 = WIND[0] - .6; s.strip.show(t > T1); a = sm(T1, WIND[0]); far = tip + V((-.75 - .8 * (1 - a), -.25, .10)); b = sm(WIND[1] - .1, WIND[1] + .7); c = sm(WIND[1], WIND[1] + .9)
        P = lambda f: s.strip.pose(mid.lerp(tip, .10), mid.lerp(tip, .60), .0100, w, f, t, off=(-.62 * (1 - min(1, max(0, t - T1) / .55)) ** 2, 0, 0), wind=(-1, -.2, .10 - .45 * b), tail=.20)
        P(far)
        if c > 0: import numpy as np; me = s.strip.o.data; X0 = np.empty(len(me.vertices) * 3); X1 = X0.copy(); me.vertices.foreach_get('co', X0); P(None); me.vertices.foreach_get('co', X1); me.vertices.foreach_set('co', X0 + (X1 - X0) * c); me.update()
    o = q.get('orb'); l = bpy.data.objects.get('orblight'); hide([s.orb, s.orb2], bool(o))
    if o:   # it comes, bends low before him, and goes into his heart
        if not l: l = light('POINT', (0, -1, 1), 0, .1, '#ffd890'); l.name = 'orblight'; l.data.shadow_soft_size = .12
        P = [(0, (.55, -1.10, 1.45)), (.9, (.22, -.75, 1.30)), (1.6, (.10, -.62, .92)), (2.1, (.06, -.60, .92)), (3.0, (0, -.20, 1.33)), (3.9, (0, -.17, 1.33))]; p = V(track(P, t)); g = 1 - .80 * sm(2.5, 3.2); f = 1 + .35 * math.sin(math.pi * sm(2.7, 3.7))
        U.face_camera(s.orb, p, .27 * g); U.face_camera(s.orb2, p + V((0, .02, 0)), .42 * (1 - .35 * sm(2.5, 3.2)) * f); l.location = p; l.data.energy = 11 * f * (1 - .5 * sm(3.2, 3.9))
# ---- things of one shot only (his own crown, saved by bench or `python3 m24.py crown`)
CROWNFILE = os.path.join(os.environ.get('B3D_HOME', os.path.expanduser('~/.b3d')), 'm24_crown.blend')
class _P(list):   # cine_set removes the objects of the last shot by walking through this list
    def __init__(p, X): super().__init__(X['all']); p.X = X
def props_of(S3, c, old):
    import sudarshana as U; bpy = S3.bpy; [bpy.data.objects.remove(o) for o in old] if old else None; n = set(bpy.data.objects); X = {}
    if c.get('extra') in ('crown', 'rise'):
        if os.path.exists(CROWNFILE):
            with bpy.data.libraries.load(CROWNFILE) as (a, b): b.objects = list(a.objects)
            [bpy.context.collection.objects.link(o) for o in b.objects]; X['crown'] = list(b.objects)
        else: X['crown'] = [S3.P.lathe('crownx', (0, 0, 0), [(0, .098), (.05, .100), (.12, .070), (.16, 0)], S3.mat('pgold', '#d9a03c', .22, 1.0), 40)]
    if c.get('extra') == 'rise': X['orb'] = U.halo('orb', '#ffe6a0', 7, .0, 3.2, rays=.75); X['orb2'] = U.halo('orb2', '#ffb03a', 1.0, .0, 2.2, rays=.5); X['l'] = S3.light('POINT', (0, 0, 0), 0, .1, '#ffd890')
    X['all'] = [o for o in bpy.data.objects if o not in n]; return _P(X)
def props_at(S3, c, p, t):
    import sudarshana as U; X = p.X; M = S3.Matrix; m = S3.math; e = c.get('extra'); sm = lambda a, b: (lambda x: x * x * (3 - 2 * x))(max(0, min(1, (t - a) / (b - a))))
    if 'crown' in X:   # it falls, springs once, rocks on its rim and settles flat
        u = t if e == 'crown' else 9; t0 = .42; z = .5 * 9.8 * max(0, t0 * t0 - u * u); a = u - t0
        if a > 0: z = max(0, .85 * a - 4.9 * a * a)
        b = max(0, a); tl = m.radians(24) * m.exp(-3.6 * b); ph = 7 * (1 - m.exp(-1.6 * b)); T = M.Translation((CROWN[0], CROWN[1], .010 + z + .100 * m.sin(tl))) @ M.Rotation(tl, 4, S3.Vector((m.cos(ph), m.sin(ph), 0))) @ M.Rotation(m.radians(200 + 30 * (1 - m.exp(-3 * b))), 4, 'Z'); [setattr(o, 'matrix_world', T) for o in X['crown']]
    if e == 'rise':
        h = .20 + 1.75 * sm(.3, 3.4); at = S3.Vector((CROWN[0] - .10 * sm(.5, 3), CROWN[1] - .18, h)); g = sm(0, .9); f = 1 + .06 * m.sin(5 * t); U.face_camera(X['orb'], at, .36 * g * f); U.face_camera(X['orb2'], at - S3.Vector((0, .02, 0)), .75 * g * f * max(.3, min(1, h / 1.0))); X['l'].location = at; X['l'].data.energy = 70 * g; X['l'].data.shadow_soft_size = .15
SOUND = dict(voice=[(A_ + (l[1].replace('s12.', 's12y.') if os.environ.get('PLATFORM') == 'youtube' else l[1]), l[4], 0) for l in LINES], music=(REEL + '/audio/score.mp3', 0, 0), bed=[], hush=[(L_[9] + 1.35, L_[9] + 1.70, .30)],
    fx=[('cape', UNTIE, -14, 0, 1.4), ('shimmer', L_[2] + .1, -20, 0, 2.5), ('conch', L_[4] + .1, -17, 0, 3.0), ('arrowsfly', L_[9] + THROW, -7, 0, 1.2), ('drum', L_[9] + 2.45, -6, 0, 1.6), ('discfall', L_[9] + 3.5 + .40, -9, 0, 1.4), ('rise', L_[10] + .2, -13, 0, 3.4), ('shimmer', L_[10] + 6.1, -13, 0, 2.5)])
import importlib.util
if importlib.util.find_spec('bpy'):
    SHOTS = shots()
    for c in SHOTS: c['n'] = int(round(c['dur'] * FPS)) + 1; c['every'] = 1 if FPS < 30 else c.get('each') or 2 * FPS // 30
