"""M26: Mata Gandhari's gaze did not make Duryodhana iron (Dec 27 2026). 75.4 s, 18 shots, one slow camera move each (SHOTPLAN.md in the reel's folder). Places: chamber (the palace by lamplight, before and during the war), kuru_dusk / kuru_dawn (the plain after the war).
Mata Gandhari (gandhari_real.py, sari3.py) keeps the cloth over her eyes in every shot, the popular scene too: there golden light, not a face without the cloth, tells it. Nothing dead or wounded is shown: the empty plain says it.
Stri 11.15.6-7: from under the cloth her gaze fell on the tips of Yudhishthira's fingers, and his beautiful nails were spoiled; Arjuna went behind Shri Krishna. nails=(t0, t1): they turn dark; iron=((t, k),...): Duryodhana's body turns to metal."""
import os, sys, json, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); REEL = os.path.join(HERE, '../../reels/M26'); A_ = REEL + '/audio/proc/'; FPS = int(os.environ.get('RATE') or (60 if os.environ.get('FPS60') else 30))
CALM = True; ART = HERE
PEOPLE = {'yudhishthira': 'yudhishthira', 'duryodhana': 'duryodhana'}   # Mata Gandhari, Shri Krishna and Arjuna have their own builders
T_ = json.load(open(REEL + '/src/timeline.json')); TOTAL = T_['total']; LINES = [(c['voice'], os.path.basename(c['audio']), 0, c['speech'], c['aStart'], c['hi'], c['en']) for c in T_['shots']]
L_ = {c['id']: c['start'] for c in T_['shots']}
from m25 import LIGHT as _L; LIGHT = dict(_L, morning=_L['dawn'], lamp=dict(k=.42, key=1.10, rim=1.9, cards=.30, fill=1.2, back='#ffc890', front='#ffe2c0'), lclose=dict(k=.48, key=1.20, rim=1.7, cards=.34, fill=1.2, back='#ffc890', front='#ffe6cc'))
from m22f import voice as _v; import m22f as F
def voice(SP, q): F.LINES, F.A_ = LINES, A_; return _v(SP, q)
GC, DC = (0, .50), (0, -.50)   # in the chamber: she looks toward -y, her son toward her
GF, YF = (0, 0), (0, -1.02)    # on the plain: the same
KF, AF = (1.05, -.70), (1.60, -.88)   # Shri Krishna; Arjuna comes to a stop behind him
def motions():
    from mocap3 import Motion; wait = lambda a, amp=.5: [dict(clip='137_41', a=a, at=-1.5, rate=.8, hold=True, amp=amp)]; talk = lambda a, rate=.5: [dict(clip='18_08', a=a, at=-1.5, rate=rate, hold=True, amp=.8)]; m = lambda p, h, takes, **q: Motion(takes, anchor=(1.5, *p, h), T=(-2, 11), **q); W = dict(leg=.80)
    return dict(g1=m(GF, 0, wait(4.0, .35)), gc=m(GC, 0, wait(2.4, .35)), gt=m(GC, 0, wait(4.0, .35)), gs=m(GC, 0, talk(2.9, .4)), gf=m(GF, 0, wait(2.4, .35)), d2=m(DC, 180, wait(4.0)), d5=m(DC, 180, wait(2.4)), y1=m((0, 0), 0, wait(4.0)), y8=m(YF, 180, wait(2.4)), y9=m(YF, 180, wait(4.0)), k11=m(KF, -90, wait(4.0)),
        y7=Motion([dict(clip='16_33', a=.1, at=-1.2, rate=.66, stride=.84), dict(clip='137_41', a=2.0, at=2.1, rate=.8, hold=True, amp=.5)], anchor=(2.3, *YF, 180), T=(-2, 8), over=-.02, track=.07),
        a11=Motion([dict(clip='16_33', a=.1, at=-1.1, rate=.72, stride=.84), dict(clip='137_41', a=2.0, at=2.1, rate=.8, hold=True, amp=.5)], anchor=(2.3, *AF, 180), T=(-2, 8), over=-.02, track=.07))
