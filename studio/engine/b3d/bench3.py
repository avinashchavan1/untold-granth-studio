"""A figure kept ready for quick tests: python3 bench3.py <film module> <who> <folder>. Builds him once (~5 min), then runs every <folder>/<who>_*.job (Python; M, s, A, C = cine3, re, os at hand), oldest first, and writes <job>.out.
again() loads mocap3, cine3 and the film module anew after an edit and gives the figure the new methods."""
import sys, os, glob, time, io, traceback, contextlib, importlib
import cine3 as C
M = importlib.import_module(C.ARGV0[0]); who, d = C.ARGV0[1:3]; os.makedirs(d, exist_ok=True); s, A = C.build(M, who); G = dict(M=M, s=s, A=A, C=C, os=os, who=who, d=d); print('ready', flush=True)
def again():
    import mocap3; importlib.reload(mocap3); a = C.ARGV0; importlib.reload(C); C.ARGV0 = a; [sys.modules.pop(k, None) for k in list(sys.modules) if k.startswith('m22')]; G['M'] = importlib.import_module(a[0]); A.__class__ = C.Actor
G['again'] = again
while not os.path.exists(d + '/STOP'):
    J = sorted(glob.glob('%s/%s_*.job' % (d, who)), key=os.path.getmtime)
    if not J: time.sleep(.5); continue
    f = J[0]; o = io.StringIO(); t = time.time()
    with contextlib.redirect_stdout(o):
        try: exec(open(f).read(), G)
        except BaseException: o.write(traceback.format_exc())
    os.remove(f); open(f[:-4] + '.out', 'w').write(o.getvalue() + '\n%.1f s\n' % (time.time() - t)); print(os.path.basename(f), 'done', flush=True)
