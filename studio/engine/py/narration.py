#!/usr/bin/env python3
"""Narrator lines for voices with engine=elevenlabs.

  list    -> prints every narrator unit + the exact request (voice_id, model, text with [tags]) and the
             file name it must be saved as. Use this when generating through the ElevenLabs connector.
  api     -> generates them directly with the ElevenLabs HTTP API (needs ELEVENLABS_API_KEY, or a network
             secret for api.elevenlabs.io injected by the environment proxy). Skips files that exist.
  jobs    -> no key or service secret here (e.g. a Claude Duet workspace with only the Supabase connector)? Writes one-use voice
             jobs: writes one SQL insert (text, voice, sha256 of a random token per line) to /tmp/voice_jobs/<reel>.sql, to run with the connector's execute_sql;
             the tokens stay in /tmp/voice_jobs/ (mode 600), never printed. `jobs N` forces N takes per line.
  fetch   -> after that insert: asks the studio's `voice` function to make each job (key saved on Connections → Voices) and
             saves the audio to the listed take path. Each token works once and expires 30 min after the insert.
  import  -> converts audio/narrator/sXX_i_tK.mp3 into audio/cb/sXX_i_tK.wav for the take picker.
  chars   -> character count (ElevenLabs bills per character)."""
import os, sys, json, subprocess, urllib.request, urllib.error
import localenv  # noqa: E402,F401  keys from .env.local off the cloud (same folder)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import *

def narr_units():
    """(shot id, unit index, voice, text, variant): variant "y" = the YouTube call-to-action line of a "cta" shot."""
    for sh in SCRIPT["shots"]:
        for var, us in (("", units(sh)), ("y", cta_units(sh))):
            for i, (txt, v, say, ex, cfg) in enumerate(us):
                if CAST[v].get("engine") == "elevenlabs": yield sh["id"], i, v, say, var

# takes per line (credits!): series.json → voice_takes, e.g. {"default": 1, "hook": 2, "reveal": 2, "sloka": 3}
# (owner, Nov 28 2026: one take for ordinary lines, more only where the delivery matters). `api N` forces N for every line.
_VT = {"default": 2, **(SER.get("voice_takes") or {})}
_SH = {sh["id"]: sh for sh in SCRIPT["shots"]}
def takes_for(sid, i):
    sh = _SH.get(sid, {})
    if sh.get("sloka_unit") == i or sh.get("proof"): return _VT.get("sloka", _VT["default"])
    if sid == SCRIPT["shots"][0]["id"]: return _VT.get("hook", _VT["default"])
    if sh.get("reveal"): return _VT.get("reveal", _VT["default"])
    return _VT["default"]

cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
if cmd == "list":
    for sid, i, v, say, var in narr_units():
        c = CAST[v]; print(json.dumps({"file": f"audio/narrator/s{sid:02d}{var}_{i}_t1.mp3", "voice_id": c["voice_id"], "model_id": c["model"], "prompt": say}, ensure_ascii=False))
elif cmd == "chars":
    n = sum(len(say) for sid, i, v, say, var in narr_units()); t = sum(len(say) * takes_for(sid, i) for sid, i, v, say, var in narr_units())
    print(n, "characters per take ·", t, "with the take rule (series.json → voice_takes)")
elif cmd == "api":
    force = int(sys.argv[2]) if len(sys.argv) > 2 else None
    key = os.environ.get("ELEVENLABS_API_KEY", "proxy-injected")
    for sid, i, v, say, var in narr_units():
        c = CAST[v]
        for k in range(1, (force or takes_for(sid, i)) + 1):
            p = take_path(sid, i, k, "mp3", "narrator", var)
            if os.path.exists(p): continue
            req = {"text": say, "model_id": c["model"], "language_code": c.get("language", "hi")}
            if c.get("voice_settings"): req["voice_settings"] = c["voice_settings"]          # cast.json → voice_settings (e.g. stability) when the owner picked one
            body = json.dumps(req).encode()
            _u, _h = localenv.eleven(f"/v1/text-to-speech/{c['voice_id']}?output_format=mp3_44100_128")   # cloud: via the app's relay (key saved in the app)
            rq = urllib.request.Request(_u, body, {**_h, "Content-Type": "application/json"})
            data = urllib.request.urlopen(rq, timeout=120).read(); open(p, "wb").write(data); print("saved", p, flush=True)   # fetch first: a refused request must not leave an empty file
