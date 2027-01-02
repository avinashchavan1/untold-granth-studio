"""Tool for the 3D cast library (engine/b3d/castlib.py). OWNER'S HARD RULE: every person on screen has a face of his own, the crowd too; nobody borrows another person's sheet. A chosen person is locked and used again in every later film.
The people live in cast/people3d/<who>.json, not here. Looks come from the text first, then the man's homeland, then how TV versions type him (age, hair, headgear only; never an actor's face): research/M23_faces.md
sheet: g = goals in mm for facefit (what differs from the average Indian man), b = shapes that give the head its character, m = body, then colours, hair, beard, headgear, cloth.
python3 faces.py solve <who...>   (drafts only; a locked face refuses)      python3 faces.py part <n>   (new crowd people for all who are too alike)"""
import sys, os, json; import castlib as C; SERIES = os.environ.get('SERIES', 'untold-mahabharata')
B = lambda age, muscle, weight, height, cauc=.80, afr=.20, asia=0.0, prop=.88: dict(gender=1.0, age=age, muscle=muscle, weight=weight, proportions=prop, height=height, cupsize=.5, firmness=.5, race=dict(asian=asia, caucasian=cauc, african=afr))
BLACK, GREY, WHITE, BROWN = (1.0, .06, .24), (1.0, .05, .28, .62), (.03, .05, .30), (.86, .34, .28)
DARK, HONEY, HAZEL = (((.010, .0036, .0015), (.060, .019, .005), (.150, .052, .013)), ((.016, .006, .002), (.120, .050, .010), (.330, .150, .030)), ((.012, .009, .004), (.085, .070, .025), (.210, .180, .070)))
def crowd(n_kings, n_vipras, P, apart=2.0, seed=5):
    """the guests on the steps: every one a new person (own measurements, head shape, age, build, skin, brows, beard, headgear, cloth). A new sheet is kept only when it lies `apart` from every other"""
    import random; R = random.Random(seed); U = R.uniform; out = {}
    LIM = dict(faceW=(124, 149, 2.0), jawW=(91, 122, 2.5), faceH=(107, 134, 2.0), noseW=(32, 41, 1.0), noseH=(45, 60, 1.0), tip=(16, 25, 1.0), eyeW=(33.5, 40.5, 1.0), gap=(26.5, 34, 1.0), eyeH=(8.8, 13.8, .6), tilt=(-2, 6.5, 1.5), mouthW=(46, 59, 1.0), chin=(41, 58, 1.5), bridge=(11, 18, 1.0))
    mean = lambda q: {k: q['g'].get(k, (dict(faceW=136, jawW=106, faceH=122, noseW=36, noseH=53, tip=19, eyeW=37.5, gap=28.4, eyeH=12.4, tilt=3.6, mouthW=52, chin=49, bridge=15.5)[k],))[0] for k in LIM}; seen = [mean(q) for q in P]
    HEADS = ('head/head-oval', 'head/head-round', 'head/head-square', 'head/head-rectangular', 'head/head-triangular', 'head/head-invertedtriangular', 'head/head-diamond'); EXTRA = ('nose/nose-hump-incr', 'nose/nose-greek-incr', 'nose/nose-curve-convex', 'nose/nose-point-down', 'nose/nose-point-width-incr', 'chin/chin-prominent-incr', 'chin/chin-cleft-incr', 'LR:cheek/{}-cheek-bones-incr', 'LR:cheek/{}-cheek-volume-incr', 'LR:cheek/{}-cheek-volume-decr', 'LR:ears/{}-ear-scale-incr', 'LR:ears/{}-ear-wing-incr', 'forehead/forehead-temple-decr')
    TONES = ('#74503a', '#7a5438', '#7e5a42', '#7e5638', '#86603f', '#8c6040', '#8f6646', '#966a48', '#9a6e50', '#a0765a'); COL = ('#a8182c', '#1f55a8', '#1d7a56', '#e88a1c', '#5a1a5e', '#0e5a5a', '#c8441a', '#f0d9a0', '#7a1c1c', '#22342e', '#c9a24a', '#d8d0b8', '#2c5c9c', '#8c2a5a', '#e6c05a', '#4a5a1c')
    for k in range(n_kings + n_vipras):
        king = k < n_kings
        for _ in range(4000):
            g = {a: U(lo, hi) for a, (lo, hi, st) in LIM.items()}; g['jawW'] = max(91, min(122, g['faceW'] * U(.72, .83)))
            if min((sum(((g[a] - o[a]) / LIM[a][2]) ** 2 for a in LIM) / len(LIM)) ** .5 for o in seen) >= apart: break
        seen.append(g); a = R.choice((.42, .48, .52, .57, .62, .68, .74, .80, .86)); old = a > .7; hc = BLACK if a < .6 else R.choice((BLACK, GREY)) if a < .72 else R.choice((GREY, WHITE)); beard = R.choice((None, None, 'line', 'short', 'full')); fuzz_ = dict(line=dict(n=24000, lo=.0015, hi=.004, k=.7), short=dict(n=50000, lo=.003, hi=.007, k=1.0), full=dict(n=60000, lo=.006, hi=.020, k=1.1)).get(beard)
        st = None if beard is None and R.random() < .35 else dict(n=int(U(800, 2200)), thick=U(.8, 1.7), reach=U(.003, .024), lift=U(-.016, .011), curl=R.choice((0, 0, .5, 1.2)), groove=U(.1, .8)); hd = R.choice(('turban', 'turban', 'turban', 'low', 'mukut', 'steps', 'leaf', 'sun3')) if king else R.choice(('knot', 'sideknot', 'sage', 'tuft', 'fringe') if a > .55 else ('knot', 'sideknot', 'tuft'))
        if hd == 'sage': st = st or dict(n=1500, thick=1.2, reach=.018, lift=-.018, curl=0, groove=.3); fuzz_ = dict(n=46000, lo=.003, hi=.008, k=1.0)
        wt = U(.28, .80); b = {R.choice(HEADS): U(.25, .6)}; [b.__setitem__(e, U(.3, .75)) for e in R.sample(EXTRA, 3)]; (b.update({'head/head-age-incr': U(.2, .6)}) if old else None); (b.update({'neck/neck-double-incr': .5}) if wt > .66 else None); afr = U(.03, .20)   # owner, Dec 26 2026: everybody must read as Indian (Arjuna had .28, the darkest skin and full lips, and did not)
        out['%s%02d' % (('raja', 'vipra')[not king], k + 1 if king else k + 1 - n_kings)] = dict(m=B(a, U(.35, .95) if king else U(.3, .65), wt, U(.44, .72), 1 - afr, afr, prop=U(.55, .95)), g={x: (round(v, 1), max(.4, LIM[x][2] * .5)) for x, v in g.items()}, b=b, tone=R.choice(TONES), iris=R.choice((DARK, DARK, DARK, HONEY)), brow=dict(arch=U(.1, 1.3), tilt=U(-.003, .006), wide=U(.75, 1.45), n=int(U(700, 1600))), stache=st, beard=fuzz_, hc=hc, head=hd, wave=U(1, 2.6), yaw=U(-16, 16),
            cloth=(R.choice(COL), R.choice(('#e0a82c', '#b88a2c', '#e8dcc0', '#a8182c')), R.choice(COL)) if king else (R.choice(('#f2ead8', '#f4ecdc', '#efe2c6', '#e8a01e', '#d8620e')), R.choice(('#a83e08', '#c9a86a', '#1d7a56', '#a8182c')), R.choice(('#f4ecdc', '#e8a01e', '#e87a1c', '#d8620e', '#f2ead8'))), age=0.1 if a < .5 else .5 if a < .65 else 1.0 if a < .78 else 1.5, look=dict(eyeSquint=U(0, .3), mouthSmile=U(0, .4), browDown=U(0, .3)), **(dict(turban=R.choice(COL)) if hd == 'turban' else {}))
    return out
