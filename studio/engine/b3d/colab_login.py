"""Colab login that survives a restart. login.py link | login.py code <file with the code>"""
import sys, json, os; from importlib import resources; from colab_cli import auth as A; from google_auth_oauthlib.flow import InstalledAppFlow
P = os.path.expanduser('~/.config/colab-cli/login_state.json'); os.makedirs(os.path.dirname(P), exist_ok=True); cfg = json.loads(resources.files('colab_cli').joinpath('oauth_config.json').read_text()); f = InstalledAppFlow.from_client_config(cfg, A.PUBLIC_SCOPES); f.redirect_uri = A.REMOTE_REDIRECT_URI
if sys.argv[1] == 'link':
    u, st = f.authorization_url(prompt='consent', token_usage='remote'); assert f.code_verifier
    os.umask(0o077); json.dump(dict(v=f.code_verifier, s=st), open(P, 'w')); print(u)
else:
    f.code_verifier = json.load(open(P))['v']; f.oauth2session.scope = None; t = f.fetch_token(code=open(sys.argv[2]).read().strip()); f.oauth2session.scope = t.get('scope'); save = next(getattr(A, n) for n in ('_save_token_to_keyring', '_set_token_in_keyring', '_store_token_in_keyring') if hasattr(A, n)); save(f.credentials.to_json()); print('LOGGED IN')
