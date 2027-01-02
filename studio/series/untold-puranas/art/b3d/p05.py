"""P05: why Ganesh ji's brother left home (Jan 2 2027; hook mould of studio/HOOKS.md). ~77 s, 17 shots, one slow camera move each. Everything happens on Mount Kailasa (sets6): morning, evening, evening with lamps, the night without a moon, the night of the full moon.
Every time inside a shot is written for its planned length and stretched to what the voices really have (fit). Nobody cheats, nobody is mocked: the parents smile, Kartikeya ji is hurt, they go after him out of love."""
import os, sys, json, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); MB = os.path.join(HERE, '../../../untold-mahabharata/art/b3d'); MB in sys.path or sys.path.append(MB); os.environ.setdefault('SERIES', 'untold-puranas')
REEL = os.path.join(HERE, '../../reels/P05'); A_ = REEL + '/audio/proc/'; FPS = int(os.environ.get('RATE') or (60 if os.environ.get('FPS60') else 30)); CALM = True; ART = HERE
PEOPLE = {'kartikeya': 'kartikeya'}   # the others have their own builders: shiva_real, parvati_real, ganesha_real
T_ = json.load(open(REEL + '/src/timeline.json')); TOTAL = T_['total']; LINES = [(c['voice'], os.path.basename(c['audio']), 0, c['speech'], c['aStart'], c['hi'], c['en']) for c in T_['shots']]; L_ = {c['id']: c['start'] for c in T_['shots']}; C_ = {c['id']: c for c in T_['shots']}
def sub(i, k=1): s = C_[i].get('sent') or [0]; return round(C_[i]['vStart'] + s[k] - .08, 3)
MOON = round(C_[12]['vStart'] + C_[12]['speech'] * .44, 3)   # "and every full moon Mata Parvati"
LIGHT = dict(day=dict(k=.58, key=1.15, rim=1.1, cards=.42, fill=1.10, face=1.35, back='#fff2dc', front='#fff3e2'), eve=dict(k=.46, key=1.05, rim=1.55, cards=.34, fill=1.0, face=1.25, back='#ffb478', front='#ffe2c4'), glow=dict(k=.36, key=1.15, rim=1.2, cards=.30, fill=.8, face=1.5, back='#ffb878', front='#ffdcae'), dark=dict(k=.20, key=.55, rim=1.5, cards=.14, fill=1.8, face=.7, back='#a9c0ff', front='#b4c4f0'), full=dict(k=.28, key=.85, rim=1.7, cards=.20, fill=1.9, face=1.05, back='#bccdff', front='#dfe4ff'))
from m22f import voice as _v; import m22f as F
def voice(SP, q): assert LINES[q[0]][0] != 'narrator', 'lips on a line of the narrator'; F.LINES, F.A_ = LINES, A_; return _v(SP, q)
class Bent:
    """a straight recorded walk laid round a circle: the same steps, every foot and the body turned with the path. R0 = the straight walk (it goes along its own heading); c = middle, r = radius, a0 = angle on the circle at time 0 (degrees, 0 = +x, 90 = +y), way = 1 anticlockwise, -1 clockwise"""
    def __init__(B, R0, c, r, a0, way=1):
        import numpy as np; from mocap3 import smooth; B.R0, B.c, B.r, B.a0, B.way = R0, np.array(c, 'd'), r, math.radians(a0), way; T = np.arange(-1.4, 8.9, .02); P = np.array([R0.place(t)[0][:2] for t in T], 'd'); P = np.stack([np.polyval(np.polyfit(T, P[:, k], 4), T) for k in (0, 1)], -1); d = np.gradient(P, axis=0); B.Q = P; B.h = np.unwrap(np.arctan2(d[:, 0], -d[:, 1])); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; B.s = s - np.interp(0, T, s)   # the recorded path itself (people never walk quite straight), its direction, the way gone
    def __getattr__(B, n): return getattr(B.__dict__['R0'], n)
    def _m(B, p):   # point of the recorded world -> (point, how far everything is turned there)
        import numpy as np; p = np.array(p, 'd'); D = ((B.Q - p[:2]) ** 2).sum(1); i = int(D.argmin()); i = max(1, min(len(D) - 2, i)); f = np.array((math.sin(B.h[i]), -math.cos(B.h[i]))); g = p[:2] - B.Q[i]; s = B.s[i] + float(g @ f); l = float(g @ np.array((math.cos(B.h[i]), math.sin(B.h[i])))); a = B.a0 + B.way * s / B.r; rr = B.r + B.way * l; q = p.copy(); q[:2] = B.c + rr * np.array((math.cos(a), math.sin(a))); t = a + (math.pi if B.way > 0 else 0); return q, math.degrees(t - B.h[i])
    def place(B, t, soft=0): import numpy as np; p, h, v = B.R0.place(t); q, d = B._m(p); return q, h + d, v
    def at(B, t): p, h, v = B.place(t); return p[:2], h, v
    def foot(B, S_, t): p, h, u, e, l = B.R0.foot(S_, t); q, d = B._m(p); return q, h + d, u, e, l
