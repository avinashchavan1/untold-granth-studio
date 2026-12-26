"""Mata Gandhari, realistic (M26, Dec 27 2026; the first woman of the 3D cast). Queen of Hastinapura, mother of a hundred sons, upright and dignified in her grief: wine-red silk sari with a gold border, its end drawn over her parted, greying hair, a dark cloth tied over both eyes
(Adi 1.103: she covered her own eyes so as not to stand above her husband). Her face, body and colours: cast/people3d/gandhari.json. python3 gandhari_real.py face|side|half|full out.jpg height samples"""
import os, castlib
from real import *
from look3 import *
from props3 import *
from sari3 import *
def gandhari_real():
    d_ = castlib.get('gandhari'); q, F = d_['sheet'], d_['face']; d, b, u = q['cloth']
    s = Body(q['m'], F, tone=q['tone'], keep=.8, brow='eyebrow006', stubble=0.0); s.zb = s.j('l-eye').z + .05; s.parted = 1; s.browfit = {k: q['brow'][k] for k in ('arch', 'tilt', 'wide')}
    e = s.co[13360]; soften(s, [(e.x + .004, e.y, e.z - .011), (e.x + .012, e.y, e.z - .014)], r=.008); seat(s); fold(s, hang=.0018, down=.0020); fit(s); aperture(s); facemm(s)
    s.facecfg = dict(brow=dict(n=q['brow']['n']), stache=None, beard=None, hair=None, haircol=q['hc'], beardcol=q['hc'], iris=dict(zip(('dark', 'mid', 'warm'), q['iris'])), look=q['look'])
    skin(s, tex='middleage_asian_female/*diffuse*.png', tone=q['tone'], red=.10, oil=.18, lipc=(.86, .50, .50), body=.15); detail(s, age=q['age'], shade=.45); deepen(s); eyes(s); kit(s); wet(s); jewels(s)
    blindfold(s, q['blind'])
    if not os.environ.get('HEAD'):
        blouse(s, q['blouse']); dhoti(s, d, b, .03, True); flare(s); s.zw = {**getattr(s, 'zw', {}), 'fan': .03}; waist(s, d, belt=True, tails=False); drape3(s, u, w=.40, folds=8, shoulder=.55, zw=.034, on=('choli',)); bodyonly(s); rings(s, armlet=False, wrists=(.72, .80, .88, .94)); garland(s, 'chain', .05, .0045, s.kit['gold'], .07)
        veil(s, u)
    s.cams = {'half': ((-.90, -3.00, 1.50), (0, -.02, 1.40), 58, .8), 'face': ((-.62, -1.95, 1.60), (0, -.05, 1.560), 90, .8), 'full': ((0, -8, 1.1), (0, 0, .85), 85, .5)}; s.light = dict(k=.70, key=1.4, cards=.40); return finish(s, 1.0)
if __name__ == '__main__': run3(gandhari_real)
