"""Zero-dependency TikTok OAuth v2 + PKCE helper for TomatoMan (stdlib only)."""
import argparse
import base64
import hashlib
import json
import secrets
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

CRED_DIR = Path("/sdcard/Download/tiktok-api-credentials")
CLIENT_PATH = CRED_DIR / "client_secret.json"
TOKEN_PATH = CRED_DIR / "token.json"
PKCE_PATH = CRED_DIR / "pkce.json"

AUTH_URL = "https://www.tiktok.com/v2/auth/authorize/"
TOKEN_URL = "https://open.tiktokapis.com/v2/oauth/token/"


def _b64url(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def _post_form(url: str, params: dict) -> dict:
    data = urllib.parse.urlencode(params).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="ignore")
        raise RuntimeError(f"TikTok OAuth error ({e.code}): {body}") from e


def make_auth_url() -> str:
    cfg = json.loads(CLIENT_PATH.read_text())
    verifier = _b64url(secrets.token_bytes(40))
    # TikTok Desktop Login Kit requires lowercase HEX SHA-256 (not base64url)
    challenge = hashlib.sha256(verifier.encode("ascii")).hexdigest()
    state = secrets.token_urlsafe(16)
    PKCE_PATH.write_text(json.dumps({"code_verifier": verifier, "state": state}, indent=2))
    params = {
        "client_key": cfg["client_key"],
        "scope": cfg.get("scopes", "user.info.basic,video.upload"),
        "response_type": "code",
        "redirect_uri": cfg["redirect_uri"],
        "state": state,
        "code_challenge": challenge,
        "code_challenge_method": "S256",
    }
    return AUTH_URL + "?" + urllib.parse.urlencode(params)


def exchange_code(raw_code: str) -> dict:
    cfg = json.loads(CLIENT_PATH.read_text())
    pkce = json.loads(PKCE_PATH.read_text()) if PKCE_PATH.exists() else {}
    code = raw_code.strip()
    if "code=" in code:
        parsed = urllib.parse.urlparse(code)
        qs = urllib.parse.parse_qs(parsed.query)
        code = qs["code"][0]
    code = urllib.parse.unquote(code)

    body = {
        "client_key": cfg["client_key"],
        "client_secret": cfg["client_secret"],
        "code": code,
        "grant_type": "authorization_code",
        "redirect_uri": cfg["redirect_uri"],
    }
    if pkce.get("code_verifier"):
        body["code_verifier"] = pkce["code_verifier"]

    tok = _post_form(TOKEN_URL, body)
    if tok.get("error") or not tok.get("access_token"):
        raise RuntimeError(f"TikTok token exchange failed: {json.dumps(tok)}")
    tok["saved_at"] = int(time.time())
    TOKEN_PATH.write_text(json.dumps(tok, indent=2))
    PKCE_PATH.unlink(missing_ok=True)
    return tok


def refresh_token() -> dict:
    cfg = json.loads(CLIENT_PATH.read_text())
    old = json.loads(TOKEN_PATH.read_text())
    body = {
        "client_key": cfg["client_key"],
        "client_secret": cfg["client_secret"],
        "grant_type": "refresh_token",
        "refresh_token": old["refresh_token"],
    }
    tok = _post_form(TOKEN_URL, body)
    tok["saved_at"] = int(time.time())
    TOKEN_PATH.write_text(json.dumps(tok, indent=2))
    return tok


def main():
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--url", action="store_true", help="Generate TikTok OAuth login URL")
    g.add_argument("--code", help="Callback URL or authorization code to exchange for token.json")
    g.add_argument("--refresh", action="store_true", help="Refresh existing token.json")
    args = p.parse_args()

    if args.url:
        print(make_auth_url())
    elif args.code:
        tok = exchange_code(args.code)
        print(json.dumps({"ok": True, "open_id": tok.get("open_id"), "scope": tok.get("scope"), "expires_in": tok.get("expires_in"), "saved": str(TOKEN_PATH)}))
    elif args.refresh:
        tok = refresh_token()
        print(json.dumps({"ok": True, "open_id": tok.get("open_id"), "scope": tok.get("scope"), "expires_in": tok.get("expires_in"), "saved": str(TOKEN_PATH)}))


if __name__ == "__main__":
    main()
