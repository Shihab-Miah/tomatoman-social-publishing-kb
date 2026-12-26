#!/usr/bin/env python3
"""Standalone TikTok Content Posting API v2 uploader for TomatoMan.

Reads credentials from EITHER:
  1. Environment variables (GitHub Actions secrets):
       - TIKTOK_CLIENT_SECRET_JSON  (contents of client_secret.json)
       - TIKTOK_TOKEN_JSON          (contents of token.json)
  2. OR local files on disk:
       - /sdcard/Download/tiktok-api-credentials/client_secret.json
       - /sdcard/Download/tiktok-api-credentials/token.json

Automatically refreshes the 24h access_token using refresh_token (valid ~180 days)
when expired or within 5 minutes of expiry.

Examples:
  # Upload a video to TikTok Inbox / Drafts (Sandbox-safe) with custom 9:16 cover stitched at frame 0
  python3 tiktok/tiktok_api_upload.py \
    --file ep03.mp4 \
    --cover Ep03_Thumbnail_TikTok_9x16.jpg \
    --mode inbox

  # Direct post (only after TikTok Production Audit approves video.publish scope)
  python3 tiktok/tiktok_api_upload.py \
    --file ep03.mp4 \
    --cover Ep03_Thumbnail_TikTok_9x16.jpg \
    --title "He brought a SHOVEL to a sword duel! #ManhwaRecap" \
    --mode direct \
    --privacy PUBLIC_TO_EVERYONE

  # Validate payload without uploading
  python3 tiktok/tiktok_api_upload.py --file ep03.mp4 --dry-run
"""
import argparse
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

CRED_DIR = Path("/sdcard/Download/tiktok-api-credentials")
CLIENT_PATH = CRED_DIR / "client_secret.json"
TOKEN_PATH = CRED_DIR / "token.json"

TOKEN_URL = "https://open.tiktokapis.com/v2/oauth/token/"
DIRECT_INIT_URL = "https://open.tiktokapis.com/v2/post/publish/video/init/"
INBOX_INIT_URL = "https://open.tiktokapis.com/v2/post/publish/inbox/video/init/"
STATUS_URL = "https://open.tiktokapis.com/v2/post/publish/status/fetch/"


def _req(
    url: str,
    method: str = "GET",
    data: bytes | None = None,
    headers: dict[str, str] | None = None,
    timeout: int = 120,
) -> tuple[int, dict[str, str], bytes]:
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, dict(resp.headers), resp.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()


def load_client() -> dict:
    env_cfg = os.environ.get("TIKTOK_CLIENT_SECRET_JSON", "").strip()
    if env_cfg:
        return json.loads(env_cfg)
    if CLIENT_PATH.exists():
        return json.loads(CLIENT_PATH.read_text())
    raise FileNotFoundError(
        "Missing TikTok client_secret.json (set TIKTOK_CLIENT_SECRET_JSON or save to "
        f"{CLIENT_PATH})"
    )


def load_token() -> tuple[dict, bool]:
    env_tok = os.environ.get("TIKTOK_TOKEN_JSON", "").strip()
    if env_tok:
        return json.loads(env_tok), False
    if TOKEN_PATH.exists():
        return json.loads(TOKEN_PATH.read_text()), True
    raise FileNotFoundError(
        f"Missing TikTok token.json (set TIKTOK_TOKEN_JSON or save to {TOKEN_PATH})"
    )


def get_valid_access_token() -> str:
    tok, from_disk = load_token()
    saved_at = int(tok.get("saved_at", 0))
    expires_in = int(tok.get("expires_in", 0))
    if tok.get("access_token") and saved_at and (saved_at + expires_in) > time.time() + 300:
        return tok["access_token"]

    if not tok.get("refresh_token"):
        return tok["access_token"]

    cfg = load_client()
    form = urllib.parse.urlencode(
        {
            "client_key": cfg["client_key"],
            "client_secret": cfg["client_secret"],
            "grant_type": "refresh_token",
            "refresh_token": tok["refresh_token"],
        }
    ).encode("utf-8")
    code, _, raw = _req(
        TOKEN_URL,
        method="POST",
        data=form,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        timeout=30,
    )
    if code not in (200, 201):
        raise RuntimeError(f"TikTok token refresh failed ({code}): {raw.decode(errors='ignore')}")
    nt = json.loads(raw.decode("utf-8"))
    if nt.get("error") or not nt.get("access_token"):
        raise RuntimeError(f"TikTok token refresh error: {json.dumps(nt)}")
    nt["saved_at"] = int(time.time())
    if from_disk:
        TOKEN_PATH.write_text(json.dumps(nt, indent=2))
    return nt["access_token"]


def prepend_cover_frame(video_path: Path, cover_path: Path, out_path: Path, dur: float = 0.2) -> Path:
    """Stitch a TikTok 9:16 cover JPG as a tiny intro frame so frame 0 shows the custom cover."""
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-loop", "1", "-t", str(dur), "-i", str(cover_path),
        "-f", "lavfi", "-t", str(dur), "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
        "-i", str(video_path),
        "-filter_complex",
        "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p[cv];"
        "[2:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p[mv];"
        "[cv][1:a][mv][2:a]concat=n=2:v=1:a=1[v][a]",
        "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        str(out_path),
    ]
    subprocess.run(cmd, check=True)
    return out_path


