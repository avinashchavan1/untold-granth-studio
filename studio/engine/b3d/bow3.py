"""A great bow that is really held and drawn (Dec 26 2026, M23): the limbs bend, the string breaks at the fingers, both arms are worked out from where the bow is.
  Bow(wood, gold, string, vane, n)   the bow with n arrows; also used as a thing of a place (lying on its stand)
    .pose(matrix, D, arrows, gone)   matrix: origin = the grip, +y = where the arrow points, +z = up along the bow; D = grip to string, metres (REST = strung and at rest); gone = how far each arrow has left
  draw(s, bow, aim, up, pull, loose) call it last (film module's moment()): up 0-1 lifts the bow into the line of aim, pull 0-1 draws the string to the jaw, loose 0-1 lets it go (the hand stays, the string runs forward)
Everything in the archer's own space (he stands at the origin, facing -y); a right-handed archer: the bow is in his left hand, so he stands with his left side toward the target (heading = heading of the target - 65)."""
import bpy, math
import numpy as np
from mathutils import Vector, Matrix
REST, HALF, SHAFT = .19, .80, .90
def heading(frm, to, turn=65): return math.degrees(math.atan2(to[0] - frm[0], -(to[1] - frm[1]))) - turn
def _new(name, V, F, m, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V], [], F); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    return o
def _rings(n, k): return [[a * k + b, a * k + (b + 1) % k, (a + 1) * k + (b + 1) % k, (a + 1) * k + b] for a in range(n - 1) for b in range(k)]
class Bow:
    def __init__(B, wood, gold, string, vane, n=5, vane2=None):
        B.u = np.linspace(-1, 1, 121); B.k = 16; a = np.arange(B.k) / B.k * math.tau; B.ca, B.sa = np.cos(a), np.sin(a); B.parts = []
        thick = lambda u: .0185 * (1 - .55 * np.abs(u) ** 1.2) * np.where(np.abs(u) < .07, 1.16, 1)
        def rod(name, lo, hi, m, more=0.0, bulge=0.0):
            i = np.flatnonzero((B.u >= lo - 1e-9) & (B.u <= hi + 1e-9)); r = thick(B.u[i]) + more + bulge * np.sin(np.linspace(0, math.pi, len(i))) ** .5; o = _new(name, np.zeros((len(i) * B.k, 3)), _rings(len(i), B.k), m); B.parts.append((o, i, r))
        rod('hbow', -1, 1, wood)
        for lo, hi in ((-1, -.90), (-.60, -.50), (-.32, -.28), (-.10, .10), (.28, .32), (.50, .60), (.90, 1)): rod('hbowg', lo, hi, gold, .0016, .0022)
        B.str = _new('hstring', np.zeros((3 * 8, 3)), _rings(3, 8), string); B.arrows = []; vane2 = vane2 or vane
        for j in range(n):   # the shaft lies along +y, its nock at the origin
            P = [(0, .0052), (SHAFT - .06, .0048)]; V = [(r * math.cos(t), y, r * math.sin(t)) for y, r in P for t in a]; s_ = _new('harrow', V, _rings(2, B.k), wood)
            H = [(SHAFT - .075, .0070), (SHAFT - .055, .0085), (SHAFT - .045, .0060)]; V = [(r * math.cos(t), y, r * math.sin(t)) for y, r in H for t in a]; c_ = _new('harrowg', V, _rings(3, B.k), gold)
            h_ = _new('harrowg', [(-.017, SHAFT - .045, 0), (0, SHAFT - .045, -.005), (.017, SHAFT - .045, 0), (0, SHAFT - .045, .005), (0, SHAFT + .045, 0)], [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]], gold, False); f = []
            for w in range(3):
                t = w * math.tau / 3 + .5; d = np.array([math.cos(t), 0, math.sin(t)]); V = []
                for q in range(9): x = q / 8; V += [d * .004 + np.array([0, .025 + .13 * x, 0]), d * (.004 + .021 * math.sin(math.pi * min(.97, .06 + x * .80)) ** .6 * (1 - .35 * x)) + np.array([0, .010 + .13 * x, 0])]
                f.append(_new('harrowv', V, [[2 * q, 2 * q + 2, 2 * q + 3, 2 * q + 1] for q in range(8)], vane if w else vane2, False))
            B.arrows.append([s_, c_, h_, *f])
        B.all = [o for o, _, _ in B.parts] + [B.str] + [o for A in B.arrows for o in A]
    def show(B, on, arrows=None):
        for o in [o for o, _, _ in B.parts] + [B.str]: o.hide_render = not on
        for A in B.arrows: [setattr(o, 'hide_render', not (on if arrows is None else arrows)) for o in A]
    def line(B, D):   # the middle of the wood, (y, z) for every u: the farther the string is drawn, the more the limbs bend back
        p = (D - REST) / .5; x = np.abs(B.u); back = (.155 + .20 * p) * x ** 2.1 - .060 * np.maximum(0, (x - .80) / .20) ** 2; z = HALF * (x - (.035 + .10 * p) * x ** 2.4); return -back, np.sign(B.u) * z
    def pose(B, M, D=REST, arrows=1, gone=None, fan=.011, hand=None):   # hand = where the arrows are while the fingers still carry them (origin = the nock, +y = the point)
        Y, Z = B.line(D); T = np.stack([np.gradient(Y), np.gradient(Z)], 1); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.stack([T[:, 1], -T[:, 0]], 1)
        for o, i, r in B.parts:
            X = np.zeros((len(i), B.k, 3)); X[..., 0] = r[:, None] * .86 * B.ca; X[..., 1] = Y[i][:, None] + N[i][:, :1] * r[:, None] * B.sa; X[..., 2] = Z[i][:, None] + N[i][:, 1:] * r[:, None] * B.sa; o.data.vertices.foreach_set('co', X.ravel()); o.data.update(); o.matrix_world = M
        P = np.array([[Y[3] - .010, Z[3]], [-D, 0], [Y[-4] - .010, Z[-4]]]); a = np.arange(8) / 8 * math.tau; X = np.zeros((3, 8, 3)); X[..., 0] = .0020 * np.cos(a); X[..., 1] = P[:, :1] + .0020 * np.sin(a); X[..., 2] = P[:, 1:]; B.str.data.vertices.foreach_set('co', X.ravel()); B.str.data.update(); B.str.matrix_world = M; n = len(B.arrows)
        for j, A in enumerate(B.arrows):   # five on one string: side by side, a finger apart, all meeting far away
            x = (j - (n - 1) / 2) * fan; g = gone[j] if gone is not None else 0; R = (hand @ Matrix.Translation((x + .018, g, 0)) if hand is not None else M @ Matrix.Translation((x + .018, -D + g, 0))) @ Matrix.Rotation(math.atan2(x, 9.0), 4, 'Z')
            for o in A: o.matrix_world = R; o.hide_render = not (arrows and g < 40 and j < (n if arrows is True else 99))
