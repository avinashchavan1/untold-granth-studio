"""3D figures (trial, Dec 22 2026): Blender (pip bpy) + MPFB/MakeHuman people. Setup: setup.sh. Needs env B3D_HOME (default ~/.b3d)."""
import os, math, sys, glob
HOME = os.environ.get('B3D_HOME', os.path.expanduser('~/.b3d')); os.environ['BLENDER_USER_RESOURCES'] = os.path.join(HOME, 'blhome')
import bpy
from mathutils import Vector, Matrix, Euler
bpy.ops.wm.read_userpref()
import addon_utils
for m in ('cycles', 'bl_ext.user_default.mpfb'): addon_utils.enable(m)
from bl_ext.user_default.mpfb.services.humanservice import HumanService as HS
from bl_ext.user_default.mpfb.services.targetservice import TargetService as TS
from bl_ext.user_default.mpfb.services.assetservice import AssetService as AS
DATA = os.path.join(HOME, 'blhome/extensions/.user/user_default/mpfb/data'); CORE = os.path.join(HOME, 'blhome/extensions/user_default/mpfb/data')

def clear():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
def target(b, frag, w):
    """frag 'nose/nose-hump-incr'; 'LR:cheek/{}-cheek-bones-incr' does both sides"""
    for f in ([frag[3:].format('l'), frag[3:].format('r')] if frag.startswith('LR:') else [frag]): TS.load_target(b, os.path.join(CORE, 'targets', f + '.target.gz'), weight=w, name=f.split('/')[-1])
def asset(kind, name): return glob.glob(os.path.join(DATA, kind, name, '*.mhclo'))[0]
def mat(name, col, rough=0.5, metal=0.0, **k):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*srgb(col), 1); p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal
    for a, v in k.items(): p.inputs[a].default_value = v
    return m
def srgb(h): return tuple((lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5))
def light(kind, loc, energy, size=1.0, col='#ffffff', at=(0, 0, 1.4)):
    l = bpy.data.lights.new('l', kind); l.energy = energy; l.color = srgb(col)
    if kind == 'AREA': l.size = size
    o = bpy.data.objects.new('l', l); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def camera(loc, at, lens=70):
    c = bpy.data.cameras.new('c'); c.lens = lens; c.sensor_fit = 'VERTICAL'; o = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.camera = o; return o
def device():   # GPU=1: the graphics chip draws the pictures (Mac: Metal; NVIDIA, e.g. Google Colab: OptiX; look first whether another program is using it); otherwise the processor
    if not os.environ.get('GPU'): return 'CPU'
    p = bpy.context.preferences.addons['cycles'].preferences
    for kind in (('METAL',) if sys.platform == 'darwin' else ('OPTIX', 'CUDA')):
        try: p.compute_device_type = kind
        except TypeError: continue   # this Blender does not know that kind of chip
        p.get_devices(); on = [d for d in p.devices if d.type == kind]
        for d in p.devices: d.use = d.type == kind
        if on: return 'GPU'
    raise RuntimeError('GPU=1 but Blender finds no graphics chip')   # never slip back to the processor unseen: a shot must come from one kind of machine
def render(path, w, h, spl=24, transparent=False, threads=0):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = device(); s.cycles.samples = spl; s.cycles.use_denoising = True; s.cycles.max_bounces = 4; s.render.film_transparent = transparent; s.render.use_persistent_data = True
    if threads: s.render.threads_mode = 'FIXED'; s.render.threads = threads
    s.view_settings.view_transform = 'Standard'; s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; s.render.filepath = path; s.render.image_settings.file_format = 'PNG'; bpy.ops.render.render(write_still=True)

def outline(objs, w=0.0016, col='#3a1a10'):
    """warm ink line round every piece (inverted hull: only its back faces show)"""
    m = bpy.data.materials.new('ink'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; e = N('ShaderNodeEmission'); e.inputs[0].default_value = (*srgb(col), 1); t = N('ShaderNodeBsdfTransparent'); g = N('ShaderNodeNewGeometry'); lp = N('ShaderNodeLightPath'); mx = N('ShaderNodeMixShader'); mm = N('ShaderNodeMath'); mm.operation = 'MULTIPLY'; o = N('ShaderNodeOutputMaterial')
    iv = N('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1; L = nt.links.new; L(g.outputs['Backfacing'], iv.inputs[1]); L(iv.outputs[0], mm.inputs[0]); L(lp.outputs['Is Camera Ray'], mm.inputs[1]); L(mm.outputs[0], mx.inputs[0]); L(t.outputs[0], mx.inputs[1]); L(e.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0])
    for ob in objs:
        ob.data.materials.append(m); q = ob.modifiers.new('ink', 'SOLIDIFY'); q.thickness = w; q.offset = 1; q.use_flip_normals = True; q.use_rim = False; q.material_offset = 50; q.use_quality_normals = True

def illustrate(path, out=None, flat=0.55, sat=1.16):
    """our drawn finish on a render: surfaces calmed, light gathered into a few soft-edged planes, colours a little richer. Alpha kept."""
    import cv2, numpy as np
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED); a = im[..., 3:] if im.shape[2] == 4 else None; b = im[..., :3]
    for _ in range(2): b = cv2.bilateralFilter(b, 7, 26, 5)
    lab = cv2.cvtColor(b.astype('f') / 255, cv2.COLOR_BGR2LAB); L = lab[..., 0]; n = 7.0; x = L / 100 * n; k = np.floor(x); f = x - k; f = np.clip((f - 0.5) / 0.42 + 0.5, 0, 1); f = f * f * (3 - 2 * f); lab[..., 0] = L * (1 - flat) + (k + f) / n * 100 * flat; lab[..., 1:] *= sat
    r = np.clip(cv2.cvtColor(lab, cv2.COLOR_LAB2BGR) * 255, 0, 255).astype('uint8'); cv2.imwrite(out or path, r if a is None else np.dstack([r, a]))