LEG = dict(shiva=1.05, parvati=.76, kartikeya=.90, ganesha=.65)
def motions():
    from mocap3 import Motion
    wait = lambda a, amp=.45: [dict(clip='137_41', a=a, at=-1.5, rate=.8, hold=True, amp=amp)]; talk = lambda a, rate=.45: [dict(clip='18_08', a=a, at=-1.5, rate=rate, hold=True, amp=.6)]
    m = lambda w, p, h, takes, **q: Motion(takes, anchor=(1.0, *p, h), T=(-2, 12), leg=LEG[w], **q); walk = lambda w, p, h, rate, a=11.9, **q: Motion([dict(clip='142_13', a=a, at=-.6, rate=rate)], anchor=(0, *p, h), T=(-1.5, 9), track=.07, leg=LEG[w], **q)
    k9 = Motion([dict(clip='16_33', a=.1, at=-1.0, rate=.74, stride=.9), dict(clip='137_41', a=2.0, at=2.2, rate=.8, hold=True, amp=.35)], anchor=(2.4, 0, 0, 0), T=(-2, 9), track=.07, over=-.02, leg=LEG['kartikeya'])   # the recorded slow walk that really stops: both feet together
    return dict(k1=walk('kartikeya', (0, 0), 0, .78), p1=m('parvati', (1.06, 2.6), -14, wait(2.4, .4)), g2=m('ganesha', (-.40, 0), -42, wait(4.0)), k2=m('kartikeya', (.42, .04), 38, wait(2.4, .4)), s2=m('shiva', (0, 0), 0, wait(4.0, .35)), s3=m('shiva', (0, 0), -6, wait(5.6, .35)), k4=walk('kartikeya', (.05, -.3), 180, .92),
        s5=m('shiva', (-.44, .55), 6, wait(4.0, .35)), p5=m('parvati', (.40, .50), -6, wait(2.4, .4)), g5=Bent(Motion([dict(clip='142_13', a=11.9, at=-.6, rate=.90, stride=.82)], anchor=(0, 0, 0, 0), T=(-1.5, 9), track=.07, leg=LEG['ganesha']), (0, .42), 1.12, 4, -1), g6=m('ganesha', (0, 0), 4, wait(4.0)), s7=m('shiva', (-.33, 0), 10, wait(2.4, .35)), p7=m('parvati', (.33, -.06), -14, wait(4.0, .4)), g7=m('ganesha', (0, 0), 0, wait(2.4)), g8=m('ganesha', (0, 0), -6, wait(5.6)), k9=k9, k10=m('kartikeya', (0, 0), 4, wait(4.0, .35)),
        k11=walk('kartikeya', (.34, .9), 180, .78), p11=m('parvati', (-.13, -.95), 176, wait(2.4, .35)), s12=walk('shiva', (0, .2), 180, .70), p12=m('parvati', (-.33, 0), 84, wait(4.0, .35)), k12=m('kartikeya', (.33, 0), -84, wait(2.4, .35)), g13=m('ganesha', (-.40, 0), -4, wait(4.0)), k13=m('kartikeya', (.42, .04), 2, wait(2.4, .4)))
def fit(c, was):   # planned seconds -> real seconds
    k = c['dur'] / was; T = lambda L: type(L)((x[0] * k, *x[1:]) for x in L); c['cam'] = {n: T(v) if n in ('loc', 'at', 'lens') else v for n, v in c['cam'].items()}; c['k'] = k
    for q in c['who']:
        for n in ('mood', 'look', 'head', 'lean', 'chest', 'finger'): q[n] = T(q[n]) if n in q else None
        [q.pop(n) for n in [n for n, v in q.items() if v is None]]
        if q.get('arms'): q['arms'] = {S_: T(v) for S_, v in q['arms'].items()}
        if q.get('namaste'): q['namaste'] = tuple(x * k for x in q['namaste'])
        q['blinks'] = tuple(b * k for b in q.get('blinks', ()))
    return c
