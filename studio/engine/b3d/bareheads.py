"""The FIRST check of every new face (Jan 1 2027: a new man was Karna again, and a distance number had called him different): heads without hair, crown, beard, moustache or mark, the same light and camera for everybody, side by side.
Only what is left can look alike: LOOK at the line. python3 bareheads.py <series> out.jpg <new> <lead> <lead> ...   (~1 minute, all heads at once; B3D_HOME and PYTHONPATH as for people_real.py)"""
import sys, os, json, subprocess, tempfile; A = sys.argv[:]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__))
def one(series, w, like, out, h=560, spl=16):   # one head; somebody with a builder of his own has no sheet: then the newcomer's skin settings, his own face
    os.environ['HEAD'] = '1'; import castlib as C, people_real as P; o = C.get(w, series); base = C.get(like, series)['sheet']; own = o['sheet'] or {}
    q = dict(base, **{k: v for k, v in own.items() if k in ('m', 'tone', 'brow', 'iris', 'look', 'age', 'tex', 'seed')})
    if not own: q.update(m=dict(gender=1.0, age=.52, muscle=.78, weight=.53, proportions=.9, height=.62, cupsize=.5, firmness=.5, race=dict(asian=0.0, caucasian=.80, african=.20)), tone='#815d44', brow=dict(arch=.3, tilt=.003, wide=1.1, n=1200))
    q.update(head='tuft', stache=None, beard=None); [q.pop(k, None) for k in ('gem', 'half', 'longbeard', 'ash')]; F = o['face']; C.get = lambda *a, **k: dict(sheet=C.tup(q), face=F); P.picture('x', 'face', out, h, spl)
if __name__ == '__main__':
    if A[1] == '--one': one(*A[2:6]); sys.exit()
    series, out, N = A[1], A[2], A[3:]; T = tempfile.mkdtemp(); J = []
    for i in range(0, len(N), 5): J = [subprocess.Popen([sys.executable, os.path.abspath(__file__), '--one', series, w, N[0], f'{T}/{w}.png'], stdout=open(f'{T}/{w}.log', 'w'), stderr=subprocess.STDOUT) for w in N[i:i + 5]]; [j.wait() for j in J]
    from PIL import Image, ImageDraw; I = []
    for w in N:
        if not os.path.exists(f'{T}/{w}.png'): print(w, 'failed:', open(f'{T}/{w}.log').read()[-600:]); continue
        I.append((w, Image.open(f'{T}/{w}.png').convert('RGBA')))
    c = min(5, len(I)); W, H = I[0][1].size; b = Image.new('RGBA', (W * c, H * ((len(I) + c - 1) // c)), (150, 144, 134, 255)); d = ImageDraw.Draw(b)
    for i, (w, im) in enumerate(I): b.alpha_composite(im, (i % c * W, i // c * H)); d.text((i % c * W + 12, i // c * H + 10), w, fill='white', font_size=26, stroke_width=2, stroke_fill='black')
    b.convert('RGB').save(out, quality=92); print(out)
