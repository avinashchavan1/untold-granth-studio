"""M22S: the river scene again (owner, Dec 24 2026: smoother bodies, fewer cuts, one gentle camera move). 12.35 s, TWO shots (the first film had seven here): the brahmin comes and asks; Karna laughs and answers.
Bodies = recorded movement of real people, slowed down (engine/b3d/mocap3.py). Everything else (people, light, voices, places) comes from m22f.py. `at` = seconds in the film."""
import m22f as F; from m22f import *; from m22f import A_, BE, KE, LIGHT, LINES, FPS, RIMHAIR
START, END = 39.95, 52.30; CUT = 46.65; TOTAL = END
def shots():
    F.shots() if not getattr(F, 'SHOTS', None) else None   # its own gestures are registered there
    from mocap3 import Motion; import acting; acting.G.update(heart2=((.40, -.62, -.90), (-.86, -.72, .46), (-1, -.22, .16), (0, 1, .1), 13), ask1=((.10, -.42, -.92), (-.28, -1, -.02), (-.22, -1, .02), (-.12, -.10, 1), 14), plead=((.13, -.36, -.95), (-.40, -1, .06), (-.42, -1, .05), (.02, .05, 1), 13), know=((.22, .04, -1), (-.48, -.92, .34), (-.30, -1, .22), (-.10, -.05, 1), 14))
    cam = lambda loc, at, lens, focus=None, **k: dict(loc=loc, at=at, lens=lens, flow=1, **({'focus': focus} if focus else {}), **k); wind = ((0, (-.12, -.20)), (2.5, (.06, -.32)), (6, (-.08, -.22)), (12, (.05, -.25))); L = CUT - START; KP, BP = (.42, 0), (-.54, -.06); KE, BE = (.38, -.02, 1.76), (-.48, -.08, 1.60)   # side by side, the river behind them; both a little open to the camera
    karna = lambda sh: Motion([dict(clip='142_13', a=39.2, at=-.1, rate=.85), dict(clip='137_41', a=2.0, at=3.5, rate=.8, hold=True, amp=.8)], anchor=(3.4, *KP, -70), T=(-2, 16), shift=sh, toeup=6)
    old = lambda sh: Motion([dict(clip='16_33', a=.1, at=-.3, rate=.78), dict(clip='18_08', a=1.0, at=2.6, rate=.8, hold=True, amp=.8)], anchor=(2.6, *BP, 74), T=(-2, 16), shift=sh, over=-.02)
    return [
    dict(id='R1', at=START, dur=L, set='ghat', stop=4.0, cam=cam([(0, (-.45, -5.95, 1.20)), (L, (-.08, -4.85, 1.32))], [(0, (-.03, 0, 1.08)), (L, (.00, 0, 1.10))], [(0, 57), (L, 51)], (0, 0, 1.4)),
        who=[dict(who='karna', route=karna(0), mood=[(0, 'calm'), (2.6, 'respect', .35), (5.0, 'calm')], look=[(0, (9, 6, 1.9)), (.5, (9, 6, 1.9)), (1.5, (1.2, -9, 1.7)), (2.7, BE)], arms={}, wind=wind, gust=.35, fan=.3, blinks=(.75, 2.1, 4.9)),
             dict(who='brahmana', route=old(0), lips=(9, START), mood=[(0, 'calm'), (2.5, 'smile', .35), (3.9, 'ask', .8), (5.6, 'smile', .4)], look=[(0, (4, -.3, 1.35)), (1.2, (4, -.3, 1.35)), (2.2, KE), (4.0, (.4, -.1, 1.45)), (4.9, KE)], arms={'R': [(0, 'cap'), (2.5, 'cap'), (3.9, 'ask1'), (6.5, 'ask1')], 'L': [(0, 'cap'), (4.2, 'cap'), (5.5, 'plead')]}, lean=((0, 2), (2.4, 2), (3.8, 5), (6.6, 6)), blinks=(1.4, 3.6, 5.9), wind=wind, gust=.3)]),
    dict(id='R2', at=CUT, dur=END - CUT, set='ghat', light='close', stop=2.4, near=0, cam=cam([(0, (-1.29, -1.81, 1.58)), (END - CUT, (-1.10, -1.57, 1.64))], [(0, (.22, -.03, 1.39)), (END - CUT, (.15, -.03, 1.46))], [(0, 42), (END - CUT, 42)], (.37, -.05, 1.7)),
        who=[dict(who='karna', top=1, route=karna(L), lit=-48, lips=(11, CUT), free=[(0, 1), (1.6, 1), (2.0, 0)], lean=((0, 4), (.5, 4), (1.1, 1), (2.2, 5), (6, 5)), mood=[(0, 'knowing', .4), (.45, 'laugh', 1.2), (1.60, 'smile', .8), (2.6, 'respect', .8), (3.9, 'knowing', .6), (5.2, 'knowing')], look=[(0, BE)], head=[(0, (0, 0, 0)), (.75, (-8, 2, 2)), (1.9, (0, 0, 0)), (3.2, (5, 1, 0)), (4.2, (0, 2, 0)), (5.5, (0, 4, -1))], shake=[(0, 0), (.45, 0), (.9, .45), (1.4, .4), (2.0, 0)], arms={'R': [(0, 'cap'), (.15, 'cap'), (1.65, 'heart2'), (2.35, 'heart2'), (3.9, 'know'), (6, 'know')]}, wind=wind, gust=.3, blinks=(.3, 2.2, 4.4))])]
import importlib.util
if importlib.util.find_spec('bpy'):
    SHOTS = shots()
    for c in SHOTS: c['n'] = int(round(c['dur'] * FPS)) + 1; c['every'] = 2 * FPS // 30
# sound: voices, music and air exactly as in the film; only the steps, cloth and armour follow the new movement (each foot heard when it lands: measured on the recorded walk)
_hit = [(.47, .23, -15), (1.17, 1.05, -15), (1.50, 1.85, -18), (1.85, 2.79, -15), (2.35, 3.73, -18), (3.32, .23, -19)]   # (lands at, where that step is in steps.mp3, dB)
SOUND = dict(F.SOUND, fx=[x for x in F.SOUND['fx'] if not (START - .1 <= x[1] < END and x[0] in ('steps', 'cape', 'armour'))] + [('steps', START + a - .06, g, b - .06, b + .42) for a, b, g in _hit] + [('cape', START + 1.0, -15, .1, 1.7), ('armour', START + 2.2, -17, .05, 1.4), ('armour', CUT + 1.35, -19, .7, 1.5)])
