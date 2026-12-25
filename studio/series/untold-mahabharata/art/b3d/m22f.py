"""M22F: the whole film of M22 with the film camera (owner, Dec 23 2026: "this is something crazy ... match the true colours and then render full length"). 38 shots, 68.2 s, everybody speaks his own words.
Worlds: ghat = as in m22t.py (river toward +y, temples toward -y, Karna at (0, 0), the brahmin at BE); dream = Surya Dev at (0, 0) a hand's breadth above the clouds, Karna before him; chamber = Karna's bed at BED.
`at` = seconds in the film, everything inside a shot counts from its own start. Frames are numbered at 30 a second; FPS60=1 numbers them at 60 (another root folder): first cine60.py links picture k of the 30 fps film as picture 2k, then only the ones in between are rendered."""
import os, sys, json; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); REEL = os.path.join(HERE, '../../reels/M22R'); A_ = REEL + '/audio/proc/'; FPS = 60 if os.environ.get('FPS60') else 30; TOTAL = 68.2
WARN, SHAKTI, BASK, KASK = 'कर्ण! इंद्र देव, ब्राह्मण के वेश में आएँगे। उन्हें कुंडल मत देना!', 'तो बदले में, उनकी अमोघ शक्ति माँग लेना। वो कभी नहीं चूकती।', 'मुझे बस, आपका कवच और कुंडल दे दीजिए।', 'बदले में, मुझे अपनी अमोघ शक्ति दीजिए।'
LINES = [   # who, file, from, to, film time, Hindi, English
    ('narrator', 's01.wav', 0, 7.51, .10, 'दानवीर कर्ण को, इंद्र देव ने धोखा नहीं दिया था! कर्ण को, एक रात पहले ही, सब पता था।', 'Indra Dev never tricked the great giver Karna. Karna knew everything, a night before.'),
    ('narrator', 's02.wav', 0, 4.91, 7.80, 'हम सुनते हैं: इंद्र देव ने, ब्राह्मण बनकर, कर्ण को ठग लिया।', "We've always heard it: Indra Dev came as a brahmin and tricked Karna."),
    ('narrator', 's03.wav', 0, 4.86, 12.85, 'पर महाभारत में, एक रात पहले, सूर्य देव कर्ण के सपने में आए।', 'But in the Mahabharata, the night before, Surya Dev came to Karna in a dream.'),
    ('surya', 'c_surya_warn.wav', 0, 5.84, 18.10, WARN, "Karna! Indra Dev will come, dressed as a brahmin. Don't give him the earrings!"),
    ('narrator', 's05_short.wav', 0, 1.15, 24.0, 'पर कर्ण नहीं माने।', 'But Karna refused.'),
    ('karna', 's06_short.wav', 0, 9, 25.55, 'ब्राह्मण माँगे, तो मैं प्राण भी दे दूँ!', 'If a brahmin asks, I would give even my life.'),
    ('surya', 'c_surya_shakti.wav', 0, 5.84, 28.70, SHAKTI, 'Then ask for his Amogh Shakti in return. It never misses.'),
    ('narrator', 's04.wav', 0, 4.16, 35.55, 'अनटोल्ड महाभारत, भाग बाईस। जुड़े रहिए!', 'Untold Mahabharata, episode 22. Stay with us!'),
    ('narrator', 's08.wav', 0, 1.44, 40.05, 'अगले दिन ब्राह्मण आए,', 'Next day, the brahmin came.'),
    ('brahmana', 'c_brahmana_ask.wav', 0, 4.08, 42.50, BASK, 'Just give me your armour and earrings.'),
    ('narrator', 's09_short.wav', 0, 1.75, 46.70, 'तब कर्ण हँसे, और बोले:', 'Then Karna laughed and said:'),
    ('karna', 's10_short.wav', 0, 3.46, 48.70, 'देवराज, मैं तो आपको पहले से ही जानता हूँ!', 'King of the gods, I already know who you are!'),
    ('karna', 'c_karna_ask.wav', 0, 3.44, 52.50, KASK, 'In return, give me your Amogh Shakti.'),
    ('narrator', 's11.wav', 0, 1.56, 56.20, 'कर्ण ठगे नहीं गए!', 'Karna was not fooled!'),
    ('narrator', 's11.wav', 3.72, 6.44, 58.06, 'और अपने हाथों से कवच काटकर दे दिया।', 'And with his own hands, he cut off his armour and gave it.'),
    ('narrator', 's12.wav', 0, 6.46, 61.50, 'कर्ण दानवीर थे, या ये सौदा था? बताइए। ऐसे सच के लिए, फ़ॉलो करें।', 'Was Karna a true giver, or was it a deal? Tell us. Follow for more such truths.')]
if os.environ.get('PLATFORM') == 'youtube': LINES[-1] = ('narrator', 's12y.wav', 0, 6.41, 61.50, LINES[-1][5].replace('फ़ॉलो', 'सब्सक्राइब'), LINES[-1][6].replace('Follow', 'Subscribe'))   # YouTube says SUBSCRIBE: own recording, own words; only the last two shots are joined again
RIMHAIR = {('01', 'karna'), ('04', 'karna'), ('07', 'karna'), ('19', 'karna'), ('09', 'surya'), ('05', 'brahmana')}   # shots whose hair takes the light from behind (cine3.hairlight): the 30 fps pictures were made so, the ones in between must match
LIGHT = dict(gold=dict(k=.50, key=1.05, rim=2.7, cards=.32, fill=1.05), close=dict(k=.55, key=1.25, rim=2.5, cards=.30, fill=1.05), night=dict(k=.24, key=1.0, rim=1.6, cards=.19, fill=3.2, back='#a9c0ff', front='#ffd9b0'), glow=dict(k=.50, key=1.30, rim=2.6, cards=.32, fill=1.2, back='#ffe6b8'), aura=dict(k=.54, key=1.5, rim=3.2, cards=.36, fill=1.2, back='#ffe0a4'))
KE, BE = (0, 0, 1.76), (-.16, -1.45, 1.60); UP = .20; SE, KD = (0, 0, 1.79 + UP), (0, -1.75, 1.76); BED = (-.55, 2.60, .855)
def voice(SP, q):   # q = (line number, shot start in the film) -> lips and loudness in shot time
    import numpy as np; i, at = q; w, a, b, t0, hi = [LINES[i][k] for k in (1, 2, 3, 4, 5)]; w = os.path.join(A_, w); off = at - t0; ev = SP.loud(w); L = SP.Lips(SP.letters(w, hi), ev, open=1.6, jaw=.36, soft=.022); k = int(round(off * 100)); return (L, ev[k:] if k >= 0 else np.concatenate([np.zeros(-k), ev])), off
