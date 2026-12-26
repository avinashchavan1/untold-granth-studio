"""timeline.json -> timeline_film.json, the words of the 3D film for render.js overlay (TIMELINE=timeline_film.json): one entry per spoken SENTENCE, big 2-4 word captions (short), so a caption never runs from one sentence into the next. python3 make_timeline_film.py"""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(H + '/timeline.json')); S = []
for s in T['shots']:
    en = re.findall(r'[^.!?]+[.!?]+', s['en']); en = [e.strip() for e in en]; st = s['sent']; f = T['fps']
    if s.get('cta') or len(st) < 2 or len(en) < 2: S.append(dict(s)); continue
    en = en[:len(st) - 1] + [' '.join(en[len(st) - 1:])]
    for k, t in enumerate(st):
        e = dict(s); e.pop('units', None); n = st[k + 1] if k + 1 < len(st) else s['speech']; env = s['env'][int(t * f):int(n * f)]; on = [i for i, v in enumerate(env) if v > .06]
        v0 = s['vStart'] + t; a = s['start'] if k == 0 else v0 - .1; b = s['vStart'] + n - .1 if k + 1 < len(st) else s['start'] + s['dur']
        e.update(en=en[k], start=round(a, 4), dur=round(b - a, 4), vStart=round(v0, 4), aStart=round(v0, 4), speech=round((on[-1] + 2) / f if on else n - t, 3), sent=[0.0], env=env)
        if k: e.pop('card', None); e.pop('quote', None)
        S.append(e)
S[-1]['en'] = S[-1]['en'].rstrip() + ' Follow for more such truths.' if 'Follow' not in S[-1]['en'] else S[-1]['en']   # what the narrator says last
for i, s in enumerate(S, 1): s['line'] = s['id']; s['id'] = i
json.dump({**T, 'short': True, 'cta_over_art': True, 'shots': S}, open(H + '/timeline_film.json', 'w'), ensure_ascii=False, indent=1)
y = {**S[-1], 'en': S[-1]['en'].replace('Follow for', 'Subscribe for')}; json.dump({**T, 'short': True, 'cta_over_art': True, 'shots': S[:-1] + [y]}, open(H + '/timeline_film_youtube.json', 'w'), ensure_ascii=False, indent=1)   # YouTube says SUBSCRIBE
for s in S: print(s['id'], s['line'], '%.2f' % s['start'], '%.2f' % s['dur'], '%.2f' % s['speech'], s['en'])