def shots():
    F.shots() if not getattr(F, 'SHOTS', None) else None; import acting
    acting.G.update(away=((.50, -.36, -.79), (-.02, -.86, .42), (-.05, -.76, .46), (-.70, -.55, .05), 26), calm=((.30, -.06, -1), (.02, -.42, -1), (0, -.35, -1), (-1, .1, 0), 20), folded=((.24, -.08, -1), (-.66, -.70, -.22), (-1, -.30, -.16), (0, 1, -.25), 15), bless=((.42, -.30, -.85), (.10, -.80, .60), (.05, -.60, .80), (0, -1, .2), 8), temple=((.80, -.42, .42), (-.80, .30, .52), (-.80, .50, .30), (-.35, -.85, -.1), 40), heart=((.44, -.30, -.85), (-.90, -.52, .30), (-1, -.16, .10), (0, 1, .1), 12), offer=((.30, -.45, -.85), (-.10, -1, .05), (-.05, -1, .05), (0, .1, 1), 12), crownbless=((.18, -.88, .24), (-.12, -.86, .42), (-.05, -1, -.06), (0, -.1, -1), 8))
    M = motions(); wind = ((0, (-.08, .06)), (2.5, (.05, .10)), (6, (-.06, .06))); low = [(0, 'calm')]; fold = {'R': [(0, 'folded')], 'L': low}
    W = lambda who, **k: dict(who=who, wind=wind, gust=.22, wide=.03, curl=20, **k); cam = lambda loc, at, lens, focus=None, **k: dict(loc=loc, at=at, lens=lens, flow=1, **({'focus': focus} if focus else {}), **k)
    g = (0, -.08, 1.56); gc = (0, .42, 1.56); yh = (0, -.94, 1.70); ahead = [(0, (0, -6, 1.5))]; Y = lambda **k: W('yudhishthira', arms={}, namaste=(-1, -.5), life=.05, **k)
    S = [
    # 1 the claim: her, and the cloth over her eyes
    dict(id='01', at=0.0, set='kuru_dusk', light='dclose', near=0, stop=2.6, cam=cam([(0, (-.62, -2.05, 1.48)), (4.55, (-.42, -1.56, 1.54))], [(0, (0, 0, 1.50)), (4.55, (0, 0, 1.57))], [(0, 40), (4.55, 41)], g),
        who=[W('gandhari', route=M['g1'], floor=0, mood=[(0, 'resolve', .4)], look=ahead, arms=fold, blinks=(), seed=3)]),
    # 1b her gaze struck someone else: the hands
    dict(id='01b', at=4.55, set='kuru_dusk', light='dclose', near=0, stop=2.0, extra='gaze', cam=cam([(0, (-.56, -1.62, 1.54)), (3.75, (-.46, -1.36, 1.54))], [(0, (.01, -.20, 1.54)), (3.75, (.01, -.24, 1.53))], [(0, 34), (3.75, 36)], (0, -.24, 1.45)),
        who=[Y(route=M['y1'], floor=0, mood=[(0, 'sad', .5), (2.0, 'surprise', .35)], follow=1.0, look=[(0, (0, -.75, 1.35))], blinks=(1.2,), seed=5)]),
    # 2 what everybody believes: her son before her, light pours over him
    dict(id='02', at=L_[2], set='chamber', light='lamp', stop=4.0, ev=.10, extra='iron', cam=cam([(0, (-3.75, -.20, 1.42)), (3.3, (-3.45, -.14, 1.46))], [(0, (0, -.02, 1.21)), (3.3, (0, -.04, 1.21))], [(0, 30), (3.3, 31)], (0, -.3, 1.5)),
        who=[W('gandhari', route=M['gc'], mood=[(0, 'calm')], look=[(0, (0, -.50, 1.70))], arms={'R': [(0, 'calm'), (.4, 'calm'), (2.0, 'bless')], 'L': low}, life=.12, blinks=(), seed=7), W('duryodhana', lit=180, route=M['d2'], iron=((1.5, 0), (3.3, .55)), mood=[(0, 'pride', .6)], look=[(0, (0, .50, 1.56))], arms={'R': low, 'L': low}, blinks=(1.3,), seed=8)]),
    # 2b hard as a thunderbolt
    dict(id='02b', at=L_[2] + 3.30, set='chamber', light='lclose', near=0, stop=2.6, ev=.10, extra='iron2', cam=cam([(0, (-.72, 1.24, 1.44)), (3.4, (-.50, 1.02, 1.52))], [(0, (0, -.50, 1.61)), (3.4, (0, -.50, 1.68))], [(0, 36), (3.4, 36)], (0, -.55, 1.7)),
        who=[W('duryodhana', lit=180, floor=0, route=M['d2'], iron=((.1, .45), (1.6, .95)), mood=[(0, 'pride', .7), (2.0, 'pride', .95)], look=[(0, (-.3, 2.5, 1.75))], arms={'R': low, 'L': low}, lean=((0, 0), (2.4, -3)), blinks=(.7,), seed=9)]),
    # 3 the old text does not know it
    dict(id='03', at=L_[3], set='chamber', light='lclose', near=0, stop=2.2, ev=.10, cam=cam([(0, (-1.62, -.62, 1.52)), (4.0, (-1.50, -.38, 1.54))], [(0, (0, .45, 1.50)), (4.0, (0, .45, 1.51))], [(0, 44), (4.0, 45)], gc),
        who=[W('gandhari', route=M['gt'], floor=0, mood=[(0, 'calm')], look=[(0, (0, -6, 1.45))], arms=fold, blinks=(), seed=11)]),
    # 4 she ties the cloth over her own eyes
    dict(id='04', at=L_[4], set='chamber', light='lclose', near=0, stop=2.4, ev=.10, cam=cam([(0, (.52, -.86, 1.56)), (6.5, (.20, -.98, 1.57))], [(0, (0, .46, 1.57)), (6.5, (0, .46, 1.56))], [(0, 34), (6.5, 38)], gc),
        who=[W('gandhari', route=M['gc'], floor=0, mood=[(0, 'calm'), (2.4, 'resolve', .4), (5.0, 'calm')], look=[(0, (0, -6, 1.45))], arms={'R': [(0, 'temple'), (3.9, 'temple'), (4.95, 'away'), (6.2, 'folded')], 'L': [(0, 'temple'), (4.0, 'temple'), (5.05, 'away'), (6.3, 'calm')]}, head=[(0, (6, 0, 0)), (4.0, (6, 0, 0)), (5.8, (-1, 0, 0))], life=.12, blinks=(), seed=13)]),
    # 5 her son asks for her blessing, again and again
    dict(id='05', at=L_[5], set='chamber', light='lamp', stop=3.6, ev=.10, cam=cam([(0, (-3.55, -.85, 1.50)), (6.5, (-3.35, -.35, 1.50))], [(0, (0, -.02, 1.23)), (6.5, (0, -.03, 1.22))], [(0, 30), (6.5, 30)], (0, 0, 1.55)),
        who=[W('gandhari', route=M['gt'], mood=[(0, 'sad', .4), (4.0, 'resolve', .4)], look=[(0, (0, -.50, 1.62))], arms=fold, blinks=(), seed=15), W('duryodhana', lit=180, route=M['d5'], mood=[(0, 'ask', .7), (3.4, 'ask', .9)], look=[(0, (0, .50, 1.52))], arms={}, namaste=(-1, -.5), life=.05, lean=((0, 0), (1.8, 10), (4.4, 10), (6.0, 4)), blinks=(1.4, 4.0), seed=16)]),
    # 6 "where there is dharma, there is victory"
    dict(id='06', at=L_[6], set='chamber', light='lclose', near=0, stop=2.0, ev=.10, cam=cam([(0, (-.52, -1.02, 1.52)), (3.2, (-.40, -.82, 1.53))], [(0, (0, .45, 1.60)), (3.2, (0, .45, 1.62))], [(0, 45), (3.2, 47)], gc),
        who=[W('gandhari', route=M['gs'], floor=0, lips=(5, L_[6]), mood=[(0, 'resolve', .6), (1.5, 'resolve', .8)], look=[(0, (0, -.50, 1.62))], arms={'R': low, 'L': low}, head=[(0, (0, 0, 0)), (1.3, (0, 0, 0)), (1.9, (4, 0, 0)), (2.7, (0, 0, 0))], blinks=(), seed=17)]),
    # 7 the empty plain
    dict(id='07', at=L_[7], set='kuru_dusk', stop=5.0, cam=cam([(0, (-2.30, -4.60, 1.60)), (4.1, (-2.00, -3.95, 1.60))], [(0, (.05, 0, 1.55)), (4.1, (.05, 0, 1.52))], [(0, 30), (4.1, 31)], (0, 0, 1.4)),
        who=[W('gandhari', route=M['gf'], mood=[(0, 'sad', .7)], look=[(0, (0, -4, .8))], arms=fold, head=[(0, (6, 0, 0))], blinks=(), seed=19)]),
    # 7b Yudhishthira comes, trembling
    dict(id='07b', at=L_[7] + 4.10, set='kuru_dusk', stop=4.0, cam=cam([(0, (-3.80, -.20, 1.50)), (3.45, (-3.55, -.45, 1.50))], [(0, (0, -.72, 1.26)), (3.45, (0, -.60, 1.28))], [(0, 29), (3.45, 30)], (0, -.9, 1.5)),
        who=[W('gandhari', route=M['gf'], lit=0, mood=[(0, 'sad', .5)], look=[(0, (0, -4, 1.3))], arms=fold, blinks=(), seed=21), Y(route=M['y7'], lit=180, mood=[(0, 'fear', .6), (2.0, 'sad', .8)], look=[(0, (0, 0, 1.2))], blinks=(1.0, 2.6), seed=22)]),
    # 8 "I am the one. Curse me"
    dict(id='08', at=L_[8], set='kuru_dusk', light='dclose', near=0, stop=2.0, ev=-1.0, hide=[('flag', 4.54, -13.89), ('pole', 3.8, -14.0)], cam=cam([(0, (-.56, .52, 1.58)), (4.95, (-.42, .30, 1.61))], [(0, (0, -1.00, 1.62)), (4.95, (0, -1.00, 1.64))], [(0, 41), (4.95, 44)], yh),
        who=[Y(route=M['y8'], lit=180, floor=0, lips=(7, L_[8]), mood=[(0, 'respect', .7), (1.6, 'sad', .9), (3.4, 'weep', .8)], look=[(0, (0, 0, 1.50)), (3.0, (0, 0, 1.50)), (4.4, (0, 0, 1.1))], head=[(0, (0, 0, 0)), (2.2, (0, 0, 0)), (2.9, (4, 0, 0)), (4.6, (7, 0, 0))], blinks=(.8, 2.9), seed=23)]),
    # 9 she is silent
    dict(id='09', at=L_[9], set='kuru_dusk', light='dclose', near=0, stop=2.0, cam=cam([(0, (-.50, -1.38, 1.50)), (2.05, (-.42, -1.24, 1.52))], [(0, (0, 0, 1.59)), (2.05, (0, 0, 1.60))], [(0, 43), (2.05, 43)], g),
        who=[W('gandhari', route=M['g1'], floor=0, mood=[(0, 'anger', .45), (1.6, 'anger', .6)], look=[(0, (0, -1.12, 1.5)), (.8, (0, -1.12, 1.5)), (2.05, (0, -1.0, 1.1))], arms=fold, head=[(0, (0, 0, 0)), (.9, (0, 0, 0)), (2.05, (6, 0, 0))], blinks=(), seed=25)]),
    # 9b he bows toward her feet
    dict(id='09b', at=L_[9] + 2.05, set='kuru_dusk', stop=3.6, extra='gaze2', cam=cam([(0, (-3.55, -.95, 1.44)), (3.4, (-3.30, -.75, 1.36))], [(0, (0, -.53, 1.22)), (3.4, (0, -.54, 1.17))], [(0, 29), (3.4, 29)], (0, -.5, 1.4)),
        who=[W('gandhari', route=M['g1'], mood=[(0, 'anger', .5)], look=[(0, (0, -.9, .9))], arms=fold, head=[(0, (9, 0, 0))], blinks=(), seed=27), Y(route=M['y9'], lit=180, mood=[(0, 'sad', .9)], look=[(0, (0, 0, .6))], lean=((0, 2), (.3, 2), (2.9, 40), (3.5, 41)), head=[(0, (5, 0, 0)), (2.6, (12, 0, 0))], blinks=(.9,), seed=28)]),
    # 9c the gaze falls on the tips of his fingers
    dict(id='09c', at=L_[9] + 5.55, set='kuru_dusk', light='dclose', near=0, stop=2.0, extra='gaze', cam=cam([(0, (-.62, -1.12, 1.58)), (3.2, (-.52, -.98, 1.57))], [(0, (.02, -.24, 1.57)), (3.2, (.02, -.26, 1.575))], [(0, 31), (3.2, 33.5)], (.02, -.30, 1.51)),
        who=[Y(route=M['y1'], floor=0, mood=[(0, 'sad', .6)], look=[(0, (0, -.6, 1.2))], head=[(0, (9, 0, 0))], blinks=(1.6,), seed=29)]),
    # 10 his beautiful nails are spoiled
    dict(id='10', at=L_[10], set='kuru_dusk', light='dclose', near=0, stop=2.0, extra='gaze', cam=cam([(0, (-.50, -.74, 1.60)), (3.9, (-.42, -.68, 1.58))], [(0, (.02, -.29, 1.51)), (3.9, (.02, -.29, 1.515))], [(0, 42), (3.9, 46)], (.01, -.30, 1.52)),
        who=[Y(route=M['y1'], floor=0, nails=(.35, 2.0), mood=[(0, 'surprise', .7)], look=[(0, (0, -.5, 1.35))], head=[(0, (9, 0, 0))], blinks=(1.2,), seed=31)]),
    # 11 Arjuna goes behind Shri Krishna
    dict(id='11', at=L_[11], set='kuru_dusk', stop=3.4, cam=cam([(0, (-1.75, -1.42, 1.50)), (3.83, (-1.60, -1.12, 1.52))], [(0, (1.15, -.82, 1.42)), (3.83, (1.15, -.66, 1.44))], [(0, 31), (3.83, 32)], (1.05, -.7, 1.6)),
        who=[W('krishna', route=M['k11'], lit=90, mood=[(0, 'calm'), (2.0, 'smile', .35)], look=[(0, (0, 0, 1.5)), (1.6, (0, 0, 1.5)), (2.8, (-.6, -1.2, 1.55))], arms={'R': low, 'L': low}, blinks=(1.0, 2.9), seed=33), W('arjuna', route=M['a11'], lit=90, mood=[(0, 'fear', .6)], look=[(0, (0, -.2, 1.5))], follow=1.0, arms={}, blinks=(1.5,), seed=34)]),
    # 12 her anger goes; she comforts him like a mother
    dict(id='12', at=L_[12], set='kuru_morning', stop=3.4, hide=[('flag', 13.73, 4.2), ('pole', 13.0, 4.0)], cam=cam([(0, (-3.45, -1.10, 1.50)), (6.13, (-3.20, -.70, 1.50))], [(0, (0, -.54, 1.26)), (6.13, (0, -.53, 1.25))], [(0, 29), (6.13, 28)], (0, -.4, 1.5)),
        who=[W('gandhari', route=M['gf'], mood=[(0, 'sad', .4), (2.0, 'calm'), (3.6, 'smile', .5)], look=[(0, (0, -1.12, 1.55))], arms={'R': [(0, 'folded'), (1.0, 'folded'), (3.0, 'crownbless')], 'L': low}, blinks=(), seed=35), Y(route=M['y9'], lit=180, mood=[(0, 'weep', .7), (3.6, 'devotion', .7)], look=[(0, (0, 0, .9)), (3.4, (0, 0, .9)), (5.0, (0, 0, 1.45))], lean=((0, 28), (6.2, 25)), blinks=(1.4, 4.4), seed=36)]),
    # 13 the question goes to us
    dict(id='13', at=L_[13], set='kuru_morning', light='close', near=0, stop=2.2, cam=cam([(0, (-.48, -1.62, 1.50)), (5.9, (-.34, -1.28, 1.52))], [(0, (0, 0, 1.54)), (5.9, (0, 0, 1.595))], [(0, 42), (5.9, 41)], g),
        who=[W('gandhari', route=M['g1'], floor=0, mood=[(0, 'calm'), (1.8, 'smile', .4)], look=[(0, (-.3, -3, 1.5))], arms=fold, blinks=(), seed=37)])]
    for a in S: a.setdefault('light', a['set'].split('_')[1] if '_' in a['set'] else 'lamp')
    for a, b in zip(S, S[1:] + [None]): a['dur'] = round((b['at'] if b else TOTAL) - a['at'], 3)
    return S
