# Instagram Publishing — Verified Working via Meta Graph API v27.0

> **Resolved (2026-12-26):** Instagram publishing is now **live and verified** via Meta Graph API `v27.0` using the shared never-expiring Page Access Token (`FB_PAGE_ACCESS_TOKEN`). The old mobile `instagram-automation` browser extension bug is completely bypassed.

---

## 📸 Account & Credentials

| Field | Value |
|-------|-------|
| **Account** | `@tomato_man_0.0` |
| **IG Business Account ID** | **`17841462135877595`** (GitHub Secret: `IG_BUSINESS_ACCOUNT_ID`) |
| **Linked Facebook Page** | `TomatoMan` (`1507017759155793`) |
| **Meta App** | `TomatoMan Uploader` (`1966877934476890`) |
| **Token Secret Name** | `FB_PAGE_ACCESS_TOKEN` (same never-expiring token used for Facebook!) |
| **Required Scopes** | `instagram_basic`, `instagram_content_publish` (both granted) |

---

## 🚀 Primary Method — Official Meta Graph API v27.0 (`ig_api_upload.py`)

Verified live end-to-end on **`@tomato_man_0.0`** (`media_id: 18041286419911947`, `IMAGE`, container processed to `FINISHED` and published cleanly).

### Environment Variables / GitHub Actions Secrets
```bash
export IG_BUSINESS_ACCOUNT_ID="17841462135877595"
export FB_PAGE_ACCESS_TOKEN="<from GitHub Secret FB_PAGE_ACCESS_TOKEN>"
```

### 1. Publish a Photo Post
```bash
# From a local image file (auto temp-hosted on litterbox.catbox.moe for 1h)
python3 instagram/ig_api_upload.py image \
  --file "card.jpg" \
  --caption "Your caption + hashtags"

# Or from an existing public HTTPS URL
python3 instagram/ig_api_upload.py image \
  --url "https://example.com/card.jpg" \
  --caption "Your caption + hashtags"
```

### 2. Publish an Instagram Reel (Video)
```bash
# From a local MP4 file (auto temp-hosted for 1h)
python3 instagram/ig_api_upload.py reel \
  --file "episode_9x16.mp4" \
  --cover-file "EpXX_Thumbnail_Reels_9x16.jpg" \
  --caption "Your caption + hashtags"

# Or from public HTTPS URLs
python3 instagram/ig_api_upload.py reel \
  --url "https://example.com/episode_9x16.mp4" \
  --cover-url "https://example.com/cover.jpg" \
  --caption "Your caption + hashtags"
```

Under the hood, `ig_api_upload.py` runs the official 3-step Instagram publishing flow:
1. `POST /{ig_id}/media` (`image_url` or `media_type=REELS` + `video_url` + `caption`) → returns `creation_id`
2. Poll `GET /{creation_id}?fields=status_code` until `status_code == "FINISHED"`
3. `POST /{ig_id}/media_publish` (`creation_id`) → returns live `media_id`, then fetches `permalink`

---

## ⚠️ Important API Limitations & Gotchas

| Limitation / Issue | Details / Fix |
|--------------------|---------------|
| **No API deletion** | Meta's Instagram Graph API returns `(#10) Insufficient permissions` on `DELETE /{media_id}` — published IG posts must be deleted manually in the Instagram app (`⋯ → Delete`) or Meta Business Suite. |
| **Public HTTPS URL required** | Unlike Facebook `/photos`, IG does not accept multipart file uploads. `ig_api_upload.py --file` automatically uploads to `litterbox.catbox.moe` with a 1-hour expiry so Meta can ingest the file cleanly. |
| **Old `instagram-automation` extension bug** | Mobile `instagram.com` routes `<input type="file">` to `/create/story/`. Use `ig_api_upload.py` instead (or Desktop View manually as fallback). |

---

<p align="center">
  <b>Instagram Publishing — Verified Live via Graph API v27.0</b><br>
  TomatoMan • @tomato_man_0.0
</p>
