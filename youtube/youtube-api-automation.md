# YouTube Publishing System — Complete Guide for AI Agents

> Everything you need to publish Dungeon Odyssey manhwa explainer videos to YouTube.  
> All files stay on your device. Nothing is pushed to GitHub unless you explicitly commit it.

---

## 📂 Where Everything Lives on Your Device

### 1. Credentials & Secrets (YouTube API)

**Directory:** `/sdcard/Download/youtube-api-credentials/`

| File | Purpose |
|------|---------|
| `client_credentials.json` | OAuth client configuration — has Client ID, project ID, client name |
| `client_secret.json` | **READY.** Desktop OAuth 2.0 client secret (`1022681880137-ii129s1lbl5uj548srumnn8l53n897n9...`). |
| `token.json` | **READY.** Auto-refreshing OAuth 2.0 token authorized for **TomatoMan** (`UC-PfkUbeo-9fxvfgGcjZ5jg`). |
| `ep02_upload_result.json` | Full upload result for Episode 2 — video ID, URL, tags, thumbnail status, proof |

### 2. Primary Official Upload Method (Recommended — Fast, 34s, Safe for 5/Day)
Use **`youtube/yt_api_upload.py`** (official YouTube Data API v3 via `requests` — zero browser UI clicking, ~8,000/10,000 daily quota for 5 uploads/day):

```bash
python3 /data/data/ai.antigem/files/home/tomatoman-social-publishing-kb/youtube/yt_api_upload.py \
  --video "<path_to_mp4>" \
  --thumbnail "<path_to_jpg>" \
  --title "<from EpXX_SEO_Facebook_IG_YouTube_TikTok.txt>" \
  --description "<from SEO txt>" \
  --tags "<comma-separated tags>" \
  --privacy private
```
- **Optional Scheduling:** Pass `--publish-at "YYYY-MM-DDTHH:MM:SSZ"` (UTC ISO-8601) to space uploads 3–4 hours apart.
- **Note (Testing Mode):** Because the OAuth consent screen is in Testing mode, API uploads start as `private` / scheduled; the user can review and set `Public` in YouTube Studio anytime. Always ask the user for timing/privacy, thumbnail, and SEO confirmation before uploading!

### 3. Video Files & SEO Data

**Directory:** `/sdcard/Download/dungeon-odyssey-manhwa-series/`

Each episode folder contains:
- `DungeonOdyssey_EpX_Manhwa_Hindi_V*.mp4` — the video file (compressed version recommended)
- `EpX_Thumbnail_Reels_9x16.jpg` — 9:16 thumbnail for YouTube Shorts
- `EpX_Thumbnail_YouTube_16x9.jpg` — 16:9 thumbnail for regular videos
- `EpX_SEO_Facebook_IG_YouTube.txt` — title, description, tags, hashtags

### 3. Documentation (this file)

**Path:** `tomatoman-social-publishing-kb/youtube/youtube-api-automation.md` (in your local git repo)

---

## 🔑 Step 1 — Get the Client Secret Key (Do This Once)

The client secret is **not** in any file yet. You must download it from Google Cloud Console:

1. Open the AntiGem browser and go to:  
   `https://console.cloud.google.com/apis/credentials?project=steel-cursor-517209-r9`

2. Under **"OAuth 2.0 Client IDs"**, find the entry named **`TomatoMan YouTube Uploader`**  
   (Client ID: `1022681880137-nb42uk0tb2d11sdvek105h2dv3r68r31.apps.googleusercontent.com`)

3. Click on that entry to open its details page.

4. Look for a **"Download JSON"** button or a **"Show secret"** link. Click it.

5. Save the downloaded JSON file as:  
   `/sdcard/Download/youtube-api-credentials/client_secret.json`

**The file should look like this structure:**
```json
{
  "installed": {
    "client_id": "1022681880137-nb42uk0tb2d11sdvek105h2dv3r68r31.apps.googleusercontent.com",
    "client_secret": "YOUR_SECRET_HERE",
    "project_id": "steel-cursor-517209-r9",
    ...
  }
}
```

> **Without `client_secret.json`, OAuth authentication will not work.** The `client_credentials.json` file already saved only has the Client ID, not the secret.

---

## 📋 Step 2 — Prerequisites (Verify Before Publishing)

Before uploading any video, confirm all of the following:

