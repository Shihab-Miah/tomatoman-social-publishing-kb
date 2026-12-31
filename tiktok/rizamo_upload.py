"""Upload and publish a TikTok video + custom cover image via Rizamo REST API v1."""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

API_BASE = "https://api.rizamo.com/v1"
DEFAULT_PROFILE_ID = "prof_01mb56h8ajegyrkxb8vabmz0jr"
DEFAULT_ACCOUNT_ID = "acc_01mb57362xfs7tq0hbs7j8tqq8"


def load_api_key() -> str:
    key = os.environ.get("RIZAMO_API_KEY", "").strip()
    if key:
        return key
    cred = Path("/sdcard/Download/rizamo-credentials/rizamo.json")
    if cred.exists():
        return json.loads(cred.read_text())["apiKey"]
    raise SystemExit("Missing RIZAMO_API_KEY env var or /sdcard/Download/rizamo-credentials/rizamo.json")


def api_call(method: str, path: str, api_key: str, body: dict | None = None) -> dict:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    req = urllib.request.Request(f"{API_BASE}{path}", data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            raw = r.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Rizamo {method} {path} -> HTTP {e.code}: {err_body}") from e


def import_media(url: str, profile_id: str, api_key: str) -> str:
    res = api_call("POST", "/media", api_key, {"url": url, "profileId": profile_id})
    med_id = res["id"]
    for _ in range(30):
        st = api_call("GET", f"/media/{med_id}", api_key)
        if st.get("status") == "ready":
            return med_id
        if st.get("status") == "failed":
            raise RuntimeError(f"Media {med_id} failed: {st}")
        time.sleep(2)
    raise TimeoutError(f"Media {med_id} did not become ready in time")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video-url", required=True, help="Public HTTPS URL of MP4")
    ap.add_argument("--cover-url", default="", help="Public HTTPS URL of TikTok 9:16 cover JPG")
    ap.add_argument("--caption", required=True, help="TikTok caption + hashtags")
    ap.add_argument("--profile-id", default=os.environ.get("RIZAMO_PROFILE_ID", DEFAULT_PROFILE_ID))
    ap.add_argument("--account-id", default=os.environ.get("RIZAMO_TIKTOK_ACCOUNT_ID", DEFAULT_ACCOUNT_ID))
    ap.add_argument("--draft", action="store_true", help="Create as draft instead of publishing immediately")
    args = ap.parse_args()

    api_key = load_api_key()
    vid_id = import_media(args.video_url, args.profile_id, api_key)
    print(f"MEDIA_VIDEO_READY id={vid_id}")

    tiktok_opts = {
        "disableComments": False,
        "disableDuet": False,
        "disableStitch": False,
        "isYourBrand": False,
        "isBrandedContent": False,
        "isAiGenerated": False,
        "consent": True,
    }
    if args.cover_url:
        cov_id = import_media(args.cover_url, args.profile_id, api_key)
        print(f"MEDIA_COVER_READY id={cov_id}")
        tiktok_opts["coverMediaId"] = cov_id

    post = api_call("POST", "/posts", api_key, {
        "profileId": args.profile_id,
        "text": args.caption,
        "mediaIds": [vid_id],
        "targets": [{
            "accountId": args.account_id,
            "options": {"tiktok": tiktok_opts},
        }],
        "status": "draft",
    })
    post_id = post["id"]
    print(f"POST_CREATED id={post_id}")

    if args.draft:
        print(json.dumps(post, indent=2))
        return

    pub = api_call("POST", f"/posts/{post_id}/publish", api_key, {})
    print("TIKTOK_PUBLISH_TRIGGERED:", json.dumps(pub)[:400])

    # Poll post status briefly for confirmation
    for _ in range(24):
        st = api_call("GET", f"/posts/{post_id}", api_key)
        targets = st.get("targets", [])
        t0 = targets[0] if targets else {}
        status = t0.get("status") or st.get("status")
        if status in ("published", "failed", "error"):
            print("TIKTOK_FINAL_STATUS:", json.dumps(t0, indent=2))
            if status in ("failed", "error"):
                sys.exit(1)
            return
        time.sleep(5)
    print("TIKTOK_POLL_TIMEOUT post_id=", post_id)


if __name__ == "__main__":
    main()
