# TomatoMan Content Manager — Compaction & Fresh-Chat Recovery Index

> **MANDATORY READ BEFORE OR AFTER ANY COMPACTION:** Read this file + the active series files below to restore 100% of production rules, voice settings, framing rules, and episode progress in one step.

## 1. Core Production & Voice Rules
- Master Skill & Pipeline Blueprint: `/data/data/ai.antigem/files/home/tomatoman-social-publishing-kb/Style Reference/TOMATOMAN_MASTER_SKILL_README.md`
- Voice & Audio Preferences (`en-US-AndrewMultilingualNeural`, `+12%`, `-1Hz` + studio-mic EQ + vibe-matched BGM): `/data/data/ai.antigem/files/home/tomatoman-social-publishing-kb/Style Reference/VOICE_PREFERENCES.md`
- Global `/MangaWriter` Skill: `/data/user/0/ai.antigem/files/home/.gemini/config/skills/MangaWriter/SKILL.md`

## 2. Locked Production Rules (Quick Checklist)
- **Pipeline Mode:** Full AI-Assisted Pipeline ONLY (`5×2` `sheets/`, `plates_preview.jpg`, `review/all.jpg`, post-encode QA). Never Zero-Waste mode.
- **Word-for-Word Subtitles & Shot Locks:** `caps` in `script.json` MUST match `text` 1-to-1; shot cuts in `src/shots.js` MUST use `Wd(word, line)` and active `FX` keys in `tools/mix.py`.
- **Tall Full-Bleed vs. Boxed Crops:** Small/tight crops (`ir > 0.78`, `forceFull: false`) → expanded `1044×1260` glowing boxed viewport (`cy = 735`). Tall/character/action panels → keep full height and use `forceFull: true` (edge-to-edge, NO box).
- **Audio Verification (MANDATORY):** Always run `ffmpeg -hide_banner -nostats -i <mp4> -vn -af volumedetect -f null -` after every encode to confirm `mean_volume` is ~`-15 to -20 dB` (never `-91.0 dB` silent!).
- **Active Workspace In-Progress:** `ep5/` (`/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/scratch/solo-farming-in-the-tower/ep5/`) starting from **Chapter 6 (`p000`)**.

## 3. YouTube & TikTok n8n / Official API Publishing
- YouTube Guide: `/data/data/ai.antigem/files/home/tomatoman-social-publishing-kb/youtube/youtube-api-automation.md`
- YouTube Scripts: `youtube/yt_api_upload.py` (Termux) & `youtube/yt_n8n_upload.py` (n8n stdlib runner, `POST http://127.0.0.1:5678/webhook/yt-upload`)
- TikTok Script & n8n Patterns: `tiktok/tiktok_n8n_upload.py` + `assets/files/N8N_WORKFLOW_PATTERNS_AND_TIKTOK.md` (`Zie619/n8n-workflows` review + TikTok `video_cover_timestamp_ms` cover rules)
- YouTube Credentials: `/sdcard/Download/youtube-api-credentials/{client_secret.json,token.json}` (channel `TomatoMan` `UC-PfkUbeo-9fxvfgGcjZ5jg`)

## 4. Active Series Manifests (Synced Copies)
- **Solo Farming In The Tower:**
  - `/data/data/ai.antigem/files/home/tomatoman-social-publishing-kb/assets/files/solo-farming-in-the-tower/SERIES_CONTEXT.md`
  - `/data/data/ai.antigem/files/home/tomatoman-social-publishing-kb/assets/files/solo-farming-in-the-tower/BUILD_MANIFEST.md`
  - Live Workspace: `/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/scratch/solo-farming-in-the-tower/`