def shots():
    import acting
    acting.G.update(hang=((.13, -.03, -1), (.03, -.24, -1), (0, -.26, -1), (-1, .1, 0), 20), calm=((.30, -.06, -1), (.02, -.42, -1), (0, -.35, -1), (-1, .1, 0), 20), low=((.20, -.06, -1), (.02, -.28, -1), (0, -.24, -1), (-1, .1, 0), 22), staff=((.42, -.16, -1), (.26, -.98, .10), (.08, -1, .12), (-1, .05, .05), 62), carry=((.34, -.10, -1), (.16, -1, -.06), (.06, -1, .06), (-1, .05, .05), 62), reach=((.26, -.86, -.42), (.06, -1, .10), (0, -1, .02), (-.15, -.2, -1), 10), reachup=((.24, -.80, -.55), (-.04, -1, .22), (-.02, -1, .14), (-.2, -.1, -1), 10),
        fold=((.30, -.40, -.92), (-.93, -.42, .14), (-1, -.10, .10), (0, 1, -.05), 26), sweet=((.42, -.18, -1), (.10, -1, .12), (-.05, -1, .02), (0, 0, 1), 16), open_=((.36, -.42, -.84), (.10, -1, .16), (.10, -1, .05), (-.15, -.1, 1), 12), raised=((.42, -.42, -.80), (.04, -.60, .92), (.02, -.14, 1), (-.45, -.9, .05), 66), belly=((.62, -.50, -.80), (-.50, -.86, -.06), (-.86, -.48, -.12), (0, 1, .1), 20), heart=((.36, -.36, -.92), (-.92, -.48, .34), (-1, -.08, .12), (0, 1, .1), 12),
        bless=((.30, -.26, -.95), (.06, -.90, .40), (.03, -.22, 1), (0, -1, .10), 7), lotus=((.30, -.30, -.95), (-.40, -.90, .24), (-.50, -.80, .25), (.1, .2, 1), 14), cheek=((.17, -.96, -.08), (.02, -.72, .69), (.02, -.52, .85), (-1, -.15, .0), 10), teach=((.34, -.22, -.95), (-.22, -.92, .32), (-.15, -.95, .25), (0, .1, 1), 12), warn=((.38, -.46, -.80), (-.10, -.92, .46), (-.06, -.80, .62), (-.55, -.6, .1), 30))
    M = motions(); import numpy as np; wind = ((0, (-.06, .05)), (2.5, (.05, .08)), (6, (-.05, .05))); gale = ((0, (-.14, .24)), (2, (.02, .34)), (5, (-.12, .24)))
    W = lambda who, **k: {**dict(who=who, wind=wind, gust=.18, wide=.03, curl=20), **k}; G, K, S, P = (lambda n: lambda **k: W(n, **k))('ganesha'), (lambda n: lambda **k: W(n, **k))('kartikeya'), (lambda n: lambda **k: W(n, **k))('shiva'), (lambda n: lambda **k: W(n, **k))('parvati')
    cam = lambda loc, at, lens, focus=None: dict(loc=loc, at=at, lens=lens, flow=1, **({'focus': focus} if focus else {})); c_ = [(0, 'calm')]; lo = [(0, 'low')]; y1 = lambda t: float(M['k1'].place(t)[0][1]); x1 = lambda t: .9 * float(np.mean([M['k1'].place(t + d)[0][0] for d in (-.5, -.25, 0, .25, .5)])); y9 = lambda t: float(M['k9'].place(t)[0][1])
    def ahead_(t): q, h, _ = M['g5'].place(t); h = math.radians(float(np.mean([M['g5'].place(t + d)[1] for d in (-.6, -.3, 0, .3, .6)])) - 13); return (float(q[0]) + 2.6 * math.sin(h), float(q[1]) - 2.6 * math.cos(h), 1.18)
    ahead = [(t, ahead_(t)) for t in np.arange(0, 6.9, .6).round(2).tolist()]   # round his parents he looks along his way, a little toward them (eyes that reach far to the side show only white)
    L = [
    # 1 the hook: he walks toward us, hurt; behind him his mother holds out her hand
    (5.0, dict(id='01', at=0.0, set='kailasa_eve', stop=3.2, cam=cam([(t, (-.36 + .082 * t + x1(t), y1(t) - 3.15, 1.56)) for t in (0, 1.25, 2.5, 3.75, 5)], [(t, (.11 + x1(t), y1(t), 1.45)) for t in (0, 1.25, 2.5, 3.75, 5)], [(0, 46), (5, 48)]),
        who=[P(route=M['p1'], mood=[(0, 'sad', .6), (2, 'sad', .9)], look=[(0, (.1, -4, 1.5)), (5, (.1, -8, 1.5))], arms={'R': [(0, 'heart'), (.3, 'heart'), (1.7, 'reachup')], 'L': [(0, 'heart')]}, blinks=(2.3,), seed=2), K(route=M['k1'], wind=gale, gust=.5, mood=[(0, 'sad', .7), (2.6, 'resolve', .5), (4.2, 'sad', .7)], look=[(0, (.4, -9, 1.25)), (2.4, (.4, -9, 1.25)), (3.4, (-.1, -12, 1.55))], head=[(0, (5, 0, 0)), (2.4, (5, 0, 0)), (3.4, (0, 0, 0))], arms={}, blinks=(1.1, 2.9), seed=3)])),
    # 2 the two brothers, back to back: each wants to be first
    (3.4, dict(id='02', at=L_[2], set='kailasa_day', stop=4.0, cam=cam([(0, (.02, -5.15, 1.42)), (3.4, (-.05, -4.90, 1.42))], [(0, (-.07, 0, 1.22)), (3.4, (-.07, 0, 1.24))], [(0, 38), (3.4, 38)], (0, -.1, 1.3)),
        who=[G(route=M['g2'], mood=[(0, 'calm'), (1.8, 'surprise')], look=[(0, (-3, -3.4, 1.3)), (1.3, (-3, -3.4, 1.3)), (2.0, (.5, -2.2, 1.55)), (2.7, (-3, -3.4, 1.3))], arms={'R': [(0, 'fold')], 'L': [(0, 'belly')]}, blinks=(.7, 2.1), seed=4), K(route=M['k2'], mood=[(0, 'pride', .6), (2, 'resolve', .6)], look=[(0, (3, -3.6, 1.7)), (1.0, (3, -3.6, 1.7)), (1.7, (-.6, -2.4, 1.25)), (2.5, (3, -3.6, 1.7))], arms={'R': [(0, 'fold')], 'L': [(0, 'fold')]}, life=.15, blinks=(1.1, 2.6), seed=5)])),
    # 2b Lord Shiva: whole and calm under the white peak
    (3.7, dict(id='02b', at=sub(2), set='kailasa_day', stop=3.6, cam=cam([(0, (-.55, -4.7, 1.05)), (3.7, (-.45, -4.2, 1.30))], [(0, (-.10, 0, 1.52)), (3.7, (-.10, 0, 1.62))], [(0, 38), (3.7, 38)], (0, -.1, 1.8)),
        who=[S(route=M['s2'], staff='stand', mood=[(0, 'calm'), (2, 'smile', .35)], look=[(0, (.8, -4, 1.2)), (1.2, (.8, -4, 1.2)), (2.4, (-.2, -4.4, 1.55))], arms={'R': [(0, 'staff')], 'L': c_}, life=.15, blinks=(1.5,), seed=6)])),
    # 3 he speaks the condition
    (5.5, dict(id='03', at=L_[3], set='kailasa_day', near=0, stop=2.4, cam=cam([(0, (-.62, -3.20, 1.80)), (5.5, (-.52, -2.95, 1.84))], [(0, (-.08, 0, 1.80)), (5.5, (-.055, 0, 1.83))], [(0, 35), (5.5, 35)], (0, -.14, 1.93)),
        who=[S(route=M['s3'], floor=0, staff='stand', lips=(2, L_[3]), mood=[(0, 'calm'), (2.4, 'resolve', .35), (4.3, 'smile', .35)], look=[(0, (.5, -3, 1.55)), (1.9, (.5, -3, 1.55)), (2.8, (-.7, -3, 1.55)), (4.4, (-.45, -2.4, 1.86))], arms={'R': [(0, 'staff')], 'L': [(0, 'calm'), (.5, 'calm'), (1.9, 'teach'), (4.2, 'teach'), (5.5, 'calm')]}, life=.15, blinks=(1.7, 3.6), seed=7)])),
    # 4 Kartikeya ji sets off at once
    (3.2, dict(id='04', hide=[('se', .45, 3.0), ('tsk', .45, 2.97)], at=L_[4], set='kailasa_day', stop=4.5, cam=cam([(0, (-.95, -4.1, 1.50)), (3.2, (-.85, -3.6, 1.56))], [(0, (.02, .2, 1.20)), (3.2, (.05, 2.2, 1.24))], [(0, 36), (3.2, 36)]),
        who=[K(route=M['k4'], lit=0, tuck=1, staff='carry', wind=gale, gust=.5, mood=[(0, 'resolve')], look=[(0, (0, 14, 1.9))], arms={'R': [(0, 'carry')]}, blinks=(), seed=8)])),
    # 5 Ganesh ji goes round his parents
    (6.2, dict(id='05', at=L_[5], set='kailasa_day', stop=4.5, cam=cam([(0, (.55, -6.1, 1.50)), (6.2, (-.35, -5.7, 1.50))], [(0, (.34, .3, 1.16)), (2, (.20, .3, 1.16)), (4.2, (-.10, .3, 1.17)), (6.2, (-.42, .3, 1.18))], [(0, 31), (6.2, 32)], (0, -.3, 1.3)),
        who=[S(route=M['s5'], mood=[(0, 'calm'), (1.5, 'smile', .7)], look=[(0, (1.2, -1.6, 1.3)), (1, (1.2, -1.6, 1.3)), (3, (0, -2.4, 1.2)), (6.2, (-1.6, -1.2, 1.25))], arms={'R': lo, 'L': lo}, blinks=(1.2, 3.9), seed=9), P(route=M['p5'], mood=[(0, 'smile', .40), (2.4, 'smile', .52)], look=[(0, (1.3, -1.4, 1.2)), (1, (1.2, -1.6, 1.2)), (3, (0, -2.4, 1.15)), (6.2, (-1.7, -1.2, 1.2))], arms={'R': [(0, 'heart')], 'L': [(0, 'lotus')]}, life=.2, blinks=(2.2, 4.9), seed=10),
            G(route=M['g5'], mood=[(0, 'devotion'), (.1, 'respect')], look=ahead, neck=20, lean=((0, 5),), arms={}, namaste=(-1, -.5), blinks=(1.6, 4.2), seed=11)])),
    # 6 his clever answer
    (5.4, dict(id='06', at=L_[6], set='kailasa_day', near=0, stop=2.6, cam=cam([(0, (.52, -3.05, 1.22)), (5.4, (.38, -2.65, 1.24))], [(0, (.02, 0, 1.13)), (5.4, (.02, 0, 1.15))], [(0, 33), (5.4, 33)], (0, -.18, 1.25)),
        who=[G(route=M['g6'], floor=0, lips=(5, L_[6]), mood=[(0, 'calm'), (2.0, 'smile'), (4.2, 'knowing')], look=[(0, (.45, -3, 1.75)), (2.6, (.45, -3, 1.75)), (3.3, (-.5, -3, 1.55)), (4.4, (.40, -2.7, 1.3))], head=[(0, (0, 0, 0)), (2.8, (0, 3, 0)), (4.2, (0, -4, 0))], arms={'R': [(0, 'belly'), (.3, 'belly'), (1.3, 'raised'), (2.9, 'raised'), (4.0, 'open_')], 'L': [(0, 'belly'), (2.9, 'belly'), (4.0, 'open_')]}, finger=((.5, 0), (1.3, 1), (2.9, 1), (3.6, 0)), blinks=(.9, 2.9, 4.9), seed=12)])),
    # 7 the parents' smile: going round them is going round the earth
    (4.6, dict(id='07', at=L_[7], set='kailasa_day', near=0, stop=3.2, cam=cam([(0, (.30, -4.45, 1.62)), (4.6, (.16, -4.0, 1.66))], [(0, (0, 0, 1.60)), (4.6, (0, 0, 1.63))], [(0, 38), (4.6, 38)], (0, -.1, 1.65)),
        who=[S(route=M['s7'], floor=0, mood=[(0, 'calm'), (1.5, 'smile', .8)], look=[(0, (.2, -3, 1.2)), (1.8, (.2, -3, 1.2)), (2.8, (.5, -.35, 1.5)), (4.0, (.2, -3, 1.3))], arms={'R': lo, 'L': lo}, blinks=(1.5, 3.3), seed=13), P(route=M['p7'], floor=0, mood=[(0, 'smile', .42), (2.2, 'smile', .55)], look=[(0, (-.1, -3, 1.15)), (1.3, (-.1, -3, 1.15)), (2.3, (-1.5, -1.9, 1.95)), (3.5, (-.1, -3, 1.2))], arms={'R': [(0, 'heart')], 'L': [(0, 'lotus')]}, life=.2, blinks=(2.0, 4.0), seed=14)])),
    # 7b the wedding: garland, lamps, petals
    (2.7, dict(id='07b', at=sub(7), set='kailasa_glow', petals=5, stop=3.0, cam=cam([(0, (-.40, -3.6, 1.18)), (2.7, (-.28, -3.2, 1.20))], [(0, (0, 0, 1.10)), (2.7, (0, 0, 1.12))], [(0, 32), (2.7, 32)], (0, -.15, 1.25)),
        who=[G(route=M['g7'], garland=1, mood=[(0, 'smile'), (1.2, 'laugh')], look=[(0, (-.3, -3.4, 1.5))], head=[(0, (0, -3, 0)), (1.6, (-3, 3, 0))], arms={'R': lo, 'L': lo}, namaste=(-1, -.5), blinks=(1.4,), seed=15)])),
    # 8 the famous prize, first worship: he already had it. The sweet in his hand
    (4.6, dict(id='08', at=L_[8], set='kailasa_glow', near=0, stop=2.6, cam=cam([(0, (-.52, -3.3, 1.12)), (4.6, (-.36, -2.75, 1.16))], [(0, (0, 0, 1.06)), (4.6, (0, 0, 1.10))], [(0, 32), (4.6, 32)], (0, -.18, 1.2)),
        who=[G(route=M['g8'], modak=1, mood=[(0, 'calm'), (2.6, 'smile')], look=[(0, (-.34, -1.3, .98)), (1.5, (-.34, -1.3, .98)), (2.6, (-.40, -2.9, 1.25))], head=[(0, (7, 0, -6)), (1.5, (7, 0, -6)), (2.6, (0, 0, 0))], arms={'R': [(0, 'sweet')], 'L': [(0, 'belly')]}, life=.15, blinks=(1.5, 3.9), seed=16)])),
    (4.1, dict(id='08b', at=sub(8), set='kailasa_glow', near=0, stop=2.4, cam=cam([(0, (.95, -2.75, 1.32)), (4.1, (.70, -2.55, 1.30))], [(0, (-.02, 0, 1.23)), (4.1, (-.02, 0, 1.23))], [(0, 36), (4.1, 36)], (0, -.18, 1.27)),
        who=[G(route=M['g7'], floor=0, mood=[(0, 'knowing'), (1.5, 'devotion'), (3.0, 'devotion'), (3.9, 'smile')], look=[(0, (.8, -2.7, 1.3))], head=[(0, (0, 0, 0)), (1.6, (5, 0, 0)), (3.0, (5, 0, 0)), (3.9, (0, 0, 0))], arms={'R': [(0, 'bless')], 'L': [(0, 'belly')]}, life=.15, blinks=(.8,), seed=17)])),
    # 9 Kartikeya ji comes back and stops
    (3.5, dict(id='09', at=L_[9], set='kailasa_eve', stop=3.4, cam=cam([(0, (.42, -3.9, 1.50)), (3.5, (.34, -3.2, 1.60))], [(0, (0, y9(0) * .5, 1.38)), (3.5, (0, 0, 1.55))], [(0, 38), (3.5, 38)]),
        who=[K(route=M['k9'], wind=gale, gust=.4, mood=[(0, 'smile', .5), (1.5, 'calm'), (2.1, 'surprise', .45), (3.3, 'sad', .7)], look=[(0, (.3, -4, 1.5))], arms={S_: [(0, 'cap'), (1.3, 'cap'), (2.5, 'hang')] for S_ in 'RL'}, life=.1, blinks=(1.5, 2.9), seed=18)])),
    # 10 he speaks
    (4.8, dict(id='10', at=L_[10], set='kailasa_eve', near=0, stop=2.2, cam=cam([(0, (-.56, -2.30, 1.64)), (4.8, (-.40, -1.95, 1.67))], [(0, (0, 0, 1.64)), (4.8, (0, 0, 1.68))], [(0, 35), (4.8, 35)], (0, -.12, 1.68)),
        who=[K(route=M['k10'], floor=0, lips=(9, L_[10]), mood=[(0, 'sad', .8), (1.9, 'resolve', .7), (4.0, 'sad', .6)], look=[(0, (.5, -3, 1.60)), (2.0, (.5, -3, 1.62)), (3.4, (2.0, -2.6, 1.55))], arms={'R': [(0, 'heart'), (1.8, 'heart'), (3.0, 'low')], 'L': lo}, life=.15, blinks=(.9, 2.6, 4.2), seed=19)])),
    # 11 he goes; his mother's hand stays in the air
    (4.8, dict(id='11', hide=[('se', .45, 3.0), ('tsk', .45, 2.97)], at=L_[11], set='kailasa_eve', stop=3.6, cam=cam([(0, (.50, -4.55, 1.55)), (4.8, (.42, -4.15, 1.58))], [(0, (-.02, 1.0, 1.28)), (4.8, (-.12, 3.0, 1.24))], [(0, 38), (4.8, 38)], (.2, .2, 1.3)),
        who=[K(route=M['k11'], lit=0, tuck=1, wind=gale, gust=.5, mood=[(0, 'sad')], look=[(0, (0, 16, 1.3))], head=[(0, (6, 0, 0))], arms={}, blinks=(), seed=20), P(route=M['p11'], lit=0, mood=[(0, 'sad')], look=[(0, (.4, 9, 1.4))], arms={'R': [(0, 'heart'), (.3, 'heart'), (1.9, 'reachup'), (3.4, 'reachup'), (4.8, 'heart')], 'L': lo}, blinks=(), seed=21)])),
    # 12 the night without a moon: Lord Shiva goes up to him
    (3.6, dict(id='12', at=L_[12], set='kailasa_dark', extra='beacon', stop=5.0, cam=cam([(0, (.95, -4.7, 1.45)), (3.6, (.85, -4.2, 1.52))], [(0, (.05, 1.0, 1.50)), (3.6, (.05, 3.0, 1.56))], [(0, 35), (3.6, 35)]),
        who=[S(route=M['s12'], lit=0, staff='carry', mood=[(0, 'calm')], look=[(0, (0, 16, 2.3))], arms={'R': [(0, 'carry')]}, blinks=(), seed=22)])),
    # 12b the full moon: mother and son
    (4.7, dict(id='12b', at=MOON, set='kailasa_full', near=0, stop=3.0, cam=cam([(0, (.12, -4.35, 1.52)), (4.7, (.02, -3.85, 1.54))], [(0, (0, 0, 1.44)), (4.7, (0, 0, 1.47))], [(0, 38), (4.7, 38)], (0, 0, 1.5)),
        who=[P(route=M['p12'], floor=0, lit=0, mood=[(0, 'weep', .5), (2.0, 'smile', .5)], look=[(0, (1.5, -.20, 2.12))], neck=20, arms={'R': [(0, 'low'), (.2, 'low'), (1.9, 'cheek')], 'L': [(0, 'low'), (.5, 'low'), (2.3, 'cheek')]}, life=.04, blinks=(1.3, 3.5), seed=23), K(route=M['k12'], floor=0, lit=0, mood=[(0, 'sad', .6), (2.4, 'smile', .5)], look=[(0, (-.42, -.05, 1.35)), (4.7, (-.42, -.05, 1.46))], head=[(0, (8, 0, 0)), (3, (6, 0, 0))], lean=((0, 6), (1.8, 13)), arms={'R': lo, 'L': lo}, blinks=(1.9, 4.0), seed=24)])),
    # 13 the question goes to us; he turns away: into the hook
    (7.6, dict(id='13', at=L_[13], set='kailasa_eve', stop=3.6, cam=cam([(0, (-.02, -5.0, 1.46)), (7.6, (.02, -5.6, 1.44))], [(0, (-.02, 0, 1.28)), (7.6, (-.02, 0, 1.24))], [(0, 38), (7.6, 38)], (0, -.1, 1.4)),
        who=[G(route=M['g13'], mood=[(0, 'calm'), (4, 'smile')], look=[(0, (.5, -2.0, 1.65)), (1.4, (.5, -2.0, 1.65)), (2.5, (-.1, -5, 1.45)), (7.6, (0, -5, 1.45))], arms={'R': [(0, 'belly')], 'L': [(0, 'belly')]}, life=.15, blinks=(1.8, 4.4, 6.3), seed=25), K(route=M['k13'], mood=[(0, 'calm'), (2.4, 'knowing', .5), (6.0, 'sad', .5)], look=[(0, (-.6, -2.0, 1.25)), (1.1, (-.6, -2.0, 1.25)), (2.2, (.1, -5, 1.45)), (5.9, (.1, -5.2, 1.45)), (7.4, (3.4, -3.2, 1.4))], arms={'R': [(0, 'fold')], 'L': [(0, 'fold')]}, life=.15, blinks=(1.3, 3.7, 5.8), seed=26)]))]
    for _, a in L: a['snow'] = dict(day=.45, eve=.8, glow=.5, dark=.7, full=.8)[a['set'].split('_')[1]]; a['snowcol'] = dict(day=(1, 1, 1), eve=(.80, .90, 1.0), glow=(.62, .82, 1.0), dark=(.62, .52, .44), full=(.95, .84, .74))[a['set'].split('_')[1]]   # blue, green, red
    for (w, a), b in zip(L, L[1:] + [None]): a.setdefault('light', a['set'].split('_')[1]); a['dur'] = round((b[1]['at'] if b else TOTAL) - a['at'], 3); fit(a, w)
    return [a for _, a in L]
