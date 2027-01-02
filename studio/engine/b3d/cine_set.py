"""The place, filmed by the moving camera (Dec 23 2026): one picture per film frame, same path and lens as the people in front.
cine_set.py <module with SHOTS, e.g. m22t> <out_root> [shot,shot | all] [height 1280] [samples 20]     PART=k/N as in speak.queue3; AT=.5,1.2 renders chosen moments small"""
import sys, os, time; ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
from claim import claim
from sets3 import *; from sets4 import *; from sets5 import *; from sets6 import *; import sets3, importlib; from cine3 import cam_at
def golden(k=1.0):   # noon with a touch of gold (true colours, blue sky): the sun stands high over the river, behind the people, and glitters on the water
    for o in [o for o in bpy.data.objects if o.type == 'LIGHT']: bpy.data.objects.remove(o)
    s = light('SUN', (9, 15, 15.5), 4.6 * k, 1, '#fff0d6', (0, 0, 0)); s.data.angle = .012; f = light('SUN', (-7, -9, 9), 1.5 * k, 1, '#fff2e0', (0, 0, 0)); f.data.angle = .5; f.visible_glossy = False; g = light('SUN', (4, 30, 8.5), 2.2 * k, 1, '#ffe6b8', (0, 0, 0)); g.data.angle = .03; g.visible_diffuse = False   # a low sun that only the water sees: glitter
    nt = bpy.context.scene.world.node_tree; b = nt.nodes['Background']; c = b.inputs[0].links[0].from_socket; N, L = nt.nodes.new, nt.links.new; tc = N('ShaderNodeTexCoord'); x = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'], x.inputs[0]); r = N('ShaderNodeMapRange'); r.inputs['From Min'].default_value = -.05; r.inputs['From Max'].default_value = .62; r.inputs['To Min'].default_value = 1; r.inputs['To Max'].default_value = 0; L(x.outputs[2], r.inputs[0])
    m = N('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = 'MIX'; q = N('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = .42; L(r.outputs[0], q.inputs[0]); L(q.outputs[0], m.inputs['Factor']); L(c, m.inputs['A']); m.inputs['B'].default_value = (1.0, .74, .46, 1); L(m.outputs['Result'], b.inputs[0])
    for m_ in [x for x in bpy.data.materials if x.name.startswith('mist')]: m_.node_tree.nodes['Emission'].inputs[0].default_value = (1.0, .88, .72, 1)
if __name__ == '__main__':
    ARG = ARGS; mod, out = ARG[:2]; ask = ARG[2] if len(ARG) > 2 else 'all'; H = int(ARG[3]) if len(ARG) > 3 else 1280; spl = int(ARG[4]) if len(ARG) > 4 else 20; M = importlib.import_module(mod); T0 = time.time(); cur = None; at_ = os.environ.get('AT'); p_ = os.environ.get('PART')
    if at_: H = 640
    for c in M.SHOTS:
        if ask != 'all' and c['id'] not in ask.split(','): continue
        if cur != c['set']:
            clear(); P.O.clear(); P.FL.clear(); [bpy.data.materials.remove(m) for m in list(bpy.data.materials)]; ev = globals()[c['set']](); cur = c['set']; X_ = None
            if c.get('gold', 1) and cur == 'ghat': golden()
            k = camera((0, -5, 1), (0, 0, 1), 50); k.data.dof.use_dof = True; k.data.clip_end = 2000; k.data.clip_start = .05; s = bpy.context.scene; s.render.engine = 'CYCLES'; y = s.cycles; y.device = device(); y.samples = spl; y.use_adaptive_sampling = False; y.use_denoising = True; y.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; y.denoising_prefilter = 'FAST'; y.denoising_use_gpu = y.device == 'GPU'; y.max_bounces = 4; y.sample_clamp_indirect = 4; y.sample_clamp_direct = 12; y.seed = 3; s.render.use_persistent_data = True; s.render.film_transparent = False; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = H * 9 // 16, H, 100; s.render.image_settings.file_format = 'PNG'
        if hasattr(M, 'props_of'): X_ = M.props_of(sets3, c, X_)   # things that belong to one shot only
        for o in bpy.data.objects:   # 'hide': [(name, x, y)] = things of the place the camera brushes past (they would show BEHIND the person, who is his own layer)
            if any(o.name.startswith(n) for n, x, y in c.get('hide', ())) or o.get('hid'):
                b = sum((o.matrix_world @ V3(v) for v in o.bound_box), V3((0, 0, 0))) / 8; o.hide_render = any(o.name.startswith(n) and math.hypot(b[0] - x, b[1] - y) < .12 for n, x, y in c.get('hide', ())); o['hid'] = 1; o.hide_render and print('hidden', o.name, '%.2f %.2f' % (b[0], b[1]))
        d = os.path.join(out, c['id'] + '_set' + ('_at' if at_ else '')); os.makedirs(d, exist_ok=True); s.view_settings.exposure = ev + c.get('ev', -.22); TT = [float(x) for x in at_.split(',')] if at_ else [i / M.FPS for i in range(c['n'])]
        from cine3 import aimcam
        s.cycles.samples = c.get('spl', spl)
        if not at_: hh = min(H, c.get('seth', H)); s.render.resolution_x, s.render.resolution_y = hh * 9 // 16, hh
        for i in sorted(range(len(TT)), key=lambda i: (next(j for j, q in enumerate((8, 4, 2, 1)) if i % q == 0), i)):
            f = '%s/%04d' % (d, i)
            if not at_ and i % c.get('every', 1) and i != len(TT) - 1 and not any(a_ <= TT[i] <= b_ for a_, b_ in c.get('dense', ())): continue   # soft backgrounds: every second picture, the film camera's own movement fills the others (cine_reel.py)
            if os.environ.get('PICK') and not at_ and not eval(os.environ['PICK'], dict(i=i, id=c['id'])): continue   # e.g. PICK="i % 6 == 3": only these pictures
            if os.path.exists(f + '.png') or (p_ and i % int(p_.split('/')[1]) != int(p_.split('/')[0])): continue
            if not claim(f): continue
            t1 = time.time(); l, a, lens, foc, roll = cam_at(c, TT[i]); aimcam(k, l, a, lens, roll); X_ and M.props_at(sets3, c, X_, TT[i]); k.data.dof.focus_distance = foc; k.data.dof.aperture_fstop = c.get('stop', 2.0); s.render.filepath = f + '.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(f + '.tmp.png', f + '.png'); os.remove(f + '.lock'); print('set', c['id'], i, '%.1f s (%.0f)' % (time.time() - t1, time.time() - T0), flush=True)