def shots():
    from cine3 import Route; import acting; import numpy as np
    acting.G.update(draw=((.30, -.10, -1), (-.62, -.72, -.10), (-.5, -.8, .1), (.2, 1, .2), 62), lift=((.34, -.40, -.80), (-.22, -.95, .62), (-.10, -1, .30), (-1, .05, .05), 66), cut=((.46, -.40, -.84), (-.92, -.62, .14), (-1, -.12, .10), (0, .95, -.25), 66), tray=((.14, -.18, -1), (-.44, -.90, -.24), (-.30, -1, .02), (0, .05, 1), 14), chest=((.36, -.30, -.95), (-.92, -.45, .30), (-1, -.05, .05), (0, 1, .1), 14), folded=((.26, -.40, -.90), (-.62, -.66, .62), (-.30, -.30, 1), (-1, -.1, .1), 6))
    st = lambda x, y, h, **k: Route([(0, (x, y))], head=((0, h),), **k); sun = lambda h=0, **k: st(0, 0, h, ground=lambda x, y: UP, **k); wind = ((0, (-.15, -.30)), (1.2, (.10, -.55)), (3, (-.1, -.35))); gale = ((0, (-.5, .9)), (1.0, (-.3, 1.3)), (2.5, (-.5, 1.0))); calm = ((0, (0, .06)), (2, (.05, .10)))
    cam = lambda loc, at, lens, focus=None, flow=1, **k: dict(loc=loc, at=at, lens=lens, flow=flow, **({'focus': focus} if focus else {}), **k); K = lambda **k: dict(who='karna', **k); B = lambda **k: dict(who='brahmana', **k); D = lambda **k: dict(who='surya', **k); low = {'R': [(0, 'low')], 'L': [(0, 'low')]}
    S = [
    # ---- 1 the claim
    dict(id='01', at=0.0, set='ghat', stop=4.0, cam=cam([(0, (.62, -4.05, .42)), (2.0, (.34, -4.45, .60))], [(0, (0, -.55, 1.12)), (2.0, (0, -1.15, 1.20))], [(0, 30), (2.0, 33)], (0, -1.0, 1.2)),
        who=[K(route=Route([(-1.4, (0, 1.15)), (2.6, (0, -2.05))], head=((0, 0),), step=.70, T=(-1.6, 4)), mood=[(0, 'calm'), (.3, 'pride', .5)], look=[(0, (.3, -9, 1.7))], wind=gale, gust=.7, blinks=(.9,))]),
    dict(id='02', at=1.95, set='ghat', every=2, seth=800, light='close', stop=1.8, near=0, cam=cam([(0, (-.72, -1.62, 1.60)), (2.1, (-.34, -1.28, 1.70))], [(0, (-.02, 0, 1.64)), (2.1, (0, -.03, 1.72))], [(0, 58), (2.1, 74)], (0, -.08, 1.7)),
        who=[K(route=st(0, 0, 0), floor=0, mood=[(0, 'pride', .5), (.9, 'resolve', .6)], look=[(0, (1.8, -6, 1.6)), (.45, (1.8, -6, 1.6)), (.95, (-.40, -2.4, 1.72))], head=[(0, (2, 0, 0)), (.95, (-1, 2, 0)), (1.5, (4, 1, 0)), (2, (0, 1, 0))], wind=gale, gust=.5, blinks=(.62,))]),
    dict(id='03', at=3.95, set='ghat', stop=3.2, cam=cam([(0, (2.05, -1.05, .72)), (2.0, (1.35, -1.95, 1.02))], [(0, (0, .02, 1.22)), (2.0, (0, 0, 1.34))], [(0, 30), (2.0, 34)], (0, 0, 1.4)),
        who=[K(route=st(0, 0, 32), mood=[(0, 'calm'), (1.2, 'knowing', .5)], look=[(0, (9, -6, 2.2)), (.7, (9, -6, 2.2)), (1.6, (3, -5, 1.6))], arms={'R': [(0, 'low'), (1.1, 'low'), (1.8, 'chest')], 'L': [(0, 'low')]}, wind=gale, gust=.7, blinks=(1.15,))]),
    dict(id='04', at=5.90, set='ghat', every=2, seth=640, light='close', stop=1.4, near=0, cam=cam([(0, (-.46, -1.04, 1.77)), (1.9, (-.22, -1.08, 1.745))], [(0, (0, -.08, 1.755)), (1.9, (0, -.08, 1.75))], [(0, 84), (1.9, 92)], (0, -.09, 1.76)),
        who=[K(route=st(0, 0, 0), floor=0, mood=[(0, 'calm'), (.55, 'knowing', .8)], look=[(0, (1.5, -4, 1.5)), (.30, (1.5, -4, 1.5)), (.62, (-.30, -2.6, 1.76))], head=[(0, (4, 0, 0)), (.65, (0, 3, 0)), (1.8, (0, 4, 0))], wind=calm, blinks=(.40,))]),
    # ---- 2 what everybody believes
    dict(id='05', at=7.75, set='ghat', stop=4.0, cam=cam([(0, (.95, .55, .40)), (2.3, (.62, .75, .62))], [(0, (-.22, -3.6, 1.16)), (2.3, (-.18, -2.4, 1.10))], [(0, 40), (2.3, 36)], (-.2, -2.6, 1.2)),
        who=[B(route=Route([(-1.4, (-.24, -5.0)), (3.2, (-.18, -2.05))], head=((0, 180),), step=.54, T=(-1.6, 5)), lit=180, mood=[(0, 'calm')], look=[(0, (0, 6, 1.2))], arms={'R': [(0, 'low'), (.9, 'low'), (2.0, 'folded')], 'L': [(0, 'low'), (.9, 'low'), (2.0, 'folded')]}, blinks=(1.2,))]),
    dict(id='06', at=10.05, set='ghat', every=2, seth=800, light='close', stop=1.8, near=0, cam=cam([(0, (.55, .02, 1.42)), (2.8, (.10, -.16, 1.56))], [(0, (-.17, -1.45, 1.52)), (2.8, (-.16, -1.45, 1.57))], [(0, 58), (2.8, 74)], (-.16, -1.38, 1.58)),
        who=[B(route=st(BE[0], BE[1], 180), lit=180, floor=0, mood=[(0, 'smile', .35), (1.0, 'doubt', .75), (2.1, 'knowing', .7)], look=[(0, (0, .8, 1.3)), (.8, (0, .8, 1.3)), (1.25, (2.4, .6, 1.62)), (2.0, (.05, .8, 1.62))], neck=34, head=[(0, (7, 2, 0)), (1.2, (3, -3, 0)), (2.1, (4, 2, 0))], blinks=(.70, 1.75))]),
    # ---- 3 the night before
    dict(id='07', at=12.80, set='chamber', light='night', stop=4.0, ev=.10, extra='lying', every=3, seth=960, spl=10, cam=cam([(0, (.24, 1.98, 2.34)), (2.7, (.10, 2.22, 2.14))], [(0, (-.58, 2.86, .96)), (2.7, (-.57, 3.02, 1.00))], [(0, 21), (2.7, 25)], (-.55, 3.1, 1.05)),
        who=[K(route=st(0, 0, 0), tilt=((0, -82),), bed=((0, BED),), sleep=1, floor=0, mood=[(0, 'calm')], look=[(0, (-.55, 3.4, 9))], arms={'R': [(0, 'chest')], 'L': [(0, 'low')]}, head=[(0, (16, 0, 12))], wear='sleep', blinks=())]),
    dict(id='08', at=15.40, set='chamber', every=2, seth=800, light='night', stop=2.0, ev=.10, near=0, extra='lying', spl=10, cam=cam([(0, (-.02, 2.46, 1.98)), (2.6, (-.26, 2.74, 1.86))], [(0, (-.55, 3.30, 1.02)), (2.6, (-.54, 3.38, 1.06))], [(0, 42), (2.6, 52)], (-.54, 3.38, 1.12)),
        who=[K(route=st(0, 0, 0), tilt=((0, -80),), bed=((0, BED),), sleep=1, floor=0, mood=[(0, 'calm')], look=[(0, (-.55, 3.4, 9))], head=[(0, (14, 0, 14)), (1.4, (14, 0, 12)), (2.5, (12, 2, 3))], arms={'R': [(0, 'chest')], 'L': [(0, 'low')]}, wear='sleep', flood=((0, 0), (.8, .15), (2.5, 1.5)), blinks=())]),
    # ---- 4 the dream
    dict(id='09', halo=1, at=18.00, set='dream', light='aura', stop=5.6, ev=0, sun=(.5, .26), veil=.8, cam=cam([(0, (.34, -4.25, .98)), (1.5, (.30, -3.95, 1.36))], [(0, (0, 0, 1.40)), (1.5, (-.03, 0, 1.36))], [(0, 28), (1.5, 30)], (0, 0, 1.6)),
        who=[D(route=sun(), floor=0, mood=[(0, 'calm'), (.5, 'smile', .3)], lips=(3, 18.00), look=[(0, KD)], arms={'R': [(0, 'low'), (1.1, 'open2')], 'L': [(0, 'low'), (1.2, 'open2')]}, wind=wind, blinks=(.9,)), K(tuck=1, route=st(-.40, -1.75, 180), floor=0, light=LIGHT['glow'], mood=[(0, 'calm')], look=[(0, SE)], arms=low, wind=wind, gust=.5, blur=1.6)]),
    dict(id='10', halo=1, at=19.35, set='dream', every=2, seth=640, light='aura', stop=2.0, near=0, sun=(.8, .1), veil=.8, cam=cam([(0, (-.62, -1.62, 1.72)), (1.8, (-.30, -1.50, 1.82))], [(0, (0, 0, 1.86)), (1.8, (0, 0, 1.92))], [(0, 48), (1.8, 60)], (0, -.08, 1.95)),
        who=[D(route=sun(), floor=0, lips=(3, 19.35), mood=[(0, 'calm'), (.5, 'resolve', .5)], look=[(0, KD)], arms={'R': [(0, 'open2'), (.6, 'open2'), (1.4, 'explain')], 'L': [(0, 'low')]}, head=[(0, (0, 0, 0)), (1.05, (3, 2, 0)), (1.6, (-1, 1, 0))], wind=wind, blinks=(.95,))]),
    dict(id='11', at=21.05, set='dream', every=2, seth=640, light='glow', stop=1.8, near=0, sun=(.2, .1), veil=.6, cam=cam([(0, (-.42, -.42, 1.72)), (1.4, (-.26, -.48, 1.75))], [(0, (0, -1.75, 1.70)), (1.4, (0, -1.75, 1.73))], [(0, 62), (1.4, 74)], (0, -1.67, 1.72)),
        who=[K(route=st(0, -1.75, 180), lit=180, floor=0, mood=[(0, 'calm'), (.35, 'surprise', .35), (.95, 'resolve', .55)], look=[(0, SE)], head=[(0, (0, 0, 0)), (.5, (-2, 2, 0)), (1.3, (2, 3, 0))], wind=wind, gust=.4, blinks=(.80,))]),
    dict(id='12', halo=1, at=22.35, set='dream', every=2, seth=640, light='aura', stop=2.2, near=0, sun=(.75, .08), veil=.8, cam=cam([(0, (.62, -2.62, 1.62)), (1.6, (.48, -2.18, 1.66))], [(0, (.02, 0, 1.72)), (1.6, (.02, 0, 1.80))], [(0, 42), (1.6, 48)], (0, -.08, 1.9)),
        who=[D(route=sun(), floor=0, lips=(3, 22.35), mood=[(0, 'resolve', .7), (.7, 'fear', .30)], look=[(0, KD)], arms={'R': [(0, 'explain'), (.55, 'warn')], 'L': [(0, 'low')]}, head=[(0, (0, 0, 0)), (.40, (2, 0, 0)), (.62, (2, 0, 8)), (.88, (2, 0, -8)), (1.12, (2, 0, 4)), (1.4, (2, 0, 0))], lean=((0, 0), (.7, 4)), wind=wind, blinks=(.25,)), K(route=st(0, -1.75, 180), floor=0, light=LIGHT['glow'], mood=[(0, 'calm')], look=[(0, SE)], arms=low, wind=wind, gust=.4, blur=8.0)]),
    dict(id='13', at=23.90, set='dream', every=2, seth=640, light='glow', stop=1.8, near=0, sun=(.2, .1), veil=.6, cam=cam([(0, (.52, -.38, 1.68)), (1.5, (.34, -.48, 1.72))], [(0, (0, -1.75, 1.66)), (1.5, (0, -1.75, 1.69))], [(0, 52), (1.5, 58)], (0, -1.67, 1.72)),
        who=[K(route=st(0, -1.75, 180), lit=180, floor=0, mood=[(0, 'respect', .6), (.7, 'smile', .5)], look=[(0, SE)], head=[(0, (4, 0, 0)), (.40, (4, 0, 7)), (.72, (4, 0, -8)), (1.04, (4, 0, 5)), (1.4, (3, 0, 0))], wind=wind, gust=.4, blinks=(.15,))]),
    dict(id='14', at=25.40, set='dream', every=2, seth=640, light='glow', stop=1.6, near=0, sun=(.2, .1), veil=.6, cam=cam([(0, (-.40, -.62, 1.72)), (1.5, (-.16, -.70, 1.74))], [(0, (0, -1.75, 1.71)), (1.5, (0, -1.75, 1.735))], [(0, 66), (1.5, 78)], (0, -1.67, 1.74)),
        who=[K(route=st(0, -1.75, 180), lit=180, floor=0, lips=(5, 25.40), mood=[(0, 'ask'), (1.25, 'resolve')], look=[(0, SE)], head=[(0, (1, 1, 0)), (.55, (0, 3, -3)), (1.35, (1, 1, 0))], wind=wind, gust=.4, blinks=(1.24,))]),
    dict(id='15', at=26.85, set='dream', every=2, seth=800, light='glow', stop=2.8, near=0, sun=(.2, .1), veil=.8, cam=cam([(0, (.95, -.15, 1.05)), (1.8, (.55, .10, 1.18))], [(0, (0, -1.75, 1.42)), (1.8, (0, -1.75, 1.46))], [(0, 36), (1.8, 38)], (0, -1.7, 1.6)),
        who=[K(route=st(0, -1.75, 180), lit=180, floor=0, lips=(5, 26.85), mood=[(0, 'resolve'), (.72, 'give')], look=[(0, SE)], arms={'R': [(0, 'low'), (.45, 'heart'), (.85, 'heart'), (1.4, 'give')], 'L': [(0, 'low')]}, head=[(0, (1, 1, 0)), (.85, (0, 1, 0)), (1.18, (5, 1, 0)), (1.55, (0, 1, 0))], wind=wind, gust=.6, blinks=(.60,))]),
    dict(id='16', halo=1, at=28.60, set='dream', light='glow', stop=5.6, sun=(.5, .30), veil=.8, cam=cam([(0, (4.5, -1.30, 1.02)), (1.6, (4.2, -.60, 1.22))], [(0, (0, -.68, 1.16)), (1.6, (0, -.68, 1.22))], [(0, 30), (1.6, 30)], (0, -.62, 1.5)),
        who=[K(route=st(0, -1.22, 180), floor=0, mood=[(0, 'respect', .6)], look=[(0, SE)], arms={'R': [(0, 'heart')], 'L': [(0, 'low')]}, wind=wind, gust=.5), D(route=sun(), floor=0, light=LIGHT['aura'], lips=(6, 28.60), mood=[(0, 'sad', .35), (.9, 'calm')], look=[(0, (0, -1.22, 1.76))], arms={'L': [(0, 'low'), (1.0, 'explain')], 'R': [(0, 'low')]}, head=[(0, (5, 0, 0)), (.9, (1, 0, 0))], wind=wind)]),
    dict(id='17', halo=1, at=30.10, set='dream', every=2, seth=640, light='aura', stop=1.8, near=0, sun=(.8, .1), veil=.8, cam=cam([(0, (.50, -1.42, 1.78)), (2.3, (.20, -1.22, 1.88))], [(0, (0, 0, 1.90)), (2.3, (0, 0, 1.94))], [(0, 54), (2.3, 66)], (0, -.08, 1.97)),
        who=[D(route=sun(), floor=0, lips=(6, 30.10), mood=[(0, 'calm'), (1.0, 'resolve', .6), (1.9, 'pride', .5)], look=[(0, KD)], arms={'R': [(0, 'low'), (.8, 'warn')], 'L': [(0, 'low')]}, head=[(0, (0, 0, 0)), (.62, (4, 1, 0)), (1.0, (0, 1, 0)), (1.6, (4, 0, 0)), (2.1, (-1, 2, 0))], wind=wind, blinks=(1.95,))]),
    dict(id='18', at=32.35, set='dream', halo=(.27, .25, 2.52), stop=8, near=0, veil=.6, sun=(.5, .45), extra='shakti', cam=cam([(0, (-.70, -3.4, 1.15)), (2.2, (.35, -2.7, 1.75))], [(0, (.04, 0, 1.95)), (2.2, (.17, 0, 2.20))], [(0, 28), (2.2, 34)], (0.1, 0, 2.0)), who=[]),
    # ---- 5 he wakes
    dict(id='19', at=34.45, set='chamber', every=2, seth=960, spl=10, light='night', stop=2.8, ev=.10, cam=cam([(0, (.98, 2.86, 1.30)), (.12, (.98, 2.84, 1.30)), (.60, (.88, 2.20, 1.52)), (1.3, (.76, 2.02, 1.58))], [(0, (-.55, 3.22, 1.05)), (.12, (-.55, 3.20, 1.06)), (.55, (-.52, 2.62, 1.56)), (1.3, (-.52, 2.60, 1.60))], [(0, 27), (1.3, 32)], (-.5, 2.7, 1.5)),
        who=[K(top=1, route=st(0, 0, 0), tilt=((0, -78), (.08, -78), (.50, -3), (.80, -7), (1.3, -6)), bed=((0, BED),), floor=0, open_=((0, 1), (.10, 1), (.20, 0)), mood=[(0, 'calm'), (.12, 'surprise', .7), (.95, 'fear', .25)], look=[(0, (-.55, 3.4, 9)), (.12, (-.1, 0, 3)), (.55, (1.2, -1.5, 1.7))], head=[(0, (0, 0, 0)), (.55, (6, 0, 0)), (.9, (0, 0, 0))], arms={'R': [(0, 'chest'), (.5, 'low')], 'L': [(0, 'low')]}, wear='sleep', shake=((0, 0), (.55, 0), (.75, .5), (1.3, .3)), blinks=(.98,))]),
    dict(id='20', at=35.60, set='chamber', every=2, seth=800, spl=10, light='night', stop=1.8, ev=.10, near=0, cam=cam([(0, (-.02, 1.18, 1.64)), (2.2, (-.30, 1.28, 1.66))], [(0, (-.55, 2.60, 1.60)), (2.2, (-.55, 2.60, 1.625))], [(0, 86), (2.2, 98)], (-.55, 2.52, 1.7)),
        who=[K(top=1, route=st(0, 0, 0), tilt=((0, -6),), bed=((0, BED),), floor=0, mood=[(0, 'fear', .2), (.7, 'doubt', .4), (1.5, 'knowing', .6)], look=[(0, (1.6, 0, 1.6)), (.7, (1.6, 0, 1.6)), (1.15, (-.35, -.5, 1.68))], head=[(0, (6, 0, 0)), (.9, (6, 2, 0)), (1.4, (0, 3, 0))], wear='sleep', blinks=(.92,))]),
    dict(id='21', at=37.75, set='chamber', every=3, seth=960, spl=10, light='night', stop=4.0, ev=.10, cam=cam([(0, (1.35, -1.55, .60)), (2.3, (1.30, -1.05, .95))], [(0, (1.75, 2.2, 1.18)), (2.3, (1.75, 3.0, 1.42))], [(0, 27), (2.3, 30)], (1.2, 1.6, 1.3)),
        who=[K(tuck=1, route=Route([(-1.2, (1.95, .20)), (1.7, (1.95, 2.20))], head=((0, 180),), step=.62, T=(-1.4, 5)), mood=[(0, 'calm')], look=[(0, (1.0, 9, 2.2))], wind=((0, (0, -.1)),), gust=.3)]),
    # ---- 6 the river
    dict(id='22', at=39.95, set='ghat', stop=5.6, cam=cam([(0, (.06, -5.12, .34)), (1.8, (.02, -4.80, 1.40))], [(0, (0, -1.0, 1.10)), (1.8, (.03, -.6, 1.14))], [(0, 26), (1.8, 28)], (0, 0, 1.2)),
        who=[K(tuck=1, route=st(.38, .10, 180), mood=[(0, 'calm')], look=[(0, (0, 30, 1.6))], arms=low, wind=wind, gust=.5), B(route=Route([(-1.2, (-.34, -3.72)), (2.2, (-.31, -.98))], head=((0, 180),), step=.56, T=(-1.2, 4)), mood=[(0, 'calm')], look=[(0, (.38, .1, 1.76))], blur=1.2)]),
    dict(id='23', at=41.65, set='ghat', stop=2.8, cam=cam([(0, (-1.35, -1.75, .62)), (1.0, (-.72, -2.05, .78))], [(0, (0, 0, 1.18)), (1.0, (0, 0, 1.24))], [(0, 25), (1.0, 27)], (0, 0, 1.4)),
        who=[K(tuck=1, fan=.15, route=Route([(0, (0, 0))], head=((-.35, 180), (.80, 0)), extra=[(-.30, .10, 'L', 105), (.05, .45, 'R', 40), (.42, .80, 'L', 0), (.70, .95, 'R', 0)]), mood=[(0, 'calm'), (.5, 'pride', .5)], look=[(0, BE)], follow=.9, arms={'R': [(0, 'low'), (.9, 'rest')], 'L': [(0, 'low'), (.9, 'rest')]}, chest=((-.35, 16), (.25, 14), (.9, 0)), wind=wind, gust=.4, blinks=(.18,))]),
    dict(id='24', at=42.63, set='ghat', every=2, seth=800, light='close', stop=2.0, near=0, cam=cam([(0, (.62, .02, 1.36)), (1.3, (.40, -.10, 1.44))], [(0, (-.16, -1.45, 1.40)), (1.3, (-.16, -1.45, 1.44))], [(0, 44), (1.3, 50)], (-.16, -1.38, 1.55)),
        who=[B(route=st(BE[0], BE[1], 180), lit=180, floor=0, lips=(9, 42.63), mood=[(0, 'calm'), (.2, 'smile', .4)], look=[(0, KE)], arms={'R': [(0, 'low'), (.6, 'beg')], 'L': [(0, 'low'), (.7, 'beg')]}, head=[(0, (5, 1, 0)), (.8, (1, 2, 0))], lean=((0, 2), (1, 5)), blinks=(.95,))]),
    dict(id='25', at=43.85, set='ghat', every=2, seth=800, light='close', stop=2.0, near=0, cam=cam([(0, (-.52, -1.22, 1.30)), (.75, (-.60, -1.18, 1.40)), (1.80, (-.78, -1.02, 1.74))], [(0, (-.02, -.16, 1.33)), (.75, (-.02, -.14, 1.40)), (1.80, (-.045, -.04, 1.70))], [(0, 62), (1.8, 78)], (-.05, -.08, 1.6)),
        who=[K(route=st(0, 0, 0), floor=0, mood=[(0, 'calm'), (1.0, 'knowing', .35)], look=[(0, BE)], wind=wind, gust=.3, blinks=(.85,), lean=((0, 0), (1.7, 1.5)))]),
    dict(id='26', at=45.62, set='ghat', every=2, seth=800, light='close', stop=2.4, near=0, cam=cam([(0, (.42, -.42, .98)), (1.0, (.36, -.34, 1.04))], [(0, (-.14, -1.45, 1.34)), (1.0, (-.14, -1.45, 1.38))], [(0, 31), (1.0, 34)], (-.16, -1.3, 1.45)),
        who=[B(route=st(BE[0], BE[1], 180), lit=180, floor=0, lips=(9, 45.62), mood=[(0, 'ask'), (.6, 'smile', .4)], look=[(0, KE)], arms={'R': [(0, 'beg'), (.6, 'tray')], 'L': [(0, 'beg'), (.6, 'tray')]}, head=[(0, (0, 1, 0)), (.5, (4, 1, 0))], lean=((0, 5), (.8, 8)), blinks=(.72,))]),
    dict(id='27', at=46.60, set='ghat', every=2, seth=800, light='close', stop=1.8, cam=cam([(0, (.02, -2.62, 1.73)), (2.0, (.17, -2.34, 1.71))], [(0, (-.13, 0, 1.50)), (2.0, (-.09, 0, 1.56))], [(0, 42), (2.0, 48)], (0, 0, 1.6)),
        who=[K(route=st(0, 0, 0), floor=0, mood=[(0, 'knowing', .4), (.42, 'laugh', 1.3), (1.62, 'smile', .8)], look=[(0, BE)], head=[(0, (0, 0, 0)), (.55, (-9, 2, 3)), (1.3, (-5, 3, 2)), (1.9, (0, 1, 0))], shake=[(0, 0), (.45, 0), (.7, 1), (1.45, .9), (1.9, 0)], arms={'R': [(0, 'low'), (.8, 'heart')], 'L': [(0, 'low')]}, wind=wind, gust=.3, blinks=(.35,)), B(route=st(BE[0], BE[1], 180), floor=0, mood=[(0, 'calm')], look=[(0, KE)], arms={'R': [(0, 'beg'), (1.0, 'beg'), (1.7, 'low')]}, blur=5.0)]),
    dict(id='28', at=48.60, set='ghat', every=2, seth=640, light='close', stop=1.6, near=0, cam=cam([(0, (-.80, -1.46, 1.58)), (2.5, (-.30, -1.34, 1.67))], [(0, (-.02, -.02, 1.67)), (2.5, (0, -.04, 1.735))], [(0, 60), (2.5, 80)], (0, -.08, 1.7)),
        who=[K(top=1, route=st(0, 0, 0), floor=0, lips=(11, 48.60), mood=[(0, 'smile', .60), (.60, 'respect'), (1.50, 'knowing', .55), (2.1, 'knowing')], look=[(0, BE), (.7, (-.16, -1.45, 1.50)), (1.6, BE)], head=[(0, (0, 0, 0)), (.70, (0, 0, 0)), (1.18, (7, 0, 0)), (1.75, (-1, 1, 0)), (2.45, (-1, 5, -2))], blinks=(1.42,), wind=wind, gust=.3)]),
    dict(id='29', at=51.06, set='ghat', every=2, seth=640, light='close', stop=1.8, near=0, cam=cam([(0, (.50, 1.36, 1.80)), (.30, (.50, 1.30, 1.80)), (1.4, (.44, .84, 1.76))], [(0, (-.25, -1.45, 1.52)), (1.4, (-.19, -1.45, 1.56))], [(0, 60), (1.4, 72)], (-.16, -1.45, 1.6)),
        who=[B(route=st(BE[0], BE[1], 180), lit=180, floor=0, mood=[(0, 'calm'), (.22, 'surprise', .78), (1.05, 'fear', .45)], look=[(0, KE)], head=[(0, (0, 0, 0)), (.40, (-5, 0, 0)), (1.3, (-3, -2, 0))], lean=((0, 0), (.45, -3.5)), blinks=(.10, .98)), K(tuck=1, route=st(0, 0, 0), back=1, floor=0, mood=[(0, 'knowing')], look=[(0, BE)], head=[(0, (0, 4, 0)), (.65, (5, 2, 0)), (1.2, (0, 2, 0))], blur=10.0, wind=wind, gust=.3)]),
    # ---- 7 his price, his gift
    dict(id='30', at=52.42, set='ghat', stop=4.0, cam=cam([(0, (-2.75, -3.75, .80)), (1.4, (-3.20, -3.42, 1.00))], [(0, (-.05, -.70, 1.12)), (1.4, (-.05, -.70, 1.10))], [(0, 37), (1.4, 37)], (0, -.7, 1.2)),
        who=[K(route=st(0, 0, 0), lips=(12, 52.42), mood=[(0, 'smile', .5), (.8, 'resolve', .6)], look=[(0, BE)], arms={'R': [(0, 'low'), (.2, 'low'), (1.0, 'offer')], 'L': [(0, 'low')]}, wind=wind, gust=.5), B(route=st(BE[0], BE[1], 180), mood=[(0, 'surprise', .5), (.8, 'calm')], look=[(0, KE)], arms=low)]),
    dict(id='31', at=53.65, set='ghat', every=2, seth=800, light='close', stop=2.4, near=0, cam=cam([(0, (.62, -1.55, 1.24)), (2.3, (.26, -1.42, 1.38))], [(0, (0, 0, 1.54)), (2.3, (0, 0, 1.60))], [(0, 42), (2.3, 50)], (0, -.08, 1.65)),
        who=[K(route=st(0, 0, 0), floor=0, lips=(12, 53.65), mood=[(0, 'resolve', .7), (1.0, 'pride', .8), (1.7, 'knowing', .5)], look=[(0, BE)], arms={'R': [(0, 'offer'), (1.0, 'offer'), (1.9, 'give')], 'L': [(0, 'low')]}, head=[(0, (0, 0, 0)), (.80, (-1, 1, 0)), (1.35, (4, 1, 0)), (1.9, (-1, 2, 0))], wind=wind, gust=.5, blinks=(.38,))]),
    dict(id='32', at=56.00, set='ghat', stop=3.5, cam=cam([(0, (-1.30, -1.55, .56)), (2.0, (.72, -1.80, .66))], [(0, (0, 0, 1.20)), (2.0, (0, 0, 1.26))], [(0, 23), (2.0, 24)], (0, 0, 1.4)),
        who=[K(route=Route([(-.6, (0, .45)), (.9, (0, 0))], head=((0, 0),), step=.55, T=(-1, 4)), mood=[(0, 'pride', .7), (1.0, 'resolve', .6)], look=[(0, BE)], arms={'R': [(0, 'draw'), (.75, 'draw'), (1.55, 'lift')], 'L': [(0, 'low')]}, wear='blade', wind=gale, gust=.8, blinks=(.5,))]),
    dict(id='33', at=58.00, set='ghat', every=2, seth=800, light='close', stop=2.0, near=0, cam=cam([(0, (-.86, -.98, 1.34)), (1.3, (-.62, -.92, 1.30))], [(0, (-.05, -.18, 1.30)), (1.3, (-.02, -.18, 1.27))], [(0, 46), (1.3, 52)], (-.04, -.25, 1.3)),
        who=[K(route=st(0, 0, 0), floor=0, mood=[(0, 'resolve', .5)], look=[(0, (0, -.6, 1.0))], arms={'R': [(0, 'lift'), (.75, 'cut'), (1.3, 'cut')], 'L': [(0, 'low')]}, wear='blade', flood=((0, 0), (.6, .2), (1.2, 2.2)), wind=wind, gust=.4, blinks=())]),
    dict(id='34', at=59.25, set='ghat', every=2, seth=640, light='close', stop=1.6, near=0, veil=1.8, sun=(.5, .9), cam=cam([(0, (-.34, -1.42, 1.64)), (1.2, (-.24, -1.30, 1.67))], [(0, (0, -.02, 1.66)), (1.2, (0, -.03, 1.69))], [(0, 60), (1.2, 66)], (0, -.08, 1.7)),
        who=[K(top=1, route=st(0, 0, 0), floor=0, mood=[(0, 'calm'), (.35, 'devotion', .8)], look=[(0, (0, -1.4, 1.3))], head=[(0, (3, 0, 0)), (1.1, (-2, 1, 0))], flood=((0, 2.0), (.5, 3.4), (1.2, 2.6)), wind=wind, gust=.6, blinks=())]),
    dict(id='35', at=60.30, set='ghat', every=2, seth=960, light='close', stop=2.4, near=0, veil=1.2, cam=cam([(0, (-.48, -2.12, 1.62)), (1.5, (-.22, -1.86, 1.68))], [(0, (0, -.25, 1.26)), (1.5, (0, -.22, 1.36))], [(0, 35), (1.5, 36)], (0, -.5, 1.25)),
        who=[K(top=1, route=st(0, 0, 0), floor=0, mood=[(0, 'devotion', .6), (.5, 'give'), (1.0, 'smile', .5)], look=[(0, (0, -1.0, 1.1)), (.35, (0, -1.0, 1.1)), (.8, BE)], arms={'R': [(0, 'tray')], 'L': [(0, 'tray')]}, lean=((0, 0), (1.2, 4)), head=[(0, (6, 0, 0)), (.8, (1, 1, 0)), (1.2, (4, 1, 0))], wear='gift', flood=((0, 2.2), (1.4, .8)), wind=wind, blinks=(.60,))]),
    # ---- 8 the question
    dict(id='36', at=61.70, set='ghat', stop=4.0, cam=cam([(0, (1.95, -4.15, .92)), (1.5, (2.25, -3.95, 1.32))], [(0, (-.07, -.72, 1.10)), (1.5, (-.07, -.72, 1.08))], [(0, 35), (1.5, 35)], (0, -.7, 1.2)),
        who=[K(route=st(0, 0, 0), mood=[(0, 'smile', .5)], look=[(0, BE)], arms={'R': [(0, 'tray')], 'L': [(0, 'tray')]}, lean=((0, 3),), wear='gift', wind=wind), B(route=st(BE[0], BE[1], 180), mood=[(0, 'respect', .8)], look=[(0, (0, 0, 1.3))], arms={'R': [(0, 'beg'), (.9, 'folded')], 'L': [(0, 'beg'), (.9, 'folded')]}, head=[(0, (2, 0, 0)), (1.2, (10, 0, 0))], lean=((0, 2), (1.3, 9)))]),
    dict(id='37', at=63.10, set='ghat', every=2, seth=640, light='close', stop=1.6, near=0, cam=cam([(0, (-.55, -1.42, 1.62)), (3.2, (-.12, -1.28, 1.70))], [(0, (-.01, -.02, 1.64)), (3.2, (0, -.03, 1.71))], [(0, 56), (3.2, 72)], (0, -.08, 1.7)),
        who=[K(route=st(0, 0, 0), floor=0, mood=[(0, 'calm'), (.7, 'doubt', .45), (1.9, 'smile', .55)], look=[(0, (1.6, -4, 1.4)), (.6, (1.6, -4, 1.4)), (1.3, (-.15, -2.6, 1.73))], head=[(0, (5, 0, 0)), (.9, (2, 4, 0)), (2.0, (0, 2, 0)), (2.45, (4, 1, 0)), (2.9, (0, 1, 0))], wear='bare', wind=wind, gust=.3, blinks=(.95, 2.75))]),
    dict(id='38', at=66.10, set='ghat', stop=5.6, veil=1.4, cam=cam([(0, (.30, -3.10, .95)), (2.1, (.10, -3.70, 1.95))], [(0, (0, .4, 1.25)), (2.1, (0, .6, 1.35))], [(0, 30), (2.1, 28)], (0, 0, 1.4)),
        who=[K(route=Route([(-1.0, (0, -.70)), (1.9, (0, .55))], head=((0, 180),), step=.55, T=(-1.2, 5)), mood=[(0, 'calm')], look=[(0, (2, 30, 3))], wear='bare', wind=wind, gust=.3)])]
    for a, b in zip(S, S[1:] + [None]): a['dur'] = (b['at'] if b else TOTAL) - a['at']
    return S
