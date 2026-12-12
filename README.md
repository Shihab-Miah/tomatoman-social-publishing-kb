# 🎬 TomatoMan Social Publishing Knowledge Base

> Complete publishing playbook for **Dungeon Odyssey** manhwa explainer series across **YouTube**, **Facebook**, and **Instagram**.  
> Built from real-world publishing experience with the TomatoMan channel network.

[![YouTube](https://img.shields.io/badge/YouTube-TomatoMan-red?logo=youtube)](https://youtube.com/@TomatoMan-n2x)
[![Facebook](https://img.shields.io/badge/Facebook-TomatoMan-blue?logo=facebook)](https://www.facebook.com/TomatoMan)
[![Instagram](https://img.shields.io/badge/Instagram-@tomato_man_0.0-purple?logo=instagram)](https://www.instagram.com/tomato_man_0.0)

---

## 🎬 AI Agent Video Production Entry Point (Read First!)

If you are an AI agent tasked with **creating or editing a TomatoMan manga/manhwa explainer video**, read these files in `Style Reference/` **before doing anything else**:
1. **[`Style Reference/TOMATOMAN_MASTER_SKILL_README.md`](Style%20Reference/TOMATOMAN_MASTER_SKILL_README.md)** — Complete production blueprint (pre-production questions, Rank-1 storytelling & smart hook rules, zero-human pure-manhwa policy, cropping, `drawPlate()` anti-blur glowing borders, transitions/VFX, Style-1 English voice, 4-layer sound/SFX locations, subtitles, and QA/offload).
2. **[`Style Reference/VOICE_PREFERENCES.md`](Style%20Reference/VOICE_PREFERENCES.md)** — Official English voiceover (`en-US-AndrewMultilingualNeural`, `rate="+9%"`, `pitch="-1Hz"` + FFmpeg studio-mic EQ).
3. **[`Style Reference/manga thumbnail reference/THUMBNAIL_MASTER_README.md`](Style%20Reference/manga%20thumbnail%20reference/THUMBNAIL_MASTER_README.md)** — Master high-CTR Thumbnail Guide (`/ThumbnailMaker`).
4. **[`Style Reference/TOP_RANKED_REFERENCE_The_Hero_Comes_Back_After_17_Years.mp4`](Style%20Reference/TOP_RANKED_REFERENCE_The_Hero_Comes_Back_After_17_Years.mp4)** — Priority #1 pacing & storytelling reference.
4. **[`assets/`](assets/)** — Shared `sfx/`, `bgm/`, `fonts/`, `overlays/`, and `files/`.
5. **Code Template Repo:** `https://github.com/Shihab-Miah/manhuwa-explainer-video-skill-for-antigravity` (`templates/manhwa-explainer/`).

---

## 📌 What This Repo Is

This is a **living knowledge base** capturing everything learned while publishing the Dungeon Odyssey manhwa explainer series. It documents:

- ✅ Step-by-step publishing workflows per platform
- ✅ Tool configurations and API usage
- ✅ Real failures and their fixes
- ✅ Human-in-the-loop (HITL) approval gates
- ✅ File paths, naming conventions, and versioning
- ✅ Troubleshooting guides for common blockers

---

## 🚀 Quick Start

| Platform | Status | Docs |
|----------|--------|------|
| **YouTube** | ✅ Live | [`youtube/`](youtube/) |
| **Facebook** | ✅ Live | [`facebook/`](facebook/) |
| **Instagram** | ⏳ Pending fix | [`instagram/`](instagram/) |

### Ep01 — Dungeon Odyssey (Published)

| Asset | Path |
|-------|------|
| Video | `/sdcard/Download/dungeon-odyssey-manhwa-series/Ep01_The_Labyrinth_Awakens/DungeonOdyssey_Ep1_Manhwa_Hindi_V2.2.0_20261208_1731.mp4` |
| Thumbnail (YouTube 16:9) | `.../Ep01_Thumbnail_YouTube_16x9.jpg` |
| Thumbnail (FB/IG 9:16) | `.../Ep01_Thumbnail_Reels_9x16.jpg` |
| SEO & Captions | `.../Ep01_SEO_Facebook_IG_YouTube.txt` |

---

## 🎥 YouTube Publishing

### Live Video

**Dungeon Odyssey Episode 1 Explained in Hindi**  
🔗 `https://youtube.com/shorts/9nWdE4vZvzo`  
📊 Format: YouTube Short  
📌 Visibility: Public

### Workflow

```text
1. yt_status          → Verify login + channel connection
2. yt_publish         → Upload video + metadata (+ await user approvals)
3. yt_publish_status  → Poll until finished=true
4. yt_update_video    → Fix thumbnail/caption if needed
```

### Required Approvals (HITL Gate)

Before `yt_publish` will proceed, you must confirm:

| Field | Value |
|-------|-------|
| `confirm_channel` | `true` — Use TomatoMan channel |
| `seo_approved` | `true` — Title + description approved |
| `altered_content` | `false` — No AI/synthetic media |
| `made_for_kids` | `false` — General audience |

### Key Lessons

- **Shorts use 9:16 thumbnails.** Uploading a 16:9 thumbnail to a Short gets it cropped. Use `Ep01_Thumbnail_Reels_9x16.jpg` for Shorts.
- **Video file size matters.** The browser file input caps at ~25 MiB. Compress large MP4s with FFmpeg before uploading (`crf 28` worked for 62 MB → 19 MB).
- **Thumbnail updates need Save.** After changing a thumbnail in YouTube Studio, click **Save** or changes won't persist.

---

## 📘 Facebook Publishing

### Live Reel

**Dungeon Odyssey Ep 1 (Hindi)**  
🔗 `https://www.facebook.com/profile.php?id=61596988364914&sk=reels_tab`  
📌 Reel ID: `29712982058394644`  
📌 Page: TomatoMan (`61596988364914`)

### Workflow

```text
1. fb_status          → Verify login + page access
2. fb_publish_reel    → Upload video + cover + caption (+ await user approvals)
3. fb_list_posts      → Verify published status
```

### Known Issues & Fixes

| Issue | Cause | Fix |
|-------|-------|-----|
| "Publish button never became active" | `fb_publish_reel` automation stalls at cover step | Upload video manually via browser, then click Next → Publish |
| "Business Suite blank grey screen" | `business.facebook.com/latest/home` doesn't render asset_id | Avoid `meta-suite-automation`; use `facebook-automation` + manual browser |
| "Composer caption not found" | Wrong page context | Open Facebook page first, then `/reels/create` |

---

## 📸 Instagram Publishing

### Status

⏳ **Blocked** — `ig_publish_post` stalls on mobile `instagram.com` because hidden `<input type="file">` elements route to `/create/story/`.

### Planned Fix

Switch the AntiGem browser tab to **Desktop View** (`instagram.com` desktop) before clicking **Create → Select from computer**, OR publish via Meta Business Suite / Meta Graph API (since `@tomato_man_0.0` is linked to TomatoMan Page).

---

## 🛡️ Human-in-the-Loop (HITL) Rules

**Never publish or schedule without these three approvals:**

1. **Timing** — Publish now, or schedule for a specific date/time?
2. **Thumbnail preference** — Which thumbnail image to use?
3. **Final caption approval** — Review and approve the exact caption text?

---

## 🛠️ Tools & Extensions

| Extension | Version | Purpose |
|-----------|---------|---------|
| `youtube-automation` | 2.0.2 | YouTube upload, SEO, publish |
| `facebook-automation` | 1.8.7 | Facebook Reels/feed publishing |
| `meta-suite-automation` | 2.9.7 | Meta Business Suite (known blank-screen issue) |
| `instagram-automation` | 1.0.14 | Instagram publishing (mobile-view bug) |
| `deepx-google-flow` | 1.2.7 | AI thumbnail generation |

---

## 📂 Directory Layout

```
tomatoman-social-publishing-kb/
├── README.md
├── youtube/
│   ├── workflow.md
│   └── ep01-publish-log.md
├── facebook/
│   ├── workflow.md
│   └── ep01-publish-log.md
├── instagram/
│   └── pending-fix.md
├── assets/
│   └── ...
└── templates/
    └── publish-checklist.md
```

---

## 📄 License

MIT — Free to use for your own publishing workflows.

---

<p align="center">
  <b>Built with ❤️ for the TomatoMan community</b><br>
  Dungeon Odyssey • Manhwa Explainer • Hinglish Narrated
</p>