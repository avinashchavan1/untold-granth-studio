"""The 3D cast library (owner, Dec 25 2026: "save the faces/models so that next time same character you can use on what we have chosen").
One file per person: series/<series>/cast/people3d/<who>.json = the sheet (build, colours, hair, beard, headgear, cloth), the solved face shapes, the measurements, which films used him, and a lock.
The same person is ALWAYS built from this file, in every film and every costume. A locked face never changes unless the owner asks (then: unlock, solve, show him, lock again).
python3 castlib.py list | check        (check = every locked person still equals his lock, no two people alike)"""
import os, sys, json, glob, hashlib
STUDIO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
folder = lambda series: os.path.join(STUDIO, 'series', series, 'cast', 'people3d')
def tup(x): return tuple(tup(i) for i in x) if isinstance(x, list) else {k: tup(v) for k, v in x.items()} if isinstance(x, dict) else x
def digest(d): return hashlib.sha256(json.dumps([d.get('sheet'), d.get('face')], sort_keys=True).encode()).hexdigest()[:16]
def find(who, series=None):
    f = glob.glob(os.path.join(folder(series or '*'), who + '.json'))
    if not f: raise SystemExit('nobody called "%s" in the 3D cast library: write a sheet of his own first (research his look), never borrow a face' % who)
    return f[0]
def get(who, series=None):
    d = json.load(open(find(who, series)))
    if d.get('lock') and d['lock'] != digest(d): raise SystemExit('%s: the locked face or sheet was changed by hand; restore it from git' % who)
    return {**d, 'sheet': tup(d.get('sheet') or {}), 'face': [tuple(x) for x in d['face']]}
def put(series, who, d, lock=False):
    os.makedirs(folder(series), exist_ok=True); f = os.path.join(folder(series), who + '.json')
    if os.path.exists(f):
        o = json.load(open(f))
        if o.get('lock') and digest(json.loads(json.dumps(d))) != o['lock']: raise SystemExit('%s is locked (the owner chose this face): not changed' % who)
        lock = lock or bool(o.get('lock'))   # a locked person stays locked
    d = json.loads(json.dumps(d)); d.pop('lock', None)
    if lock: d['lock'] = digest(d)
    t = f + '.tmp'; json.dump(d, open(t, 'w'), indent=1, ensure_ascii=False); os.replace(t, f)
def everyone(series='*'): return {os.path.basename(f)[:-5]: json.load(open(f)) for f in sorted(glob.glob(os.path.join(folder(series), '*.json')))}
STEP = dict(nasolab=4.0, tilt=1.5, chin=1.5, faceH=2.0, faceW=2.0, jawW=2.5, eyeH=.6)
def apart(a, b): return (sum(((a[k] - b[k]) / STEP.get(k, 1.0)) ** 2 for k in a) / len(a)) ** .5
def alike(D, least=2.0): n = [w for w in D if D[w].get('mm')]; return sorted((round(apart(D[a]['mm'], D[b]['mm']), 2), a, b) for i, a in enumerate(n) for b in n[:i])
def drift(D):   # people with a builder file of their own (karna_real.py ...): its FACE must still be the one in the library
    import re, ast; o = []
    for w, d in D.items():
        f = glob.glob(os.path.join(STUDIO, 'series', '*', 'art', 'b3d', d['build'].split()[0])); m = re.search(r"FACE = (\[.*?\)\])", open(f[0]).read(), re.S) if f else None
        if not f or (m and [list(x) for x in ast.literal_eval(m.group(1))] != d['face']): o.append(w)
    return o
if __name__ == '__main__':
    D = everyone(); bad = [w for w, d in D.items() if d.get('lock') and d['lock'] != digest(d)] + drift(D); T = alike(D)
    if sys.argv[1:] == ['list']: [print('%-16s %-8s %-22s %-8s %s' % (w, 'locked' if d.get('lock') else 'draft', d.get('name', ''), ', '.join(d.get('films', [])), d['build'])) for w, d in D.items() if d.get('kind') != 'crowd']
    print('%d people, %d locked, changed: %s' % (len(D), sum('lock' in d for d in D.values()), ', '.join(bad) or 'none')); [print('  %.2f  %s - %s%s' % (r, a, b, '  <-- TOO ALIKE' if r < 2 else '')) for r, a, b in T[:4]]; sys.exit(1 if bad else 0)
