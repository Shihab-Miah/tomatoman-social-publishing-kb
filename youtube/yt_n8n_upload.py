"""Zero-dependency YouTube Data API v3 uploader for n8n (stdlib only, works in Termux & Ubuntu proot)."""
import argparse
import base64
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

CRED_DIR = Path("/sdcard/Download/youtube-api-credentials")
CLIENT_SECRET_PATH = CRED_DIR / "client_secret.json"
TOKEN_PATH = CRED_DIR / "token.json"


def _req(url: str, method: str = "GET", data: bytes | None = None, headers: dict | None = None, timeout: int = 120):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, dict(resp.headers), resp.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()


def get_access_token() -> str:
    cfg = json.loads(CLIENT_SECRET_PATH.read_text())["installed"]
    tok = json.loads(TOKEN_PATH.read_text())
    if tok.get("expires_at", 0) > time.time() + 60 and tok.get("access_token"):
        return tok["access_token"]
    body = urllib.parse.urlencode({
        "client_id": cfg["client_id"],
        "client_secret": cfg["client_secret"],
        "refresh_token": tok["refresh_token"],
        "grant_type": "refresh_token",
    }).encode()
    code, _, raw = _req(cfg["token_uri"], method="POST", data=body, headers={"Content-Type": "application/x-www-form-urlencoded"}, timeout=30)
    if code != 200:
        raise RuntimeError(f"Token refresh failed ({code}): {raw.decode(errors='ignore')}")
    nt = json.loads(raw.decode())
    tok["access_token"] = nt["access_token"]
    tok["expires_at"] = time.time() + int(nt.get("expires_in", 3600))
    TOKEN_PATH.write_text(json.dumps(tok, indent=2))
    return tok["access_token"]


def upload_and_set_thumb(payload: dict) -> dict:
    token = get_access_token()
    vpath = Path(payload["video"])
    if not vpath.exists():
        raise FileNotFoundError(f"Video not found: {vpath}")

    privacy = payload.get("privacy", "public")
    status_obj = {"privacyStatus": privacy, "selfDeclaredMadeForKids": False}
    if payload.get("publish_at"):
        status_obj["privacyStatus"] = "private"
        status_obj["publishAt"] = payload["publish_at"]

    tags = payload.get("tags", [])
    if isinstance(tags, str):
        tags = [t.strip() for t in tags.split(",") if t.strip()]

    meta = {
        "snippet": {
            "title": payload["title"][:100],
            "description": payload.get("description", ""),
            "tags": tags,
            "categoryId": str(payload.get("category_id", "24")),
            "defaultLanguage": "en",
        },
        "status": status_obj,
    }

    fsize = vpath.stat().st_size
    init_url = "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status"
    code, hdrs, raw = _req(
        init_url,
        method="POST",
        data=json.dumps(meta).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json; charset=UTF-8",
            "X-Upload-Content-Length": str(fsize),
            "X-Upload-Content-Type": "video/mp4",
        },
        timeout=30,
    )
    if code not in (200, 201):
        raise RuntimeError(f"Resumable init failed ({code}): {raw.decode(errors='ignore')}")
    upload_url = hdrs.get("Location") or hdrs.get("location")

    chunk = 2 * 1024 * 1024
    vid_data = None
    with vpath.open("rb") as fh:
        pos = 0
        while pos < fsize:
            buf = fh.read(chunk)
            end = pos + len(buf) - 1
            for attempt in range(4):
                code, _, raw = _req(
                    upload_url,
                    method="PUT",
                    data=buf,
                    headers={
                        "Content-Length": str(len(buf)),
                        "Content-Range": f"bytes {pos}-{end}/{fsize}",
                    },
                    timeout=180,
                )
                if code in (200, 201, 308):
                    break
                if attempt == 3:
                    raise RuntimeError(f"Chunk upload failed ({code}): {raw.decode(errors='ignore')}")
                time.sleep(2 * (attempt + 1))
            if code in (200, 201):
                vid_data = json.loads(raw.decode())
                break
            pos += len(buf)

    vid_id = vid_data["id"]

    # Poll until processed before setting thumbnail
    proc_status = "uploaded"
    for _ in range(24):
        sc, _, sraw = _req(
            f"https://www.googleapis.com/youtube/v3/videos?part=status&id={vid_id}",
            headers={"Authorization": f"Bearer {token}"},
            timeout=15,
        )
        if sc == 200:
            items = json.loads(sraw.decode()).get("items", [])
            if items:
                proc_status = items[0].get("status", {}).get("uploadStatus", "uploaded")
                if proc_status == "processed":
                    break
        time.sleep(5)

    thumb_status = None
    thumb_keys = []
    tpath_str = payload.get("thumbnail", "")
    if tpath_str and Path(tpath_str).exists():
        tc, _, _ = _req(
            f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid_id}&uploadType=media",
            method="POST",
            data=Path(tpath_str).read_bytes(),
            headers={"Authorization": f"Bearer {token}", "Content-Type": "image/jpeg"},
            timeout=60,
        )
        thumb_status = tc
        if tc == 200:
            vc, _, vraw = _req(
                f"https://www.googleapis.com/youtube/v3/videos?part=snippet&id={vid_id}",
                headers={"Authorization": f"Bearer {token}"},
                timeout=15,
            )
            if vc == 200:
                items = json.loads(vraw.decode()).get("items", [])
                if items:
                    thumb_keys = list(items[0].get("snippet", {}).get("thumbnails", {}).keys())

    return {
        "ok": True,
        "video_id": vid_id,
        "url": f"https://youtu.be/{vid_id}",
        "upload_status": proc_status,
        "privacy": privacy,
        "thumb_status": thumb_status,
        "thumb_keys": thumb_keys,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--json-b64", required=True)
    args = p.parse_args()
    payload = json.loads(base64.b64decode(args.json_b64).decode())
    res = upload_and_set_thumb(payload)
    print(json.dumps(res))


if __name__ == "__main__":
    main()