# ---- things only this film needs ----
ARM = ('vamb', 'band'); JEWEL = ('kundala', 'kundalag', 'hook')
def before(cast_, who):   # remember which pieces are the armour
    if who != 'karna': return
    k0 = cast_.kavacha
    def kav(s, *a, **k): n = len(s.parts); r = k0(s, *a, **k); s.armour = [o for o in s.parts[n:] if o.name.split('.')[0] not in ARM]; return r
    cast_.kavacha = kav; c0 = cast_.crown
    def crw(s, *a, **k): n = len(s.parts); r = c0(s, *a, **k); s.crownparts = s.parts[n:]; return r
    cast_.crown = crw
def dress(s, who):
    if who != 'karna': return
    from look3 import drape3; from props3 import garland; n = len(s.parts); drape3(s, '#9c1424', zw=.046); garland(s, 'pearls', .03, .0046, s.kit['pearl'], .07, gem=s.kit['ruby']) if 'pearl' in s.kit else None; s.under = list(s.parts[n:])
def after(s, who, A):
    if who != 'karna': return
    from look3 import bpy, Vector, Matrix, mat; from mathutils import Matrix as M4; s.gift = []; keep = ('plate', 'rim', 'belt1', 'rivet', 'rays'); zc = 1.22; s.backs = [o for o in s.armour if o.name.split('.')[0] in ('plate', 'rim', 'belt1', 'rivet', 'curl') and not any(g.name.startswith('head') for g in o.vertex_groups)]
    for o in s.armour:   # the breastplate once more, free of the body, to lie in his hands
        n = o.name.split('.')[0]; xs = [abs(v.co.x) for v in o.data.vertices]; zs = [v.co.z for v in o.data.vertices]; sun = n.startswith(('sun', 'boss')) and max(xs) < .16
        if not (sun or n in keep) or (n in ('rim', 'rivet', 'pad') and any(g.name.startswith(('upperarm', 'spine01')) for g in o.vertex_groups)): continue
        if n == 'rays' and max(xs) > .17: continue
        c = bpy.data.objects.new('gift_' + n, o.data.copy()); bpy.context.collection.objects.link(c); c.data.transform(M4.Translation((0, .02, -zc))); c.data.shape_keys and c.shape_key_clear(); [c.modifiers.new('s', 'SOLIDIFY')] and setattr(c.modifiers[-1], 'thickness', .004) if n == 'plate' else None; s.gift.append(c)
    g = s.kit['gold']; steel = mat('steel', '#c9cdd2', .16, 1.0); V = []; F = []; H = [(0, .0135), (.03, .015), (.10, .013), (.16, .0105), (.205, .0060), (.235, .0006)]   # a short straight dagger: ridge in the middle, two edges
    for z, w in H: V += [(-w, 0, z), (0, -.0032 * min(1, w / .01), z), (w, 0, z), (0, .0032 * min(1, w / .01), z)]
    for k in range(len(H) - 1): F += [[4 * k + i, 4 * k + (i + 1) % 4, 4 * k + 4 + (i + 1) % 4, 4 * k + 4 + i] for i in range(4)]
    import palace as P; b = P.add('blade', V, F, steel, False); h = P.lathe('blade', (0, 0, -.115), [(0, 0), (.004, .012), (.016, .014), (.026, .008), (.05, .0105), (.075, .0095), (.095, .0085), (.102, .026), (.110, .028), (.116, .010), (.118, 0)], g, 24); s.blade = [x for x in bpy.data.objects if x.name.split('.')[0] == 'blade']
    s.fillet = []
    for o in [o for o in s.crownparts if o.name.startswith('crb')][:2]:   # the pearl band he sleeps in: the crown's lowest row, close to the hair
        c = o.copy(); c.data = o.data.copy(); bpy.context.collection.objects.link(c)
        for v in c.data.vertices: v.co.x *= .885
        s.fillet.append(c)
    s.eyeparts = [o for o in bpy.data.objects if o.type == 'MESH' and o.name.split('.')[0].lower().startswith(('eyeball', 'eyecorner', 'eyeshell', 'eye3', 'iris')) and not o.hide_render]; print('eyes', [o.name for o in s.eyeparts])
    print('armour', len(s.armour), 'pieces, in the hands', len(s.gift), 'blade', len(s.blade), flush=True)
