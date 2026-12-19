"""Official YouTube Data API v3 uploader using Desktop OAuth 2.0 + requests (no extra pip deps)."""
import argparse
import http.server
import json
import os
import secrets
import sys
import threading
import time
import urllib.parse
from pathlib import Path
import requests

CRED_DIR = Path("/sdcard/Download/youtube-api-credentials")
CLIENT_SECRET_PATH = CRED_DIR / "client_secret.json"
TOKEN_PATH = CRED_DIR / "token.json"
SCOPE = "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly"


def load_client():
    if not CLIENT_SECRET_PATH.exists():
        raise FileNotFoundError(f"Missing {CLIENT_SECRET_PATH}")
    data = json.loads(CLIENT_SECRET_PATH.read_text())
    return data["installed"]


def refresh_or_auth(open_auth_only: bool = False) -> str:
    cfg = load_client()
    if TOKEN_PATH.exists() and not open_auth_only:
        tok = json.loads(TOKEN_PATH.read_text())
        if tok.get("expires_at", 0) > time.time() + 60 and tok.get("access_token"):
            return tok["access_token"]
        if tok.get("refresh_token"):
            r = requests.post(
                cfg["token_uri"],
                data={
                    "client_id": cfg["client_id"],
                    "client_secret": cfg["client_secret"],
                    "refresh_token": tok["refresh_token"],
                    "grant_type": "refresh_token",
                },
                timeout=30,
            )
            if r.ok:
                nt = r.json()
                tok["access_token"] = nt["access_token"]
                tok["expires_at"] = time.time() + int(nt.get("expires_in", 3600))
                TOKEN_PATH.write_text(json.dumps(tok, indent=2))
                return tok["access_token"]

    # One-time Desktop OAuth loopback flow
    state = secrets.token_urlsafe(16)
    got = {"code": None, "err": None}

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            qs = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            if qs.get("state", [None])[0] != state:
                got["err"] = "state_mismatch"
            elif "error" in qs:
                got["err"] = qs["error"][0]
            else:
                got["code"] = qs.get("code", [None])[0]
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h2>YouTube API Authorized! You can close this tab.</h2>")

        def log_message(self, *_):
            pass

    srv = http.server.HTTPServer(("127.0.0.1", 0), Handler)
    port = srv.server_address[1]
    redir = f"http://127.0.0.1:{port}"
    auth_url = (
        f"{cfg['auth_uri']}?"
        + urllib.parse.urlencode({
            "client_id": cfg["client_id"],
            "redirect_uri": redir,
            "response_type": "code",
            "scope": SCOPE,
            "access_type": "offline",
            "prompt": "consent",
            "state": state,
        })
    )
    print(f"AUTH_URL {auth_url}", flush=True)
    srv.timeout = 180
    srv.handle_request()
    srv.server_close()

    if not got["code"]:
        raise RuntimeError(f"OAuth failed: {got['err']}")

    r = requests.post(
        cfg["token_uri"],
        data={
            "code": got["code"],
            "client_id": cfg["client_id"],
            "client_secret": cfg["client_secret"],
            "redirect_uri": redir,
            "grant_type": "authorization_code",
        },
        timeout=30,
    )
    r.raise_for_status()
    tok = r.json()
    tok["expires_at"] = time.time() + int(tok.get("expires_in", 3600))
    TOKEN_PATH.write_text(json.dumps(tok, indent=2))
    print(f"TOKEN_SAVED {TOKEN_PATH}", flush=True)
    return tok["access_token"]


def upload_video(args):
    token = refresh_or_auth()
    vpath = Path(args.video)
    if not vpath.exists():
        raise FileNotFoundError(f"Video not found: {vpath}")

    status_obj = {
        "privacyStatus": args.privacy,
        "selfDeclaredMadeForKids": False,
    }
    if args.publish_at:
        status_obj["privacyStatus"] = "private"
        status_obj["publishAt"] = args.publish_at

    meta = {
        "snippet": {
            "title": args.title[:100],
            "description": args.description,
            "tags": [t.strip() for t in args.tags.split(",") if t.strip()] if args.tags else [],
            "categoryId": args.category_id,
            "defaultLanguage": "en",
        },
        "status": status_obj,
    }

    fsize = vpath.stat().st_size
    init_res = requests.post(
        "https://www.googleapis.com/upload/youtube/v3/videos",
        params={"uploadType": "resumable", "part": "snippet,status"},
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json; charset=UTF-8",
            "X-Upload-Content-Length": str(fsize),
            "X-Upload-Content-Type": "video/mp4",
        },
        json=meta,
        timeout=30,
    )
    init_res.raise_for_status()
    upload_url = init_res.headers["Location"]

    chunk = 2 * 1024 * 1024
    with vpath.open("rb") as fh:
        pos = 0
        while pos < fsize:
            buf = fh.read(chunk)
            end = pos + len(buf) - 1
            for attempt in range(4):
                try:
                    r = requests.put(
                        upload_url,
                        headers={
                            "Content-Length": str(len(buf)),
                            "Content-Range": f"bytes {pos}-{end}/{fsize}",
                        },
                        data=buf,
                        timeout=180,
                    )
                    break
                except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as exc:
                    if attempt == 3:
                        raise
                    time.sleep(2 * (attempt + 1))
            if r.status_code in (200, 201):
                vid_data = r.json()
                break
            if r.status_code != 308:
                r.raise_for_status()
            pos += len(buf)
            print(f"UPLOAD_PCT {int(pos * 100 / fsize)}%", flush=True)

    vid_id = vid_data["id"]
    print(f"UPLOAD_OK id={vid_id} url=https://youtu.be/{vid_id}", flush=True)

    if args.thumbnail:
        tpath = Path(args.thumbnail)
        if tpath.exists():
            tr = requests.post(
                "https://www.googleapis.com/upload/youtube/v3/thumbnails/set",
                params={"videoId": vid_id, "uploadType": "media"},
                headers={"Authorization": f"Bearer {token}", "Content-Type": "image/jpeg"},
                data=tpath.read_bytes(),
                timeout=60,
            )
            print(f"THUMB_STATUS {tr.status_code}", flush=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--auth-only", action="store_true")
    p.add_argument("--video", default="")
    p.add_argument("--thumbnail", default="")
    p.add_argument("--title", default="")
    p.add_argument("--description", default="")
    p.add_argument("--tags", default="")
    p.add_argument("--privacy", default="private", choices=["private", "unlisted", "public"])
    p.add_argument("--publish-at", default="", help="ISO-8601 UTC e.g. 2026-12-14T12:00:00Z")
    p.add_argument("--category-id", default="24")
    args = p.parse_args()

    if args.auth_only:
        refresh_or_auth(open_auth_only=True)
        return
    upload_video(args)


if __name__ == "__main__":
    main()
