"""M22T: the ten-second camera test of the river scene (M22R shots 8-10; owner's answers Dec 23 2026): the brahmin comes, Karna turns, the armour, the laugh, "Devraj ... I already know who you are".
World: the river lies toward +y, our steps and temples toward -y. Karna stands at the water (0, 0), the brahmin stops 1.45 m before him. Times are seconds inside each shot; FILM = when each shot starts in the test."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); REEL = os.path.join(HERE, '../../reels/M22R'); FPS = 30
SH = {q['id']: q for q in json.load(open(REEL + '/src/timeline_short.json'))['shots']}
LIGHT = dict(gold=dict(k=.50, key=1.05, rim=2.7, cards=.32, fill=1.05), close=dict(k=.55, key=1.25, rim=2.5, cards=.30, fill=1.05))
KE, BE = (0, 0, 1.76), (-.16, -1.45, 1.60)   # the eyes of both, in the world
def voice(SP, q):   # -> (lips, loudness in shot time), offset into the recording
    import numpy as np; sh, t0 = q; s = SH[sh]; w = os.path.join(REEL, s['audio']); off = t0 - (s['vStart'] - s['start']); ev = SP.loud(w); L = SP.Lips(SP.letters(w, s['hi']), ev, open=1.6, jaw=.36, soft=.022); k = int(round(off * 100)); return (L, ev[k:] if k >= 0 else np.concatenate([np.zeros(-k), ev])), off
def shots():
    from cine3 import Route; st = lambda x, y, h, **k: Route([(0, (x, y))], head=((0, h),), **k); wind = ((0, (-.15, -.30)), (1.2, (.10, -.55)), (3, (-.1, -.35)))
    return [
    # 1 the brahmin comes: low behind his feet, the camera rises over his shoulder; Karna at the water, cape in the river wind
    dict(id='A', at=0.0, dur=1.40, set='ghat', cam=dict(loc=[(0, (.06, -5.12, .34)), (1.5, (.02, -4.85, 1.32))], at=[(0, (0, -1.0, 1.10)), (1.5, (.03, -.6, 1.14))], lens=[(0, 26), (1.5, 28)], focus=(0, 0, 1.2)), stop=5.6,
        who=[dict(who='karna', route=st(.38, .10, 180), mood=[(0, 'calm')], look=[(0, (0, 30, 1.6)), (.75, (0, 30, 1.6)), (1.4, (6, 10, 1.6))], arms={'R': [(0, 'low')], 'L': [(0, 'low')]}, wind=wind, gust=.5),
             dict(who='brahmana', route=Route([(-1.2, (-.34, -3.72)), (2.2, (-.31, -.98))], head=((0, 180),), step=.56, T=(-1.2, 4)), mood=[(0, 'calm')], look=[(0, (.38, .1, 1.76))], blur=1.2)]),
    # 2 Karna turns: low angle, the camera circles against his turn, the cape flies round
    dict(id='B', at=1.40, dur=.98, set='ghat', cam=dict(loc=[(0, (-1.35, -1.75, .62)), (1.0, (-.72, -2.05, .78))], at=[(0, (0, 0, 1.18)), (1.0, (0, 0, 1.24))], lens=[(0, 25), (1.0, 27)], focus=(0, 0, 1.4)), stop=2.8,
        who=[dict(who='karna', route=Route([(0, (0, 0))], head=((-.35, 180), (.80, 0)), extra=[(-.30, .10, 'L', 105), (.05, .45, 'R', 40), (.42, .80, 'L', 0), (.70, .95, 'R', 0)]), mood=[(0, 'calm'), (.5, 'pride', .5)], look=[(0, BE)], follow=.9, arms={'R': [(0, 'low'), (.9, 'rest')], 'L': [(0, 'low'), (.9, 'rest')]}, chest=((-.35, 16), (.25, 14), (.9, 0)), wind=wind, gust=.4, blinks=(.18,))]),
    # 3 "the armour ... and the earrings": along the sun on his breast up to the earring
    dict(id='C', seth=960, at=2.38, dur=1.5533, set='ghat', light='close', cam=dict(loc=[(0, (-.52, -1.22, 1.30)), (.55, (-.60, -1.18, 1.40)), (1.60, (-.78, -1.02, 1.74))], at=[(0, (-.02, -.16, 1.33)), (.55, (-.02, -.14, 1.40)), (1.60, (-.045, -.04, 1.70))], lens=[(0, 62), (1.6, 78)], focus=(-.05, -.08, 1.6)), stop=2.0, near=0,
        who=[dict(who='karna', route=st(0, 0, 0), mood=[(0, 'calm'), (.9, 'knowing', .35)], look=[(0, BE)], wind=wind, gust=.3, blinks=(.75,), floor=0, lean=((0, 0), (1.5, 1.5)))]),
    # 4 he laughs: over the brahmin's shoulder, the camera slides past him
    dict(id='D', seth=960, at=3.9333, dur=2.0, set='ghat', light='close', cam=dict(loc=[(0, (.02, -2.62, 1.73)), (2.0, (.17, -2.34, 1.71))], at=[(0, (-.13, 0, 1.50)), (2.0, (-.09, 0, 1.56))], lens=[(0, 42), (2.0, 48)], focus=(0, 0, 1.6)), stop=1.8,
        who=[dict(who='karna', route=st(0, 0, 0), mood=[(0, 'knowing', .4), (.42, 'laugh', 1.3), (1.62, 'smile', .8)], look=[(0, BE)], head=[(0, (0, 0, 0)), (.55, (-9, 2, 3)), (1.3, (-5, 3, 2)), (1.9, (0, 1, 0))], shake=[(0, 0), (.45, 0), (.7, 1), (1.45, .9), (1.9, 0)], arms={'R': [(0, 'low'), (.8, 'heart')], 'L': [(0, 'low')]}, wind=wind, gust=.3, blinks=(.35,), floor=0),
             dict(who='brahmana', route=st(BE[0], BE[1], 180), mood=[(0, 'calm')], look=[(0, KE)], arms={'R': [(0, 'beg'), (1.0, 'beg'), (1.7, 'low')]}, blur=5.0, floor=0)]),
    # 5 "Devraj ...": round his face, closer and closer
    dict(id='E', seth=960, at=5.9333, dur=2.46, set='ghat', light='close', cam=dict(loc=[(0, (-.80, -1.46, 1.58)), (2.5, (-.30, -1.34, 1.67))], at=[(0, (-.02, -.02, 1.67)), (2.5, (0, -.04, 1.735))], lens=[(0, 60), (2.5, 80)], focus=(0, -.08, 1.7)), stop=1.6, near=0,
        who=[dict(who='karna', route=st(0, 0, 0), lips=(10, 0), mood=[(0, 'smile', .60), (.60, 'respect'), (1.50, 'knowing', .55), (2.1, 'knowing')], look=[(0, BE), (.7, (-.16, -1.45, 1.50)), (1.6, BE)], head=[(0, (0, 0, 0)), (.70, (0, 0, 0)), (1.18, (7, 0, 0)), (1.75, (-1, 1, 0)), (2.45, (-1, 5, -2))], blinks=(1.42,), wind=wind, gust=.3, floor=0)]),
    # 6 the brahmin is found out: over Karna's shoulder, a quick push in
    dict(id='F', seth=960, at=8.3933, dur=1.36, set='ghat', light='close', cam=dict(loc=[(0, (.50, 1.36, 1.80)), (.30, (.50, 1.30, 1.80)), (1.4, (.44, .84, 1.76))], at=[(0, (-.25, -1.45, 1.52)), (1.4, (-.19, -1.45, 1.56))], lens=[(0, 60), (1.4, 72)], focus=(-.16, -1.45, 1.6)), stop=1.8, near=0,
        who=[dict(who='brahmana', route=st(BE[0], BE[1], 180), lit=180, mood=[(0, 'calm'), (.22, 'surprise', .78), (1.05, 'fear', .45)], look=[(0, KE)], head=[(0, (0, 0, 0)), (.40, (-5, 0, 0)), (1.3, (-3, -2, 0))], lean=((0, 0), (.45, -3.5)), blinks=(.10, .98), floor=0),
             dict(who='karna', route=st(0, 0, 0), mood=[(0, 'knowing')], look=[(0, BE)], head=[(0, (0, 4, 0)), (.65, (5, 2, 0)), (1.2, (0, 2, 0))], blur=10.0, wind=wind, gust=.3, floor=0)]),
    # 7 both of them, face to face, before the shining river
    dict(id='G', at=9.7533, dur=1.45, set='ghat', cam=dict(loc=[(0, (-2.75, -3.75, .80)), (1.5, (-3.25, -3.40, 1.02))], at=[(0, (-.05, -.70, 1.12)), (1.5, (-.05, -.70, 1.10))], lens=[(0, 37), (1.5, 36)], focus=(0, -.7, 1.2)), stop=4.0,
        who=[dict(who='karna', route=st(0, 0, 0), mood=[(0, 'smile', .6)], look=[(0, BE)], arms={'R': [(0, 'low'), (.2, 'low'), (1.2, 'offer')], 'L': [(0, 'low')]}, wind=wind, gust=.5),
             dict(who='brahmana', route=st(BE[0], BE[1], 180), mood=[(0, 'surprise', .5), (.8, 'calm')], look=[(0, KE)], arms={'R': [(0, 'low')], 'L': [(0, 'low')]})])]
TOTAL = 11.2; A_ = REEL + '/audio/'
SOUND = dict(voice=[(A_ + 'proc/s08.wav', .10, 0), (A_ + 'proc/s09_short.wav', 4.0333, 0), (A_ + 'proc/s10_short.wav', 6.0333, 0)], music=(A_ + 'score_short.mp3', 36.7333, -7), bed=('river', -5),
    hush=[(5.85, 6.62, .06), (8.10, 8.92, .10)],   # silence after the laugh, and before "I already know"
    fx=[('steps', .02, -17, .17, .75), ('steps', .52, -16, .97, 1.5), ('steps', 1.02, -17, 1.77, 2.3), ('cape', 1.42, -13, .95, 1.75), ('armour', 1.66, -14, .05, 1.4), ('armour', 2.55, -18, .7, 1.5), ('drum', 4.42, -9, 0, 3), ('laugh0', 4.46, -13, .24, 2.2), ('bell', 6.72, -17, 0, 2.6), ('drum', 9.0, -8, 0, 3), ('conch', 9.62, -16, 0, 4), ('steps', 8.62, -18, 2.6, 3.1)])
import importlib.util
if importlib.util.find_spec('bpy'):
    SHOTS = shots()
    for c in SHOTS: c['n'] = int(round(c['dur'] * FPS)) + 1