def fetch_status(publish_id: str, token: str) -> dict:
    code, _, raw = _req(
        STATUS_URL,
        method="POST",
        data=json.dumps({"publish_id": publish_id}).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json; charset=UTF-8",
        },
        timeout=30,
    )
    try:
        return json.loads(raw.decode("utf-8"))
    except Exception:
        return {"http_status": code, "raw": raw.decode(errors="ignore")}


def upload_video(
    video_path: Path,
    mode: str = "inbox",
    title: str = "",
    cover_path: Path | None = None,
    privacy_level: str = "SELF_ONLY",
    cover_ts_ms: int = 0,
    dry_run: bool = False,
) -> dict:
    if not video_path.exists():
        raise FileNotFoundError(f"Video not found: {video_path}")

    upload_path = video_path
    cover_stitched = False
    if cover_path and cover_path.exists():
        cover_ts_ms = 0
        if not dry_run:
            tmp_out = video_path.with_name(f"{video_path.stem}_tiktok_cover_tmp.mp4")
            upload_path = prepend_cover_frame(video_path, cover_path, tmp_out)
            cover_stitched = True

    fsize = upload_path.stat().st_size
    if fsize <= 64 * 1024 * 1024:
        chunk_size = fsize
        total_chunks = 1
    else:
        chunk_size = 10 * 1024 * 1024
        # TikTok requires floor division; trailing bytes are appended to the last chunk
        total_chunks = max(1, fsize // chunk_size)

    init_body: dict = {
        "source_info": {
            "source": "FILE_UPLOAD",
            "video_size": fsize,
            "chunk_size": chunk_size,
            "total_chunk_count": total_chunks,
        }
    }
    if mode == "direct":
        init_body["post_info"] = {
            "title": title[:2200],
            "privacy_level": privacy_level,
            "disable_comment": False,
            "disable_duet": False,
            "disable_stitch": False,
            "video_cover_timestamp_ms": cover_ts_ms,
        }

    endpoint = INBOX_INIT_URL if mode == "inbox" else DIRECT_INIT_URL
    if dry_run:
        return {
            "ok": True,
            "dry_run": True,
            "mode": mode,
            "endpoint": endpoint,
            "video_bytes": fsize,
            "total_chunks": total_chunks,
            "cover_provided": bool(cover_path and cover_path.exists()),
            "init_payload": init_body,
        }

    token = get_valid_access_token()
    code, _, raw = _req(
        endpoint,
        method="POST",
        data=json.dumps(init_body).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json; charset=UTF-8",
        },
        timeout=30,
    )
    if code not in (200, 201):
        if cover_stitched and upload_path != video_path:
            upload_path.unlink(missing_ok=True)
        raise RuntimeError(f"TikTok init failed ({code}): {raw.decode(errors='ignore')}")

    init_resp = json.loads(raw.decode("utf-8"))
    upload_url = init_resp["data"]["upload_url"]
    publish_id = init_resp["data"]["publish_id"]

    try:
        with upload_path.open("rb") as fh:
            pos = 0
            for idx in range(total_chunks):
                read_len = (fsize - pos) if idx == total_chunks - 1 else chunk_size
                buf = fh.read(read_len)
                end = pos + len(buf) - 1
                uc, _, uraw = _req(
                    upload_url,
                    method="PUT",
                    data=buf,
                    headers={
                        "Content-Type": "video/mp4",
                        "Content-Length": str(len(buf)),
                        "Content-Range": f"bytes {pos}-{end}/{fsize}",
                    },
                    timeout=300,
                )
                if uc not in (200, 201, 206):
                    raise RuntimeError(
                        f"TikTok chunk {idx + 1}/{total_chunks} failed ({uc}): "
                        f"{uraw.decode(errors='ignore')}"
                    )
                pos += len(buf)
    finally:
        if cover_stitched and upload_path != video_path:
            upload_path.unlink(missing_ok=True)

    status = fetch_status(publish_id, token)
    return {
        "ok": True,
        "mode": mode,
        "publish_id": publish_id,
        "cover_stitched": cover_stitched,
        "video_bytes": fsize,
        "status": status,
    }


def main() -> None:
    p = argparse.ArgumentParser(description="TomatoMan TikTok Content Posting API v2 Uploader")
    p.add_argument("--file", required=True, type=Path, help="Local 9:16 MP4 video path")
    p.add_argument("--cover", type=Path, default=None, help="Optional TikTok-safe 9:16 cover JPG (stitched as frame 0)")
    p.add_argument("--title", default="", help="Caption/title (used in --mode direct)")
    p.add_argument("--mode", default="inbox", choices=["inbox", "direct"], help="inbox (Drafts/Sandbox) or direct (audited)")
    p.add_argument(
        "--privacy",
        default="SELF_ONLY",
        choices=["SELF_ONLY", "PUBLIC_TO_EVERYONE", "MUTUAL_FOLLOW_FRIENDS", "FOLLOWER_OF_CREATOR"],
    )
    p.add_argument("--dry-run", action="store_true", help="Validate without uploading")
    args = p.parse_args()

    out = upload_video(
        video_path=args.file,
        mode=args.mode,
        title=args.title,
        cover_path=args.cover,
        privacy_level=args.privacy,
        dry_run=args.dry_run,
    )
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
