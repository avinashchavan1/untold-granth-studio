#!/usr/bin/env python3
"""Build the app and deploy it to the channel's Vercel project (channel.json → infra.vercel_project_id, vercel_team_id, app_url).
Uploads the built files (dist/ + vercel.json) straight to the Vercel API: no Git link needed. The Vercel token is injected by the
environment proxy (network secret for api.vercel.com); never put it in code."""
import hashlib, json, os, subprocess, sys, time, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
C = json.load(open("channel.json")); INF = C["infra"]; TEAM, PRJ = INF["vercel_team_id"], INF["vercel_project_id"]
API, H = "https://api.vercel.com", {"Authorization": "Bearer proxy-injected"}
def call(method, path, body=None, headers=None, raw=None):
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    h = dict(H, **(headers or {})); h.setdefault("Content-Type", "application/json")
    rq = urllib.request.Request(f"{API}{path}{'&' if '?' in path else '?'}teamId={TEAM}", data, h, method=method)
    try: return json.load(urllib.request.urlopen(rq, timeout=120))
    except urllib.error.HTTPError as e: sys.exit(f"Vercel {method} {path}: {e.code} {e.read().decode()[:400]}")
if "--no-build" not in sys.argv: subprocess.run(["npm", "run", "build"], check=True)
files = [(os.path.relpath(os.path.join(r, f), "dist"), os.path.join(r, f)) for r, _, fs in os.walk("dist") for f in fs if f not in ("_redirects", "_headers")]
files.append(("vercel.json", "vercel.json"))
listing = []
for name, path in files:
    b = open(path, "rb").read(); sha = hashlib.sha1(b).hexdigest()
    call("POST", "/v2/files", raw=b, headers={"Content-Type": "application/octet-stream", "x-vercel-digest": sha, "Content-Length": str(len(b))})
    listing.append({"file": name.replace(os.sep, "/"), "sha": sha, "size": len(b)})
d = call("POST", "/v13/deployments", {"name": INF.get("vercel_project", "app"), "project": PRJ, "target": "production", "files": listing,
                                      "projectSettings": {"framework": None, "buildCommand": "", "installCommand": "", "outputDirectory": None}})
did = d["id"]
for _ in range(60):
    s = call("GET", f"/v13/deployments/{did}"); st = s.get("readyState")
    if st in ("READY", "ERROR", "CANCELED"): break
    time.sleep(3)
print(f"deploy {did}: {st} → {C['app_url']}  ({len(listing)} files; this build: https://{s.get('url')})")
sys.exit(0 if st == "READY" else 1)
