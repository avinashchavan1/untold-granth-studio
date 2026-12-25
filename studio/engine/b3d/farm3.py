"""Renders film frames of the realistic figures on every machine that helps (Dec 23 2026).
farm3.py <module, e.g. m22r> <frames root> <cut,cut,...> [--workers 3] [--push tmp/M22R]     keeps the workers going (a worker that dies is started again, frames it left half done are freed), packs every finished cut and, with --push, uploads it to the private masters repo
farm3.py kit <tar> <b3d home> <reel dir>    packs everything a fresh machine needs (figures, textures, baked skins, the spoken lines)      farm3.py send|get <file> <path in repo>
PART=2/5 in the environment: only every fifth frame of each cut, from frame 2 (one shot spread over five machines; packed as <cut>_part2.tar).
On a helper machine: bash engine/b3d/helper.sh tmp/M22R <cuts>"""
import sys, os, time, glob, subprocess, tarfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE))); A = sys.argv[1:]
def hub():
    sys.path.insert(0, ROOT + '/scripts'); os.environ.setdefault('HF_TOKEN', 'hf_proxyinjected000000000000000000000'); from channel import HF_MASTERS; from huggingface_hub import HfApi; return HfApi(), HF_MASTERS
def send(f, to):
    api, repo = hub()
    for k in range(5):
        try: api.upload_file(path_or_fileobj=f, path_in_repo=to, repo_id=repo, repo_type='dataset', commit_message='temporary film frames'); print('sent', to, os.path.getsize(f) // 10 ** 6, 'MB', flush=True); return
        except Exception as e: print('again', type(e).__name__, str(e)[:160], flush=True); time.sleep(8 * 2 ** k)
    raise SystemExit('could not send ' + to)
if __name__ == '__main__':
    if A[0] == 'send': send(A[1], A[2]); sys.exit()
    if A[0] == 'get': api, repo = hub(); import shutil; from huggingface_hub import hf_hub_download as g; shutil.copy(g(repo, A[2], repo_type='dataset'), A[1]); sys.exit()
    if A[0] in ('keep', 'back'):   # keep <frames folder> <prefix in the repo>: send the pictures not sent yet as one more small tar; back: fetch all that this prefix holds (after a machine was reset, or to collect every machine's share)
        O, pre = A[1:3]; os.makedirs(O, exist_ok=True); log = O + '/kept.txt'; done = set(open(log).read().split()) if os.path.exists(log) else set()
        if A[0] == 'keep':
            time.sleep(6)   # a picture finished a moment ago counts too (the last one of two helpers stayed behind, Dec 24 2026)
            new = [f for f in sorted(os.path.relpath(x, O) for x in glob.glob(O + '/*/????.png')) if f not in done and time.time() - os.path.getmtime(O + '/' + f) > 5]
            if new:
                t = '%s/keep%d.tar' % (O, os.getpid()); x = tarfile.open(t, 'w'); [x.add(O + '/' + f, f) for f in new]; x.close(); send(t, '%s_%d.tar' % (pre, int(time.time()))); os.remove(t); open(log, 'a').write('\n'.join(new) + '\n')
            print('kept', len(new), 'more, in all', len(done) + len(new), flush=True)
        else:
            api, repo = hub(); from huggingface_hub import hf_hub_download as g; import re; ds = os.path.dirname(pre); got = O + '/got.txt'; had = set(open(got).read().split()) if os.path.exists(got) else set()
            try: L = [x.path for x in api.list_repo_tree(repo, ds, repo_type='dataset') if x.path.startswith(pre) and x.path.endswith('.tar') and x.path not in had]
            except Exception as e: L = []; print('nothing there', type(e).__name__)
            for f in L:
                x = tarfile.open(g(repo, f, repo_type='dataset', local_dir=O + '/.dl')); N = [m for m in x.getmembers() if m.isfile() and re.fullmatch(r'[\w]+/\d{4}\.png', m.name)]; x.extractall(O, N, filter='data'); x.close(); os.remove(O + '/.dl/' + f); open(got, 'a').write(f + '\n')
                if len(A) > 3: open(log, 'a').write('\n'.join(m.name for m in N) + '\n')   # `mine`: these are already in the repo
            print('fetched', len(L), 'parcels', flush=True)
        sys.exit()
    if A[0] == 'kit':
        with tarfile.open(A[1], 'w') as t:
            for n in ('blhome', 'cache', 'real', 'set'): t.add(os.path.join(A[2], n), 'b3/' + n)
            for f in glob.glob(A[3] + '/audio/proc/*_short.wav') + glob.glob(A[3] + '/audio/proc/*.json'): t.add(f, 'audio/' + os.path.basename(f))
        print(os.path.getsize(A[1]) // 10 ** 6, 'MB'); sys.exit()
    mod, root, cuts = A[0], os.path.abspath(A[1]), A[2].split(','); W = int(A[A.index('--workers') + 1]) if '--workers' in A else 3; to = A[A.index('--push') + 1] if '--push' in A else None
    art = glob.glob(ROOT + '/studio/series/*/art/b3d/%s.py' % mod)[0]; sys.path.insert(0, os.path.dirname(art)); M = __import__(mod); CUT = [c for c in M.CUTS if c['id'] in cuts]; env = dict(os.environ, PYTHONPATH=HERE); os.makedirs(root, exist_ok=True); P = []; packed = set()
    PT = os.environ.get('PART'); mine = lambda i: not PT or i % int(PT.split('/')[1]) == int(PT.split('/')[0]); left = lambda c: [i for i in range(c['n']) if mine(i) and not os.path.exists('%s/%s/%04d.png' % (root, c['id'], i))]
    while True:
        for x in [x for x in P if x[1].poll() is not None]:
            P.remove(x); print('worker for', x[0], 'ended', x[1].returncode, flush=True)
            if not any(y[0] == x[0] for y in P): [os.remove(f) for c in CUT if c['who'] == x[0] for f in glob.glob('%s/%s/*.lock' % (root, c['id']))]   # nobody holds these frames any more
        for c in CUT:
            for f in glob.glob('%s/%s/*.lock' % (root, c['id'])):
                if time.time() - os.path.getmtime(f) > 1200: os.remove(f)
            if c['id'] not in packed and not left(c):
                packed.add(c['id'])
                if to:
                    nm = c['id'] + ('_part' + PT.split('/')[0] if PT else ''); t = '%s/%s.tar' % (root, nm)
                    with tarfile.open(t, 'w') as z: [z.add('%s/%s/%04d.png' % (root, c['id'], i), '%s/%04d.png' % (c['id'], i)) for i in range(c['n']) if mine(i)]
                    send(t, '%s/%s.tar' % (to, nm)); os.remove(t)
        L = {}
        for c in CUT: L[c['who']] = L.get(c['who'], 0) + len(left(c))
        if not sum(L.values()): break
        if len(P) < W:
            own = lambda w: sum(y[0] == w for y in P); C = [w for w in L if L[w] > (8 * own(w) if own(w) else 0)]
            if C:
                w = max(C, key=lambda w: L[w] / (own(w) + 1)); lg = open('%s/worker_%s_%d.log' % (root, w, time.time()), 'w'); P.append((w, subprocess.Popen(['nice', '-n', '5', sys.executable, art, w, root, ','.join(cuts)], env=env, stdout=lg, stderr=subprocess.STDOUT))); print(time.strftime('%H:%M'), 'worker for', w, 'left', L, flush=True)
        if int(time.time()) % 300 < 20: print(time.strftime('%H:%M'), 'left', L, flush=True)
        time.sleep(20)
    [p.wait() for _, p in P]; print('ALL DONE', cuts, flush=True)
