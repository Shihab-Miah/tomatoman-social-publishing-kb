---
name: ThumbnailMaker
description: Create high-CTR 9:16 (Shorts/Reels) and 16:9 (YouTube) TomatoMan manhwa thumbnails using authentic chapter art, dual-emotion contrast, smooth feathered blending, giant 2-4 word hooks, curved arrows, and mandatory EPISODE XX badges from tomatoman-social-publishing-kb.
---

# ThumbnailMaker — TomatoMan Manhwa Thumbnail Skill

When the user invokes `/ThumbnailMaker` (or asks for a manga/manhwa thumbnail), follow this exact workflow:

## Step 1: Load the Source-of-Truth Guide
Read:
1. `/data/data/ai.antigem/files/home/tomatoman-social-publishing-kb/Style Reference/manga thumbnail reference/THUMBNAIL_MASTER_README.md`
2. Reference examples in `/data/data/ai.antigem/files/home/tomatoman-social-publishing-kb/Style Reference/manga thumbnail reference/`

## Step 2: Non-Negotiable Rules
- **NEVER let AI redraw or invent manhwa characters** — always composite **100% authentic original art** from the chapter's cleaned `assets/` plates.
- **2 clean elements beat 3–4 cluttered ones:** Use strong dual-emotion contrast (warm/calm vs. cool/adrenaline, matching `POWERLESS PSYCHO?!`). Avoid dark unreadable crops and noisy portals.
- **Zero borders, zero white strips, zero speech bubbles, zero foreign SFX.** Blend seams smoothly with `220–260px` feathered alpha gradients into a dark center band.
- **Typography:** Giant 2–4 word `Inter-Black.otf` hook (`#FFE135` Yellow + `#FFFFFF` White, or White + Red) with `14–16px` black stroke + hard drop shadow.
- **Arrow & Badge:** Smooth Bezier curved yellow/red arrow pointing **directly at the main protagonist** + mandatory top-right red **`EPISODE XX`** pill badge (white border).

## Step 3: Mandatory Visual QA & Output Location
1. Visually inspect the rendered thumbnail with `read_file` and verify:
   - **BOTH eyes/eyebrows** of the bottom character sit 100% clear below the hook text (shift panel down if text touches eyes/forehead!).
   - On `16:9` side-by-side thumbnails, **all characters and mascots stay fully visible** in their own horizontal zones without being covered or half-faded by an overlapping adjacent panel.
2. Save inside `/sdcard/Download/<series-slug>/EpXX_<Title>/` as:
   - `EpXX_Thumbnail_Reels_9x16.jpg` (`1080×1920`)
   - `EpXX_Thumbnail_YouTube_16x9.jpg` (`1280×720`)
   - Alongside the episode `.mp4` and `EpXX_SEO_Facebook_IG_YouTube.txt`.
