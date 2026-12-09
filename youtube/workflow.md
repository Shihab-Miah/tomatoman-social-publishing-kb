# YouTube Publishing Playbook

> Everything learned publishing Dungeon Odyssey Episode 1 to the TomatoMan YouTube channel.

---

## 📺 Published Video

| Field | Value |
|-------|-------|
| **Title** | Dungeon Odyssey Episode 1 Explained in Hindi \| Hidden Overpowered Dungeon Baby Awakens! |
| **Video ID** | `9nWdE4vZvzo` |
| **URL** | `https://youtube.com/shorts/9nWdE4vZvzo` |
| **Format** | YouTube Short |
| **Visibility** | Public |
| **Channel** | TomatoMan (`UC-PfkUbeo-9fxvfgGcjZ5jg`) |
| **Made for Kids** | No |
| **Altered Content** | No |
| **Category** | Entertainment |
| **Language** | English |

---

## 📋 Step-by-Step Workflow

### Step 1 — Verify Login & Channel

```bash
# Tool: yt_status
# Parameters: { open_browser: true }
```

**Expected result:**
- `logged_in: true`
- `channel_connected: true`
- `channel_id: "UC-PfkUbeo-9fxvfgGcjZ5jg"`
- `channel_name: "TomatoMan"`

### Step 2 — Publish the Video

```bash
# Tool: yt_publish
# Parameters:
{
  "video_path": "/sdcard/Download/dungeon-odyssey-manhwa-series/Ep01_The_Labyrinth_Awakens/DungeonOdyssey_Ep1_Manhwa_Hindi_V2.2.0_20261208_1731.mp4",
  "thumbnail_path": "/sdcard/Download/dungeon-odyssey-manhwa-series/Ep01_The_Labyrinth_Awakens/Ep01_Thumbnail_YouTube_16x9.jpg",
  "title": "Dungeon Odyssey Episode 1 Explained in Hindi | Hidden Overpowered Dungeon Baby Awakens!",
  "description": "Dungeon Odyssey Chapter 1 Full Recap in conversational Hinglish with synced English subtitles! ...",
  "tags": ["Dungeon Odyssey Episode 1 Hindi", "Dungeon Odyssey Chapter 1 Explained", "Manhwa Recap Hindi", "Overpowered MC Manhwa Hindi", "Dungeon Baby Manhwa", "Kim Jin Woo", "Action Manhwa Explanation"],
  "privacy_status": "PUBLIC",
  "publish_now": true,
  "confirm_channel": true,
  "seo_approved": true,
  "thumbnail_choice": "manual",
  "use_live_suggest": true,
  "altered_content": false,
  "made_for_kids": false
}
```

**Result:** Returns `job_id` — poll with `yt_publish_status`.

### Step 3 — Poll Until Finished

```bash
# Tool: yt_publish_status
# Parameters: { job_id: "<job_id>", wait_seconds: 50 }
```

Repeat until `finished: true`.

### Step 4 — Fix Thumbnail (If Needed)

Shorts use a 9:16 vertical player. A 16:9 thumbnail gets cropped.

```bash
# Tool: yt_update_video
# Parameters:
{
  "video_id": "9nWdE4vZvzo",
  "thumbnail_path": "/sdcard/Download/dungeon-odyssey-manhwa-series/Ep01_The_Labyrinth_Awakens/Ep01_Thumbnail_Reels_9x16.jpg"
}
```

Then click **Save** in YouTube Studio.

---

## 🔑 Required Approvals (HITL Gate)

Before calling `yt_publish`, obtain user approval for:

| Approval | Question | Value Used |
|----------|----------|------------|
| Channel | Continue with TomatoMan? | `confirm_channel: true` |
| SEO | Title + description approved? | `seo_approved: true` |
| Altered content | AI/synthetic media? | `altered_content: false` |
| Made for kids | Kids content? | `made_for_kids: false` |

---

## 📝 Caption & SEO (from Ep01_SEO_Facebook_IG_YouTube.txt)

**Title:** Dungeon Odyssey Episode 1 Explained in Hindi | Hidden Overpowered Dungeon Baby Awakens!

**Description:**
```
Dungeon Odyssey Chapter 1 Full Recap in conversational Hinglish with synced English subtitles!

After the Great War, orphaned kids raised on monster milk gained superhuman power and were named Dungeon Babies. While others rushed back into labyrinths, Kim Jin-Woo stayed away — until a filming crew job goes horribly wrong on Floor 1, awakening the ancient Throne of Naga.

Language: Hindi (Hinglish) + English Subtitles
Original Series: Dungeon Odyssey (Son Minwoo / Glump)
```

**Tags:**
1. Dungeon Odyssey Episode 1 Hindi
2. Dungeon Odyssey Chapter 1 Explained
3. Manhwa Recap Hindi
4. Overpowered MC Manhwa Hindi
5. Dungeon Baby Manhwa
6. Kim Jin Woo
7. Action Manhwa Explanation

---

## ⚠️ Known Issues & Fixes

| Issue | Cause | Fix |
|-------|-------|-----|
| Thumbnail cropped/cut off | 16:9 thumbnail on a Short (9:16 player) | Use `Ep01_Thumbnail_Reels_9x16.jpg` instead |
| File too large for browser upload (>25 MiB) | AntiGem browser file input limit | Compress with FFmpeg: `crf 28, -maxrate 2M, -bufsize 4M` |
| Thumbnail change not persisting | Forgot to click Save in Studio | Always click **Save** after thumbnail upload |
| `yt_publish` returns `needs_user_input` | Missing `altered_content` or `made_for_kids` | Provide both boolean values |

---

## 📊 File Sizes (Ep01)

| File | Size | Notes |
|------|------|-------|
| Original MP4 | 62.63 MB | Exceeds 25 MiB browser limit |
| Compressed MP4 | 19.5 MB | FFmpeg crf 28 — under limit |
| Thumbnail 16:9 | 185 KB | For regular videos |
| Thumbnail 9:16 | 338 KB | For Shorts |

---

## 🔧 Tool Reference

| Tool | Purpose | Key Parameters |
|------|---------|----------------|
| `yt_status` | Login + channel check | `open_browser`, `confirm_channel` |
| `yt_publish` | Upload + publish | `video_path`, `thumbnail_path`, `title`, `description`, `tags`, `privacy_status`, `publish_now`, `confirm_channel`, `seo_approved`, `altered_content`, `made_for_kids` |
| `yt_publish_status` | Poll upload progress | `job_id`, `wait_seconds` |
| `yt_update_video` | Edit existing video | `video_id`, `thumbnail_path`, `title`, `description`, `tags`, `privacy_status` |
| `yt_list_videos` | List channel videos | `channel_id`, `max`, `refresh` |

---

<p align="center">
  <b>YouTube Publishing — Verified Working</b><br>
  TomatoMan • Dungeon Odyssey Ep01
</p>