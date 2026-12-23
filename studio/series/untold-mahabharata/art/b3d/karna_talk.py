"""Karna moves and speaks: the first test of the realistic figure in motion (Dec 23 2026). M22 shot 7: the narrator says "Then Karna laughed, and said:" while he laughs,
then he speaks the line himself: "Devraj, I already know who you are!". The voice is the narrator's recording, only to test the lips; Karna's own voice is the owner's pick.
python3 karna_talk.py <s07.wav> <frames folder>   (several workers may share the folder; then engine/b3d/cut3.py makes the film)"""
import os, sys; ARG = sys.argv[1:]; sys.argv = sys.argv[:1]
from karna_real import *
import speak as SP, bake3
WAV = ARG[0]; TXT = 'तब कर्ण हँसे, और बोले: देवराज, मैं तो आपको पहले से जानता हूँ!'
CH_ = SP.letters(WAV, TXT); ENV = SP.loud(WAV); LP = SP.Lips(CH_, ENV, start=2.2); E2 = ENV.copy(); E2[:220] = 0   # he nods only with his own words
LF = SP.Life(E2, blinks=(.62, 2.12, 3.98), glances=((0, (-.42, -.10)), (.70, (-.05, -.02)), (1.50, (.03, .02)), (2.35, (0, 0)), (3.45, (.05, .03)), (4.30, (-.02, 0))), seed=.6, nod=2.2)
CAM1 = ((-.42, -2.55, 1.65), (.02, 0, 1.612), 82)   # chest up, 9:16, his face in the upper third, the whole crown in the picture
def LQ(t):   # his laugh shows the teeth
    e = lambda x: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, x))); o = LP(t); g = e((t - .74) / .21) * (1 - e((t - 1.35) / .4)); o['viseme_I'] = max(o['viseme_I'], .55 * g); return o
def act1(s, t):
    SP.perform3(s, t, CAM1[0], LQ, LF, yaw=((0, 9), (1.4, 7), (5.2, 6)), head=((0, (5.5, 2.0, -9)), (.75, (4.5, 1.0, -13)), (1.05, (-1.0, 2.5, -15)), (1.7, (1.5, 2.0, -16)), (2.4, (3.0, .5, -15)), (3.3, (1.0, 2.0, -17)), (4.1, (3.2, 1.0, -15)), (4.9, (4.4, 2.2, -16)), (5.25, (2.6, 1.6, -16))), lean=((0, 0), (2.2, 0), (2.9, 1.2), (5.2, 1.0)),
        face=dict(mouthSmile=((0, .22), (.62, .24), (1.0, .74), (1.45, .62), (1.8, .46), (2.3, .30), (4.7, .28), (5.2, .48)), cheekSquint=((0, .05), (.65, .06), (1.0, .42), (1.8, .28), (2.4, .12), (4.8, .12), (5.2, .26)), eyeSquint=((0, .12), (.7, .12), (1.0, .34), (1.9, .24), (2.5, .14), (5.2, .24)),
                  browOuterUp=((0, .05), (2.2, .05), (2.45, .30), (2.9, .10), (3.9, .10), (4.1, .34), (4.6, .12), (5.2, .10)), browInnerUp=((0, 0), (2.2, 0), (2.45, .14), (2.9, .04), (4.0, .04), (4.15, .18), (4.6, .04)), browDown=((0, .14), (2.3, .08), (5.2, .10)), jawOpen=((0, 0), (.74, 0), (.92, .24), (1.08, .15), (1.22, .24), (1.5, .06), (1.8, 0))))
if __name__ == '__main__':
    import time; T = time.time(); clear(); s = karna_real(); SP.ready(s, 'karna'); act1(s, 0); place(k=.62, key=1.5, rim=.75, cards=.25); print('built %.0f s' % (time.time() - T), flush=True); SP.queue3(s, act1, 79, 15, CAM1, ARG[1])