# ---- people
def before(cast_, who):
    if who == 'krishna': cast_.bansuri = lambda *a, **k: None
def after(s, who, A):
    if not s.b.modifiers.get('underdhoti'):
        g_ = s.b.vertex_groups.new(name='underdhoti'); g_.add([i for i, p in enumerate(s.co) if (.10 if who == 'gandhari' else .38) < p.z < s.top - .10 and s.isb[i] and abs(p.x) < .30 and s.kit['arm'](i) < .05], 1, 'REPLACE'); m_ = s.b.modifiers.new('underdhoti', 'MASK'); m_.vertex_group = 'underdhoti'; m_.invert_vertex_group = True; s.b.modifiers.move(len(s.b.modifiers) - 1, 0)
    if who == 'yudhishthira': _nailbed(s)
def _nailbed(s):   # the body has real nails (vertex group 'fingernails'): a soft pale shine in every shot, dark and dull once her gaze has fallen on them
    at = s.b.data.attributes.new('nailbed', 'FLOAT', 'POINT'); g = s.gi['fingernails']; n = 0
    for v in s.b.data.vertices: w = max([q.weight for q in v.groups if q.group == g] or [0]); at.data[v.index].value = w; n += w > .5
    print('nails:', n, 'points', flush=True)
def moment(s, who, c, q, t):
    import real; real.tophair(s, True); real.stick(s); from m24 import _together; [_together(s, S_, 1) for S_ in ('R', 'L')] if not q.get('namaste') else None
    if q.get('namaste') and getattr(s, 'hm', None): import look3; look3.armhair(s, s.hm)
    from acting import track
    if who == 'yudhishthira':
        N = q.get('nails'); u = 0 if not N else max(0, min(1, (t - N[0]) / (N[1] - N[0]))); u = u * u * (3 - 2 * u); real.shade(s, 'nailbed', True); nt = s.skinmat.node_tree; x = nt.nodes['Principled BSDF'].inputs['Base Color'].links[0].from_node; s.shades['nailbed'].default_value = .55 + .42 * u; x.inputs[7].default_value = (.62 * (1 - u) + .018 * u, .36 * (1 - u) + .010 * u, .27 * (1 - u) + .010 * u, 1)
    if who == 'duryodhana':
        k = track(q['iron'], t) if q.get('iron') else 0; p = s.skinmat.node_tree.nodes['Principled BSDF']; 
        if not getattr(s, 'ironmix', None): nt = s.skinmat.node_tree; l = p.inputs['Base Color'].links[0].from_socket; n = nt.nodes.new('ShaderNodeVectorMath'); n.operation = 'MULTIPLY'; nt.links.new(l, n.inputs[0]); nt.links.new(n.outputs[0], p.inputs['Base Color']); s.ironmix = n   # bright bronze: metal shows only its own colour, and brown skin as metal looked black
        s.ironmix.inputs[1].default_value = (1 + 2.2 * k, 1 + 3.2 * k, 1 + 4.2 * k); p.inputs['Metallic'].default_value = .88 * k; p.inputs['Subsurface Weight'].default_value = 1 - k