| # | Check | How to Verify |
|---|-------|---------------|
| 1 | Google account logged in | AntiGem browser, YouTube Studio accessible |
| 2 | YouTube channel connected | Channel: **TomatoMan**, ID: `UC-PfkUbeo-9fxvfgGcjZ5jg` |
| 3 | YouTube Data API v3 enabled | Google Cloud Console → APIs & Services → Enabled APIs |
| 4 | OAuth client ID created | Name: `TomatoMan YouTube Uploader`, Type: Desktop app |
| 5 | Client secret downloaded | File: `/sdcard/Download/youtube-api-credentials/client_secret.json` |
| 6 | Video file exists | Compressed MP4 under 25 MiB (browser upload limit) |
| 7 | Thumbnail file exists | 9:16 for Shorts, 16:9 for regular videos |
| 8 | SEO text ready | From `EpX_SEO_Facebook_IG_YouTube.txt` |

---

## 🎬 Step 3 — Upload Workflow (Per Episode)

### Sub-step A — Verify Login & Channel

Call this tool first:

```
Tool: yt_status
Parameters: { open_browser: true }
```

Expected result:
- `logged_in: true`
- `channel_connected: true`
- `channel_id: "UC-PfkUbeo-9fxvfgGcjZ5jg"`
- `channel_name: "TomatoMan"`

If not logged in, open YouTube Studio in the AntiGem browser and sign in with the Google account that owns the TomatoMan channel.

---

### Sub-step B — HITL Approvals (MANDATORY — Do Not Skip)

Before calling `yt_publish`, obtain three approvals from the user:

| Approval | Question | Typical Answer |
|----------|----------|----------------|
| **Timing** | Publish now, or schedule for a specific date/time? | `publish_now: true` (or provide ISO timestamp) |
| **Thumbnail** | Which thumbnail image to use? | `EpX_Thumbnail_Reels_9x16.jpg` for Shorts (9:16), `EpX_Thumbnail_YouTube_16x9.jpg` for regular (16:9) |
| **Caption** | Approve the exact description text? | Yes — use text from `EpX_SEO_Facebook_IG_YouTube.txt` |

Also supply these booleans in `yt_publish`:
- `confirm_channel: true` — use TomatoMan channel
- `seo_approved: true` — title + description approved
- `altered_content: false` — no AI/synthetic media
- `made_for_kids: false` — general audience

---

### Sub-step C — Publish the Video

Call this tool:

```
Tool: yt_publish
Parameters:
{
  "video_path": "/sdcard/Download/dungeon-odyssey-manhwa-series/EpX_.../DungeonOdyssey_EpX_Manhwa_Hindi_V*.mp4",
  "thumbnail_path": "/sdcard/Download/dungeon-odyssey-manhwa-series/EpX_.../EpX_Thumbnail_Reels_9x16.jpg",
  "title": "<from SEO file>",
  "description": "<from SEO file>",
  "tags": ["<tag1>", "<tag2>", ...],
  "privacy_status": "PUBLIC",
  "publish_now": true,
  "confirm_channel": true,
  "seo_approved": true,
  "altered_content": false,
  "made_for_kids": false,
  "thumbnail_choice": "manual",
  "use_live_suggest": true,
  "upload_method": "chooser"
}
```

Key parameters explained:
- `upload_method: "chooser"` — uses native file picker (more reliable than copy-paste)
- `thumbnail_choice: "manual"` — use the thumbnail file you specify
- `use_live_suggest: true` — enriches tags with live YouTube Suggest keywords

The tool returns a `job_id`. Save it.

---

### Sub-step D — Poll Until Finished

```
Tool: yt_publish_status
Parameters: { "job_id": "<job_id_from_step_c>", "wait_seconds": 50 }
```

Call repeatedly until `finished: true`. The upload may take 1–6 minutes depending on file size and connection.

Example successful result includes:
- `status: "published"`
- `video_id` (e.g., `kkL5RJYKM7w`)
- `video_url` (e.g., `https://youtu.be/kkL5RJYKM7w`)
- `thumbnail.ok: true` — thumbnail uploaded successfully
- `details_verified.ok: true` — title, description, tags all confirmed in YouTube Studio

---

### Sub-step E — Fix Thumbnail If Needed

If the video is a Short (9:16 vertical) and you used a 16:9 thumbnail, it may appear cropped. Fix it:

```
Tool: yt_update_video
Parameters:
{
  "video_id": "<video_id_from_result>",
  "thumbnail_path": "/sdcard/Download/dungeon-odyssey-manhwa-series/EpX_.../EpX_Thumbnail_Reels_9x16.jpg"
}
```

Then click **Save** in YouTube Studio.

---

## 📝 Step 4 — SEO Data Source

Each episode's SEO file (`EpX_SEO_Facebook_IG_YouTube.txt`) contains:

```
[TITLE]
<YouTube title>

[DESCRIPTION]
<Full description>

[SEO TAGS]
<tag1>, <tag2>, <tag3>, ...

[HASHTAGS]
#<hashtag1> #<hashtag2> ...
```

Use the `[TITLE]`, `[DESCRIPTION]`, and `[SEO TAGS]` sections for YouTube publishing.

