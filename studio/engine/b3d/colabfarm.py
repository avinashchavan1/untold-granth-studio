"""One film drawn on several Colab GPU machines at once, led from this computer (which draws nothing itself). Dec 26 2026.
--step 6 = first only every 6th picture at full size: a true 10-a-second preview of the whole film; the same command without it then fills in the rest, nothing is drawn twice.
python3 colabfarm.py <film module> <out folder> <work folder> --machines 4 [--hours 5] [--gpus T4,L4,G4]
<work folder>: parts/ = the kit in pieces, code.tar = the engine, setup.sh = installs both on a machine, extra/ = files that go into $B3D_HOME.
Every machine draws small pieces of about 40 pictures; whatever is not HERE is still to be done, so a machine that is lost costs only its last minutes. Pictures come over every minute or two, checked by size.
Machines are switched off when nothing is left, when this program ends for any reason, and by a watchdog of its own (--watch) if this program itself dies."""
import sys, os, json, time, subprocess, threading, glob, re, argparse, importlib
if not os.environ.get('RATE'): os.environ['RATE'] = '60'   # the machines draw 60 a second: count the same way here (forgotten once, Dec 27 2026)
A = argparse.ArgumentParser(); A.add_argument('mod'); A.add_argument('out'); A.add_argument('work'); A.add_argument('--machines', type=int, default=4); A.add_argument('--hours', type=float, default=5); A.add_argument('--gpus', default='T4,L4,G4'); A.add_argument('--watch', type=int); A.add_argument('--lanes', type=int, default=3); A.add_argument('--dry', action='store_true'); A.add_argument('--names'); A.add_argument('--shots'); A.add_argument('--who'); A.add_argument('--plan'); A.add_argument('--first', default=''); A.add_argument('--adopt', action='store_true'); A.add_argument('--auto', action='store_true'); A.add_argument('--empty', action='store_true'); A.add_argument('--keep', action='store_true'); A.add_argument('--step', type=int, default=1)
a = A.parse_args(); W = os.path.abspath(os.path.expanduser(a.work)); OUT = os.path.abspath(os.path.expanduser(a.out)); BEAT = W + '/beat'; names = a.names.split(',') if a.names else ['m%d' % (k + 1) for k in range(a.machines)]   # --names m2: a second leader with its own machine, its own <work folder> and its own --who (a GPU and a processor machine side by side, P05); os.makedirs(OUT, exist_ok=True)
def colab(*q, t=60):
    try: return subprocess.run(['colab', *q], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=t)
    except subprocess.TimeoutExpired: return subprocess.CompletedProcess(q, 99, '', 'timeout')
def off(n):   # --keep: when every picture is here the machine stays on for the next film
    if a.keep and not a.watch and not left(): print('kept on', n, flush=True); return True
    for _ in range(5):
        colab('stop', '-s', n, t=60)
        if '[%s]' % n not in colab('sessions', t=40).stdout: return True
        time.sleep(4)
    print('!! STILL ON', n, flush=True); return False
if a.watch:   # the watchdog: switches everything off when the leader is gone or silent for 12 minutes
    while True:
        time.sleep(20)
        try: os.kill(a.watch, 0); alive = time.time() - os.path.getmtime(BEAT) < 720
        except OSError: alive = False
        if not alive: [off(n) for n in names]; print('watchdog: all off', flush=True); sys.exit()
sys.argv = sys.argv[:1]; M = importlib.import_module(a.mod); lock = threading.RLock(); say = lambda *q: print(time.strftime('%H:%M:%S'), *q, flush=True)
def need():   # every picture of the film that is not here yet: {folder: [numbers]}
    N = {}
    for c in M.SHOTS:
        for q in c['who']: N['%s_%s' % (c['id'], q['who'])] = list(range(c['n']))
        N[c['id'] + '_set'] = [i for i in range(c['n']) if not (i % c.get('every', 1) and i != c['n'] - 1 and not any(x <= i / M.FPS <= y for x, y in c.get('dense', ())))]
    return {d: [i for i in L if i % a.step == 0 and not os.path.exists('%s/%s/%04d.png' % (OUT, d, i))] for d, L in N.items() if (not a.who or d.split('_')[1] in a.who.split(',')) and (not a.shots or d.split('_')[0] in a.shots.split(','))}   # --shots 01,11 = only these (each shot of a person comes whole from ONE kind of machine); --who krishna,set = only these