class _P(list):
    def __init__(p, X): super().__init__(X['all']); p.X = X
def props_of(S3, c, old):   # light only: what her gaze does (golden for the popular scene, a thin pale ray for the text's own)
    import sudarshana as U; bpy = S3.bpy; [bpy.data.objects.remove(o) for o in old] if old else None; n = set(bpy.data.objects); X = {}; e = c.get('extra')
    if e in ('iron', 'iron2'): X['h'] = U.halo('ironglow', '#ff9e36', 1.1, .0, 2.2, add=True); X['l'] = S3.light('POINT', (0, 0, 1), 0, .1, '#ffd080')
    if e in ('gaze', 'gaze2'): X['h'] = U.halo('gazeglow', '#ffd58a', 1.0, .0, 2.6, add=True)
    X['all'] = [o for o in bpy.data.objects if o not in n]; return _P(X)
def props_at(S3, c, p, t):
    import sudarshana as U; X = p.X; e = c.get('extra'); V = S3.Vector; sm = lambda a, b: (lambda x: x * x * (3 - 2 * x))(max(0, min(1, (t - a) / (b - a))))
    if e == 'iron': g = sm(.9, 2.6); U.face_camera(X['h'], V((.35, DC[1], 1.35)), 1.15 * g + .001); X['l'].location = (.45, DC[1], 1.6); X['l'].data.energy = 60 * g
    if e == 'iron2': g = .75 + .25 * sm(0, 1.6); U.face_camera(X['h'], V((.05, DC[1] - .45, 1.55)), 1.0 * g); X['l'].location = (.3, DC[1] - .6, 1.9); X['l'].data.energy = 60 * g
    if e == 'gaze': U.face_camera(X['h'], V((.12, -.24, 1.52)), .26 * sm(.2, 1.2) + .001)
    if e == 'gaze2': U.face_camera(X['h'], V((.14, -.74, 1.20)), .30 * sm(1.9, 3.1) + .001)
