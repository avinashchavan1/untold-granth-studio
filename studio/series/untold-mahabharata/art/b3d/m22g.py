"""M22G: the whole film again (owner, Dec 24 2026: smooth royal bodies, few cuts, one gentle camera move; the river scene "is spot on"). 68.2 s, 15 shots (m22f.py had 38), 60 fps. Same voices, words, music.
Bodies = recorded movement (engine/b3d/mocap3.py); people, light, voices, places from m22f.py; shots R1 + R2 = the approved river scene (m22s.py). `at` = seconds in the film."""
import m22f as F, m22s as R; from m22f import *; from m22f import A_, BED, UP, LIGHT, LINES, FPS
RIMHAIR = set(); KP, BP = (.42, 0), (-.54, -.06); KE, BE = (.38, -.02, 1.76), (-.48, -.08, 1.60)
def motions():
    from mocap3 import Motion; up = lambda x, y: UP; wait = lambda a, amp=.8: [dict(clip='137_41', a=a, at=-1.5, rate=.8, hold=True, amp=amp)]; talk = lambda a, rate=.5: [dict(clip='18_08', a=a, at=-1.5, rate=rate, hold=True, amp=.9)]   # 18_08 twitches at 5.9-6.5 s: stay out of there
    stand = lambda x, y, h, takes, **k: Motion(takes, anchor=(1.5, x, y, h), T=(-2, 9), **k)
    return dict(
        g1=Motion([dict(clip='142_13', a=11.9, at=-.6, rate=.85)], anchor=(4.0, 0, -1.55, 0), T=(-1.5, 5)),
        g2=stand(0, 0, 14, wait(4.0)), g3=Motion([dict(clip='16_33', a=.1, at=-.35, rate=.66, stride=.84), dict(clip='18_08', a=1.0, at=3.0, rate=.8, hold=True, amp=.8)], anchor=(3.0, -.10, -1.45, 180), T=(-2, 8), over=-.02, track=.07),
        g5=stand(0, 0, 0, talk(6.7, .40), ground=up), g6=stand(0, -1.75, 180, wait(4.0, .6)), g7k=stand(0, -1.02, 158, talk(6.7, .52)), g7d=stand(0, 0, 22, talk(2.9, .54), ground=up),
        g12k=stand(*KP, -70, talk(6.7, .55)), g12b=stand(*BP, 74, talk(2.9, .52), over=-.02), g13=stand(0, 0, -12, wait(4.0)), g14k=stand(*KP, -70, wait(4.0, .6)), g14b=stand(*BP, 74, talk(6.7, .50), over=-.02), g15=stand(0, 0, -6, talk(2.9, .48)))
