---
name: MangaWriter
description: Produce TomatoMan 1080x1920 English manhwa/manga explainer videos following the combined Rank-1 storytelling, Style-1 Andrew voice, anti-blur glowing borders, transitions, 4-layer SFX, and cropping pipeline from tomatoman-social-publishing-kb.
---

# MangaWriter — TomatoMan Video Production Skill

When the user invokes `/MangaWriter` (or asks you to produce a manga/manhwa explainer video), follow this exact workflow:

## Step 1: Load the Source-of-Truth Docs
Read these files first before writing scripts or cropping panels:
1. `/data/data/ai.antigem/files/home/tomatoman-social-publishing-kb/Style Reference/TOMATOMAN_MASTER_SKILL_README.md`
2. `/data/data/ai.antigem/files/home/tomatoman-social-publishing-kb/Style Reference/VOICE_PREFERENCES.md`
3. Companion template & tools: `/data/data/ai.antigem/files/home/manhuwa-explainer-video-skill-for-antigravity/AGENTS.md` (and `templates/manhwa-explainer/`)

## Step 2: Mandatory Pre-Production Questions (Ask First!)
Before extracting panels or writing `script.json`, ask the user:
1. **Which series / chapter(s)** and **how many chapters** are we producing?
2. **Target size & format:**
   - **Tight Short / Reel (`~60–75s`):** Fast Rank-1 hook + key twists + cliffhanger
   - **Full-Chapter Recap (`~120–220s+`):** Complete chapter depth (no filler)
   - **Long-Form Compilation:** Combined multi-chapter feature

## Step 3: Non-Negotiable Production Rules
- **Visuals:** Zero human presenters and zero AI/cartoon characters — 100% clean, bubble-free cropped manhwa panels (`scan_bounds.py` + `crop_plates.py` with `lanczos` + `unsharp`).
- **Anti-Blur & Glow:** Use `drawPlate()` (`src/core/lib.js`). Tall strips (`ir <= 0.78`) cover-fit at `<= 1.07x` zoom; short/wide panels (`ir > 0.78`) render 1:1 in a floating viewport with a `5px` glowing rim (`ember`) over a blurred dark `img._amb` backdrop.
- **Storytelling & Hooks:** Use Rank-1 pacing (`0:00–0:15` `"Imagine..."` hook on Episode 1 / standalone Reels; `3–5s` cold-open stakes hook on Ep 2+; `"Imagine..."` once at `0:00` only in combined movies). Keep commentary/twist beats every `12–20s` over expressive manhwa panels using Style-1 deictic pointing (`"this dude right here"`). Never add unrequested Follow/Part CTAs.
- **Transitions & VFX:** Use `'white'` flash on major twists/entrances and context-matched cuts (`'shutter'`, `'crimson'`, `'cyan'`, `'dark'`), `36` radial speed lines, dust motes, and screen shake—never spam generic `whoosh`.
- **Voiceover (Style 1 English):** `edge-tts` `en-US-AndrewMultilingualNeural` (`rate="+9%"`, `pitch="-1Hz"`) + FFmpeg studio-mic mastering (`highpass=f=75`, `lowshelf +3dB @ 140Hz`, `equalizer +2dB @ 3.5kHz`, `acompressor`, `loudnorm=-16`, `48 kHz`).
- **Sound & SFX:** 4-layer ducked mix (`tools/mix.py`: `-18 dB` voice, `-23 dB` music, `-25 dB` ambience) + 17 procedural cues + stems from `tomatoman-social-publishing-kb/assets/{sfx,bgm}/`, shared `sfx_bank/`, or `earshot make`.
- **Subtitles:** `Inter-Black.otf` (`CAP.y = 1545`) synced to `words.json` with `*gold`, `~cyan`, `^redBright` highlights.
- **QA & Offload:** Inspect `review/all.jpg` + sample full-res frames before `OP.renderAll({ q: 0.92, concurrency: 4 })`, verify with `ffprobe`, and move finished MP4s to `/sdcard/Download/<project-name>/`.
