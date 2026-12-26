# TikTok Publishing Playbook

> Verified publishing playbook for **TomatoMan** on TikTok using the official **Content Posting API v2** — updated **2026-12-26**.

---

## 🎵 Current Setup Status

| Field | Value |
|-------|-------|
| **Mode** | **Sandbox → Inbox/Drafts** (`video.upload` scope) |
| **Scopes Granted** | `user.info.basic`, `video.upload` |
| **Local Credentials** | `/sdcard/Download/tiktok-api-credentials/` (`client_secret.json`, `token.json`) |
| **GitHub Actions Secrets** | `TIKTOK_CLIENT_SECRET_JSON`, `TIKTOK_TOKEN_JSON` |
| **Access Token TTL** | 24 hours (auto-refreshed by `tiktok_api_upload.py`) |
| **Refresh Token TTL** | ~180 days |

> **Why Inbox/Drafts mode?** Unaudited TikTok apps upload straight into the account's **Inbox / Drafts** notification so you can review, paste the caption/hashtags, and tap **Post**. To enable hands-free **Direct Public Posting** (`--mode direct`), submit the app for TikTok Production Audit with the `video.publish` scope.

---

## 🚀 Primary Method — `tiktok_api_upload.py`

Zero-dependency Python (stdlib + `ffmpeg` for optional cover stitching). Reads credentials from **either** GitHub Actions secrets (`TIKTOK_CLIENT_SECRET_JSON` / `TIKTOK_TOKEN_JSON`) **or** `/sdcard/Download/tiktok-api-credentials/`.

### 1. Upload to TikTok Inbox / Drafts (with `/ThumbnailMaker` Cover)
```bash
python3 tiktok/tiktok_api_upload.py \
  --file "/sdcard/Download/<series-slug>/EpXX_<Title>/Video.mp4" \
  --cover "/sdcard/Download/<series-slug>/EpXX_<Title>/EpXX_Thumbnail_TikTok_9x16.jpg" \
  --mode inbox
```

> **TikTok Cover Note:** The Content Posting API does not accept a separate JPG thumbnail upload. Passing `--cover` uses `ffmpeg` to stitch your `/ThumbnailMaker` `EpXX_Thumbnail_TikTok_9x16.jpg` cleanly as a `0.2s` frame 0 (`video_cover_timestamp_ms = 0`) and deletes the temporary MP4 immediately after upload.

### 2. Direct Post (Only After Production Audit Approves `video.publish`)
```bash
python3 tiktok/tiktok_api_upload.py \
  --file "episode_9x16.mp4" \
  --cover "EpXX_Thumbnail_TikTok_9x16.jpg" \
  --title "Your caption + hashtags" \
  --mode direct \
  --privacy PUBLIC_TO_EVERYONE
```

### 3. Dry Run (Validate Without Uploading)
```bash
python3 tiktok/tiktok_api_upload.py --file "episode_9x16.mp4" --dry-run
```

### 4. Manual Token Refresh / Re-Auth
```bash
# Refresh using saved refresh_token (valid ~180 days)
python3 tiktok/tiktok_auth.py --refresh

# Full OAuth PKCE login (if refresh_token ever expires)
python3 tiktok/tiktok_auth.py --url
python3 tiktok/tiktok_auth.py --code "<callback_url_or_code>"
```

---

## 🎨 Thumbnail Safe Zone (`/ThumbnailMaker`)

Always use `EpXX_Thumbnail_TikTok_9x16.jpg` (`1080×1920`):
- Keep all faces, giant 2–4 word hook text, and the red `EPISODE XX` pill badge inside TikTok's **`3:4` profile-grid safe zone (`y=240..1680`)**.
- Offset the badge inward (`x_pad=115`, `y=265`) to clear TikTok's right-rail icons.

---

<p align="center">
  <b>TikTok Publishing — Content Posting API v2 (Sandbox Inbox Verified)</b><br>
  TomatoMan
</p>