# ---- people
def before(cast_, who):
    import speak, moods, functools, look3
    for n, f in list(getattr(speak, '_own', {}).items()): setattr(speak, n, f)
    if who == 'shiva': speak.cloth3 = functools.partial(look3.cloth3, skip=('snake', 'cobra', 'cobraeye', 'cobrapupil', 'cobratongue', 'moon', 'snakeeye', 'aura', 'jasmin', 'rudr', *look3.cloth3.__defaults__[-1]))
    if who == 'ganesha':
        import ganesha_act
        def ready(s, w):
            from look3 import cloth3, goldsmith, reset; print('cloth', cloth3(s)); print('gold', goldsmith(s)); reset(s); s.faceobjs = getattr(s, 'faceobjs', []); ganesha_act.install(s)
        speak.ready = ready; moods.prepare = lambda s: None; moods.creases = lambda s: None; moods.act = ganesha_act.act
def dress(s, who):
    if who in ('shiva', 'kartikeya'):   # the trident, the spear: made while the gold is still there (look3.goldsmith takes unused metals away), then it follows the hand (moment)
        import bpy, devas_real as D; had = set(bpy.data.objects); D.staff(s, 'R', who == 'shiva'); s.staffo = [o for o in bpy.data.objects if o not in had]; s.staff0 = _hold(s)
    if who == 'ganesha':
        from outfit import kit; from look3 import mat; from mathutils import Vector as V
        n0 = len(s.parts); g = kit(s); sh = g['sh']; tree = s.bvh(lambda i: s.isb[i] and g['arm'](i) < .25 and s.co[i].z < sh.z + .10); m = mat('marigold', '#f08a12', .75); m2 = mat('marigold2', '#ffc42e', .75)
        def lay(name, side, drop, rr, mt, step):   # from the front, straight onto his chest and belly: round the neck path it slipped over his upper arms (a child's chest is narrow)
            P = []
            for i in range(121):
                u = i / 120 * 2 - 1; x = side * math.copysign(abs(u) ** .62, u); z = sh.z + .035 - (drop + .035) * (1 - abs(u) ** 2.1) ** .9; h, nn = s.cast(V((x, -1, z)), V((0, 1, 0)), tree=tree)
                if h: P.append(h + V((0, -rr * .80, 0)))
            s.trim(name, P, rr, mt, rr * step, 'near', False, 0.0, 12)
        lay('varmala', .088, .215, .0185, m, 1.45); lay('varmala2', .080, .185, .0110, m2, 2.9); s.varmala = s.parts[n0:]; [(o.vertex_groups.clear(), o.vertex_groups.new(name='spine02').add(range(len(o.data.vertices)), 1, 'REPLACE')) for o in s.varmala]   # it hangs on the chest alone: tied to the nearest skin it stuck to his wrists in the namaste
        [setattr(o, 'hide_render', True) for o in s.varmala]