RUN = time.strftime('%H%M'); PIECE = 40 if a.step == 1 else 240; given = {}   # piece -> (machine, time)
def pieces(kind):   # the pieces still to do for 'set' or a person
    f = [(x.split(':') + ['0'])[:2] for x in a.first.split(',') if x]   # --first 07_shishupala:200,09b_shishupala = these pictures (from number 200 on) before all others
    return sorted([((d, k * PIECE, k * PIECE + PIECE - 1), n) for d, L in need().items() if d.split('_')[1] == kind for k in sorted({i // PIECE for i in L}) for n in [sum(i // PIECE == k for i in L)]], key=lambda p: not any(p[0][0] == d and p[0][2] >= int(i) for d, i in f))
def take(kind, m):
    with lock:
        P = [(p, n) for p, n in pieces(kind) if p not in given]
        if not P: return None
        given[P[0][0]] = (m, time.time()); return P[0][0]
NODE = r'''
import os, sys, json, glob, subprocess, re
Q = json.loads(sys.argv[1] if len(sys.argv) > 9 else QUERY); os.chdir('/content')
ENV = 'export B3D_HOME=/content/b3 ' + ('' if Q.get('cpu') else 'GPU=1 ') + 'RATE=60 PYTHONUNBUFFERED=1 PYTHONPATH=/content/repo/studio/engine/b3d:' + Q['art'] + '; cd /content/repo/studio; '
def bg(cmd, log): subprocess.Popen('nohup bash -c "%s" > %s 2>&1 &' % (cmd.replace('"', '\\"').replace('$', '\\$'), log), shell=True, start_new_session=True)
if not os.path.exists('go'):
    open('go', 'w').write('1'); bg('cd /content; cat k.a? > kit.tar && cat m.a? > kit2.tar && rm -f k.a? m.a?; bash setup.sh; mkdir -p b3; tar xf kit2.tar -C b3; cp extra_* b3/; cd b3; for f in extra_*; do [ -e $f ] && mv $f ${f#extra_}; done; touch /content/ready', 'setup.log')
if os.path.exists('ready'):
    for l, who in Q['lanes'].items():
        if os.path.exists(l): continue
        os.makedirs(l); os.makedirs('f', exist_ok=True)
        if who == 'set': bg(ENV + 'while true; do j=$(ls -tr /content/%s/*.job 2>/dev/null | head -1); if [ -z "$j" ]; then sleep 1; continue; fi; bash $j; mv $j ${j%%.job}.out; done' % l, l + '/log')
        else: bg(ENV + '/content/v/bin/python engine/b3d/bench3.py %s %s /content/%s' % (Q['mod'], who, l), l + '/log')
for l, js in Q['jobs'].items():
    for n, s in js.items():
        f = '%s/%s' % (l, n)
        if not os.path.isdir(l) or os.path.exists(f + '.seen'): continue
        open(f + '.tmp', 'w').write(s); os.rename(f + '.tmp', f + '.job'); open(f + '.seen', 'w').write('')
sent = set(open('sent').read().split()) if os.path.exists('sent') else set()
if Q['ack'] and os.path.exists('pack_%s.list' % Q['ack']): sent |= set(open('pack_%s.list' % Q['ack']).read().split()); open('sent', 'w').write('\n'.join(sent)); 0
[os.remove(f) for f in glob.glob('pack_*')]
F = [f for f in glob.glob('f/*/0*.png') if re.search(r'/0\d{3}\.png$', f) and f not in sent][:120]; size = 0
if F and Q['pack']: open('pack_%s.list' % Q['pack'], 'w').write('\n'.join(F)); subprocess.run('tar cf pack_%s.tar -T pack_%s.list' % (Q['pack'], Q['pack']), shell=True); size = os.path.getsize('pack_%s.tar' % Q['pack'])
bad = {os.path.basename(o): open(o).read()[-300:] for o in glob.glob('L*/*.out') if 'Traceback' in open(o).read()}
print('NODE ' + json.dumps(dict(cpu=os.cpu_count(), vram=int((re.findall(r'\d+', subprocess.run('nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits', shell=True, capture_output=True, text=True).stdout) or [0])[0]), ready=os.path.exists('ready'), lanes={l: [os.path.isdir(l), len(glob.glob(l + '/*.job'))] for l in Q['lanes']}, n=len(F), size=size, bad=bad, setup=open('setup.log').read()[-160:] if os.path.exists('setup.log') and not os.path.exists('ready') else '')))
'''
ART = '/content/repo/studio/series/untold-mahabharata/art/b3d' if not os.environ.get('ART') else os.environ['ART']
def ask(n, Q):
    f = '%s/node_%s.py' % (W, n); open(f, 'w').write('QUERY = %r\n' % json.dumps(Q) + NODE); o = colab('exec', '-s', n, '-f', f, t=75).stdout; g = re.findall(r'^NODE (\{.*\})\s*$', o, re.M); return json.loads(g[-1]) if g else None
def auto(cpu, vram=0):   # --auto: as many lanes as the machine has processor cores and card memory for (measured on a T4, Dec 26 2026: a picture = ~5 s posing on ~1 core, then ~7 s drawing with the grain cleaned on the card; ~3 GB of card memory a lane)
    W_ = {q['who']: sum(n for _, n in pieces(q['who'])) for c in M.SHOTS for q in c['who']}; W_ = {w: n for w, n in W_.items() if n and (not a.who or w in a.who.split(','))}; tot = sum(W_.values()) or 1; L = {}
    sets = min(2 if cpu >= 24 else 1, len(pieces('set'))); n = max(2, round((cpu - sets) / 1.2)); n = min(n, max(2, int((vram - 1500) / 2000))) if vram else n   # Dec 27 2026: with 4 lanes on 8 cores a third of the processor and most of the card stood idle
    who = sorted(W_, key=lambda w: W_[w])
    S = [w for w in who for _ in range(max(1, round(n * W_[w] / tot)))]; S = (S + who[-1:] * n)[:max(n, len(who))] if who else []
    return {**{'L%d_%s' % (j, w): w for j, w in enumerate(S)}, **{'Ls%d' % j: 'set' for j in range(sets)}}   # the person is part of the name: a lane keeps its person for life
def plan(k):   # --plan S0:shishupala,L0:krishna,Ls:set = the lanes of machine 1 said outright
    if a.plan and k == 0: return dict(x.split(':') for x in a.plan.split(','))
    return share(k)
def share(k):   # who sits in which lane of machine k: the places and the person with less to draw go first
    who = sorted({q['who'] for c in M.SHOTS for q in c['who'] if pieces(q['who'])}, key=lambda w: sum(n for _, n in pieces(w))); L = []
    P = {w: sum(n for _, n in pieces(w)) for w in who}; tot = sum(P.values()) or 1; lanes = a.machines * a.lanes; S = []
    for w in who: S += [w] * (max(1, round(lanes * P[w] / tot)) if P[w] else 0)
    S = (S + [who[-1]] * lanes)[:lanes]; mine = S[k * a.lanes:(k + 1) * a.lanes]; return dict([('L%d' % j, w) for j, w in enumerate(mine)] + ([('Ls', 'set')] if k < 2 and pieces('set') else []))
END = time.time() + a.hours * 3600; stopall = threading.Event()
def left(): return sum(len(L) for L in need().values())
def job(p, who):
    d, x, y = p; sh = d.split('_')[0]
    if who == 'set': return "PICK='%d <= i <= %d and i %% %d == 0' /content/v/bin/python engine/b3d/cine_set.py %s /content/f %s 1280 20\n" % (x, y, a.step, a.mod, sh)
    return "import sys, importlib\nsys.modules.pop('%s', None); M = importlib.import_module('%s')\n" % (a.mod, a.mod) + "os.environ['FRAMES'] = '%d-%d'; os.environ['PART'] = '0/%d'\nC.shoot(M, who, s, A, '/content/f', '%s', 720, 1280, 5)\n" % (x, y, a.step, sh)
def machine(k):
    n = names[k]; gp = a.gpus.split(','); g = k   # the machines ask for different kinds at the same time
    while not stopall.is_set() and left() and time.time() < END:
        had = (a.adopt or a.empty) and g == k and 'Hardware' in colab('status', '-s', n, t=40).stdout   # --adopt: a machine that an earlier leader left running (stop that leader with kill -9, the watchdog too: then it cannot switch the machine off)
        G = gp[g % len(gp)]; g += 1; r = subprocess.CompletedProcess(0, 0, '', '') if had else colab('new', '-s', n, '--gpu', G, *(['--high-mem'] if G != 'L4' else []), t=330); s = colab('status', '-s', n, t=40).stdout
        if 'Hardware' not in s: ST[n]['why'] = (r.stdout + r.stderr).strip().split('\n')[-1][:140]; say(n, G, 'not free:', ST[n]['why']); stopall.wait(900 if 'precondition' in ST[n]['why'] else 20 + 10 * k); continue   # refused outright (one GPU per account at a time, Dec 26 2026): ask again only every quarter of an hour
        ST[n]['got'] = G; t0 = time.time(); say(n, 'ADOPTED' if had else 'GOT', G)
        try: work(k, n, had)
        except Exception as e: say(n, 'error', repr(e)[:200])
        off(n); ST[n]['got'] = None; say(n, 'off after %.0f min' % ((time.time() - t0) / 60))
        with lock: [given.pop(p) for p in [p for p, v in given.items() if v[0] == n]]
def up(n, src, dst):
    for _ in range(4):
        if 'Uploaded' in colab('upload', '-s', n, src, dst, t=240).stdout: return
        time.sleep(3)
    raise RuntimeError('upload failed ' + dst)
def work(k, n, had=False):
    from concurrent.futures import ThreadPoolExecutor
    F = [(f, '/content/' + os.path.basename(f)) for f in sorted(glob.glob(W + '/parts/*')) + [W + '/code.tar', W + '/setup.sh']] + [(f, '/content/extra_' + os.path.basename(f)) for f in glob.glob(W + '/extra/*')]
    if not had or a.empty:   # --empty: the machine is ours already but has nothing on it yet
        a.empty = False
        with ThreadPoolExecutor(6) as E: list(E.map(lambda x: up(n, *x), F))
        for tr in range(6):   # a piece can arrive full of zeros and still be called "Uploaded" (Dec 27 2026: tar stopped there without a word, every lane died): compare every piece
            import hashlib; want = {d: hashlib.md5(open(f, 'rb').read()).hexdigest() for f, d in F}; q = W + '/md5_%s.py' % n; open(q, 'w').write("import hashlib, os\nprint('MD5 ' + repr({d: hashlib.md5(open(d, 'rb').read()).hexdigest() if os.path.exists(d) else '' for d in %r}))" % (list(want),)); m = re.search(r'MD5 (\{.*\})', colab('exec', '-s', n, '-f', q, '--timeout', '100', t=150).stdout); got = eval(m.group(1), {}) if m else {}
            wrong = [(f, d) for f, d in F if got.get(d) != want[d]]
            if not wrong: break
            if m: say(n, 'pieces damaged on the way, again:', [os.path.basename(f) for f, _ in wrong]); [up(n, *x) for x in wrong]
        else: raise RuntimeError('the kit never arrived whole')
        say(n, 'kit uploaded')
    if a.auto:
        r = None
        while r is None and not stopall.is_set(): r = ask(n, dict(lanes={}, jobs={}, ack=None, pack='', mod=a.mod, art=ART, cpu=a.gpus == 'CPU'))
        lanes = auto(r['cpu'], r['vram']); say(n, r['cpu'], 'cores, lanes', lanes)
    else: lanes = plan(k)
    room = len(lanes); jobs = {l: {} for l in lanes}; mine = {}; ack = pack = None; c = 0; bad = 0; last = time.time(); idle = 0
    while not stopall.is_set() and time.time() < END:
        c += 1; pack = '%s%s_%d' % (n, RUN, c); r = ask(n, dict(lanes=lanes, jobs=jobs, ack=ack, pack=pack, mod=a.mod, art=ART, cpu=a.gpus == 'CPU'))
        if r is None:
            bad += 1; say(n, 'no answer', bad)
            if bad >= 6: return
            time.sleep(8); continue
        bad = 0; ack = None
        if r['size']:
            f = '%s/%s.tar' % (W, pack); colab('download', '-s', n, '/content/pack_%s.tar' % pack, f, t=240)
            if os.path.exists(f) and os.path.getsize(f) == r['size']: subprocess.check_call(['tar', 'xf', f, '-C', OUT, '--strip-components', '1']); ack = pack; last = time.time(); ST[n]['pics'] += r['n']
            os.path.exists(f) and os.remove(f)
        for b, tx in r['bad'].items():
            if b not in ST[n]['bad']: ST[n]['bad'][b] = tx; say(n, 'FAULT', b, tx[-160:].replace('\n', ' '))
        if len(ST[n]['bad']) > 6: say(n, 'too many faults, stopping this machine'); stopall.set(); return
        if r['setup'] and c % 4 == 0: say(n, 'setting up:', r['setup'].strip().split('\n')[-1][:90])
        if a.auto and r['ready']:   # a lane whose person (or place) has nothing left gives its room to whoever still has the most to do
            free = {w: sum(x for p, x in pieces(w) if p not in given) for w in {q['who'] for c in M.SHOTS for q in c['who']} if not a.who or w in a.who.split(',')}; most = max(free, key=free.get)
            work_ = [l for l, w in lanes.items() if not r['lanes'].get(l, [0, 0])[0] or r['lanes'][l][1] or (free.get(w) if w != 'set' else any(p not in given for p, _ in pieces('set')))]
            if len(work_) < room and free[most]: l = 'L%s_%s' % (RUN + str(c), most); lanes[l] = most; jobs[l] = {}; say(n, 'new lane', l); r['lanes'][l] = [False, 0]
        busy = 0
        for l, who in lanes.items():
            on, q = r['lanes'][l]; busy += q
            if on and q < 2 and r['ready']:
                p = take(who, n)
                if p: nm = '%s_%s%03d' % (who, RUN, len(jobs[l])); jobs[l][nm] = job(p, who); mine[p] = 1; busy += 1
        idle = idle + 1 if r['ready'] and not busy and not r['size'] else 0
        if idle >= 3: say(n, 'nothing left for this machine'); return
        if r['ready'] and time.time() - last > 1500: say(n, '25 minutes without a picture'); return
        time.sleep(4 if ack else 25)
ST = {n: dict(got=None, pics=0, bad={}, why='') for n in names}
if a.dry: N = need(); print({d: len(L) for d, L in N.items()}, left()); [print(names[k], plan(k)) for k in range(a.machines)]; print(take('set', 'x'), take('krishna', 'x')); sys.exit()
open(BEAT, 'w').write(''); WD = subprocess.Popen([sys.executable, os.path.abspath(__file__), a.mod, OUT, W, '--machines', str(a.machines), *(['--names', a.names] if a.names else []), '--watch', str(os.getpid())], stdout=open(W + '/watch.log', 'w'), stderr=subprocess.STDOUT, start_new_session=True)
T = [threading.Thread(target=machine, args=(k,), daemon=True) for k in range(a.machines)]; [t.start() for t in T]; n0 = left(); t0 = time.time(); last = 0
try:
    while left() and time.time() < END and any(t.is_alive() for t in T) and not stopall.is_set():
        os.utime(BEAT); time.sleep(15)
        if time.time() - last > 300: last = time.time(); say('LEFT %d of %d' % (left(), n0), {n: (v['got'], v['pics']) for n, v in ST.items()})
finally:
    if a.keep and not left(): WD.kill()   # else the watchdog would switch the kept machine off
    stopall.set(); [t.join(120) for t in T]; [off(n) for n in names]; say('END, left', left(), colab('sessions').stdout.strip()[-120:])
