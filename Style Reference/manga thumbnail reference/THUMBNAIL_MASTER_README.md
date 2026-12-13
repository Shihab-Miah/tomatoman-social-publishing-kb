# TomatoMan Master Thumbnail Guide (`9:16` Shorts/Reels & `16:9` YouTube)

> **Single Source of Truth for AI Agents:** Read this file before creating any TomatoMan manhwa/manga thumbnail. Reference images live in this folder (`Style Reference/manga thumbnail reference/`).

---

## 1. Golden Rules (Learned From Real Iterations)

1. **NEVER Let AI Redraw or Invent Characters:**
   - Do **NOT** ask an image-generation AI to redraw manhwa protagonists or invent monsters from scratch—AI distorts character faces and goes off-model (e.g., generic fantasy dragons).
   - Always use **100% authentic original chapter art** from the cleaned `assets/` plates. Use AI/editing tools **only** for background atmosphere, clean blending, erasing SFX, or adding text.
2. **Quality Over Quantity (2 Clean Elements Beat 3–4 Cluttered Ones):**
   - Never force a noisy 3rd element (like a busy portal) or a dark, unreadable crop just to "include more."
   - Two bright, crisp, high-emotion panels beat a muddy collage every time.
3. **0.5-Second Dual-Emotion Contrast (Best-Performing Archetype):**
   - Match the *`POWERLESS PSYCHO?!`* rule: show the **same protagonist** in two opposite emotions/palettes (e.g., **Top:** calm smiling Park Sejun farming in warm green light → **Bottom:** screaming, diving head-first into electric-blue energy).
4. **Zero Borders, Zero White Strips, Zero Speech Bubbles, Zero Foreign SFX:**
   - Crop cleanly above/below bubbles and Korean SFX (`탁`, `크르르르`, `우웅`).
   - Blend top and bottom panels using **wide feathered alpha gradients (`~220–260px`)** into a soft dark center band—**never** leave a harsh straight cut or white strip gap.
5. **Giant 2–4 Word Hook Text (`Inter-Black.otf`):**
   - Use **`#FFE135` Yellow + `#FFFFFF` White** (for hype/underdog/irony) or **White + Red** (for danger/survival), with a `14–16px` black stroke + hard drop shadow.
   - Bridge the center seam (`y ≈ 865–1015` on `1080×1920`).
   - **Mandatory Eye-Visibility QA Check:** After rendering, visually inspect the image to guarantee **BOTH eyes and eyebrows** of the bottom character sit 100% clear below the hook text. Shift the bottom panel down if text grazes their forehead/eyes!
6. **Curved Arrow (Optional — Vary Across Styles!):**
   - You do **NOT** have to force the exact same split-panel + arrow layout on every episode. Rotate naturally across all 6 reference archetypes below (e.g., full-bleed crimson aura poster, confrontation + speed lines, dark-vs-bright focus, or single-word impact banner) based on the episode's strongest visual moment.
   - When you *do* use a curved arrow, aim it cleanly at the main protagonist—and omit it on `9:16` Reels/Shorts if the composition already reads cleanly without it.
7. **Always Include the Episode Number Badge:**
   - Place a crisp red **`EPISODE XX`** pill badge (white border, bold `Inter-Black`, `((•)) LIVE` style) at the top-right corner so viewers immediately recognize the series episode.
8. **`16:9` Wide Thumbnail Character Separation (No Overlap):**
   - When compositing side-by-side panels for `16:9` (`1280×720`), keep every key character and mascot inside their own non-overlapping horizontal safe zone (use a tighter center blend `~60–90px` or explicit character offset) so an adjacent panel never covers or half-fades a character's face, ears, or body.

---

## 2. The 6 Reference Archetypes in This Folder
- `936195402_...` (`POWERLESS PSYCHO?!`) — Split-panel duality, Yellow + White hook, red pill badge (**primary template**)
- `938385640_...` (`SCHOOL OF MONSTERS?!`) — Split-panel confrontation + radial speed lines
- `929189277_...` (`THEY BANNED HIM from TRAINING`) — Before/after + curved yellow arrow + sparks
- `942547970_...` (`LAST CHANCE`) — Dark-vs-bright emotional contrast + White + Red hook + red arrow
- `755208179_...` (`THE SCHOOL BANS LONG HAIR`) — Full-bleed dark crimson poster + glowing rim aura
- `511528165_...` (`ENDURANCE`) — Single-word action impact on red banner

---

## 3. Standard Thumbnail Specs & Naming
- **Shorts / Reels / Facebook Vertical Cover (`9:16`):** `1080 × 1920` JPEG (`quality=95`), saved as `EpXX_Thumbnail_Reels_9x16.jpg` inside `/sdcard/Download/<series-slug>/EpXX_<Title>/`
- **TikTok-Safe Vertical Cover (`9:16`):** `1080 × 1920` JPEG (`quality=95`), saved as `EpXX_Thumbnail_TikTok_9x16.jpg` inside the same episode folder. Keep all faces, hook text, and `EPISODE XX` badge (`x_pad=115`, `y=265`) inside TikTok's `3:4` profile-grid safe zone (`y=240..1680`) with darkened `180px` top / `340px` bottom feed UI margins.
- **YouTube Long-Form Cover (`16:9`):** `1280 × 720` JPEG (`quality=95`), saved as `EpXX_Thumbnail_YouTube_16x9.jpg` inside the same episode folder
- **SEO & Keywords File:** Save `EpXX_SEO_Facebook_IG_YouTube_TikTok.txt` alongside the thumbnails (prioritizing viral search keywords + natural keyword-rich captions over excessive hashtags).
- **Mandatory Visual QA:** Always open every rendered JPEG with `read_file` and verify: (1) authentic un-distorted faces, (2) both eyes visible below text, (3) zero white strips/bubbles, (4) smooth feathered blend, (5) `EPISODE XX` badge crisp and unclipped.