def moment(s, who, c, q, t):
    from acting import track
    from look3 import bpy, Vector, Matrix, math
    if q.get('sleep') or q.get('open_'):   # the lids are held by hand: asleep, then wide awake
        from look3 import expr; k = 1 if q.get('sleep') else track(q['open_'], t)
        if k > .02: import real; expr(s, eyeBlink=k, eyeSquint=.1, mouthSmile=.10, browInnerUp=.05, browDown=0); bpy.context.view_layer.update(); real.hairs(s, s.hm)   # the lashes go down with the lids
    if who != 'karna': return
    import real; real.tophair(s, bool(q.get('top', 1))); real.stick(s); real.nape(s, bool(q.get('tuck')))
    shut = bool(q.get('sleep')) or (q.get('open_') and track(q['open_'], t) > .9); [setattr(o, 'hide_render', bool(shut)) for o in s.eyeparts]   # closed lids: nothing wet may shine through
    w = q.get('wear', 'full'); off = w in ('gift', 'bare'); vis = lambda L, on: [setattr(o, 'hide_render', not on) for o in L]; vis(s.armour, not off); vis(s.under, off); vis(s.crownparts, w != 'sleep'); vis(s.fillet, w == 'sleep'); vis(s.backs, not off and not q.get('back')); vis([o for o in s.parts if o.name.split('.')[0] == 'cape'], not off and w != 'sleep'); vis([o for o in s.parts if o.name.split('.')[0] in JEWEL], not off); vis(s.gift, w == 'gift'); vis(s.blade, w == 'blade')
    pb = s.rig.pose.bones; W = s.rig.matrix_world
    if w == 'blade': m = W @ pb['wrist.R'].matrix; p = (W @ pb['finger3-1.R'].head).lerp(W @ pb['wrist.R'].head, .10); y = (m.to_3x3() @ Vector((0, 1, 0))).normalized(); n = (m.to_3x3() @ s._pn['R']).normalized(); ax = y.cross(n).normalized(); ax = ax if BLADE > 0 else -ax; X = n; Z = ax; Y = Z.cross(X); R = Matrix((X, Y, Z)).transposed().to_4x4(); R.translation = p + n * .022 + Z * .058; [setattr(o, 'matrix_world', R) for o in s.blade]
    if w == 'gift': a, b = [W @ pb['finger3-1.' + k].head for k in 'LR']; p = (a + b) / 2; g_ = q.get('giftlie'); R = Matrix.Rotation(math.radians(g_ or -34), 4, 'X'); R.translation = p + Vector((0, .03, .125) if g_ else (0, .085, .118)); [setattr(o, 'matrix_world', R) for o in s.gift]
