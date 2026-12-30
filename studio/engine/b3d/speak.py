"""A face that talks (Dec 23 2026): real teeth and tongue, Hindi mouth shapes, lip-sync read from the recording itself, blinks and the small movements of a living head.
mouth(s) after face3: teeth, gums, tongue, 13 mouth shapes; beard and down then move with the skin (skinhair).
letters(wav, text): when each letter is spoken (ElevenLabs forced alignment, kept beside the wav as <name>.align.json). Lips(letters, env)(t) -> weights for expr().
Life(...)(t): blinks, glances, nods on the stressed words, breathing."""
from look3 import *
from claim import claim
import json, wave
VIS = ('PP', 'FF', 'DD', 'kk', 'CH', 'SS', 'nn', 'RR', 'aa', 'E', 'I', 'O', 'U'); VN = tuple('viseme_' + v for v in VIS)
def _refs(f):   # which three body points carry each point of a MakeHuman piece, and how much
    L_ = open(f).read().splitlines(); i = next(k for k, l in enumerate(L_) if l.startswith('verts')); I, W = [], []
    for l in L_[i + 1:]:
        p = l.split()
        if len(p) == 1 and p[0].isdigit(): I.append([int(p[0])] * 3); W.append([1, 0, 0])
        elif len(p) >= 6: I.append([int(x) for x in p[:3]]); W.append([float(x) for x in p[3:6]])
        else: break
    return np.array(I), np.array(W)
def _deltas(s, names):
    kb = s.b.data.shape_keys.key_blocks; n = len(s.b.data.vertices); b = np.zeros(n * 3, 'f'); kb[0].data.foreach_get('co', b); out = {}
    for k in names: a = np.zeros(n * 3, 'f'); kb[k].data.foreach_get('co', a); out[k] = (a - b).reshape(-1, 3)
    return out
def mouth(s, tone=(.80, .74, .62)):
    """the mouth from inside. Teeth are a little ivory, never white; gums and tongue dark and wet"""
    drop(s, 'mteeth', 'mtongue'); kb = s.b.data.shape_keys.key_blocks
    for v in VIS:
        if 'viseme_' + v not in kb: TS.load_target(s.b, os.path.join(DATA, 'targets/visemes', 'viseme_%s.target' % v), weight=0.0, name='viseme_' + v)
    D = _deltas(s, FN + VN); s.mouthobjs = []
    for kind, name in (('teeth', 'teeth_base'), ('tongue', 'tongue01')):
        f = asset(kind, name); had = set(bpy.data.objects.keys()); o = HS.add_mhclo_asset(f, s.b, asset_type=kind.capitalize(), subdiv_levels=0) or [x for x in bpy.data.objects if x.name not in had][-1]; o.name = 'm' + kind; I, W = _refs(f); co = np.array([v.co[:] for v in o.data.vertices])
        if not o.data.shape_keys: o.shape_key_add(name='Basis')
        for k in FN + VN: d = (D[k][I] * W[..., None]).sum(1); q = o.shape_key_add(name=k); q.data.foreach_set('co', (co + d).astype('f').ravel()); q.value = 0
        o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); m = bpy.data.materials.new('m' + kind); m.use_nodes = True; nt, N, L = nodes(m); p = nt.nodes['Principled BSDF']; g = [x for x in glob.glob(os.path.join(os.path.dirname(f), '*.png')) if 'thumb' not in x]
        if g:
            t = N('ShaderNodeTexImage'); t.image = img(g[0]); c = N('ShaderNodeMix'); c.data_type = 'RGBA'; c.blend_type = 'MULTIPLY'; c.inputs[0].default_value = 1; L(t.outputs[0], c.inputs[6]); c.inputs[7].default_value = (*(tone if kind == 'teeth' else (.62, .40, .38)), 1); L(c.outputs[2], p.inputs['Base Color'])
        p.inputs['Roughness'].default_value = .16 if kind == 'teeth' else .30; p.inputs['Subsurface Weight'].default_value = .25; p.inputs['Subsurface Scale'].default_value = .002; p.inputs['Subsurface Radius'].default_value = (1, .5, .35); o.data.materials.clear(); o.data.materials.append(m); s.mouthobjs.append(o); s.faceobjs.append(o); s.parts.append(o) if o not in s.parts else None
        z = o.modifiers.new('sub', 'SUBSURF') if kind == 'tongue' else None
        if z: z.levels = 0; z.render_levels = 1
    for o in s.faceobjs:   # the moustache rides on the talking lip
        if o is not s.b and o.name.split('.')[0] in ('rstache',) and VN[0] not in o.data.shape_keys.key_blocks: follow(s, o, VN)
    return skinhair(s)
