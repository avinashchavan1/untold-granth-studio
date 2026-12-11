#!/usr/bin/env bash
# Build the app and deploy it: to Vercel when channel.json → infra.vercel_project_id is set (scripts/deploy_vercel.py),
# else to the Netlify site (scripts/deploy_netlify.sh). Tokens are network secrets injected by the environment proxy.
set -euo pipefail
cd "$(dirname "$0")/.."
if python3 -c "import json,sys; sys.exit(0 if json.load(open('channel.json'))['infra'].get('vercel_project_id') else 1)"; then
  exec python3 scripts/deploy_vercel.py "$@"
fi
exec bash scripts/deploy_netlify.sh
