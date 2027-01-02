"""Every person of M23, each built from his OWN file in the 3D cast library (cast/people3d/<who>.json, engine/b3d/castlib.py). python3 people_real.py <name> face|half|full|side|back out.png height samples   (transparent picture; HEAD=1 = no clothes, quicker)"""
import sys, os, json; ARGV = sys.argv[:]; sys.argv = sys.argv[:1]
from real import *
from look3 import *
from props3 import *
import castlib
def hidebeads(s):   # under long loose hair nobody sees the beads at his back: taken away there, or one or two prick through the hair
    import bmesh; sh = s.j('l-shoulder')
    for o in [o for o in s.parts if o.name.split('.')[0] in ('mala', 'mala2')]:
        b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.y > sh.y + .015 and abs(v.co.x) < abs(sh.x) * .95], context='VERTS'); b.to_mesh(o.data); b.free()
def person(w):
    d_ = castlib.get(w); q, F = d_['sheet'], d_['face']; hd = q['head']; crowned = hd in ('sun3', 'mukut', 'low', 'steps', 'leaf'); loose = hd == 'loose'; maned = crowned or loose; king = crowned or hd in ('turban', 'band'); strong = q['m']['muscle'] > .8; calm_legs = [('legs/l-lowerleg-muscle-decr', .6), ('legs/r-lowerleg-muscle-decr', .6), ('legs/l-upperleg-muscle-decr', .3), ('legs/r-upperleg-muscle-decr', .3)]; armed = w == 'dhrishtadyumna'
    B_ = q.get('build')   # his own build (owner, Dec 26 2026: Arjuna looked like a bodybuilder): how strong the V shape, the shoulders, the stomach and the muscle lines are
    extra = [(k, v) for k, v in (('torso/torso-vshape-incr', B_['v']), ('LR:arms/{}-upperarm-shoulder-muscle-incr', B_['shoulder']), ('stomach/stomach-tone-incr', B_['stomach'])) if v] + [tuple(x) for x in B_.get('more', [])] if B_ else [('torso/torso-vshape-incr', .55), ('LR:arms/{}-upperarm-shoulder-muscle-incr', .5), ('stomach/stomach-tone-incr', .5)] if strong else [('stomach/stomach-pregnant-incr', .25)] if q['m']['weight'] > .7 else []
    extra = extra + calm_legs if q['m']['muscle'] > .5 else extra
    s = Body(q['m'], F + extra, tone=q['tone'], keep=.8, brow='eyebrow006', stubble=0.0, **(dict(hair='long01') if maned else {})); s.browfit = {k: q['brow'][k] for k in ('arch', 'tilt', 'wide')}; s.crownz = .053; s.fuller = 1.08; bald = hd in ('tuft', 'fringe')
    if armed: s.zsolid = True; s.engrave = {'plate': (.86, .0020), 'yoke': (.70, .0015)}; s.padstep = .0014
    if bald: s.hl = (.30,) * 8 if hd == 'tuft' else (.30, .30, .30, .10, .020, .010, -.040, -.075); s.hln = 1500 if hd == 'tuft' else 9000
    if strong: slim(s, .0025)
    e = s.co[13360]; soften(s, [(e.x + .004, e.y, e.z - .011), (e.x + .012, e.y, e.z - .014)], r=.008); ((muscles(s, B_['lines']) if B_['lines'] else None) if B_ else muscles(s, 1.5) if strong and not armed else None); seat(s); fold(s, **(dict(hang=.0018, down=.0020) if q['age'] > 1.1 else {})); fit(s); aperture(s); facemm(s)
    s.evencloth = q.get('evencloth', 0)
    s.facecfg = dict(brow=dict(n=q['brow']['n']), stache=q['stache'], beard=q['beard'], hair=dict(wave=q.get('wave', 1.8), long=q.get('hairlong', .85), wisps=q.get('wisps', 12), **(dict(sink=.016, back=q.get('hairback', 0)) if loose else {})) if maned else None, haircol=q['hc'], beardcol=q['hc'], iris=dict(zip(('dark', 'mid', 'warm'), q['iris'])), look=q['look'])
    tuck(s) if maned else None; skin(s, tone=q['tone'], red=.07, oil=.22, lipc=(.76, .49, .48), **{k: q[k] for k in ('tex', 'keep') if q.get(k)}); detail(s, seed=q.get('seed', 1), age=q['age'], shade=q.get('shade', .35 + .3 * min(1, q['age']))); deepen(s); eyes(s); kit(s, **(dict(hair='#e8e2d6') if q['hc'] == (.03, .05, .30) else {})); (kajal(s) if king or w.startswith('arjuna') or q.get('kajal') else None); wet(s); jewels(s); d, b, u = q.get('cloth', ('#f2ead8', '#c9a86a', '#f4ecdc'))
    if not os.environ.get('HEAD'):
        if armed: kavacha(s, '#7a1c0c', None, 'scroll'); under(s)
        dhoti(s, d, b, .12, king); waist(s, u, belt=king, tails=False); s.zw = {} if king else {'fan': 0, 'tail': 0}
        drape3(s, u, **(dict(w=.235, zw=.050, off=.017, on=('plate', 'yoke', 'pad', 'rim', 'curl', 'boss', 'lame', 'belt1', 'rivet')) if armed else dict(w=.20) if king else dict(w=.17, zw=0, **({'deep': q['deep']} if 'deep' in q else {})))); (rings(s) if king and not armed else None)
    if king and not armed: garland(s, 'pearls', .02, .005, s.kit['pearl'], .07); garland(s, 'chain', .12, .006, s.kit['gold'], .09)
    elif not king:
        seed = rudraksha()
        if w != 'arcaka': garland(s, 'mala', .09, .0060 if loose else .0074, seed, .085, 1.8)
        if w.startswith('arjuna') or w == 'tapasvi': garland(s, 'mala2', .19, .0080, seed, .10, 1.8)
    if loose: hidebeads(s)
    if crowned: crown(s, hd); locks(s); temple(s)
    if loose: s.crownz = .078; s.zb = s.j('l-eye').z + s.crownz; half = q.get('half') and not os.environ.get('OPEN'); s.parted = 0 if half else 1; s.facecfg['lockwave'] = q.get('lockwave', 1.0); locks(s); temple(s)   # long open hair, no crown: parted in the middle, or half of it tied up in a knot (Ashwatthama)
    if loose and half: elder3(s, r=q.get('knot', .028), long=0, dens=q.get('ldens', 16), fine=q.get('lfine', .0009), soft=q.get('lsoft', .011), jit=q.get('ljit', .011), hl=q.get('hl', (.061, .066, .060, .046, .036, .036, .040, .046)), at=(0, *(q['swept'] if 'swept' in q and not os.environ.get('KNOT') else (.026, .10)))); s.hl, s.hln = (.086, .092, .084, .046, .008, .010, -.04, -.075), 9000; s.knotted = 1   # knotted: no second hair on top (real.tophair) in a film's moment()
    if q.get('gem') and not os.environ.get('NOGEM'): mani3(s, **q['gem'])
    if q.get('longbeard'): elder3(s, long=q['longbeard'], n=2600, only=True)   # Bhishma: a crown and a long white beard
    if hd in ('turban',): turban3(s, q['turban'], knot=-1 if w in ('shakuni', 'virata') else 1)
    if hd == 'band': turban3(s, '#c9a24a', band=True); elder3(s, r=.018, long=0, hl=(.080, .082, .076, .046, .010, .010, -.04, -.075), at=(0, .035, .2))
    if hd == 'knot': elder3(s, r=q.get('knot', .030), long=0, dens=q.get('dens', 16), fine=.0011, hl=q.get('hl', (.054, .057, .057, .040, .010, .006, -.040, -.075)))
    if hd == 'sideknot': elder3(s, r=.032, long=0, dens=12, fine=.0012, hl=(.070, .070, .060, .036, .006, .004, -.040, -.075), at=(.045, -.055, .15))
    if hd == 'sage': elder3(s, r=.040, long=.24, dens=8, fine=.0022, hl=(.066, .070, .066, .044, .008, .006, -.04, -.075))
    if hd == 'tuft': elder3(s, r=.012, long=0, dens=10, fine=.0012, hl=(.30, .30, .30, .30, .30, .30, .062, .045), at=(0, .050, -.6))
    if king: earrings(s, 'drop' if w in ('dhrishtadyumna', 'shalya', 'virata', 'sudakshina') else 'sun')
    if w.startswith('arjuna') or w in ('vipra', 'tapasvi') or q.get('ash'): tripundra3(s)
    elif w == 'arcaka': urdhva3(s)
    elif crowned: tilak_real(s, r=.0050)
    (moustache_real(s) if q['stache'] else None); brows(s); s.eyebrows.hide_render = True; return finish(s, 1.0)
