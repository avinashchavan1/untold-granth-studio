"""The words of the film (m22f.LINES) -> timeline_film.json for render.js overlay: one entry per spoken line, from its first real word (captions, hook card, verse bands, FOLLOW). python3 make_timeline_film.py (PLATFORM=youtube: the SUBSCRIBE ending -> timeline_film_youtube.json)"""
import json, os, sys, wave, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/../../../art/b3d']; import m22f as M
old = json.load(open(H + '/timeline_short.json')); Q = {s['id']: s.get('quote') for s in old['shots']}; CITE = {4: 'Mahabharata 3.284.11, 15 (CE)', 5: 'Mahabharata 3.284.24-29 (CE)', 6: 'Mahabharata 3.284.24-29 (CE)', 7: 'Mahabharata 3.286.13-14 (CE)', 10: 'Mahabharata 3.294.2-6 (CE)', 11: 'Mahabharata 3.294.13 (CE)', 12: 'Mahabharata 3.294.14 (CE)', 13: 'Mahabharata 3.294.21 (CE)', 15: 'Mahabharata 3.294.38 (CE)'}
S = []
for i, (who, f, a, b, t, hi, en) in enumerate(M.LINES, 1):
    w = wave.open(H + '/../audio/proc/' + f); sr = w.getframerate(); x = np.frombuffer(w.readframes(10 ** 8), 'i2').reshape(-1, w.getnchannels())[:, 0] / 32768.; x = x[int(a * sr):int(b * sr)]
    ev = [float(np.sqrt((x[int(k * sr / 30):int((k + 1) * sr / 30)] ** 2).mean() + 1e-12)) for k in range(int(len(x) / sr * 30))]; on = [k for k, v in enumerate(ev) if v > .06 * max(ev)]; sp = (on[-1] + 2) / 30; cut = max(0, on[0] - 3); lead = cut / 30; ev = ev[cut:]; t += lead; sp -= lead; st = 0 if i == 1 else t - .1
    s = dict(id=i, voice=who, en=en, hi=hi, start=round(st, 3), vStart=t, aStart=t, speech=round(sp, 3), audioLen=round(len(x) / sr - lead, 3), sent=[0.0], env=[round(v / max(ev), 3) for v in ev], audio='audio/proc/' + f)
    if i in CITE: s['cite'] = CITE[i]
    if i == 4: s['quote'] = Q[3]
    if i == 12: s['quote'] = Q[10]
    if i == 1: s['card'] = old['shots'][0]['card']
    if i == 16: s.update(cta=True, sent=[0.0, round(4.108 - lead, 3)], audio_youtube='audio/proc/s12y.wav')
    S.append(s)
for a, b in zip(S, S[1:] + [None]): a['dur'] = round((b['start'] if b else M.TOTAL) - a['start'], 3)
json.dump({**{k: v for k, v in old.items() if k != 'shots'}, 'total': M.TOTAL, 'shots': S}, open(H + ('/timeline_film_youtube.json' if os.environ.get('PLATFORM') == 'youtube' else '/timeline_film.json'), 'w'), ensure_ascii=False, indent=1); print([(s['id'], s['start'], s['dur'], s['speech']) for s in S])
