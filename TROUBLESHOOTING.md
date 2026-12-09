# Troubleshooting Guide

> Common issues encountered while publishing Dungeon Odyssey episodes and how to fix them.

---

## 📺 YouTube Issues

### Issue: Thumbnail cropped/cut off on Shorts
**Symptom:** 16:9 thumbnail appears cropped in the Shorts player  
**Cause:** Shorts use a 9:16 vertical player; 16:9 thumbnails get cropped  
**Fix:** Use `Ep01_Thumbnail_Reels_9x16.jpg` (9:16 aspect ratio)  
**Tool:** `yt_update_video` with `thumbnail_path` pointing to the 9:16 image

### Issue: `yt_publish` returns `needs_user_input`
**Symptom:** Publish call returns asking for `altered_content` and `made_for_kids`  
**Cause:** Missing required boolean fields  
**Fix:** Provide `altered_content: false` and `made_for_kids: false` in the call

### Issue: Video file too large for browser upload
**Symptom:** Upload fails with "files are too large to build inside the page (25 MiB)"  
**Cause:** AntiGem browser file input limit  
**Fix:** Compress with FFmpeg:
```bash
ffmpeg -i input.mp4 -c:v libx264 -crf 28 -c:a aac -b:a 128k -maxrate 2M -bufsize 4M output.mp4
```
Reduced Ep01 from 62.63 MB → 19.5 MB

### Issue: Thumbnail change not persisting
**Symptom:** Thumbnail reverts after navigating away  
**Cause:** Forgot to click **Save** in YouTube Studio  
**Fix:** Always click **Save** after thumbnail upload

---

## 📘 Facebook Issues

### Issue: "Reel 'Publish' button never became active"
**Symptom:** `fb_publish_reel` times out at cover step  
**Cause:** Automation stalls before Publish becomes active  
**Fix:** Use manual browser workflow — upload via browser, click Next, upload cover, click Post

### Issue: "Business Suite blank grey screen"
**Symptom:** `meta-suite-automation` fails with "asset_id not detected"  
**Cause:** `business.facebook.com/latest/home` doesn't render properly in WebView  
**Fix:** Avoid `meta-suite-automation`; use `facebook-automation` + manual browser

### Issue: "Composer caption could not be verified"
**Symptom:** `fb_publish` fails to locate caption editor  
**Cause:** Wrong page context  
**Fix:** Open Facebook page first, then navigate to `/reels/create`

### Issue: File too large (>25 MiB)
**Symptom:** Upload fails due to size  
**Fix:** Compress MP4 with FFmpeg before uploading

---

## 📸 Instagram Issues

### Issue: `ig_publish_post` stalls on mobile
**Symptom:** Hidden `<input type="file">` routes to `/create/story/`  
**Cause:** Mobile `instagram.com` layout  
**Fix:** Switch tab to Desktop View, OR publish via Meta Business Suite / Graph API

---

## 🛠️ General Troubleshooting Commands

| Problem | Tool | Command |
|---------|------|---------|
| Check FB login | `fb_status` | `{ open_browser: false }` |
| Check YT login | `yt_status` | `{ open_browser: true }` |
| Poll YT upload | `yt_publish_status` | `{ job_id: "...", wait_seconds: 50 }` |
| List YT videos | `yt_list_videos` | `{ channel_id: "UC-PfkUbeo-9fxvfgGcjZ5jg", refresh: true }` |
| List FB posts | `fb_list_posts` | `{ limit: 15, status: "published" }` |
| Check FB pending | `fb_resume_pending` | `{}` |
| Check extension status | `fb_doctor` / `yt_connection_status` | `{}` |

---

<p align="center">
  <b>Troubleshooting — Keep This Updated</b><br>
  TomatoMan Social Publishing Knowledge Base
</p>