def after(s, who, A):
    import bpy
    if who == 'shiva': import devas_real as D; D.tigerfine(s)
    if who in ('shiva', 'kartikeya', 'ganesha') and not s.b.modifiers.get('underdhoti'):
        top = next((max(v.co.z for v in o.data.vertices) for o in s.parts if o.name.split('.')[0] == 'dhoti'), 1.0); g_ = s.b.vertex_groups.new(name='underdhoti'); k = .38 * top / 1.0; g_.add([i for i, p in enumerate(s.co) if k < p.z < top - .10 and s.isb[i] and abs(p.x) < .30 and s.kit['arm'](i) < .05], 1, 'REPLACE'); m_ = s.b.modifiers.new('underdhoti', 'MASK'); m_.vertex_group = 'underdhoti'; m_.invert_vertex_group = True; s.b.modifiers.move(len(s.b.modifiers) - 1, 0)
def _hold(s, S_='R'):   # the middle of the closed hand
    pb = s.rig.pose.bones; w = s.rig.matrix_world; a, b, t = w @ pb['wrist.' + S_].head, w @ pb['finger3-2.' + S_].head, w @ pb['finger1-3.' + S_].tail; return a.lerp(b, .80).lerp(t, .30)
def moment(s, who, c, q, t):
    import bpy, real; from acting import track; from mathutils import Vector as V, Matrix as X; from m24 import _together, _finger; k = c.get('k', 1)
    if who in ('parvati', 'kartikeya') and not getattr(s, 'knotted', 0): real.tophair(s, True)
    if who != 'ganesha': real.stick(s)
    bpy.context.view_layer.update(); [_together(s, S_, .35 if q.get('finger') and S_ == 'R' else 1) for S_ in 'RL']; q.get('finger') and _finger(s, track(q['finger'], t)); bpy.context.view_layer.update()
    st = q.get('staff')
    if who in ('shiva', 'kartikeya'):
        if getattr(s, 'staffo', None):
            [setattr(o, 'hide_render', not st) for o in s.staffo]
            if st: d = _hold(s) - s.staff0; d.z = 0 if st == 'stand' else max(.02, d.z + .05); [setattr(o, 'matrix_world', X.Translation(d)) for o in s.staffo]
    if who == 'ganesha':
        [setattr(o, 'hide_render', not q.get('garland')) for o in getattr(s, 'varmala', [])]
        for o in [o for o in bpy.data.objects if o.name.split('.')[0] == 'modak']: bpy.data.objects.remove(o)
        if q.get('modak'): from ganesha_real import modak; modak(s, 1.75, '#fff3d6')