def skinhair(s, names=('stub', 'fuzz')):   # each beard hair is tied to the exact spot of skin it grows from, so it moves with the jaw and the smile
    from mathutils.interpolate import poly_3d_calc
    F = [p.vertices[:] for p in s.b.data.polygons if all(s.isb[i] for i in p.vertices)]; tr = BVHTree.FromPolygons(s.co, F); s.ridehair = []
    for nm in names:
        o = bpy.data.objects.get(nm)
        if not o: continue
        c = o.data; n = len(c.points); P = np.empty(n * 3, 'f'); c.points.foreach_get('position', P); P = P.reshape(-1, 3); sz = np.array([x.points_length for x in c.curves]); st = np.concatenate([[0], np.cumsum(sz)[:-1]]); I = np.zeros((len(sz), 4), int); W = np.zeros((len(sz), 4), 'f')
        for k, a in enumerate(st):
            h = tr.find_nearest(Vector(P[a])); v = F[h[2]]; w = poly_3d_calc([s.co[i] for i in v], h[0]); I[k, :len(v)] = v; W[k, :len(v)] = w
        s.ridehair.append((o, P.copy(), np.repeat(np.arange(len(sz)), sz), I, W))
    s.kd3 = None; return len(s.ridehair)
def skinmove(s):   # call after expr(): lays the beard and down on the skin of this moment (in the head's own space)
    kb = s.b.data.shape_keys.key_blocks; nm = [k for k in FN + VN + ('lidArcLeft', 'lidArcRight') if k in kb]
    if getattr(s, 'kd3', None) is None: s.kd3 = _deltas(s, nm)
    d = np.zeros((len(s.b.data.vertices), 3), 'f')
    for k in nm:
        if abs(kb[k].value) > 1e-4: d += s.kd3[k] * kb[k].value
    for o, P, own, I, W in s.ridehair: o.data.points.foreach_set('position', (P + (d[I] * W[..., None]).sum(1)[own]).astype('f').ravel()); o.data.update_tag()
# ---- from letters to lips ----
MAT = {'ा': 'aa', 'ि': 'i', 'ी': 'i', 'ु': 'u', 'ू': 'u', 'ृ': 'ri', 'े': 'e', 'ै': 'e', 'ो': 'o', 'ौ': 'o', 'ॉ': 'o', 'ॅ': 'e'}; IND = {'अ': 'a', 'आ': 'aa', 'इ': 'i', 'ई': 'i', 'उ': 'u', 'ऊ': 'u', 'ऋ': 'ri', 'ए': 'e', 'ऐ': 'e', 'ओ': 'o', 'औ': 'o', 'ऑ': 'o'}
CON = {c: k for k, L_ in dict(k='कखगघङक़ख़ग़', c='चछजझशष', s='स', t='तथदधटठडढ', n='नणञ', p='पफबभम', v='व', y='य', r='र', l='लळ', h='ह').items() for c in L_ if c != '़'}
# what the mouth does for each sound: shapes, how strongly it insists (a closed p/b/m always wins), how long it lasts (s)
SND = dict(aa=(dict(aa=.74), 1, .085), a=(dict(aa=.34, E=.12), .8, .060), i=(dict(I=.66), 1, .070), u=(dict(U=.85, O=.18), 1.1, .080), e=(dict(E=.62, aa=.12), 1, .075), o=(dict(O=.80, U=.18), 1.1, .080), ri=(dict(RR=.45, I=.2), 1, .06), p=(dict(PP=.72), 7, .046), f=(dict(FF=.8), 3, .046), v=(dict(FF=.42, U=.28), 1.6, .050),
           t=(dict(DD=.50), 1.2, .045), n=(dict(nn=.45), 1.0, .048), l=(dict(nn=.34, DD=.16), 1.0, .048), r=(dict(RR=.40), .9, .045), k=(dict(kk=.42), .8, .045), s=(dict(SS=.56), 1.5, .052), c=(dict(CH=.60), 1.5, .052), y=(dict(I=.35), .8, .045), h=(dict(aa=.14), .35, .045))