BLADE = 1
def props_of(S3, c, old):   # the Amogh Shakti: a golden spear with a leaf of light
    if old: [S3.bpy.data.objects.remove(o) for o in old]
    P = S3.P; n = set(S3.bpy.data.objects)
    if c.get('extra') == 'lying':   # the sleeper is his own layer; these soft forms, unseen by the camera, lay his shadow on the bed
        m = S3.mat('ghost', '#808080', .9); x, y, z = BED
        for (a, b, h), (dx, dy, dz) in (((.20, .34, .11), (0, .33, .0)), ((.11, .13, .10), (0, .80, .07)), ((.17, .52, .08), (0, -.50, -.02)), ((.07, .34, .06), (.29, .20, -.03)), ((.07, .34, .06), (-.29, .20, -.03))): o = P.lathe('ghost', (0, 0, 0), [(-S3.math.cos(i / 12 * S3.math.pi), S3.math.sin(i / 12 * S3.math.pi)) for i in range(13)], m, 24); o.scale = (a, b, h); o.location = (x + dx, y + dy, z + dz); o.visible_camera = False; o.visible_glossy = False
        return [o for o in S3.bpy.data.objects if o not in n]
    if c.get('extra') != 'shakti': return None
    g = S3.mat('spear', '#e0a640', .20, 1.0); f = S3.glow('leaf', '#ffc65a', 1.6); r = S3.mat('spruby', '#c01020', .1); P.lathe('sp', (0, 0, -1.25), [(0, 0), (.02, .018), (.10, .026), (.14, .014), (.5, .013), (.52, .021), (.55, .021), (.57, .013), (1.35, .013), (1.37, .022), (1.42, .022), (1.44, .014), (1.70, .014), (1.74, .030), (1.80, .038), (1.86, .026), (1.90, .017)], g, 40)
    for k, (w, d, m) in enumerate(((.075, .011, f), (.088, .007, g))):
        H = [i / 40 for i in range(41)]; W_ = lambda u: w * (S3.math.sin(S3.math.pi * min(1, u * 1.02) ** .62) ** .9 if u < .98 else 0) + .001; V = [];
        for u in H: z = .62 + u * (.56 + .03 * k); V += [(-W_(u), 0, z), (0, -d * (1 - u * .6) - (0 if k else .004), z), (W_(u), 0, z), (0, d * (1 - u * .6) + (0 if k else .004), z)]
        P.add('sp', V, [[4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j] for i in range(40) for j in range(4)], m, False)
    for a in range(6): t = a / 6 * S3.math.tau; P.lathe('sp', (.034 * S3.math.cos(t), .034 * S3.math.sin(t), .55), [(-.008, 0), (0, .008), (.008, 0)], r, 12)
    L = S3.light('POINT', (0, -.5, 1.0), 60, .2, '#ffd890'); L2 = S3.light('AREA', (-2.0, -2.2, 2.6), 260, 1.4, '#fff0d8', (0, 0, 1.7)); [o.data.transform(S3.Matrix.Diagonal((1.7, 1.7, 1, 1))) for o in S3.bpy.data.objects if o not in n and o.type == 'MESH']; return [o for o in S3.bpy.data.objects if o not in n]
