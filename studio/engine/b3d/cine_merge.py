"""cine_merge.py <module> <out folder> <folder>[:shot,shot] ...   puts the parts of all machines into one folder (hard links). Later folders win; a redone shot (folder:19,20) must be COMPLETE in the later
folders together, or nothing of it is taken (old and new pictures mixed would flicker). Prints every missing or unreadable picture; exit code 1 if there are any. FPS60=1 for the 60 fps film."""
import sys, os, glob, importlib, shutil
mod, out, src = sys.argv[1], sys.argv[2], sys.argv[3:]; M = importlib.import_module(mod); N = {c['id']: c for c in M.SHOTS}; need = {}
for c in M.SHOTS:
    for q in c['who']: need['%s_%s' % (c['id'], q['who'])] = set(range(c['n']))
    e = c.get('every', 1); need[c['id'] + '_set'] = {i for i in range(c['n']) if i % (e * (2 if M.FPS == 60 and e > 1 else 1)) == 0} | ({c['n'] - 1} if M.FPS == 30 else set())
got = {k: {} for k in need}; redo = {}
for s in src:
    f, _, shots = s.partition(':'); L = {}
    for d in glob.glob(f + '/*_*'):
        k = os.path.basename(d)
        if k not in need or (shots and k[:2] not in shots.split(',')): continue
        for p in glob.glob(d + '/[0-9][0-9][0-9][0-9].png'):
            if os.path.getsize(p) > 1000: L.setdefault(k, {})[int(os.path.basename(p)[:4])] = p
    for k, v in L.items(): (redo.setdefault(k, {}) if shots else got[k]).update(v)
for k, v in redo.items():
    if need[k] <= set(v): got[k] = v; print('redone', k, len(v))
    else: print('NOT COMPLETE, old one kept:', k, 'missing', sorted(need[k] - set(v))[:20])
bad = 0
for k in sorted(need):
    d = os.path.join(out, k); shutil.rmtree(d, ignore_errors=True); os.makedirs(d); m = sorted(need[k] - set(got[k]))
    if m: bad += len(m); print('MISSING', k, len(m), m[:20])
    for i, p in got[k].items(): os.link(p, '%s/%04d.png' % (d, i))
print('pictures', sum(len(v) for v in got.values()), 'missing', bad); sys.exit(bool(bad))
