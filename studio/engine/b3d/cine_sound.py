"""Sound for a film-camera scene (Dec 23 2026): voices, music that breathes round them, the river, steps, cape, armour, a hush before the reveal.  cine_sound.py <module with SOUND> <sfx dir> <out.wav>
M.SOUND = dict(voice=[(file, at, gain)], music=(file, from_s, gain), hush=[(t0, t1, level)], fx=[(name, at, gain dB, from_s, to_s)], bed=(name, gain dB))"""
import sys, os, subprocess, importlib, numpy as np, re
mod, SFX, out = sys.argv[1:4]; sys.argv = sys.argv[:1]; M = importlib.import_module(mod); SR = 48000; N = int(M.TOTAL * SR); Q = M.SOUND
def rd(f, a=0, b=None): x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4').reshape(-1, 2).copy(); return x[int(a * SR):int(b * SR) if b else None]
def fade(x, i=.008, o=.05): x = x.copy(); n, m = max(1, int(i * SR)), max(1, int(o * SR)); n, m = min(n, len(x)), min(m, len(x)); x[:n] *= np.linspace(0, 1, n)[:, None]; x[-m:] *= np.linspace(1, 0, m)[:, None] ** 1.5; return x
def put(buf, x, at): i = int(at * SR); j = max(0, -i); i = max(0, i); n = min(len(x) - j, N - i); buf[i:i + n] += x[j:j + n] if n > 0 else 0
def env(x, ms): k = int(ms / 1000 * SR); p = np.convolve((x ** 2).mean(1), np.ones(k) / k, 'same'); return np.sqrt(p)
db = lambda g: 10 ** (g / 20); Z = lambda: np.zeros((N, 2), 'f8'); t = np.arange(N) / SR; V, MU, FX, BED = Z(), Z(), Z(), Z()
for f, at, g in Q['voice']: x = rd(f); x = x * (.16 / np.percentile(env(x, 100)[::480], 85)) * db(g); put(V, x, at)   # every speaker equally loud, whatever level he was recorded at
f, a, g = Q['music']; put(MU, fade(rd(f, a, a + M.TOTAL), .02, .9), 0); MU *= db(g); n, g = Q['bed']; put(BED, fade(rd('%s/%s.mp3' % (SFX, n), 0, M.TOTAL), .15, .8), 0); BED *= db(g)
for n, at, g, a, b in Q['fx']: x = rd('%s/%s.mp3' % (SFX, n), a, b); put(FX, fade(x) * db(g) / max(.05, np.abs(x).max()), at)
sp = np.clip(env(V, 120) / .05, 0, 1); k = int(.12 * SR); sp = np.convolve(sp, np.ones(k) / k, 'same'); h = np.ones(N)
for a, b, lv in Q['hush']: w = np.clip((t - a) / .22, 0, 1) * np.clip((b - t) / .05, 0, 1); h *= 1 - (1 - lv) * w
mix = V + MU * (1 - .50 * sp)[:, None] * h[:, None] + BED * (1 - .35 * sp)[:, None] * (.25 + .75 * h)[:, None] + FX * (1 - .30 * sp)[:, None]; raw = out + '.raw.wav'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', raw], input=mix.tobytes(), check=True); I = lambda f: float(re.findall(r'I:\s+(-?[\d.]+) LUFS', subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr)[-1])
g = -14 - I(raw)
for _ in range(3): subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', 'volume=%.2fdB,alimiter=limit=.80:attack=4:release=80:level=0,aresample=%d' % (g, SR), '-c:a', 'pcm_s16le', out], check=True); L = I(out); g += -14 - L
os.remove(raw); print('sound', out, 'loudness %.1f' % L)