def props_at(S3, c, X, t):
    if c.get('extra') != 'shakti': return
    m = S3.Matrix; a = S3.math.radians(40 + 95 * t); R = m.Translation((0, 0, 1.62 + .05 * S3.math.sin(t * 2))) @ m.Rotation(S3.math.radians(16), 4, 'Y') @ m.Rotation(a, 4, 'Z'); [setattr(o, 'matrix_world', R) for o in X if o.type == 'MESH']
LIB = os.path.join(HERE, '../../../untold-ramayana/music/files/')
SOUND = dict(voice=[(A_ + l[1], l[4], 0, l[2], l[3]) for l in LINES],
    music=[(LIB + 'epic_pulse/epic_pulse_01.mp3', 67.9, 0, 7.75, -1.5, .02, .5), (LIB + 'night_mystery/night_mystery_01.mp3', 78, 7.75, 12.6, -3, .3, .7), (LIB + 'devotional_glow/devotional_glow_01.mp3', 12.6, 12.6, 34.40, 0, .5, .08), (LIB + 'night_mystery/night_mystery_02.mp3', 58, 34.9, 39.8, -4, .6, .8), (LIB + 'heroic_strings/a23_main.mp3', 28.3, 39.8, 46.6, -4, .8, .6), (LIB + 'heroic_strings/a23_main.mp3', 58.3, 46.6, 67.0, 0, .5, 1.2)],
    bed=[('river', -6, 0, 12.8), ('night', -8, 12.8, 18.0), ('dream', -9, 18.0, 34.4), ('night', -7, 34.4, 39.95), ('river', -5, 39.95, TOTAL)],
    hush=[(17.55, 18.02, .15), (33.0, 33.15, .5), (48.52, 49.29, .06), (50.77, 51.59, .10), (57.65, 58.1, .25)],
    fx=[('steps', .10, -17, .17, .75), ('steps', .70, -17, .97, 1.5), ('drum', 0.02, -10, 0, 3), ('armour', 1.2, -18, .05, 1.4), ('cape', 1.0, -17, .1, 1.7), ('drum', 5.92, -12, 0, 3), ('armour', 5.3, -18, .7, 1.5),
        ('steps', 7.9, -17, .17, .75), ('steps', 8.5, -17, .97, 1.5), ('steps', 9.1, -17, 1.77, 2.3), ('bell', 9.9, -18, 0, 2.6), ('bell', 12.85, -22, 0, 3),
        ('shimmer', 15.9, -14, 0, 3.0), ('conch', 17.95, -13, 0, 4), ('drum', 18.02, -9, 0, 3), ('cape', 18.2, -18, .1, 1.7), ('drum', 22.4, -14, 0, 3), ('armour', 27.7, -18, .05, 1.4), ('spear', 32.30, -9, 0, 3), ('shimmer', 32.9, -15, 0, 2),
        ('drum', 34.45, -7, 0, 3), ('gasp', 34.52, -9, 0, 1.4), ('armour', 34.75, -14, .05, 1.4), ('steps', 37.8, -16, .17, .75), ('steps', 38.4, -16, .97, 1.5), ('steps', 39.0, -16, 1.77, 2.3), ('cape', 37.9, -19, .1, 1.7),
        ('steps', 39.97, -17, .17, .75), ('steps', 40.47, -16, .97, 1.5), ('steps', 41.0, -17, 1.77, 2.3), ('cape', 41.67, -13, .95, 1.75), ('armour', 41.9, -14, .05, 1.4), ('armour', 44.2, -19, .7, 1.5),
        ('drum', 47.09, -9, 0, 3), ('laugh0', 47.13, -13, .24, 2.2), ('bell', 49.39, -17, 0, 2.6), ('drum', 51.67, -8, 0, 3), ('steps', 51.2, -18, 2.6, 3.1), ('cape', 56.1, -15, .1, 1.7), ('steps', 56.2, -17, .97, 1.5), ('blade', 56.75, -11, 0, 1.9), ('drum', 57.5, -14, 0, 3),
        ('blade', 58.75, -15, .2, 1.6), ('shimmer', 59.0, -10, 0, 3.6), ('drum', 60.32, -6, 0, 3), ('armour', 60.40, -11, .05, 1.4), ('conch', 60.5, -13, 0, 4), ('bell', 63.15, -19, 0, 3), ('steps', 66.3, -18, .17, .75), ('steps', 66.9, -18, .97, 1.5), ('rise', 66.6, -20, 0, 1.6)])
import importlib.util
if importlib.util.find_spec('bpy'):
    SHOTS = shots()
    for c in SHOTS: c['n'] = int(round(c['dur'] * FPS)) + 1
    for c in SHOTS: c.setdefault('every', (1 if c['id'] == '18' else 2) * FPS // 30)   # places: every second picture is rendered, the ones between are made from both neighbours (people always every picture)
