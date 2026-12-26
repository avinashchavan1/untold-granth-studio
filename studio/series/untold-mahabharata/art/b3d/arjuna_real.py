"""Arjuna, realistic version (Dec 23 2026), in exactly Karna's finish; his approved look (arjuna_b, picture A): darker skin, carved gold armour, royal blue silk with a broad gold border, the tall crown with a toothed fan,
a full straight moustache, the Gandiva. The great sun on the plate is Karna's alone: Arjuna's armour carries leaf-work. His face comes from the 3D cast library (cast/people3d/arjuna.json)."""
import os
from real import *
from look3 import *
from props3 import *
import castlib; WHO = castlib.get(os.environ.get('ARJUNA', 'arjuna')); FACE, Q = WHO['face'], WHO['sheet']   # the face the owner chose on Dec 25 2026 (3D cast library): the same in armour and in the brahmin's disguise (people_real.py arjuna)
def arjuna_real():
    s = Body(Q['m'], FACE + [('torso/torso-vshape-incr', Q.get('build', {}).get('v', .55))] + ([] if 'build' in Q else [('LR:arms/{}-upperarm-shoulder-muscle-incr', .5)]), tone='#8a5a3c', keep=.75, hair='long01', brow='eyebrow006', stubble=.20)
    s.browfit = {k: Q['brow'][k] for k in ('arch', 'tilt', 'wide')}; s.crownz = .053; s.zsolid = True; s.engrave = {'plate': (.86, .0020), 'yoke': (.70, .0015)}; s.padstep = .0014; s.fuller = 1.10; slim(s, .0025); e = s.co[13360]; soften(s, [(e.x + .004, e.y, e.z - .011), (e.x + .012, e.y, e.z - .014)], r=.008); seat(s); fold(s); fit(s); aperture(s); facemm(s)
    s.facecfg = dict(brow=dict(n=Q['brow']['n']), stache=Q['stache'], beard=None, hair=dict(wave=1.9, long=.72, wisps=14), haircol=(1.0, .06, .24), beardcol=(1.0, .08, .26), iris=dict(zip(('dark', 'mid', 'warm'), Q['iris'])), look=Q['look'])
    tuck(s); skin(s, tone=Q['tone'], red=.07, oil=.26, lipc=(.74, .48, .48)); detail(s, age=Q['age'], shade=.45); deepen(s); eyes(s); kit(s); kajal(s); wet(s); jewels(s)
    if not os.environ.get('HEAD'):
        kavacha(s, '#14307e', None, 'scroll'); print('collar under the plate:', under(s)); rings(s, armlet=False, wrists=()); dhoti(s, '#1b45b4', '#e0a82c', .2); waist(s, '#d9a02a', low=.009)
        drape3(s, '#1d4fd2', w=.235, zw=.050, off=.017, on=('plate', 'yoke', 'pad', 'rim', 'curl', 'boss', 'lame', 'belt1', 'rivet')); gandiva3(s)
    if os.environ.get('HEAD') != '2': crown(s, 'mukut')
    earrings(s, 'drop'); tilak_real(s, r=.0058); moustache_real(s); brows(s); temple(s); s.eyebrows.hide_render = True; locks(s); s.cams = {'half': ((-.90, -3.00, 1.56), (0, -.02, 1.510), 60, .8), 'face': ((-.62, -1.95, 1.77), (0, -.05, 1.755), 92, .8)}; return finish(s, 1.0)
if __name__ == '__main__': run3(arjuna_real)