elif cmd in ("jobs", "fetch"):
    import hashlib, secrets, uuid
    jdir = "/tmp/voice_jobs"; os.makedirs(jdir, mode=0o700, exist_ok=True)
    jfile = os.path.join(jdir, os.path.basename(os.path.normpath(REEL)) + ".json")
    if cmd == "jobs":
        force = int(sys.argv[2]) if len(sys.argv) > 2 else None
        jobs, rows = [], []
        q = lambda x: "null" if x is None else "'" + str(x).replace("'", "''") + "'"
        for sid, i, v, say, var in narr_units():
            c = CAST[v]
            for k in range(1, (force or takes_for(sid, i)) + 1):
                p = take_path(sid, i, k, "mp3", "narrator", var)
                if os.path.exists(p): continue
                jid, tok = str(uuid.uuid4()), secrets.token_hex(32)
                jobs.append({"id": jid, "token": tok, "file": p})
                vs = json.dumps(c["voice_settings"]) if c.get("voice_settings") else None
                rows.append(f"({q(jid)}, {q(say)}, {q(c['voice_id'])}, {q(c['model'])}, {q(c.get('language', 'hi'))}, "
                            f"{q(vs)}::jsonb, {q(hashlib.sha256(tok.encode()).hexdigest())}, 'narration jobs')")
        if not rows: print("-- nothing to make: every take file exists"); sys.exit(0)
        fd = os.open(jfile, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w") as f: json.dump(jobs, f)
        sql = jfile[:-5] + ".sql"   # text + hashes only, safe to read and pass to the connector
        open(sql, "w", encoding="utf-8").write("insert into public.voice_jobs (id, text, voice_id, model_id, language_code, voice_settings, token_hash, requested_by) values\n"
                                               + ",\n".join(rows) + ";\n")
        print(f"{len(rows)} jobs, {sum(len(say) for sid, i, v, say, var in narr_units())} chars per take. Run the SQL in {sql} with the Supabase connector's execute_sql, then `narration fetch` within 30 min")
    else:
        url = json.load(open(os.path.join(localenv.ROOT, "channel.json")))["infra"]["supabase_url"].rstrip("/")
        jobs = json.load(open(jfile)) if os.path.exists(jfile) else []
        for j in jobs:
            rq = urllib.request.Request(f"{url}/functions/v1/voice/{j['id']}", b"", {"x-job-token": j["token"]}, method="POST")
            try:
                data = urllib.request.urlopen(rq, timeout=180).read()
                os.makedirs(os.path.dirname(j["file"]), exist_ok=True); open(j["file"], "wb").write(data); print("saved", j["file"], flush=True)
            except urllib.error.HTTPError as e:
                print("failed", j["file"], e.code, e.read()[:300].decode("utf-8", "replace"), flush=True)   # 401 = spent/expired/unknown
        os.remove(jfile)   # every token is spent once tried: for anything that failed, run `narration jobs` again for a fresh one
elif cmd == "import":
    n = 0
    for f in sorted(os.listdir(os.path.join(AUD, "narrator"))):
        if not f.endswith(".mp3"): continue
        dst = os.path.join(AUD, "cb", f[:-4] + ".wav")
        if os.path.exists(dst) and os.path.getmtime(dst) > os.path.getmtime(os.path.join(AUD, "narrator", f)): continue
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(AUD, "narrator", f), "-ac", "1", "-ar", "44100", "-c:a", "pcm_s16le", dst], check=True); n += 1
    print("imported", n, "narrator takes")