def _two(S, W, a, b, pole):   # shoulder, wrist, the two bones, where the elbow points -> elbow, wrist (moved in when out of reach)
    d = W - S; L = min(d.length, (a + b) * .994); d = d.normalized(); W = S + d * L; x = (a * a - b * b + L * L) / (2 * L); h = math.sqrt(max(0, a * a - x * x)); p = pole - d * pole.dot(d); return S + d * x + p.normalized() * h, W
def _lerp(a, b, k): return a + (b - a) * k
def draw(s, bow, aim, up=1.0, pull=0.0, loose=0.0, gone=None, arrows=1, side=.030, chin=.128, ahead=.005):
    from outfit import curl; from acting import palm
    bpy.context.view_layer.update(); pb = s.rig.pose.bones; Z = Vector((0, 0, 1)); J = lambda n: pb[n].head.copy()
    eye = (J('eye.L') + J('eye.R')) / 2; u = (Vector(aim) - (eye - Z * .10)).normalized(); right = u.cross(Z).normalized(); top = right.cross(u).normalized()   # `right` = the side of the string hand's elbow, away from his face
    front = Vector((0, -1, 0)); front = (front - u * front.dot(u)).normalized()
    N = eye + u * ahead - top * chin + right * side   # the string comes to the corner of the jaw
    sL, eL, wL = J('upperarm01.L'), J('lowerarm01.L'), J('wrist.L'); sR, eR, wR = J('upperarm01.R'), J('lowerarm01.R'), J('wrist.R'); aL, bL, aR, bR = (eL - sL).length, (wL - eL).length, (eR - sR).length, (wR - eR).length
    q = N - sL; k = q.dot(u); reach = (aL + bL) * .985; far = -k + math.sqrt(max(.01, k * k - q.length_squared + reach * reach)); full = far + .075   # how far the bow arm can push the grip away along the arrow
    G1 = N + u * _lerp(min(full, .43), full, pull); D = _lerp(REST, full, pull); Ds = _lerp(D, REST, min(1, loose * 1.0))
    # the bow hand: from where it hangs into the line of aim; while the arrow is laid on, the bow arm is bent (else the other hand cannot reach the string), then one hand pushes and the other pulls
    W1 = G1 - u * .075 - top * .012; E, W = _two(sL, _lerp(wL, W1, up), aL, bL, _lerp(eL - (sL + wL) / 2 + Vector((.05, .06, 0)), -top * .5 - front * .15, up)); s.aim('upperarm01.L', E - sL); s.aim('lowerarm01.L', W - J('lowerarm01.L')); low = Vector((.05, -.35, -1)).normalized(); s.aim('wrist.L', _lerp(low, u - top * .10, up)); palm(s, 'L', _lerp(Vector((-1, .1, 0)), front, up)); curl(s, 'L', 62)
    bpy.context.view_layer.update(); w, f = J('wrist.L'), J('finger3-1.L'); pn = (pb['wrist.L'].matrix.to_3x3() @ s._pn['L']).normalized(); g = _lerp(w, f, .80) + pn * .026
    # the bow itself: upright in the aim, tilted forward while it hangs
    y0 = Vector((.25, -1, -.25)).normalized(); z0 = Vector((-.10, -.45, 1)); y = _lerp(y0, u, up).normalized(); z = _lerp(z0, top, up); z = (z - y * z.dot(y)).normalized(); x = y.cross(z); M = Matrix((x, y, z)).transposed().to_4x4(); M.translation = g
    # the string hand
    near = max(0, min(1, (up - .35) / .65)); near = near * near * (3 - 2 * near); nock = g - y * (D + .02 * loose) ; W2 = nock - y * (.085 + .03 * loose) + right * .020 - z * .004; pole = right * .40 - u * .85 + top * .30; E, W = _two(sR, _lerp(wR, W2, near), aR, bR, _lerp(eR - (sR + wR) / 2 + Vector((-.05, .06, 0)), pole, near)); s.aim('upperarm01.R', E - sR); s.aim('lowerarm01.R', W - J('lowerarm01.R')); s.aim('wrist.R', _lerp(low, y + right * -.05, near)); palm(s, 'R', _lerp(Vector((1, .1, 0)), -right, near)); curl(s, 'R', _lerp(20, 58 - 30 * loose, near))
    import look3 as H_; H_.armhair(s, s.hm) if getattr(s, 'hm', None) else None   # the down of the arms goes with them
    hand = None   # the arrows come up IN the string hand and are laid on the string; they never appear in the air (owner's 10 s scene, Dec 26 2026)
    if arrows and near < 1:
        bpy.context.view_layer.update(); hd = _lerp(low, y, near).normalized(); n_ = J('wrist.R') + hd * .085 - (right * .020 - z * .004) * near; n_ = _lerp(n_, nock, max(0, min(1, (near - .8) / .2))); y1 = Vector((-.10, -1, -.42)).normalized(); x1 = y1.cross(Z).normalized(); H0 = Matrix((x1, y1, x1.cross(y1))).transposed(); hand = H0.to_quaternion().slerp(M.to_3x3().to_quaternion(), near).to_matrix().to_4x4(); hand.translation = n_
    bow.pose(M, Ds, arrows, gone, hand=hand); return dict(grip=g, nock=nock, dir=u, D=D, full=full)
