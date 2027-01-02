# a real Indian cobra (owner, Jan 2 2027: "make snake very very real"): a swept body with its own back and belly, overlapping scales worked out pixel by pixel,
# wide belly plates, a thin ribbed hood with the bands of its throat, a true head (jaw, lips, eyes under a brow, nostrils, forked tongue)
from eye3 import *
from wear import *
import bpy, math, numpy as np
from mathutils import Vector

ease = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, 'f') - a) / (b - a), 0, 1))
unit = lambda v: v / np.maximum(1e-9, np.linalg.norm(v, axis=-1, keepdims=True))

def material():
    m = bpy.data.materials.new('cobra'); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes.new, nt.links.new; p = nt.nodes['Principled BSDF']
    M = lambda op, a, b=None, c=None, clamp=False: _m(N, L, op, a, b, c, clamp)
    def at(n): a = N('ShaderNodeAttribute'); a.attribute_name = n; return a
    st = lambda v, lo, hi: (lambda t: M('MULTIPLY', M('MULTIPLY', t, t), M('MULTIPLY_ADD', t, -2.0, 3.0)))(M('DIVIDE', M('SUBTRACT', v, lo), hi - lo, clamp=True))
    a = at('sn'); x = N('ShaderNodeSeparateXYZ'); L(a.outputs['Vector'], x.inputs[0]); u, v, belly = x.outputs; b = at('sk'); y = N('ShaderNodeSeparateXYZ'); L(b.outputs['Vector'], y.inputs[0]); head, dark, wing = y.outputs
    # the back: diamonds in slanting rows; each scale rises toward its free end (toward the tail) and drops to the next
    i, j = M('ADD', u, v), M('SUBTRACT', u, v); fi, fj = M('FRACT', i), M('FRACT', j); e = M('MINIMUM', M('MINIMUM', fi, M('SUBTRACT', 1.0, fi)), M('MINIMUM', fj, M('SUBTRACT', 1.0, fj))); t = M('MULTIPLY', M('ADD', fi, fj), .5)
    edge = st(e, .0, .20); hb = M('MULTIPLY', edge, M('MULTIPLY_ADD', t, -.55, 1.0)); cb = N('ShaderNodeCombineXYZ'); L(M('FLOOR', i), cb.inputs[0]); L(M('FLOOR', j), cb.inputs[1]); wn = N('ShaderNodeTexWhiteNoise'); wn.noise_dimensions = '2D'; L(cb.outputs[0], wn.inputs['Vector'])
    # the belly: one wide plate after another
    fb = M('FRACT', M('MULTIPLY', u, .80)); eb = M('MULTIPLY', st(fb, .0, .14), M('SUBTRACT', 1.0, st(fb, .93, 1.0))); hv = M('MULTIPLY', eb, M('MULTIPLY_ADD', fb, -.5, 1.0))
    # the head: large smooth shields, the same left and right
    hp = at('sh'); vo = N('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 1; L(hp.outputs['Vector'], vo.inputs['Vector']); eh = st(vo.outputs['Distance'], .0, .07)
    mix = lambda f, a_, b_: M('ADD', M('MULTIPLY', a_, M('SUBTRACT', 1.0, f)), M('MULTIPLY', b_, f))
    H = mix(belly, hb, hv); H = mix(head, H, M('MULTIPLY', eh, .45)); E = mix(belly, edge, M('MULTIPLY_ADD', eb, .5, .5)); E = mix(head, E, M('MULTIPLY_ADD', eh, .45, .55))
    fine = N('ShaderNodeTexNoise'); fine.inputs['Scale'].default_value = 420; fine.inputs['Detail'].default_value = 3; g = N('ShaderNodeNewGeometry'); tc = N('ShaderNodeTexCoord'); L(tc.outputs['Object'], fine.inputs['Vector'])
    c = at('sc'); k = M('MULTIPLY', M('MULTIPLY', M('MULTIPLY_ADD', E, .52, .48), M('MULTIPLY_ADD', M('MULTIPLY', t, M('SUBTRACT', 1.0, belly)), -.42, 1.16)), M('MULTIPLY_ADD', wn.outputs['Value'], .30, .84)); k = M('MULTIPLY', k, M('MULTIPLY_ADD', fine.outputs[0], .30, .86)); k = M('MULTIPLY', k, M('SUBTRACT', 1.0, M('MULTIPLY', dark, .93)))
    mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; L(c.outputs['Color'], mx.inputs[6]); g3 = N('ShaderNodeCombineColor'); [L(k, g3.inputs[q]) for q in range(3)]; L(g3.outputs[0], mx.inputs[7]); L(mx.outputs[2], p.inputs['Base Color'])
    L(M('ADD', M('MULTIPLY_ADD', E, -.20, .50), M('MULTIPLY', fine.outputs[0], .12)), p.inputs['Roughness']); p.inputs['Specular IOR Level'].default_value = .5; p.inputs['Coat Weight'].default_value = .18; p.inputs['Coat Roughness'].default_value = .22
    p.inputs['Subsurface Weight'].default_value = .06; p.inputs['Subsurface Radius'].default_value = (.004, .002, .001)
    bp = N('ShaderNodeBump'); bp.inputs['Distance'].default_value = .00085; bp.inputs['Strength'].default_value = .95; L(H, bp.inputs['Height']); L(bp.outputs[0], p.inputs['Normal']); return m

def _m(N, L, op, a, b, c, clamp):
    n = N('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: L(v, n.inputs[i])
    return n.outputs[0]

def cobra(s, path, back, R=.0135, hood=.045, hoodlen=.105, headlen=.047, nn=112, rigid=True, tongue=True):
    """path: points tail -> snout (m); back: the direction of its back at each of them. The last `headlen` is the head, before it the hood."""
    P, B = np.array([tuple(q) for q in path], float), unit(np.array([tuple(q) for q in back], float)); n0 = 900; tt = np.linspace(0, len(P) - 1, n0); Q = smooth(P, n0); D = np.stack([np.interp(tt, range(len(P)), B[:, c]) for c in range(3)], 1)
    L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; T_ = L_[-1]; h0 = T_ - headlen; d0 = h0 - hoodlen; ss = np.unique(np.r_[np.arange(0, d0 - .01, .0024), np.arange(d0 - .01, h0, .0011), np.arange(h0, T_ - .006, .0006), T_ - .006 * (1 - np.sin(np.linspace(0, math.pi / 2, 22)))]); K = len(ss)
    def re(A, sm):
        X = np.stack([np.interp(ss, L_, A[:, c]) for c in range(3)], 1); g = np.linspace(0, T_, 1400); Y = np.stack([np.interp(g, L_, A[:, c]) for c in range(3)], 1); r = int(sm / T_ * 1400); w = np.hanning(2 * r + 3)[1:-1]; w /= w.sum(); Y = np.stack([np.convolve(np.pad(Y[:, c], len(w) // 2, 'reflect', reflect_type='odd'), w, 'valid') for c in range(3)], 1); return np.stack([np.interp(ss, g, Y[:, c]) for c in range(3)], 1)
    C = re(Q, .012); D = re(D, .030); T = unit(np.gradient(C, ss, axis=0)); D = unit(D - T * (D * T).sum(1, keepdims=True)); W = np.cross(T, D)   # T forward, D back, W to its side
    h = np.clip((ss - h0) / headlen, 0, 1); q = np.clip((ss - d0) / hoodlen, 0, 1.45); taper = np.minimum(1, .07 + (ss / .30) ** .85)
    neck = 1 - .22 * ease(ss, d0 - .06, d0 + .01); bw = R * taper * neck; bh = bw * .96   # half width and half height of the body
    f = np.where(q < .58, ease(q, -.10, .58) ** .8, np.sqrt(np.clip(1 - ((q - .58) / .47).clip(0, 1) ** 2.4, 0, 1))) * (ss > d0 - .02); hw = bw + (hood - bw) * f   # the hood: widest in its upper half, then quickly in to the head
    X_ = (0, .10, .26, .42, .58, .74, .88, 1.0); HW = np.interp(h, X_, (.0112, .0134, .0158, .0154, .0134, .0114, .0092, .0070)) * (R / .0135); HH = np.interp(h, X_, (.0092, .0098, .0104, .0104, .0098, .0084, .0068, .0050)) * (R / .0135); end = np.sqrt(np.clip(1 - ((ss - (T_ - .006)) / .006).clip(0, 1) ** 2, 0, 1)) * .985 + .015
    ih = ease(h, 0, .10); ph = (np.arange(nn) + .5) / nn * math.tau - math.pi; cs, sn = np.cos(ph)[None], np.sin(ph)[None]; U = lambda a: a[:, None]   # ph 0 = the middle of the back, +-pi the middle of the belly
    wd = hw * (1 - ih) + HW * ih * end; hh = bh * (1 - ih) + HH * ih * end; x = sn * U(wd); F = U(f * (1 - ih))
    z = np.sign(cs) * np.abs(cs) ** U(1 - .22 * ih) * U(hh) * np.where(cs < 0, .84, 1.0); core = np.exp(-(x / U(bw * 1.05)) ** 2); thin = .0021 * np.sqrt(np.clip(1 - sn ** 2, 0, 1)) * np.sign(cs)
    z = z * (1 - F) + F * (core * np.sign(cs) * U(bh) * .82 * np.sqrt(np.clip(1 - np.clip(x / U(bw * 2.2), -1, 1) ** 2, 0, 1)) + thin * (1 - core * .5)); z -= F * .0115 * (np.abs(x) / U(np.maximum(hw, 1e-5))) ** 2.0   # the wings curve forward, toward the belly side
    rib = np.sin(U(ss) / .0062 * math.tau + np.abs(x) * 260) * F * (1 - core) * .00042; z += rib   # its ribs under the skin
    ax = np.abs(x); brow = np.exp(-((U(h) - .60) / .13) ** 2 - ((np.abs(ph)[None] - .98) / .24) ** 2); x = x * (1 + .07 * brow); z += .0009 * brow * (h > 0)[:, None]   # the ridge over the eye
    eye = np.exp(-((U(h) - .61) / .055) ** 2 - ((np.abs(ph)[None] - 1.28) / .20) ** 2); x *= 1 - .07 * eye; jaw = 1.98 - .16 * ease(h, .20, .9) + .10 * np.sin(h * 7); lip = np.exp(-((np.abs(ph)[None] - U(jaw)) / .050) ** 2) * U(ease(h, .13, .20)); x *= 1 - .055 * lip   # mouth line, slightly smiling at the corner
    nos = np.exp(-((U(h) - .915) / .020) ** 2 - ((np.abs(ph)[None] - 1.18) / .13) ** 2); x *= 1 - .08 * nos
    V = (C[:, None] + W[:, None] * x[..., None] + D[:, None] * z[..., None]).reshape(-1, 3); i = np.arange(K - 1)[:, None] * nn; k_ = np.arange(nn)[None]; k2 = (k_ + 1) % nn; fc = np.stack([i + k_, i + k2, i + nn + k2, i + nn + k_], -1).reshape(-1, 4).tolist(); fc += [list(range(nn))[::-1], list(range((K - 1) * nn, K * nn))]
    me = bpy.data.meshes.new('cobra'); me.from_pydata(V.tolist(), [], fc); me.update(); o = bpy.data.objects.new('cobra', me); bpy.context.collection.objects.link(o); me.materials.append(material()); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    # colours: a warm olive-brown back with pale broken rings, cream belly; the throat of the hood pale gold with two dark bands and two spots
    rg = np.random.default_rng(3); sh, pp = np.broadcast_to(U(ss), x.shape), np.broadcast_to(np.abs(ph)[None], x.shape); bel = ease(pp, 2.02, 2.22); bel = np.where(F > .05, np.maximum(bel, ease(pp, 1.54, 1.60) * (F > .05) * ease(-np.abs(x), -hood * 2, -.0)), bel); vent = ease(pp, 1.52, 1.62) * np.clip(F * 3, 0, 1)
    wob = .0022 * np.sin(ph * 3 + 1)[None] + .0016 * np.sin(ph * 7)[None]; ring = np.exp(-(((sh + wob) / .046 + .5) % 1 - .5) ** 2 / .0042) * (1 - .35 * np.sin(sh * 190) ** 2); br, lt, cr = np.array((.096, .055, .022)), np.array((.40, .29, .14)), np.array((.60, .47, .27)); dk = np.array((.020, .012, .007))
    col = br[None, None] * (1 + .35 * np.sin(sh * 73 + 1.3 * np.sin(ph * 2))[..., None] * .6); mixc = lambda c, k, d: c * (1 - k[..., None]) + d * k[..., None]; col = mixc(col, ring * .80 * (1 - U(ih)), lt); col = mixc(col, ease(pp, 1.45, 2.05) * .55, lt); col = mixc(col, np.maximum(bel, vent), cr)
    qs = (sh - d0) / hoodlen; band = np.maximum(np.exp(-((qs - .10 - .9 * (ax / hood) ** 2 * .10) / .060) ** 2), .85 * np.exp(-((qs + .16) / .050) ** 2)); spot = np.exp(-((qs - .56) / .075) ** 2 - ((ax - .0195) / .0052) ** 2); col = mixc(col, np.clip(np.maximum(band * np.maximum(vent, bel), spot * vent), 0, 1) * .90, dk)
    hc = np.array((.150, .078, .027)); col = mixc(col, U(ih) * (1 - ease(pp, 1.75, 2.0)), hc); col = mixc(col, U(ih) * ease(pp, 1.45, 1.62) * (1 - ease(pp, 1.9, 2.0)) * .55, lt); col = mixc(col, U(ih) * ease(pp, 1.95, 2.1), cr); streak = np.exp(-((pp - 1.5 - .25 * (.6 - U(h))) / .07) ** 2) * U(ease(h, .18, .34) * (1 - ease(h, .55, .60))); col = mixc(col, streak * .7, dk)
    for n_, kind, A in (('sn', 'FLOAT_VECTOR', np.stack([sh / (.0066 * R / .0135), np.broadcast_to(ph[None] / math.tau * 22, x.shape), np.maximum(bel, 0) * (1 - vent) + vent * ease(-ax, -.016, -.010)], -1)), ('sk', 'FLOAT_VECTOR', np.stack([np.broadcast_to(U(ih), x.shape), np.clip(lip * .95 + nos * 1.2 + eye * .55, 0, 1), np.broadcast_to(F, x.shape)], -1)), ('sh', 'FLOAT_VECTOR', np.stack([ax / .0062 + .5, (sh - h0) / .0085, np.broadcast_to(np.round(pp / 1.05) * 3.1, x.shape)], -1)), ('sc', 'FLOAT_COLOR', np.concatenate([col, np.ones((*col.shape[:2], 1))], -1))): a = me.attributes.new(n_, kind, 'POINT'); a.data.foreach_set('vector' if 'VECTOR' in kind else 'color', A.reshape(-1).astype('f'))
    g = {}; ib = int(np.searchsorted(ss, d0 - .02)); one = s.blend(Vector(C[ib]))   # body: the skin beside it; hood and head: one piece, they never bend with an arm
    def give(ob, rows, per):
        gg = {}
        for r in rows:
            for bn, w in (one if r >= ib else s.blend(Vector(C[r]))).items():
                if bn in s.bones and w > .01: gg.setdefault((s.bones[bn], round(w, 4)), []).extend(per(r))
        for (bn, w), l in gg.items(): (ob.vertex_groups.get(bn) or ob.vertex_groups.new(name=bn)).add(l, w, 'REPLACE')
        s.fin(ob)
    give(o, range(K), lambda r: range(r * nn, r * nn + nn)); o.data.update()
    def extra(nm, V_, F_, m): e_ = bpy.data.meshes.new(nm); e_.from_pydata([tuple(v) for v in V_], [], F_); e_.update(); e_.polygons.foreach_set('use_smooth', [True] * len(e_.polygons)); b_ = bpy.data.objects.new(nm, e_); bpy.context.collection.objects.link(b_); e_.materials.append(m); give(b_, [K - 1], lambda r: range(len(V_))); return b_
    def ball(nm, c, r, ax_, m, lo=-1.0):   # a ball, or only its cap looking along ax_
        A = unit(np.cross(ax_, (.3, .1, 1.0))); B_ = np.cross(ax_, A); tq = np.linspace(0, math.acos(lo), 18); V_ = [c + r * (ax_ * math.cos(t) + (A * math.cos(p_) + B_ * math.sin(p_)) * math.sin(t)) for t in tq for p_ in np.linspace(0, math.tau, 28, endpoint=False)]; F_ = [[a * 28 + b, a * 28 + (b + 1) % 28, a * 28 + 28 + (b + 1) % 28, a * 28 + 28 + b] for a in range(17) for b in range(28)]; return extra(nm, V_, F_, m)
    r_ = int(np.argmin(np.abs(h - .61))); iris, pup, wet_ = mat('cobraeye', '#7a4a14', .12), mat('cobrapupil', '#020101', .05), None
    for sg in (1, -1):
        c = C[r_] + W[r_] * sg * wd[r_] * .80 + D[r_] * hh[r_] * .34; ax_ = unit(W[r_] * sg * .86 + T[r_] * .46 + D[r_] * .16); er = .0036 * R / .0135; ball('cobraeye', c, er, ax_, iris); ball('cobrapupil', c, er * 1.02, ax_, pup, lo=.78)
    if tongue:
        m = mat('cobratongue', '#3a0a10', .25); b0 = C[-1] - T[-1] * .003 - D[-1] * .0012; V_, F_ = [], []
        def rod(pts, r0):
            k0 = len(V_)
            for j_, p_ in enumerate(pts): rr = r0 * (1 - .75 * j_ / (len(pts) - 1)); V_.extend([p_ + (W[-1] * math.cos(a) * 1.5 + D[-1] * math.sin(a) * .7) * rr for a in np.linspace(0, math.tau, 8, endpoint=False)])
            F_.extend([[k0 + a * 8 + b, k0 + a * 8 + (b + 1) % 8, k0 + a * 8 + 8 + (b + 1) % 8, k0 + a * 8 + 8 + b] for a in range(len(pts) - 1) for b in range(8)])
        st_ = [b0 + T[-1] * .016 * t - D[-1] * .003 * t * t for t in np.linspace(0, 1, 6)]; rod(st_, .0008)
        for sg in (1, -1): rod([st_[-1] + T[-1] * .010 * t + W[-1] * sg * .0045 * t ** 1.4 + D[-1] * .0025 * t * t for t in np.linspace(0, 1, 8)], .00055)
        extra('cobratongue', V_, F_, m)
    return o
