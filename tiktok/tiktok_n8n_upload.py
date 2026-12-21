"""Zero-dependency TikTok Content Posting API v2 runner for n8n (stdlib only, supports --dry-run)."""
import argparse
import base64
import json
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

CRED_DIR = Path("/sdcard/Download/tiktok-api-credentials")
TOKEN_PATH = CRED_DIR / "token.json"
INIT_URL = "https://open.tiktokapis.com/v2/post/publish/video/init/"
INBOX_INIT_URL = "https://open.tiktokapis.com/v2/post/publish/inbox/video/init/"


def _req(url: str, method: str = "GET", data: bytes | None = None, headers: dict | None = None, timeout: int = 120):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, dict(resp.headers), resp.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()


def prepend_cover_frame(video_path: Path, cover_path: Path, out_path: Path, dur: float = 0.2) -> Path:
    """Stitch a TikTok 9:16 cover JPG as a tiny intro frame so video_cover_timestamp_ms=0 shows the custom cover."""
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


def run(payload: dict) -> dict:
    vpath = Path(payload["video"])
    if not vpath.exists():
        raise FileNotFoundError(f"Video not found: {vpath}")

    cover_str = payload.get("thumbnail", "")
    cover_path = Path(cover_str) if cover_str else None
    prepend = bool(payload.get("prepend_cover", False))
    cover_ts_ms = int(payload.get("video_cover_timestamp_ms", 0))
    mode = payload.get("mode", "inbox")  # "inbox" (Drafts/Sandbox) or "direct" (audited Public/Private)
    dry_run = bool(payload.get("dry_run", not TOKEN_PATH.exists()))

    upload_path = vpath
    cover_stitched = False
    if prepend and cover_path and cover_path.exists():
        if not dry_run:
            tmp_out = vpath.with_name(vpath.stem + "_tiktok_cover.mp4")
            upload_path = prepend_cover_frame(vpath, cover_path, tmp_out)
            cover_stitched = True
            cover_ts_ms = 0
        else:
            cover_ts_ms = 0

    fsize = upload_path.stat().st_size
    if fsize <= 64 * 1024 * 1024:
        chunk_size = fsize
        total_chunks = 1
    else:
        chunk_size = 10 * 1024 * 1024
        # TikTok requires floor division; trailing bytes are appended to the final chunk
        total_chunks = max(1, fsize // chunk_size)

    init_body = {
        "source_info": {
            "source": "FILE_UPLOAD",
            "video_size": fsize,
            "chunk_size": chunk_size,
            "total_chunk_count": total_chunks,
        }
    }
    if mode == "direct":
        init_body["post_info"] = {
            "title": str(payload.get("title", ""))[:2200],
            "privacy_level": payload.get("privacy_level", "SELF_ONLY"),
            "disable_comment": bool(payload.get("disable_comment", False)),
            "disable_duet": bool(payload.get("disable_duet", False)),
            "disable_stitch": bool(payload.get("disable_stitch", False)),
            "video_cover_timestamp_ms": cover_ts_ms,
        }

    if dry_run:
        return {
            "ok": True,
            "dry_run": True,
            "reason": "token.json not configured yet — validated payload cleanly" if not TOKEN_PATH.exists() else "dry_run requested",
            "endpoint": INBOX_INIT_URL if mode == "inbox" else INIT_URL,
            "video_exists": True,
            "video_bytes": fsize,
            "cover_exists": bool(cover_path and cover_path.exists()),
            "prepend_cover_enabled": prepend,
            "note": "TikTok API does not accept a separate JPG thumbnail; prepend_cover=true stitches the cover JPG as frame 0 and sets video_cover_timestamp_ms=0.",
            "init_payload": init_body,
        }

    token = json.loads(TOKEN_PATH.read_text())["access_token"]
    endpoint = INBOX_INIT_URL if mode == "inbox" else INIT_URL
    code, _, raw = _req(
        endpoint,
        method="POST",
        data=json.dumps(init_body).encode(),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json; charset=UTF-8",
        },
        timeout=30,
    )
    if code not in (200, 201):
        raise RuntimeError(f"TikTok init failed ({code}): {raw.decode(errors='ignore')}")
    init_resp = json.loads(raw.decode())
    upload_url = init_resp["data"]["upload_url"]
    publish_id = init_resp["data"]["publish_id"]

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
                raise RuntimeError(f"TikTok chunk upload failed ({uc}): {uraw.decode(errors='ignore')}")
            pos += len(buf)

    if cover_stitched and upload_path != vpath:
        upload_path.unlink(missing_ok=True)

    return {
        "ok": True,
        "dry_run": False,
        "mode": mode,
        "publish_id": publish_id,
        "cover_stitched": cover_stitched,
        "video_cover_timestamp_ms": cover_ts_ms,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--json-b64", required=True)
    args = p.parse_args()
    payload = json.loads(base64.b64decode(args.json_b64).decode())
    print(json.dumps(run(payload)))


if __name__ == "__main__":
    main()