SOUND = dict(voice=[(A_ + (l[1].replace('s13.', 's13y.') if os.environ.get('PLATFORM') == 'youtube' else l[1]), l[4], 0) for l in LINES], music=(REEL + '/audio/score.mp3', 0, 0), bed=[], hush=[(L_[10] - .45, L_[10] - .05, .25)],
    fx=[('drum', 4.55, -10, 0, 1.6), ('shimmer', L_[2] + 1.0, -12, 0, 2.4), ('armour', L_[2] + 3.4, -12, 0, 1.4), ('night', L_[4], -19, 0, 6.4), ('bell', L_[6] - .2, -17, 0, 3.0), ('steps', L_[7] + 4.1, -14, 0, 2.6), ('shimmer', L_[9] + 4.6, -14, 0, 2.5), ('drum', L_[10] + .1, -9, 0, 1.6), ('steps', L_[11] + .1, -13, 0, 2.2), ('bell', L_[12] + 1.6, -17, 0, 3.0)])
import importlib.util
if importlib.util.find_spec('bpy'):
    SHOTS = shots()
    for c in SHOTS: c['n'] = int(round(c['dur'] * FPS)) + 1; c['every'] = 1 if FPS < 30 else (3 if c['set'] == 'chamber' and FPS == 60 else 2 * FPS // 30)