def shots():
    F.shots() if not getattr(F, 'SHOTS', None) else None; import acting
    acting.G.update(folded=((.05, -.52, -.85), (-.79, -.44, .46), (.08, -.2, 1), (-1, -.05, .05), -13), foldedl=((.05, -.52, -.85), (-.79, -.44, .38), (.08, -.2, 1), (-1, -.05, .05), -13), rise=((.16, -.26, -.93), (-.22, -.95, -.30), (-.12, -1, .05), (-.75, 0, .65), 10), offer=((.12, -.22, -.95), (-.50, -.86, -.22), (-.42, -.90, .02), (-.75, 0, .65), 8), traygive=((.14, -.34, -.93), (-.38, -1, -.06), (-.30, -1, .04), (0, .05, 1), 14), show=((.10, -.40, -.93), (-.34, -1, .06), (-.24, -1, .10), (-.10, -.05, 1), 14), ahead=((.20, -.42, -.90), (.02, -1, .12), (.05, -1, .16), (0, .10, 1), 14), hold2=((.22, -.10, -1), (-.02, -.34, -1), (0, -.30, -1), (-1, -.1, 0), 62), slice=((.46, -.34, -.84), (-.80, -.62, -.12), (-.92, -.36, -.02), (0, .85, .50), 66), sunopen=((.34, -.34, -.92), (.02, -1, -.10), (.06, -1, .02), (-.05, -.10, 1), 12))
    M = motions(); L = lambda a, b: b - a; calm = ((0, (0, .06)), (2, (.05, .10))); wind = ((0, (-.12, -.20)), (2.5, (.06, -.32)), (6, (-.08, -.22))); breeze = ((0, (-.35, .55)), (1.5, (-.2, .8)), (3.5, (-.35, .6)), (6, (-.25, .7)))
    cam = lambda loc, at, lens, focus=None, **k: dict(loc=loc, at=at, lens=lens, flow=1, **({'focus': focus} if focus else {}), **k); K = lambda **k: dict(who='karna', **k); B = lambda **k: dict(who='brahmana', **k); D = lambda **k: dict(who='surya', **k)
    old = {c['id']: c for c in F.SHOTS}; r1, r2 = R.SHOTS; spear = {k: v for k, v in old['18'].items() if k not in ('n', 'dur', 'every')}
    S = [
    # 1 the claim: he comes toward us along the river, then looks at us: he knew
    dict(id='G1', at=0.0, set='ghat', stop=4.0, cam=cam([(0, (.34, -5.60, 1.15)), (4, (.26, -5.95, 1.28))], [(0, (0, -.2, 1.20)), (4, (0, -1.0, 1.28))], [(0, 50), (4, 50)], (0, -.6, 1.3)),
        who=[K(route=M['g1'], mood=[(0, 'calm'), (1.6, 'pride', .45)], look=[(0, (.4, -12, 1.75))], arms={}, wind=breeze, gust=.4, blinks=(1.1, 3.1))]),
    dict(id='G2', at=4.0, set='ghat', light='close', stop=2.0, near=0, cam=cam([(0, (-.58, -1.98, 1.60)), (3.75, (-.36, -1.74, 1.65))], [(0, (0, 0, 1.58)), (3.75, (0, -.02, 1.62))], [(0, 50), (3.75, 50)], (0, -.08, 1.7)),
        who=[K(top=1, route=M['g2'], mood=[(0, 'calm'), (1.5, 'calm'), (2.5, 'knowing', .75)], look=[(0, (4.5, -7, 1.75)), (.9, (4.5, -7, 1.75)), (2.2, (-.52, -3.0, 1.68)), (3.75, (-.52, -3.0, 1.68))], arms={}, wind=breeze, gust=.3, blinks=(.6, 1.55), seed=3)]),
    # 2 what everybody believes
    dict(id='G3', at=7.75, set='ghat', stop=3.2, cam=cam([(0, (.46, 1.95, 1.34)), (5.05, (.26, 1.30, 1.46))], [(0, (-.10, -1.45, 1.18)), (5.05, (-.10, -1.45, 1.36))], [(0, 42), (5.05, 42)], (-.1, -1.45, 1.4)),
        who=[B(route=M['g3'], life=.05, lit=180, mood=[(0, 'calm'), (1.8, 'smile', .35), (3.2, 'doubt', .55), (4.4, 'knowing', .7)], look=[(0, (0, 7, 1.4)), (2.4, (0, 7, 1.4)), (3.5, (3.0, 4, 1.55)), (4.0, (3.0, 4, 1.55)), (4.8, (.2, 5, 1.55))], wide=.03, curl=22, drape=2.2, fan=.45, middle=.7, namaste=(2.5, 4.35), arms={'R': [(0, 'cap'), (1.75, 'cap'), (4.3, 'folded', 'rise')], 'L': [(0, 'cap'), (1.75, 'cap'), (4.3, 'foldedl', 'rise')]}, head=[(0, (0, 0, 0)), (3.1, (0, 0, 0)), (4.2, (7, 0, 0)), (5.0, (3, 0, 0))], lean=((0, 2), (2.8, 2), (4.2, 6)), blinks=(1.0, 3.0), wind=calm, gust=.2, seed=5)]),
    # 3 the night before: he sleeps, a golden light grows
    dict(id='G4', at=12.80, set='chamber', light='night', stop=3.4, ev=.10, extra='lying', spl=10, cam=cam([(0, (.22, 2.00, 2.32)), (5.2, (-.12, 2.52, 1.98))], [(0, (-.58, 2.90, .97)), (5.2, (-.55, 3.24, 1.03))], [(0, 23), (5.2, 35)], (-.55, 3.2, 1.08)),
        who=[K(route=old['07']['who'][0]['route'], tilt=((0, -81),), bed=((0, BED),), sleep=1, floor=0, mood=[(0, 'calm')], look=[(0, (-.55, 3.4, 9))], arms={'R': [(0, 'chest')], 'L': [(0, 'low')]}, head=[(0, (15, 0, 13)), (3.2, (15, 0, 13)), (5.2, (13, 1, 7))], wear='sleep', flood=((0, 0), (2.4, .05), (5.0, 1.5)), blinks=())]),
    # 4 the dream
    dict(id='G5', halo=1, at=18.0, set='dream', light='aura', stop=3.2, near=0, ev=0, sun=(.6, .2), veil=.8, cam=cam([(0, (.46, -3.40, 1.56)), (6, (.24, -2.80, 1.70))], [(0, (0, 0, 1.62)), (6, (0, 0, 1.72))], [(0, 40), (6, 40)], (0, -.05, 1.9)),
        who=[D(route=M['g5'], floor=0, lips=(3, 18.0), mood=[(0, 'calm'), (1.4, 'smile', .3), (2.6, 'resolve', .5), (4.3, 'fear', .28)], look=[(0, (0, -2.6, 1.74))], arms={'R': [(0, 'cap'), (.3, 'cap'), (1.8, 'sunopen'), (2.6, 'sunopen'), (4.4, 'warn')], 'L': [(0, 'cap'), (.4, 'cap'), (1.9, 'sunopen'), (2.9, 'sunopen'), (4.4, 'cap')]}, head=[(0, (0, 0, 0)), (4.45, (2, 0, 0)), (4.85, (2, 0, 5)), (5.3, (2, 0, -5)), (5.75, (1, 0, 0))], lean=((0, 1), (4.2, 1), (5.2, 4)), wind=wind, gust=.3, blinks=(1.0, 2.7, 4.1), seed=7)]),
    dict(id='G6', at=24.0, set='dream', light='glow', stop=2.2, near=0, sun=(.2, .1), veil=.7, cam=cam([(0, (.56, .52, 1.48)), (4.6, (.34, .16, 1.55))], [(0, (.05, -1.75, 1.44)), (4.6, (.07, -1.75, 1.52))], [(0, 38), (4.6, 38)], (0, -1.67, 1.7)),
        who=[K(route=M['g6'], lit=180, floor=0, lips=(5, 24.0), mood=[(0, 'respect', .6), (1.0, 'smile', .45), (1.8, 'ask'), (3.0, 'resolve'), (3.8, 'give')], look=[(0, (0, 0, 1.96))], arms={'R': [(0, 'cap'), (1.2, 'cap'), (2.6, 'heart2'), (3.2, 'heart2'), (4.5, 'ahead')]}, head=[(0, (3, 0, 0)), (.45, (3, 0, 5)), (.95, (3, 0, -5)), (1.45, (1, 0, 0)), (3.5, (0, 1, 0)), (3.9, (4, 1, 0)), (4.5, (0, 1, 0))], wind=wind, gust=.35, blinks=(1.35, 3.0), seed=9)]),
    dict(id='G7', halo=1, bed=[(0, -1.02, .17, .85), (0, 0, .33, .85)], at=28.60, set='dream', light='glow', stop=5.0, sun=(.5, .30), veil=.8, cam=cam([(0, (4.45, -1.10, 1.22)), (3.75, (4.15, -.78, 1.32))], [(0, (0, -.56, 1.28)), (3.75, (0, -.55, 1.32))], [(0, 35), (3.75, 35)], (0, -.5, 1.6)),
        who=[K(route=M['g7k'], floor=0, mood=[(0, 'respect', .6), (2.4, 'resolve', .4)], look=[(0, (0, 0, 1.96))], arms={}, wind=wind, gust=.35, blinks=(1.8,), unwash=dict(gm=1.45, tint=(.46, .65, .86), red=2.0, hue=(23, 31), face=(.276, .357, .074, .049))), D(route=M['g7d'], floor=0, light=LIGHT['aura'], lips=(6, 28.60), mood=[(0, 'sad', .3), (1.2, 'calm'), (2.4, 'resolve', .5)], look=[(0, (0, -1.02, 1.74))], arms={'L': [(0, 'cap'), (.4, 'cap'), (2.0, 'explain'), (3.75, 'explain')]}, head=[(0, (4, 0, 0)), (1.2, (1, 0, 0))], wind=wind, gust=.3, blinks=(.8, 2.9), seed=11, unwash=dict(gm=1, tint=(1, 1, 1), red=2.0))]),
    {**spear, 'id': 'G8', 'at': 32.35, 'fine': 2},
    # 5 he wakes, and understands
    dict(id='G9', at=34.45, set='chamber', hide=[('post', .55, 1.80)], light='night', stop=2.4, ev=.10, spl=10, cam=cam([(0, (.95, 2.42, 1.46)), (2.6, (.80, 1.86, 1.58)), (5.5, (.62, 1.62, 1.62))], [(0, (-.55, 3.16, 1.06)), (.7, (-.55, 3.10, 1.12)), (2.6, (-.53, 2.62, 1.56)), (5.5, (-.53, 2.60, 1.60))], [(0, 33), (5.5, 44)], (-.5, 2.7, 1.5)),
        who=[K(top=1, route=old['19']['who'][0]['route'], tilt=((0, -78), (.65, -78), (2.45, -4), (5.5, -6)), bed=((0, BED),), floor=0, open_=((0, 1), (.22, 1), (.50, 0)), mood=[(0, 'calm'), (.35, 'surprise', .55), (2.2, 'fear', .2), (3.3, 'doubt', .35), (4.6, 'knowing', .7)], look=[(0, (-.55, 3.4, 9)), (.6, (-.3, 2.0, 5)), (2.3, (1.6, 0, 1.75)), (3.3, (1.6, 0, 1.75)), (4.3, (.75, .4, 1.66))], head=[(0, (4, 0, 0)), (1.6, (7, 0, 0)), (2.8, (2, 0, 0)), (4.4, (0, 2, 0))], arms={'R': [(0, 'chest'), (.8, 'chest'), (2.3, 'low')], 'L': [(0, 'low')]}, wear='sleep', shake=((0, 0), (2.0, 0), (2.6, .3), (4.0, .1)), blinks=(1.5, 3.1, 4.9))]),
    # 6 the river: the approved scene
    {k: v for k, v in r1.items() if k not in ('n', 'dur', 'every')}, {k: v for k, v in r2.items() if k not in ('n', 'dur', 'every')},
    # 7 his price, his gift
    dict(id='G12', at=52.30, set='ghat', stop=4.0, cam=cam([(0, (-1.00, -4.75, 1.25)), (3.8, (-.78, -4.38, 1.32))], [(0, (.07, 0, 1.10)), (3.8, (.07, 0, 1.13))], [(0, 38), (3.8, 38)], (0, 0, 1.4)),
        who=[K(route=M['g12k'], lips=(12, 52.30), mood=[(0, 'smile', .5), (1.0, 'resolve', .7), (2.4, 'pride', .6), (3.3, 'knowing', .5)], look=[(0, BE)], arms={'R': [(0, 'cap'), (.3, 'cap'), (1.7, 'show'), (3.8, 'show')]}, head=[(0, (0, 0, 0)), (1.9, (0, 0, 0)), (2.4, (4, 1, 0)), (3.0, (0, 1, 0))], wind=wind, gust=.35, blinks=(.5, 2.9), seed=13),
             B(route=M['g12b'], mood=[(0, 'surprise', .55), (1.6, 'fear', .3), (3.0, 'respect', .5)], look=[(0, KE)], arms={}, lean=((0, 0), (1.0, 1), (3, 4)), head=[(0, (-3, 0, 0)), (2.0, (0, 0, 0)), (3.4, (4, 0, 0))], blinks=(.9, 2.6), wind=wind, gust=.3, seed=15)]),
    dict(id='G13', at=56.10, set='ghat', light='close', stop=2.4, near=0, cam=cam([(0, (-.58, -2.80, 1.36)), (3.4, (-.36, -2.42, 1.41))], [(0, (0, 0, 1.33)), (3.4, (0, 0, 1.38))], [(0, 42), (3.4, 42)], (0, -.1, 1.5)),
        who=[K(top=1, route=M['g13'], mood=[(0, 'pride', .6), (1.4, 'resolve', .6), (3.0, 'devotion', .5)], look=[(0, (-1.6, -3.4, 1.7)), (.8, (-1.6, -3.4, 1.7)), (2.1, (-.1, -.8, 1.15)), (3.4, (-.1, -.8, 1.10))], arms={'R': [(0, 'hold2'), (.3, 'hold2'), (1.7, 'lift'), (1.95, 'lift'), (3.1, 'slice')]}, wear='blade', flood=((0, 0), (2.1, .1), (3.4, 2.4)), wind=breeze, gust=.35, blinks=(.9,), seed=17)]),
    dict(id='G14', at=59.50, set='ghat', stop=4.0, veil=1.2, cam=cam([(0, (1.02, -4.75, 1.24)), (4.4, (.76, -4.38, 1.32))], [(0, (-.05, 0, 1.10)), (4.4, (-.05, 0, 1.13))], [(0, 40), (4.4, 40)], (0, 0, 1.4)),
        who=[K(top=1, route=M['g14k'], mood=[(0, 'devotion', .6), (1.2, 'give'), (2.6, 'smile', .5)], look=[(0, (-.05, -.02, 1.15)), (.8, (-.05, -.02, 1.15)), (1.8, BE)], arms={'R': [(0, 'tray'), (.5, 'tray'), (2.3, 'traygive')], 'L': [(0, 'tray'), (.5, 'tray'), (2.3, 'traygive')]}, lean=((0, 1), (2.4, 4)), wear='gift', giftlie=-62, flood=((0, 2.0), (1.8, .7)), wind=wind, gust=.3, blinks=(1.1, 3.3), seed=19),
             B(route=M['g14b'], life=.05, mood=[(0, 'surprise', .3), (1.4, 'respect', .8)], look=[(0, (.0, 0, 1.2)), (1.6, KE), (2.8, (.38, 0, 1.50))], namaste=(1.5, 3.1), arms={'R': [(0, 'cap'), (.9, 'cap'), (3.0, 'folded', 'offer')], 'L': [(0, 'cap'), (.9, 'cap'), (3.0, 'foldedl', 'offer')]}, head=[(0, (0, 0, 0)), (2.2, (0, 0, 0)), (3.6, (7, 0, 0))], lean=((0, 2), (2.2, 2), (3.8, 7)), blinks=(.7, 2.9), wind=wind, gust=.3, seed=21)]),
    # 8 the question
    dict(id='G15', at=63.90, set='ghat', light='close', stop=2.0, near=0, cam=cam([(0, (-.52, -2.10, 1.56)), (4.3, (-.28, -1.78, 1.61))], [(0, (0, 0, 1.52)), (4.3, (0, 0, 1.57))], [(0, 46), (4.3, 46)], (0, -.08, 1.7)),
        who=[K(top=1, route=M['g15'], mood=[(0, 'calm'), (.8, 'doubt', .35), (2.2, 'smile', .5)], look=[(0, (3.0, -6, 1.6)), (.5, (3.0, -6, 1.6)), (1.7, (-.42, -3, 1.66)), (4.3, (-.42, -3, 1.66))], arms={}, head=[(0, (2, 0, 0)), (1.8, (0, 3, 0)), (2.7, (0, 2, 0)), (3.2, (4, 1, 0)), (3.8, (0, 1, 0))], wear='bare', wind=wind, gust=.3, blinks=(.35, 2.1, 3.7), seed=23)])]
    for a, b in zip(S, S[1:] + [None]): a['dur'] = round((b['at'] if b else TOTAL) - a['at'], 3)
    return S