# ---- things of one shot only
class _P(list):
    def __init__(p, X): super().__init__(X['all']); p.X = X
def props_of(S3, c, old):
    bpy = S3.bpy; [bpy.data.objects.remove(o) for o in old] if old else None; n = set(bpy.data.objects); X = {}; bpy.context.scene.cycles.transparent_max_bounces = 40
    if c.get('extra') == 'beacon':   # a small warm light far up: where his son lives now
        import sudarshana as U; X['b'] = [U.halo('beacon', '#ffd9a0', 7, .0, 3.0, add=True), U.halo('beaconglow', '#ffb060', .8, .0, 2.4, add=True)]
    X['all'] = [o for o in bpy.data.objects if o not in n]; return _P(X)
def props_at(S3, c, p, t):
    import sudarshana as U
    if c.get('extra') == 'beacon': k = 1 + .05 * math.sin(t * 5.1) + .03 * math.sin(t * 8.3); U.face_camera(p.X['b'][0], S3.Vector((-1.9, 30, 6.4)), .28 * k); U.face_camera(p.X['b'][1], S3.Vector((-1.9, 30.1, 6.4)), 1.5 * k)
SOUND = dict(voice=[(A_ + (l[1].replace('s13.', 's13y.') if os.environ.get('PLATFORM') == 'youtube' else l[1]), l[4], 0) for l in LINES], music=(REEL + '/audio/score.mp3', 0, 0), bed=[], hush=[(L_[10] - .35, L_[10] + .05, .25)],
    fx=[('steps', .1, -15, 0, 4.6), ('drum', .05, -10, 0, 1.6), ('bell', sub(2) + .2, -17, 0, 3.0), ('drum', sub(2) + .15, -12, 0, 1.6), ('steps', L_[4] + .1, -14, 0, 2.8), ('bell', L_[5] + .2, -18, 0, 3.0), ('shimmer', L_[6] + 2.9, -15, 0, 2.0), ('bell', sub(7) + .05, -12, 0, 3.0), ('shimmer', sub(7) + .1, -12, 0, 2.4), ('shimmer', L_[8] + 1.4, -16, 0, 2.2), ('steps', L_[9], -15, 0, 2.0), ('drum', L_[9] + 2.0, -10, 0, 1.6), ('steps', L_[11] + .3, -15, 0, 4.0), ('night', L_[12], -17, 0, 3.6), ('shimmer', MOON + .5, -13, 0, 2.5)])
import importlib.util
if importlib.util.find_spec('bpy'):
    SHOTS = shots()
    for c in SHOTS: c['n'] = int(round(c['dur'] * FPS)) + 1; c['every'] = 1 if FPS < 30 else c.get('each') or 2 * FPS // 30