---

## 🛠️ Step 5 — Known Issues & Fixes

| Issue | Cause | Fix |
|-------|-------|-----|
| `yt_publish` returns "YouTube Studio Details form did not appear" | YouTube Studio dynamic UI | Retry with `upload_method: "chooser"` |
| `yt_publish` returns "file picker not found" | Browser automation timing | Wait for YouTube Studio tab to load, then poll |
| Thumbnail cropped on Shorts | 16:9 thumbnail on 9:16 Shorts player | Use `EpX_Thumbnail_Reels_9x16.jpg` via `yt_update_video`, then click **Save** in Studio |
| `yt_publish` returns `needs_user_input` | Missing `altered_content` or `made_for_kids` | Provide both booleans (`false`, `false`) |
| Video file too large (>25 MiB) | AntiGem browser file input cap | Compress: `ffmpeg -i input.mp4 -c:v libx264 -crf 28 -c:a aac -b:a 128k -maxrate 2M -bufsize 4M output.mp4` |
| Thumbnail change not persisting | Forgot to click Save in YouTube Studio | Always click **Save** after thumbnail upload |
| Upload stuck at `running` for >5 minutes | YouTube Studio processing delay | Keep polling `yt_publish_status` with `wait_seconds: 50` |

---

## 📊 Step 6 — Example: Completed Ep02 Upload

**Video:** `DungeonOdyssey_Ep2_Manhwa_Hindi_V2.2.0_20261208_1841_compressed.mp4`  
**Size:** 17.9 MB | **Dimensions:** 1080×1920 (9:16 Short) | **Duration:** ~3 min 17 sec

| Field | Value |
|-------|-------|
| Video ID | `kkL5RJYKM7w` |
| Video URL | https://youtu.be/kkL5RJYKM7w |
| Channel | TomatoMan (`UC-PfkUbeo-9fxvfgGcjZ5jg`) |
| Title | Dungeon Odyssey Episode 2 Explained in Hindi \| New King of the Naga & Stolen Cash! |
| Thumbnail | `Ep02_Thumbnail_Reels_9x16.jpg` (9:16) — uploaded & preview confirmed |
| Tags | 5 tags, all verified and matched |
| Description | 348 chars, from SEO file |
| Category | Science & Technology |
| Language | English |
| Made for Kids | No |
| Altered Content | No |
| Privacy | Public |
| Status | ✅ Published |

**Upload result saved at:** `/sdcard/Download/youtube-api-credentials/ep02_upload_result.json`

---

## 🗂️ Complete Directory Structure

```
/sdcard/Download/dungeon-odyssey-manhwa-series/
├── Ep01_The_Labyrinth_Awakens/
│   ├── DungeonOdyssey_Ep1_Manhwa_Hindi_V2.2.0_20261208_1731_compressed.mp4
│   ├── Ep01_Thumbnail_Reels_9x16.jpg
│   ├── Ep01_Thumbnail_YouTube_16x9.jpg
│   └── Ep01_SEO_Facebook_IG_YouTube.txt
├── Ep02_New_King_Of_Naga/
│   ├── DungeonOdyssey_Ep2_Manhwa_Hindi_V2.2.0_20261208_1841_compressed.mp4
│   ├── Ep02_Thumbnail_Reels_9x16.jpg
│   ├── Ep02_Thumbnail_YouTube_16x9.jpg
│   └── Ep02_SEO_Facebook_IG_YouTube.txt
├── Ep03_ through Ep10_ (each with MP4, SEO txt, 9x16 & 16x9 thumbnails)
└── ...

/sdcard/Download/youtube-api-credentials/
├── client_credentials.json   # OAuth client config (Client ID, project ID)
├── client_secret.json        # ← CREATE THIS: download from Google Cloud Console
└── ep02_upload_result.json   # Example upload result
```

---

## ⚡ Quick Reference for Another AI Agent

1. **Read** `client_credentials.json` → get Client ID + project ID
2. **Download** `client_secret.json` from Google Cloud Console → save to `/sdcard/Download/youtube-api-credentials/`
3. **Call** `yt_status { open_browser: true }` → confirm TomatoMan channel connected
4. **Get HITL approvals** (timing, thumbnail, caption) from user
5. **Call** `yt_publish` with video path, thumbnail path, title, description, tags, and required booleans
6. **Poll** `yt_publish_status { job_id, wait_seconds: 50 }` until `finished: true`
7. **Verify** thumbnail uploaded, all tags matched, visibility public
8. **Fix thumbnail** with `yt_update_video` if cropped on Shorts

---

**Built with ❤️ for the TomatoMan community** • Dungeon Odyssey • Manhwa Explainer • Hinglish Narrated