def landings(m, T=9.0):   # when each foot comes down (for the step sounds)
    import numpy as np; o = []
    for q in 'LR': on = m.F[q]['on'].astype(int); o += [float(m.tt[i + 1]) for i in np.flatnonzero(np.diff(on) == 1)]
    return sorted(round(x, 2) for x in o if 0 < x < T)
# sound: voices, music and air as in the film; steps, cloth, blade and armour follow the new pictures
_piece = ((.17, .75), (.97, 1.5), (1.77, 2.3)); _steps = lambda at, L, dB: [('steps', at + x - .06, dB, _piece[i % 3][0], _piece[i % 3][1] - .12) for i, x in enumerate(L)]
STEPS = {'G1': [.53, 1.45, 2.38, 3.26], 'G3': [.73, 1.47, 2.17]}   # filled from landings() (kept as numbers so the sound can be mixed without the recordings)
def sound():
    keep = [x for x in F.SOUND['fx'] if x[0] in ('drum', 'bell', 'shimmer', 'conch', 'spear', 'laugh0', 'rise')]
    river = [x for x in R.SOUND['fx'] if R.START - .1 <= x[1] < R.END and x[0] in ('steps', 'cape', 'armour')]
    return dict(F.SOUND, fx=keep + river + _steps(0.0, STEPS['G1'], -16) + _steps(7.75, STEPS['G3'], -18) + [('cape', .9, -18, .1, 1.7), ('armour', 1.7, -19, .05, 1.4), ('armour', 5.4, -20, .7, 1.5), ('cape', 18.4, -19, .1, 1.7), ('armour', 26.0, -19, .05, 1.4), ('gasp', 34.82, -10, 0, 1.4), ('cape', 35.4, -20, .1, 1.7), ('armour', 53.0, -20, .7, 1.5), ('blade', 56.75, -11, 0, 1.9), ('blade', 58.75, -15, .2, 1.6), ('armour', 60.40, -12, .05, 1.4)])
SOUND = sound()
import importlib.util
if importlib.util.find_spec('bpy'):
    SHOTS = shots()
    for c in SHOTS: c['n'] = int(round(c['dur'] * FPS)) + 1; c['every'] = 3 if c['set'] == 'chamber' and FPS == 60 else (1 if c.get('fine') else 2) * FPS // 30