VOW = ('aa', 'a', 'i', 'u', 'e', 'o', 'ri')
def letters(wav, text, root=None):   # when each letter is spoken; one small request, then kept beside the recording
    f = os.path.splitext(wav)[0] + '.align.json'
    if not os.path.exists(f):
        import urllib.request, uuid; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'py')); import localenv
        b = uuid.uuid4().hex; e = lambda s_: s_.encode(); body = e('--%s\r\nContent-Disposition: form-data; name="text"\r\n\r\n%s\r\n--%s\r\nContent-Disposition: form-data; name="file"; filename="a.wav"\r\nContent-Type: audio/wav\r\n\r\n' % (b, text, b)) + open(wav, 'rb').read() + e('\r\n--%s--\r\n' % b); u, h = localenv.eleven('/v1/forced-alignment')
        r = json.load(urllib.request.urlopen(urllib.request.Request(u, data=body, headers={**h, 'Content-Type': 'multipart/form-data; boundary=' + b}, method='POST'), timeout=90)); json.dump(dict(text=text, characters=r['characters']), open(f, 'w'), ensure_ascii=False)
    return json.load(open(f))['characters']
def sounds(chars):
    """Devanagari letters -> [(sound, middle, start, end)], with the unspoken 'a' left out the way Hindi leaves it out (तब = tab, देवराज = devraaj)"""
    W, w = [], []
    for c in chars:
        if '\u0900' <= c['text'] <= '\u0963' or '\u0970' < c['text'] <= '\u097f': w.append(c)
        elif w: W.append(w); w = []
    if w: W.append(w)
    out = []
    for w in W:
        S_ = []; i = 0   # syllables: [consonant, its times, vowel or None, its times, written?]
        while i < len(w):
            c = w[i]['text']; t0, t1 = w[i]['start'], w[i]['end']
            if c in IND: S_.append([None, None, IND[c], (t0, t1), True]); i += 1; continue
            if c in CON:
                k = CON[c]; j = i + 1
                if j < len(w) and w[j]['text'] == '़': k = {'p': 'f', 't': 'r', 'c': 's'}.get(k, k); t1 = w[j]['end']; j += 1
                if j < len(w) and w[j]['text'] in MAT: S_.append([k, (t0, t1), MAT[w[j]['text']], (w[j]['start'], w[j]['end']), True]); i = j + 1; continue
                if j < len(w) and w[j]['text'] == '्': S_.append([k, (t0, w[j]['end']), None, None, True]); i = j + 1; continue
                m = t0 + (t1 - t0) * .5; S_.append([k, (t0, m), 'a', (m, t1), False]); i = j; continue
            i += 1   # nasal dots: the vowel already carries them
        n = len(S_)
        for q in range(n - 1, -1, -1):
            c, tc, v, tv, wr = S_[q]
            if v == 'a' and not wr and n > 1 and (q == n - 1 or (q > 0 and S_[q - 1][2] and S_[q + 1][2] and not (q + 1 == n - 1 and not S_[q + 1][4] and S_[q + 1][2] is None) and S_[q + 1][0])): S_[q] = [c, (tc[0], tv[1]), None, None, wr]
        for c, tc, v, tv, _ in S_:
            if c: out.append((c, sum(tc) / 2, *tc))
            if v: out.append((v, sum(tv) / 2, *tv))
    return out