def picture(w, view, out, h, spl):
    import time; T = time.time(); clear(); s = person(w); face3(s); cloth3(s); goldsmith(s); ez = s.j('l-eye').z; full = view == 'full'; r = .5 if full else .8
    l, a, f = {'face': ((-.50, -2.15, ez + .03), (0, -.05, ez + .012), 104), 'half': ((-.80, -3.2, ez - .16), (0, -.02, ez - .21), 60), 'full': ((0, -8, 1.3), (0, 0, 1.03), 85), 'side': ((-2.6, -.30, ez - .02), (0, -.02, ez - .06), 80), 'back': ((.9, 3.0, ez - .05), (0, 0, ez - .16), 66)}[view]
    if full:   # the legs under the cloth are never seen: hide them, so no calf comes through the dhoti
        g_ = s.b.vertex_groups.new(name='underdhoti'); g_.add([i for i, p in enumerate(s.co) if .24 < p.z < s.top - .10 and s.isb[i] and abs(p.x) < .30 and s.kit['arm'](i) < .05], 1, 'REPLACE'); md = s.b.modifiers.new('underdhoti', 'MASK'); md.vertex_group = 'underdhoti'; md.invert_vertex_group = True; s.b.modifiers.move(len(s.b.modifiers) - 1, 0)
    pose3(s, (-.5, -2.15, ez + .03) if view in ('side', 'back') else l, yaw=castlib.get(w)['sheet'].get('yaw', 0) if full else 8); place(k=.62, key=1.5, rim=.75, cards=.25); camera(l, a, f)
    if os.environ.get('MODEL'): bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.environ['MODEL']), compress=True, copy=True)   # the finished 3D model itself, opens in Blender
    shoot(out, int(h * r), h, spl); print('person', w, '%.0f s' % (time.time() - T), flush=True)
if __name__ == '__main__': picture(ARGV[1], ARGV[2], ARGV[3], int(ARGV[4]), int(ARGV[5]))
