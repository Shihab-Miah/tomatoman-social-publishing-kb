#!/usr/bin/env python3
"""Official Meta Graph API v27.0 uploader for TomatoMan Instagram (@tomato_man_0.0).

Reads credentials strictly from environment variables (GitHub Actions secrets or local .env):
  - FB_PAGE_ACCESS_TOKEN    (never-expiring Page Access Token with instagram_content_publish)
  - IG_BUSINESS_ACCOUNT_ID  (17841462135877595)

Note: Instagram Graph API requires a publicly reachable HTTPS URL for media ingestion.
You can pass either --url <https://...> OR --file <local_path> (which temporarily uploads
to litterbox.catbox.moe with 1h auto-expiry so Instagram can fetch it).

Also note: Meta's Instagram Graph API does NOT support deleting published IG media via API.
Delete test posts manually in the Instagram app (⋯ → Delete) or Meta Business Suite.

Examples:
  # Publish a photo post from a local file
  python3 instagram/ig_api_upload.py image --file card.jpg --caption "Breaking manga news!"

  # Publish a Reel from a public HTTPS video URL
  python3 instagram/ig_api_upload.py reel --url "https://example.com/ep01.mp4" --caption "Ep 1!"

  # Publish a Reel from a local MP4 file (auto temp-hosted for 1h)
  python3 instagram/ig_api_upload.py reel --file ep01.mp4 --caption "Ep 1!"
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path
import requests

GRAPH_VERSION = os.environ.get("META_GRAPH_VERSION", "v27.0")
GRAPH_BASE = f"https://graph.facebook.com/{GRAPH_VERSION}"


def get_creds() -> tuple[str, str]:
    token = os.environ.get("FB_PAGE_ACCESS_TOKEN", "").strip()
    ig_id = os.environ.get("IG_BUSINESS_ACCOUNT_ID", "").strip()
    if not token or not ig_id:
        sys.exit(
            "Error: Set FB_PAGE_ACCESS_TOKEN and IG_BUSINESS_ACCOUNT_ID in your environment "
            "(or pass them from GitHub Actions secrets)."
        )
    return ig_id, token


def upload_temp_public_url(file_path: Path, ttl: str = "1h") -> str:
    """Upload local media to litterbox.catbox.moe with automatic expiration."""
    with file_path.open("rb") as f:
        r = requests.post(
            "https://litterbox.catbox.moe/resources/internals/api.php",
            data={"reqtype": "fileupload", "time": ttl},
            files={"fileToUpload": (file_path.name, f)},
            timeout=300,
        )
    r.raise_for_status()
    url = r.text.strip()
    if not url.startswith("https://"):
        raise RuntimeError(f"Temp upload failed: {url}")
    return url


def wait_until_finished(creation_id: str, token: str, max_wait_s: int = 300) -> dict:
    deadline = time.time() + max_wait_s
    last = {}
    while time.time() < deadline:
        r = requests.get(
            f"{GRAPH_BASE}/{creation_id}",
            params={"fields": "status_code,status", "access_token": token},
            timeout=30,
        )
        r.raise_for_status()
        last = r.json()
        code = last.get("status_code")
        if code == "FINISHED":
            return last
        if code in {"ERROR", "EXPIRED"}:
            raise RuntimeError(f"Instagram processing failed: {json.dumps(last)}")
        time.sleep(4)
    raise TimeoutError(f"Timed out waiting for container {creation_id}: {last}")


def publish_media(
    media_kind: str,
    media_url: str,
    caption: str,
    cover_url: str | None = None,
    share_to_feed: bool = True,
) -> dict:
    ig_id, token = get_creds()

    payload: dict[str, str] = {
        "caption": caption,
        "access_token": token,
    }
    if media_kind == "image":
        payload["image_url"] = media_url
    elif media_kind == "reel":
        payload["media_type"] = "REELS"
        payload["video_url"] = media_url
        payload["share_to_feed"] = "true" if share_to_feed else "false"
        if cover_url:
            payload["cover_url"] = cover_url
    else:
        raise ValueError(f"Unsupported media_kind: {media_kind}")

    # Step 1: Create media container
    c_r = requests.post(f"{GRAPH_BASE}/{ig_id}/media", data=payload, timeout=60)
    c_r.raise_for_status()
    creation_id = c_r.json()["id"]

    # Step 2: Poll until processing is FINISHED
    wait_until_finished(creation_id, token)

    # Step 3: Publish container
    p_r = requests.post(
        f"{GRAPH_BASE}/{ig_id}/media_publish",
        data={"creation_id": creation_id, "access_token": token},
        timeout=60,
    )
    p_r.raise_for_status()
    media_id = p_r.json()["id"]

    # Step 4: Verify permalink
    info = requests.get(
        f"{GRAPH_BASE}/{media_id}",
        params={"fields": "id,media_type,permalink,timestamp", "access_token": token},
        timeout=30,
    ).json()
    return info


def main() -> None:
    parser = argparse.ArgumentParser(description="TomatoMan Instagram Graph API Uploader")
    sub = parser.add_subparsers(dest="cmd", required=True)

    for name in ("image", "reel"):
        p = sub.add_parser(name, help=f"Publish an Instagram {name}")
        src = p.add_mutually_exclusive_group(required=True)
        src.add_argument("--url", help="Public HTTPS media URL")
        src.add_argument("--file", type=Path, help="Local media file (temp-hosted for 1h)")
        p.add_argument("--caption", default="")
        if name == "reel":
            p.add_argument("--cover-url", default=None, help="Optional public HTTPS cover image URL")
            p.add_argument("--cover-file", type=Path, default=None, help="Optional local cover image")
            p.add_argument("--no-feed", action="store_true", help="Do not share Reel to main grid")

    args = parser.parse_args()
    media_url = args.url if args.url else upload_temp_public_url(args.file)
    cover_url = None
    if args.cmd == "reel":
        if args.cover_url:
            cover_url = args.cover_url
        elif args.cover_file:
            cover_url = upload_temp_public_url(args.cover_file)

    out = publish_media(
        media_kind=args.cmd,
        media_url=media_url,
        caption=args.caption,
        cover_url=cover_url,
        share_to_feed=not getattr(args, "no_feed", False),
    )
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
