"""Joining a 3D film on plain Colab machines (8 cores each, no GPU, two at a time), Jan 2 2027: M27, 5,786 pictures.
First send to the private masters repo (farm3.py send): the pictures as tars a, b, c (shot folders at the top), the words layer, code.tar of colab_pack.sh. Then
python3 colab_join.py <work folder> <prefix, e.g. tmp/M27> <film module> "j1=08:4 09:2 04:2" "j2=13:3 05:2"     writes <work>/j1.py ...; then, for each machine:
colab new -s j1 --high-mem;  colab exec -s j1 -f j1.py --timeout 7000     (keep that command running: a machine whose kernel is not busy is switched off after about half an hour, and everything on it is lost)
It fetches all from the repo itself through short-lived addresses (10 GB in about a minute; uploading took 40), joins 5 shots at once (shot:workers) and leaves /content/seg/<shot>.mp4, or <shot>.FAULT with the reason. Fetch every shot as soon as it is there."""
import sys, os, json; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '../../../scripts')); import requests; from channel import HF_MASTERS as R
W, PRE, MOD = sys.argv[1:4]; U = {}
for n, p in dict(a=PRE + '/all_a.tar', b=PRE + '/all_b.tar', c=PRE + '/all_c.tar', words=PRE + '/words.mov', code=PRE + '/code.tar', kit='3d/kit.tar', skins='3d/skins.tar').items():
    r = requests.get('https://huggingface.co/datasets/%s/resolve/main/%s' % (R, p), headers={'Authorization': 'Bearer ' + os.environ.get('HF_TOKEN', 'hf_proxyinjected000000000000000000000')}, allow_redirects=False, timeout=30); assert r.status_code in (302, 307), (p, r.status_code); U[n] = r.headers['location']
NODE = '''
import subprocess, os, time, json
from concurrent.futures import ThreadPoolExecutor
U = json.loads(%r); W = %r.split(); os.chdir('/content'); os.makedirs('f', exist_ok=True); os.makedirs('b3', exist_ok=True); os.makedirs('repo', exist_ok=True); os.makedirs('seg', exist_ok=True); sh = lambda c: subprocess.run(c, shell=True, capture_output=True, text=True)
def get(n):
    d = dict(a='f', b='f', c='f', kit='b3', skins='b3', code='repo').get(n)
    for k in range(3):
        r = sh("curl -sfL '%%s' | tar xf - -C %%s" %% (U[n], d) if d else "curl -sfL -o words.mov '%%s'" %% U[n])
        if r.returncode == 0: return n + ' ok'
    return n + ' FAILED ' + r.stderr[-200:]
t = time.time(); open('say', 'w').write('fetching')
with ThreadPoolExecutor(7) as E: R = list(E.map(get, U))
n = sh("find f -name '????.png' | wc -l").stdout.strip(); r = sh('bash repo/studio/engine/b3d/colab_setup.sh 2>&1 | tail -3') if False else sh("pip install -q uv; uv venv -q --python 3.13 v; uv pip install -q --python v/bin/python bpy==5.3.1 numpy scipy opencv-python-headless pillow requests onnxruntime; (apt-get -qq update; apt-get -qq install -y libxkbcommon0 libsm6 libxi6 libxxf86vm1 libxfixes3 libgl1 libegl1 ffmpeg) >/dev/null 2>&1")
open('say', 'w').write('%%s pictures %%s setup %%s %%.0f s' %% (R, n, r.stderr[-200:], time.time() - t)); print(open('say').read(), flush=True)
A = '/content/repo/studio'; e = {**os.environ, 'B3D_HOME': '/content/b3', 'RATE': '60', 'PYTHONPATH': A + '/engine/b3d:' + A + '/series/untold-mahabharata/art/b3d'}
def join(x):
    s, k = x.split(':'); r = subprocess.run(['/content/v/bin/python', 'engine/b3d/cine_reel.py', %r, '/content/f', '/content/x.mp4', '--overlay', '/content/words.mov', '--seg', '/content/seg', '--only', s, '--workers', k], cwd=A, env=e, capture_output=True, text=True)
    if r.returncode: open('/content/seg/%%s.FAULT' %% s, 'w').write(r.stderr[-1500:])
    open('/content/say', 'a').write('\\n%%s %%s %%.0f s' %% (s, r.returncode, time.time() - t)); print(s, r.returncode, '%%.0f' %% (time.time() - t), flush=True)
with ThreadPoolExecutor(5) as E: list(E.map(join, W))
print('ALL DONE', flush=True)
'''
for a in sys.argv[4:]: j, w = a.split('=', 1); open('%s/%s.py' % (W, j), 'w').write(NODE % (json.dumps(U), w, MOD)); print(j, w)