if __name__ == '__main__':
    ASK = sys.argv[1:]; sys.argv = sys.argv[:1]; import time; T0 = time.time(); from facefit import *; import facefit, castlib as C
    def settle(sheet): clear(); o = solve(sheet['g'], sheet['m'], sheet.get('b', {}), show=False, cap=dict(sheet.get('cap', {}))); return o, facefit.solve.last
    if ASK[0] == 'solve':
        for w in ASK[1:]:
            d = json.load(open(C.find(w, SERIES)))
            if d.get('lock'): print(w, 'is locked: skipped', flush=True); continue
            d['face'], d['mm'] = settle(C.tup(d['sheet'])); C.put(SERIES, w, d); print('solved', w, flush=True)
    else:   # one pass: whoever is closer than 2.0 to somebody already kept gets a new sheet, until his MEASURED face is apart from all
        D = C.everyone(SERIES); keep = {w: d for w, d in D.items() if d.get('kind') != 'crowd'}; todo = []
        for w, d in D.items():
            if w in keep: continue
            if min(C.apart(d['mm'], o['mm']) for o in keep.values()) >= 2.0: keep[w] = d
            else: todo.append(w)
        print('to draw again:', len(todo), flush=True)
        for n, w in enumerate(todo):
            for tr in range(40):
                king = w[0] == 'r'; sh = list(crowd(int(king), int(not king), [o['sheet'] for o in keep.values() if o.get('sheet')], 2.2 if tr < 25 else 2.0, int(ASK[1]) * 100000 + n * 100 + tr).values())[0]; f, mm = settle(sh); r = min(C.apart(mm, o['mm']) for o in keep.values())
                if r >= 2.0: d = {**D[w], 'sheet': sh, 'face': f, 'mm': mm}; C.put(SERIES, w, d); keep[w] = d; print('new', w, 'after', tr + 1, 'closest %.2f' % r, '%.0f s' % (time.time() - T0), flush=True); break
            else: print('NOT FOUND', w, flush=True)
