"""M22R, the first full reel with the realistic figures (Dec 23 2026): every performance, one figure per cut, the way a film cuts between faces.
m22r.py <karna|surya|brahmana> <out_root> [cut,cut | all] [test]     several workers may share <out_root>; `test` = one small picture per cut
Times are seconds inside the shot; the length of each shot comes from src/timeline_short.json. The film is put together by engine/b3d/reel3.py from CUTS."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); REEL = os.path.join(HERE, '../../reels/M22R')
FPS = 15; TL = json.load(open(REEL + '/src/timeline_short.json')); SH = {q['id']: q for q in TL['shots']}; END = None
# id: shot, who, from, to, light, camera, background (part of our palace), feelings, and the acting tracks
C = lambda *a, **k: dict(zip(('id', 'shot', 'who', 't0', 't1', 'light', 'cam', 'mood'), a), **k)
CUTS = [
    C('01a', 1, 'karna', 0, 3.85, 'day', 'hook', [(0, 'calm'), (1.5, 'pride', .7)], head=[(0, (5, 1, -4)), (.5, (5, 1, -4)), (1.5, (1, 2, -16)), (3.8, (2, 1, -15))], yaw=[(0, 16), (1.6, 8)], glances=((0, (-.9, -.1)), (.75, (0, 0))), blinks=(.70, 2.9), bg=[250, 560], set='ghat', spin=-14),
    C('01b', 1, 'karna', 3.85, END, 'day', 'hookface', [(0, 'calm'), (1.6, 'smile', .55)], head=[(0, (3, 1, -13)), (1.8, (1, 4, -16)), (3.8, (3, 2, -14))], blinks=(1.3, 3.2), bg=[620, 930], set='ghat', spin=12),
    C('02a', 2, 'brahmana', 0, 2.55, 'day', 'half', [(0, 'calm'), (.6, 'smile', .3)], arms={'R': [(0, 'low'), (.9, 'beg')], 'L': [(0, 'low'), (1.1, 'beg')]}, head=[(0, (6, 0, -10)), (1.4, (9, 3, -14))], lean=[(0, 3), (1.2, 7)], blinks=(1.6,), bg=[560, 1010], set='ghat', spin=172, at=(0, -2.2)),
    C('02b', 2, 'brahmana', 2.55, END, 'day', 'face', [(0, 'smile', .3), (1.2, 'doubt', .45)], head=[(0, (7, 2, -14)), (1.4, (3, -3, -18)), (2.6, (4, -2, -17))], glances=((0, (0, 0)), (1.0, (.55, .02)), (1.7, (0, 0))), blinks=(.95,), bg=[620, 930], set='ghat', spin=186, at=(0, -2.2)),
    C('03a', 3, 'karna', 0, 2.5, 'night', 'face', [(0, 'calm')], face={'eyeBlink': 1.0, 'mouthSmile': .06, 'browInnerUp': .06}, head=[(0, (11, 9, -8)), (2.5, (13, 10, -7))], blinks=(), nolife=1, bg=[150, 460], set='chamber', spin=0),
    C('03b', 3, 'surya', 2.5, 5.0, 'glow', 'half', [(0, 'calm'), (.8, 'smile', .35)], arms={'R': [(0, 'low'), (1.0, 'open2')], 'L': [(0, 'low'), (1.1, 'open2')]}, head=[(0, (2, 0, -12)), (1.2, (5, 1, -15))], blinks=(1.5,), bg=[330, 780], set='dream', spin=0),
    C('03c', 3, 'surya', 5.0, 7.45, 'glow', 'chest', [(0, 'calm'), (.5, 'sad', .35)], arms={'R': [(0, 'low'), (.8, 'explain'), (2.4, 'explain')]}, head=[(0, (4, 1, -13)), (1.1, (1, -2, -17)), (2.2, (5, 0, -14))], lean=[(0, 0), (.8, 3)], blinks=(1.75,), bg=[330, 640], set='dream', spin=6),
    C('03d', 3, 'surya', 7.45, END, 'glow', 'chest', [(0, 'sad', .35), (.4, 'fear', .32)], arms={'R': [(0, 'explain'), (.7, 'warn')]}, head=[(0, (4, 0, -14)), (.7, (1, 0, -16)), (1.0, (1, 0, -11)), (1.35, (1, 0, -20)), (1.7, (1, 0, -12)), (2.0, (2, 0, -16))], blinks=(.35,), push=1.10, bg=[380, 660], set='dream', spin=-5),
    C('04a', 4, 'karna', 0, END, 'night', 'chest', [(0, 'sad', .22), (1.9, 'doubt', .5), (3.2, 'calm')], arms={'R': [(0, 'low'), (.9, 'think')]}, head=[(0, (9, 3, -6)), (1.0, (8, 3, -6)), (2.4, (3, 4, -16))], glances=((0, (-.8, -.3)), (2.0, (0, 0))), blinks=(.6, 1.95, 3.7), bg=[640, 950], set='chamber', spin=38),
    C('05a', 5, 'karna', 0, END, 'night', 'face', [(0, 'calm'), (.3, 'smile', .35)], head=[(0, (3, 1, -14)), (.35, (4, 1, -8)), (.7, (4, 1, -20)), (1.05, (4, 1, -10)), (1.4, (3, 2, -15))], blinks=(.45,), bg=[150, 460], set='chamber', spin=-32),
    C('06a', 6, 'karna', 0, END, 'night', 'chest', [(0, 'calm'), (.5, 'pride', .55), (2.0, 'devotion', .28)], lips=1, arms={'R': [(0, 'low'), (.2, 'low'), (1.0, 'heart')]}, head=[(0, (3, 1, -14)), (.9, (-1, 2, -16)), (1.9, (6, 2, -13)), (2.6, (3, 1, -15))], blinks=(.35, 2.0), bg=[640, 950], set='chamber', spin=38),
    C('07a', 7, 'surya', 0, 2.35, 'glow', 'chest', [(0, 'sad', .5), (1.1, 'calm')], arms={'R': [(0, 'low'), (1.0, 'explain')]}, head=[(0, (8, 3, -10)), (1.0, (3, 0, -16)), (2.2, (4, 1, -15))], blinks=(.8,), bg=[330, 640], set='dream', spin=6),
    C('07b', 7, 'surya', 2.35, END, 'glow', 'hookface', [(0, 'calm'), (.4, 'smile', .55)], head=[(0, (3, 1, -15)), (.5, (1, 1, -16)), (1.0, (8, 1, -14)), (1.5, (2, 2, -16)), (2.4, (3, 2, -15))], blinks=(1.05,), bg=[380, 690], set='dream', spin=-3),
    C('08a', 8, 'brahmana', 0, 2.25, 'day', 'chest', [(0, 'calm'), (.3, 'smile', .28)], arms={'R': [(0, 'beg'), (.9, 'explain')], 'L': [(0, 'low')]}, head=[(0, (7, 1, -13)), (1.0, (3, 0, -16)), (2.2, (6, 2, -14))], lean=[(0, 5)], blinks=(1.2,), bg=[560, 870], set='ghat', spin=172, at=(0, -2.2)),
    C('08b', 8, 'karna', 2.25, END, 'day', 'half', [(0, 'calm'), (.5, 'smile', .35)], arms={'R': [(0, 'rest')]}, head=[(0, (4, 1, -13)), (.9, (8, 2, -14)), (1.6, (3, 2, -15))], blinks=(.8,), bg=[250, 700], set='ghat', spin=-10),
    C('09a', 9, 'karna', 0, END, 'day', 'chest', [(0, 'smile', .4), (.30, 'laugh', .95), (1.55, 'smile', .7)], head=[(0, (4, 1, -13)), (.6, (0, 2, -15)), (1.6, (2, 2, -15))], blinks=(.12,), shake=[(0, 0), (.28, 0), (.5, 1), (1.35, .9), (1.9, 0)], bg=[250, 560], set='ghat', spin=-14),
    C('10a', 10, 'karna', 0, END, 'day', 'face', [(0, 'smile', .7), (.8, 'smile', .38), (2.6, 'pride', .6)], lips=1, head=[(0, (1, 2, -14)), (1.0, (3, 0, -16)), (2.0, (0, 2, -15)), (3.0, (4, 3, -16))], blinks=(1.15, 2.95), bg=[620, 930], set='ghat', spin=12),
    C('11a', 11, 'karna', 0, 3.3, 'day', 'chest', [(0, 'calm'), (.3, 'pride', .75)], arms={'R': [(0, 'low'), (.9, 'explain'), (2.8, 'open2')]}, head=[(0, (3, 1, -15)), (1.0, (-2, 0, -17)), (2.4, (3, 1, -14))], blinks=(.5, 2.5), bg=[640, 950], set='ghat', spin=-14),
    C('11b', 11, 'brahmana', 3.3, 4.75, 'day', 'face', [(0, 'calm'), (.10, 'surprise', .62), (1.15, 'devotion', .3)], head=[(0, (5, 0, -14)), (.45, (-2, 0, -15)), (1.4, (4, 1, -14))], blinks=(.08,), bg=[560, 870], set='ghat', spin=186, at=(0, -2.2)),
    C('11c', 11, 'karna', 4.75, END, 'gift', 'half', [(0, 'calm'), (.5, 'devotion', .45), (1.4, 'smile', .4)], arms={'R': [(0, 'heart'), (.35, 'heart'), (1.3, 'offer')]}, head=[(0, (9, 2, -10)), (.7, (9, 2, -10)), (1.6, (4, 2, -15))], lean=[(0, 0), (1.3, 3)], blinks=(1.25,), bg=[250, 700], set='ghat', spin=-10),
    C('12a', 12, 'karna', 0, 4.0, 'day', 'chest', [(0, 'calm'), (.6, 'doubt', .5), (2.6, 'smile', .45)], head=[(0, (3, 2, -14)), (1.2, (3, 6, -17)), (3.0, (2, 2, -14))], blinks=(.9, 2.7), bg=[250, 560], set='ghat', spin=12),
    C('12b', 12, 'karna', 4.0, END, 'day', 'chest', [(0, 'smile', .45), (.6, 'pride', .5), (1.6, 'calm')], head=[(0, (2, 2, -14)), (1.0, (6, 1, -13)), (1.6, (2, 1, -12)), (2.4, (5, 1, -4))], yaw=[(0, 8), (2.4, 16)], blinks=(1.0,), bg=[250, 560], set='ghat', spin=-14)]
for c in CUTS: c['t1'] = SH[c['shot']]['dur'] if c['t1'] is END else c['t1']; c['n'] = int(round((c['t1'] - c['t0']) * FPS)) + 2   # two spare frames: the last cut never runs dry
LIGHT = dict(day=dict(k=.62, key=1.5, rim=.75, cards=.25), gift=dict(k=.66, key=1.6, rim=.95, cards=.30), night=dict(k=.24, key=.62, rim=1.05, cards=.14, fill=2.6), glow=dict(k=.44, key=1.55, rim=1.9, cards=.30, fill=1.2))
CAM = dict(chest=((-.42, -2.58), .000, 81), face=((-.40, -2.45), .026, 108), half=((-.62, -3.05), -.165, 66), hook=((-.42, -2.75), .075, 81), hookface=((-.40, -2.70), .075, 100))   # position, aim above/below the resting point, lens
EYES = dict(karna=1.790, surya=1.809, brahmana=1.62)   # height of the eyes above the floor (each figure tells it when it is ready)
def camera_of(c, ez): p, dz, f = CAM[c['cam']]; z = ez - .072 + dz; return ((p[0], p[1], z + .03), (.02, 0, z), f)
if __name__ == '__main__':
    who, root = sys.argv[1:3]; ask = sys.argv[3] if len(sys.argv) > 3 else 'all'; test = 'test' in sys.argv; sys.argv = sys.argv[:1]; import importlib, time; T0_ = time.time()
    keep_ = (who, root, ask, test); from real import *; who, root, ask, test = keep_; cast_ = importlib.import_module(who + '_real'); import speak as SP, moods as MD, bake3; from look3 import place, light; from acting import track
    clear(); s = getattr(cast_, who + '_real')(); MD.prepare(s); SP.ready(s, who); MD.creases(s); MD.MOODS['calm']['face'].update(eyeBlink=.10, eyeSquint=.12); MD.MOODS['smile']['face'].update(eyeBlink=.17); ez = s.j('l-eye').z; print('eyes at %.3f, ready %.0f s' % (ez, time.time() - T0_), flush=True)
    WAV = {i: os.path.join(REEL, q['audio']) for i, q in SH.items()}
    for c in CUTS:
        if c['who'] != who or (ask != 'all' and c['id'] not in ask.split(',')): continue
        d = os.path.join(root, c['id']); n = c['n']; os.makedirs(d, exist_ok=True)
        if all(os.path.exists('%s/%04d.png' % (d, i)) for i in range(n)) and not test: continue
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type == 'LIGHT']; place(**LIGHT[c['light']]); cam = camera_of(c, ez); lips = env = None
        if c.get('lips'): q = SH[c['shot']]; off = q['vStart'] - q['start']; ch = SP.letters(WAV[c['shot']], q['hi']); ev = SP.loud(WAV[c['shot']]); L0 = SP.Lips(ch, ev); lips = (lambda L0, off, t0: lambda t: L0(t + t0 - off))(L0, off, c['t0']); env = np.concatenate([np.zeros(int(round((off) * 100))), ev]) if off > 0 else ev
        life = SP.Life(env, blinks=c.get('blinks', (1.2,)), glances=c.get('glances', ((0, (0, 0)), (1.1, (.05, .02)), (2.3, (-.02, 0)))), seed=int(c['id'][:2]) * .7, nod=2.0)
        def act(s, t, c=c, cam=cam, lips=lips, life=life):
            f = c.get('face'); K = c['mood']; h = track(c.get('head', [(0, (3, 1.5, -15))]), t); kw = dict(yaw=c.get('yaw', [(0, 8)]), lean=c.get('lean', [(0, 0)]), shake=c.get('shake', [(0, 0)]))
            if c.get('arms'): kw['arms'] = c['arms']
            if f:   # asleep: the lids are held by hand
                keep = MD.MOODS['calm']; MD.MOODS['calm'] = dict(face={**keep['face'], **f}); MD.act(s, t, cam[0], K, life, lips, head=h, **kw); MD.MOODS['calm'] = keep
            else: MD.act(s, t, cam[0], K, life, lips, head=h, **kw)
        if test: i = int(n * .62); SP.queue3(s, lambda s, t, a=act, i=i: a(s, i / FPS), 1, FPS, cam, d + '_test', 360, 640, 6)
        else: SP.queue3(s, act, n, FPS, cam, d)
        print(c['id'], 'done %.0f s' % (time.time() - T0_), flush=True)
