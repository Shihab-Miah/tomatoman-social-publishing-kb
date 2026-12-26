#!/usr/bin/env python3
"""Official Meta Graph API v27.0 uploader for TomatoMan Facebook Page (Photos, Videos, Reels, Delete).

Reads credentials strictly from environment variables (GitHub Actions secrets or local .env):
  - FB_PAGE_ACCESS_TOKEN  (never-expiring Page Access Token for TomatoMan)
  - FB_PAGE_ID            (Graph API Page ID: 1507017759155793 — NOT the 61596988364914 URL ID)

Examples:
  # Upload a photo post
  python3 facebook/fb_api_upload.py photo --file card.jpg --caption "Breaking manga news!"

  # Upload a feed video
  python3 facebook/fb_api_upload.py video --file ep01.mp4 --title "Ep 1" --caption "Caption here"

  # Upload a Facebook Reel (3-phase resumable upload)
  python3 facebook/fb_api_upload.py reel --file ep01.mp4 --caption "Caption here"

  # Delete a Facebook post by ID
  python3 facebook/fb_api_upload.py delete --post-id 1507017759155793_122118868785566278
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
RUPLOAD_BASE = f"https://rupload.facebook.com/video-upload/{GRAPH_VERSION}"


def get_creds() -> tuple[str, str]:
    token = os.environ.get("FB_PAGE_ACCESS_TOKEN", "").strip()
    page_id = os.environ.get("FB_PAGE_ID", "").strip()
    if not token or not page_id:
        sys.exit(
            "Error: Set FB_PAGE_ACCESS_TOKEN and FB_PAGE_ID in your environment "
            "(or pass them from GitHub Actions secrets)."
        )
    return page_id, token


def upload_photo(file_path: Path, caption: str) -> dict:
    page_id, token = get_creds()
    with file_path.open("rb") as f:
        r = requests.post(
            f"{GRAPH_BASE}/{page_id}/photos",
            data={"caption": caption, "access_token": token},
            files={"source": (file_path.name, f)},
            timeout=120,
        )
    r.raise_for_status()
    return r.json()


def upload_video(file_path: Path, title: str, caption: str) -> dict:
    page_id, token = get_creds()
    with file_path.open("rb") as f:
        r = requests.post(
            f"{GRAPH_BASE}/{page_id}/videos",
            data={
                "title": title,
                "description": caption,
                "access_token": token,
            },
            files={"source": (file_path.name, f)},
            timeout=600,
        )
    r.raise_for_status()
    return r.json()


def set_video_thumbnail(video_id: str, thumb_path: Path) -> dict:
    _, token = get_creds()
    with thumb_path.open("rb") as f:
        r = requests.post(
            f"{GRAPH_BASE}/{video_id}/thumbnails",
            data={"is_preferred": "true", "access_token": token},
            files={"source": (thumb_path.name, f, "image/jpeg")},
            timeout=60,
        )
    r.raise_for_status()
    return r.json()


def upload_reel(
    file_path: Path,
    caption: str,
    publish_state: str = "PUBLISHED",
    thumb_path: Path | None = None,
) -> dict:
    page_id, token = get_creds()
    file_size = file_path.stat().st_size

    # Phase 1: Initialize upload session
    init_r = requests.post(
        f"{GRAPH_BASE}/{page_id}/video_reels",
        data={"upload_phase": "start", "access_token": token},
        timeout=60,
    )
    init_r.raise_for_status()
    init_data = init_r.json()
    video_id = init_data["video_id"]
    upload_url = init_data.get("upload_url", f"{RUPLOAD_BASE}/{video_id}")

    # Phase 2: Upload binary MP4 bytes
    with file_path.open("rb") as f:
        up_r = requests.post(
            upload_url,
            headers={
                "Authorization": f"OAuth {token}",
                "offset": "0",
                "file_size": str(file_size),
            },
            data=f,
            timeout=600,
        )
    up_r.raise_for_status()

    # Phase 3: Finish & publish Reel
    fin_r = requests.post(
        f"{GRAPH_BASE}/{page_id}/video_reels",
        data={
            "upload_phase": "finish",
            "video_id": video_id,
            "video_state": publish_state,
            "description": caption,
            "access_token": token,
        },
        timeout=60,
    )
    fin_r.raise_for_status()
    result = fin_r.json()
    result["video_id"] = video_id

    # Brief status check
    for _ in range(5):
        st = requests.get(
            f"{GRAPH_BASE}/{video_id}",
            params={"fields": "status,permalink_url", "access_token": token},
            timeout=30,
        ).json()
        result["status"] = st
        if st.get("status", {}).get("video_status") in {"ready", "published"}:
            break
        time.sleep(3)

    if thumb_path and thumb_path.exists():
        result["thumbnail"] = set_video_thumbnail(video_id, thumb_path)

    return result


def delete_post(post_id: str) -> dict:
    _, token = get_creds()
    r = requests.delete(
        f"{GRAPH_BASE}/{post_id}",
        params={"access_token": token},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()


def main() -> None:
    parser = argparse.ArgumentParser(description="TomatoMan Facebook Graph API Uploader")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_photo = sub.add_parser("photo", help="Publish a photo post")
    p_photo.add_argument("--file", required=True, type=Path)
    p_photo.add_argument("--caption", default="")

    p_video = sub.add_parser("video", help="Publish a feed video")
    p_video.add_argument("--file", required=True, type=Path)
    p_video.add_argument("--title", default="")
    p_video.add_argument("--caption", default="")

    p_reel = sub.add_parser("reel", help="Publish a Facebook Reel (3-phase resumable)")
    p_reel.add_argument("--file", required=True, type=Path)
    p_reel.add_argument("--caption", default="")
    p_reel.add_argument("--thumbnail", type=Path, default=None)
    p_reel.add_argument("--state", default="PUBLISHED", choices=["PUBLISHED", "DRAFT"])

    p_thumb = sub.add_parser("thumb", help="Attach preferred thumbnail to an existing FB video/Reel")
    p_thumb.add_argument("--video-id", required=True)
    p_thumb.add_argument("--file", required=True, type=Path)

    p_del = sub.add_parser("delete", help="Delete a Facebook post by ID")
    p_del.add_argument("--post-id", required=True)

    args = parser.parse_args()
    if args.cmd == "photo":
        out = upload_photo(args.file, args.caption)
    elif args.cmd == "video":
        out = upload_video(args.file, args.title, args.caption)
    elif args.cmd == "reel":
        out = upload_reel(args.file, args.caption, args.state, args.thumbnail)
    elif args.cmd == "thumb":
        out = set_video_thumbnail(args.video_id, args.file)
    else:
        out = delete_post(args.post_id)

    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