def loud(wav, step=.01):   # loudness of the voice, 0..~1.2, every 10 ms
    w = wave.open(wav); sr, ch = w.getframerate(), w.getnchannels(); a = np.frombuffer(w.readframes(w.getnframes()), 'i2').astype('f').reshape(-1, ch).mean(1) / 32768; h = int(sr * step); e = np.sqrt((a[:len(a) // h * h].reshape(-1, h) ** 2).mean(1)); k = np.hanning(7); e = np.convolve(e, k / k.sum(), 'same'); return e / (np.percentile(e, 92) + 1e-9)
class Lips:
    def __init__(L_, chars, env=None, start=0.0, end=1e9, lead=.045, force=1.0, open=1.0, jaw=0.0, soft=.018): L_.open, L_.jaw, L_.soft = open, jaw, soft; L_.S = [x for x in sounds(chars) if start <= x[1] <= end]; L_.env = env; L_.lead = lead; L_.force = force
    def raw(L_, t):
        N_ = {}; D_ = .20
        for k, m, a, b in L_.S:
            sh, al, th = SND[k]; th = max(th, (b - a) * .62 if k in VOW else 0); d = al * math.exp(-(abs(t - m) / th) ** 1.7)
            if d < 1e-4: continue
            g = 1.0
            if k in VOW and L_.env is not None: g = .62 + .46 * min(1.15, float(np.interp(m, np.arange(len(L_.env)) * .01, L_.env)))   # a louder vowel opens wider
            D_ += d
            for v, w in sh.items(): N_[v] = N_.get(v, 0) + d * w * g
        return {v: w / D_ for v, w in N_.items()}
    def __call__(L_, t):   # the lips move a moment before the sound. open: how far vowels open (1 = murmur, ~1.6 = clear speech); jaw: how far the jaw drops with them (0-.5), slower than the lips, never through a closed p/b/m
        o = dict.fromkeys(VIS, 0.0); V = dict(aa=1.0, O=.62, E=.55, RR=.35, I=.28, U=.22, kk=.25, nn=.15, DD=.12); q_ = L_.soft
        for q, w in ((-2 * q_, .08), (-q_, .24), (0, .36), (q_, .24), (2 * q_, .08)) if L_.jaw else ((-q_, .25), (0, .5), (q_, .25)):
            for v, x in L_.raw(t + L_.lead + q).items(): o[v] += w * x * L_.force
        r = {'viseme_' + v: min(1.0, x * (L_.open if v in ('aa', 'E', 'I', 'O', 'U') else 1)) for v, x in o.items()}
        if L_.jaw:
            J = 0
            for q, w in ((-.075, .10), (-.05, .15), (-.025, .16), (0, .18), (.025, .16), (.05, .15), (.075, .10)): J += w * sum(V.get(v, 0) * x for v, x in L_.raw(t + L_.lead + q).items())
            r['jawOpen'] = L_.jaw * J * 1.6 * (1 - min(1, o['PP'] / .42) ** 1.5) * (1 - .8 * min(1, o['FF'] / .5))
        return r
# ---- the living head ----
def blinkat(t, T, close=.085, hold=.035, open_=.19):   # lids fall fast and open slowly
    b = 0
    for c in T:
        u = t - c
        if -close < u <= 0: x = 1 + u / close; b = max(b, x * x * (3 - 2 * x))
        elif 0 < u <= hold: b = 1
        elif hold < u < hold + open_: x = 1 - (u - hold) / open_; b = max(b, x * x * (3 - 2 * x))
    return b
class Life:
    """small movements that never stop: breathing, a drifting head, nods on the loud words, glances, blinks"""
    raw_ = os.environ.get('STILL') == 'raw'   # raw = as in the first films; now the head of somebody who stands and speaks drifts slowly and little, and nods with the phrase, not with every syllable
    def __init__(L_, env=None, blinks=(1.2, 4.1), glances=((0, (0, 0)),), seed=0.0, nod=2.0): L_.env, L_.blinks, L_.glances, L_.seed, L_.nod = env, blinks, glances, seed, nod if L_.raw_ else nod * .7; NW_ = 31 if L_.raw_ else 91; L_.slow = None if env is None else np.convolve(env, np.hanning(NW_) / np.hanning(NW_).sum(), 'same')
    def head(L_, t):
        s_ = L_.seed; w = lambda f, p: math.sin(math.tau * f * t + p + s_); e = float(np.interp(t + .02, np.arange(len(L_.slow)) * .01, L_.slow)) if L_.slow is not None else 0
        if not L_.raw_: return (.40 * w(.15, 0) + L_.nod * e, .35 * w(.12, 2.1), .50 * w(.10, .7))
        return (.55 * w(.21, 0) + .30 * w(.47, 1.3) + L_.nod * e, .50 * w(.17, 2.1) + .25 * w(.39, .4) + .5 * e * w(.31, .9), .75 * w(.13, .7) + .35 * w(.33, 2.6))
    def breath(L_, t): return math.sin(math.tau * t / 3.6 + L_.seed)
    def eyes(L_, t):   # the eyes jump, then rest
        a = L_.glances[0][1]
        for (t0, p), nx in zip(L_.glances, list(L_.glances[1:]) + [(1e9, None)]):
            if t >= t0: x = min(1, (t - t0) / .045); a = tuple(q + (r - q) * x for q, r in zip(a, p)); a = p if x >= 1 else a
        return a
def perform3(s, t, look, lips=None, life=None, yaw=((0, 8),), head=((0, (2.5, 1.5, -16)),), lean=((0, 0),), face={}, left='belt', arms=None, shake=((0, 0),), body=None):
    """one moment of a realistic figure. Tracks as in acting.perform; `head` and `yaw` in degrees; `look` = the world point he looks at"""
    away_ = [] if os.environ.get('SLOWPOSE') else [o for o in list(bpy.context.view_layer.objects) if o and o is not s.rig and not o.hide_viewport and o.type in ('MESH', 'CURVES')]; [setattr(o, 'hide_viewport', True) for o in away_]   # while the bones turn only the skeleton is worked out (0.6 ms instead of 40 a step, Dec 27 2026)
    from acting import track; L_ = life or Life(); y = track(yaw, t); h = track(head, t); sk = track(shake, t); wv = sk * (.5 + .5 * math.sin(math.tau * 3.7 * t)) ** 1.4   # `shake` 0-1: the shoulders and chest of a laugh
    n = L_.head(t); br = L_.breath(t); king(s, yaw=y, left=left, head=(h[0] + n[0], h[1] + n[1], h[2] + n[2] - y)); s.turn('spine03', track(lean, t), 0, 0); s.turn('spine01', .35 * br - 1.1 * wv, 0, 0)
    if body: body(s, t)   # walking legs (cine3.Actor)
    for q, S_ in ((1, 'L'), (-1, 'R')):
        if 'shoulder01.' + S_ in s.rig.pose.bones: s.turn('shoulder01.' + S_, 0, -q * (.45 * br + 3.2 * wv), 0)
    if arms:   # gestures by name (acting.G): {'R': [(0, 'low'), (1.2, 'explain')], 'L': ...}; an arm without a track keeps its standing pose
        from acting import G, palm; Rz = Matrix.Rotation(math.radians(y), 3, 'Z')
        for q, S_ in ((1, 'L'), (-1, 'R')):
            if S_ not in arms: continue
            u, l, w, p_, c = track(arms[S_], t, lambda n: G[n] if isinstance(n, str) else n); f = lambda v, e=0.0: Rz @ Vector((q * v[0], v[1], v[2] + e)); s.aim('upperarm01.' + S_, f(u, .012 * br)); s.aim('lowerarm01.' + S_, f(l, .02 * br)); s.aim('wrist.' + S_, f(w)); palm(s, S_, f(p_)); curl(s, S_, c)
    cfg = getattr(s, 'facecfg', {}).get('look', {}); F = {**dict(mouthSmile=.26, cheekSquint=0, eyeSquint=.10, browDown=.14, eyeBlink=-.18, jawOpen=0, browInnerUp=0, browOuterUp=0), **cfg}; F.update({k: track(v, t) for k, v in face.items()}); b = blinkat(t, L_.blinks); F.update({k: F[k] * (1 - b) + b for k in ('eyeBlink', 'eyeBlinkLeft', 'eyeBlinkRight') if k in F})   # a feeling sets each eye by itself: both must still blink
    F['jawOpen'] = F.get('jawOpen', 0) * (1 - .28 * sk + .56 * wv)
    own = F.get('jawOpen', 0) * track(getattr(L_, 'free', None) or ((0, 0.0),), t)   # life.free 1 = a laugh or a sigh before (after) the words may open the mouth by itself
    F.update(lips(t) if lips else dict.fromkeys(VN, 0.0)); F['jawOpen'] = max(F.get('jawOpen', 0), own)   # silent = no word shape at all: without this the lips keep the last word of whatever shot was rendered before (M22R, Dec 24 2026)
    if lips and L_.slow is not None:   # the brows lift a little with the stressed words, a moment before the sound
        e = .20 * float(np.interp(t + .08, np.arange(len(L_.slow)) * .01, L_.slow)) - .07
        for k in ('browInnerUp', 'browOuterUp', 'browOuterUpLeft', 'browOuterUpRight'):
            if k in F: F[k] = max(0, F[k] + e)
    [setattr(o, 'hide_viewport', False) for o in away_]; expr(s, **F); dx, dz = L_.eyes(t); P = Vector(look); side_ = Vector((P.y, -P.x, 0)).normalized(); gaze(s, P + side_ * dx + Vector((0, 0, dz)), tell=False); stick(s); skinmove(s) if getattr(s, 'ridehair', None) else None; hairs(s, s.hm); armhair(s, s.hm); setattr(s.hair, 'hide_render', True) if getattr(s, 'hair', None) else None; dress(s)
def dress(s): [x.data.materials.__setitem__(0, s.fm) for x in bpy.data.objects if x.name.split('.')[0] in ('h_rstache', 'h_rbrow', 'stub')]
def light3(s):   # posing needs only the skeleton and the hair guides; everything else is worked out once, at render time
    for o in [x for x in bpy.data.objects if x.type == 'MESH']:
        if o.name.split('.')[0] in SPLIT: continue
        for m in o.modifiers: m.show_viewport = False
def headbox(s, w, h):   # HEADBOX=1: only the head is rendered again (hair, crown or face changed after the film was made); headfix.py lays it into the finished picture
    from bpy_extras.object_utils import world_to_camera_view as W; sc = bpy.context.scene; r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; bpy.context.view_layer.update(); e = s.j('l-eye'); M = s.rig.matrix_world @ s.rig.pose.bones['head'].matrix @ s.rig.data.bones['head'].matrix_local.inverted(); Q = [W(sc, sc.camera, M @ Vector((x, y, e.z + z))) for x in ((-.065, .065) if os.environ['HEADBOX'] == 'mouth' else (-.13, .13)) for y in (-.15, -.03 if os.environ['HEADBOX'] == 'mouth' else .13) for z in ((-.135, -.025) if os.environ['HEADBOX'] == 'mouth' else (-.14, .17))]   # HEADBOX=mouth: only lips and chin
    c = lambda v, n: int(min(n, max(0, v))); x0, x1 = c(min(q.x for q in Q) * w - 28, w - 8), c(max(q.x for q in Q) * w + 28, w); y0, y1 = c(min(q.y for q in Q) * h - 28, h - 8), c(max(q.y for q in Q) * h + 28, h); x1, y1 = max(x1, x0 + 8), max(y1, y0 + 8)
    r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0 / w, x1 / w, y0 / h, y1 / h; return x0, x1, h - y1, h - y0   # rows counted from the top, as in the picture
def mine(i):
    if os.environ.get('ONLY'): return i in [int(x) for x in os.environ['ONLY'].split(',')]   # ONLY=18,30,42: exactly these pictures (a test)
    p = os.environ.get('PART'); r = [int(x) for x in os.environ.get('FRAMES', '0-999999').split('-')]; return r[0] <= i <= r[1] and (not p or i % int(p.split('/')[1]) == int(p.split('/')[0]))   # FRAMES=70-130: only these pictures (a repair). PART=2/5: this machine renders every fifth frame, from frame 2
def queue3(s, act, n, fps, cam, d, w=720, h=1280, spl=5):
    """renders act(s, t) as frames d/0000.png...; coarse to fine, so a rough film can be watched early; any number of workers share the list (a .lock file claims a frame)"""
    import time as _t; from base import device; dev = device(); os.makedirs(d, exist_ok=True); light3(s); sc = bpy.context.scene; c = sc.cycles; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type == 'CAMERA']; cm = camera(*cam); cm.data.dof.use_dof = False; os.environ.pop('CROP', None); order = sorted(range(n), key=lambda i: (next(k for k, q in enumerate((8, 4, 2, 1)) if i % q == 0), i))
    for i in order:
        f = os.path.join(d, '%04d' % i)
        if not mine(i) or os.path.exists(f + '.png') or os.path.exists(d + '/STOP'): continue
        if not claim(f): continue
        t0 = _t.time(); act(s, i / fps); os.environ.get('HEADBOX') and open(d + '/box.txt', 'a').write('%d %d %d %d %d\n' % (i, *headbox(s, w, h))); t1 = _t.time(); sc.render.engine = 'CYCLES'; c.device = dev; c.samples = spl; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'; c.denoising_use_gpu = dev == 'GPU'; c.max_bounces = 5; c.transparent_max_bounces = 16; sc.render.film_transparent = True; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .25; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100; sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_depth = '16'; sc.render.filepath = f + '.tmp.png'; bpy.ops.render.render(write_still=True); os.rename(f + '.tmp.png', f + '.png'); os.remove(f + '.lock'); open(os.path.join(d, 'log.txt'), 'a').write('%d pose %.1f picture %.1f\n' % (i, t1 - t0, _t.time() - t1))
def ready(s, who):   # everything a moving figure needs, in the right order
    import bake3; face3(s); cloth3(s); goldsmith(s); bake3.quick(s, who); reset(s); expr(s, eyeBlink=0, eyeSquint=0, mouthSmile=0, cheekSquint=0, browDown=0); mouth(s); s.fm = hairmat(*getattr(s, 'facecfg', {}).get('beardcol', (.88, .30, .32))); s.fm.name = 'facehair'
