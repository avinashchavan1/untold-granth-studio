"""Bones and camera of every picture of a film, WITHOUT rendering (~0.05 s a picture): run inside bench3 (exec(open(...).read())) with TAG = file name part, SHOTS = 'all' or 'G5,G6', OUT = folder.
Writes OUT/<shot>_<who>_<TAG>.npz: B = skinning matrices (pictures, bones, 3, 4), PV = camera (pictures, 4, 4: x, y in pictures 0..1 after dividing by w), V + W = a sample of the skin. steady.py compares two of them."""
import speak as SP, moods as MD, numpy as np, bpy, time
nop = lambda *a, **k: None; OLD = {}
for mod, names in ((SP, 'hairs armhair skinmove stick dress expr gaze light3 mouth'), (MD, 'clearlids drops stick'), (__import__('real'), 'hairs tophair stick nape skinmove')):
    for n in names.split():
        if hasattr(mod, n): OLD[(mod, n)] = getattr(mod, n); setattr(mod, n, nop)
A.cloth = nop; A.tuck = nop; REC = []
bn = [b.name for b in s.rig.data.bones if b.name in s.gi]; rest = {b: np.array(s.rig.data.bones[b].matrix_local.inverted()) for b in bn}; ix = {b: i for i, b in enumerate(bn)}
rg = np.random.default_rng(1); body = [i for i in range(len(s.co)) if s.isb[i]]; pick = sorted(rg.choice(body, min(5000, len(body)), replace=False)); V = np.array([[*s.co[i], 1] for i in pick]); W = np.zeros((len(pick), len(bn)), 'f')
for k, i in enumerate(pick):
    for g, w in s.W[i].items():
        b = s.bones.get(g, '')
        if b in ix: W[k, ix[b]] = w
W /= np.maximum(W.sum(1, keepdims=True), 1e-6)
def rec(s_, act, n, fps, cam, d, w=720, h=1280, spl=5):
    from base import camera
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type == 'CAMERA']; cm = camera(*cam); sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100; B = np.zeros((n, len(bn), 3, 4), 'f'); PV = np.zeros((n, 4, 4)); t0 = time.time()
    for i in range(n):
        act(s_, i / fps); bpy.context.view_layer.update(); mw = np.array(s_.rig.matrix_world); pb = s_.rig.pose.bones
        for b, k in ix.items(): B[i, k] = (mw @ np.array(pb[b].matrix) @ rest[b])[:3]
        PV[i] = np.array(cm.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(), x=w, y=h)) @ np.array(cm.matrix_world.inverted())
    f = '%s/%s_%s.npz' % (OUT, os.path.basename(d), TAG); np.savez(f, B=B, PV=PV, V=V, W=W, bn=np.array(bn)); print(f, n, '%.0f s' % (time.time() - t0))
HID = [o.name for o in bpy.data.objects if o.type in ('MESH', 'CURVE', 'CURVES') and not o.hide_viewport]; [setattr(bpy.data.objects[o], 'hide_viewport', True) for o in HID]   # only the bones are wanted: twenty times faster
q3 = SP.queue3; SP.queue3 = rec
try: C.shoot(M, who, s, A, OUT + '/none', SHOTS)
finally:
    SP.queue3 = q3; [setattr(bpy.data.objects[o], 'hide_viewport', False) for o in HID if o in bpy.data.objects]; [setattr(m_, n_, f_) for (m_, n_), f_ in OLD.items()]; del A.cloth, A.tuck
