# n8n Workflow Patterns (`Zie619/n8n-workflows`) & TikTok Automation Notes

> Reviewed on `2026-12-22` from `https://github.com/Zie619/n8n-workflows` and TikTok Content Posting API v2 docs.

## 1. Key Takeaways from `Zie619/n8n-workflows`
- **What the repo contains:** Advertises `4,343+` workflow templates (live search at `https://zie619.github.io/n8n-workflows`), with `2,061` workflow JSONs in the GitHub `workflows/` tree.
- **Direct Social Video Uploaders:**
  - `tiktok`, `instagram`, `shorts`, `reel`, `blotato`, `upload`: **0** direct workflow JSONs in the repo tree (n8n has no built-in native TikTok/Reels uploader node — social video publishing requires `HTTP Request` + OAuth2, `Execute Command` + script, or a third-party API).
  - `youtube`: **6** workflow JSONs (mostly `youTube` node for metadata/fetching + `scheduleTrigger` / `formTrigger` / `telegram` / `twitter`).
- **Useful n8n Template Patterns Worth Copying:**
  - Standard workflow settings from templates:
    ```json
    {
      "executionOrder": "v1",
      "saveManualExecutions": true,
      "callerPolicy": "workflowsFromSameOwner",
      "executionTimeout": 3600,
      "retryOnFail": true,
      "retryCount": 3,
      "retryDelay": 1000
    }
    ```
  - Always include a `stopAndError` (error handler) branch and `stickyNote` documentation for multi-step workflows.
  - Best architecture for **Android Termux + Ubuntu proot n8n (`v1.123.111`)**:
    `Webhook` (`POST`) → `Code` (base64-encode payload) → `Execute Command` (zero-dependency Python stdlib `urllib.request` runner) → `Respond to Webhook`.
    *(Note: Ubuntu proot Python does NOT have `requests` installed by default, so always use Python stdlib `urllib.request` in n8n runners.)*

## 2. TomatoMan YouTube n8n Workflow (Verified Live)
- **Workflow:** `TomatoMan YouTube API Uploader` (`ID: a93X3JiN0Ds9DfW9`, `POST http://127.0.0.1:5678/webhook/yt-upload`)
- **Runner Script:** `/data/data/ai.antigem/files/home/tomatoman-social-publishing-kb/youtube/yt_n8n_upload.py`
- **Credentials:** `/sdcard/Download/youtube-api-credentials/{client_secret.json,token.json}`
- **Important Gotcha:** Because the Google Cloud OAuth app is in **Testing** mode, `token.json` refresh tokens expire every **7 days** (`400 invalid_grant`). Run `python3 youtube/yt_api_upload.py --auth-only` and re-authorize once when expired.
- **Stop n8n command (runnable UI block):**
  ```bash
  pkill -f "n8n start" || true
  ```

## 3. TikTok Content Posting API v2 — Exact Thumbnail & Setting Rules
- **Endpoint:** `POST https://open.tiktokapis.com/v2/post/publish/video/init/` (`FILE_UPLOAD`)
- **Credentials needed later:** `/sdcard/Download/tiktok-api-credentials/{client_key,client_secret,token.json}` from `developers.tiktok.com` (Sandbox = Drafts/Inbox or Private; Public direct post requires TikTok App Audit).
- **Thumbnail / Cover Rule (CRITICAL):**
  - TikTok's official Content Posting API **does NOT support uploading a separate JPG/PNG custom thumbnail image**.
  - It **only** supports selecting a frame from the uploaded video via `post_info.video_cover_timestamp_ms` (`int32`, milliseconds).
  - **TomatoMan Workaround:** Programmatically prepend `EpXX_Thumbnail_TikTok_9x16.jpg` as a tiny `0.2s` silent intro frame with FFmpeg (optional flag `--prepend-cover`) and pass `video_cover_timestamp_ms: 0` so TikTok automatically uses our exact `3:4`-safe custom cover!
- **Supported `post_info` Settings:**
  - `title` (caption + hashtags, max 2200 chars)
  - `privacy_level` (`PUBLIC_TO_EVERYONE`, `MUTUAL_FOLLOW_FRIENDS`, `FOLLOWER_OF_CREATOR`, `SELF_ONLY`)
  - `disable_comment`, `disable_duet`, `disable_stitch` (booleans)
  - `video_cover_timestamp_ms` (`int32`, placed inside `post_info`, NOT `source_info`)
- **n8n Runner Script:** `/data/data/ai.antigem/files/home/tomatoman-social-publishing-kb/tiktok/tiktok_n8n_upload.py` (supports `--dry-run` for safe testing before TikTok API credentials exist).
