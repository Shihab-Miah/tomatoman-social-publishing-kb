# TomatoMan Master Manhwa Explainer Skill & Style Blueprint

> **Single Source of Truth for AI Agents:** Load this README alongside `https://github.com/Shihab-Miah/manhuwa-explainer-video-skill-for-antigravity` (`templates/manhwa-explainer/`) to produce TomatoMan `1080×1920`, `30 fps` English manhwa explainer videos. **Zero human presenters and zero AI/cartoon characters** — 100% authentic, bubble-free manhwa panels driven by Rank-1 storytelling, Style-1 English narration, anti-blur glowing viewports, and 4-layer contextual audio.

---

## 0. Mandatory Pre-Production Questions (Ask User First!)
Before extracting panels or writing `script.json`, the AI agent MUST ask the user:
1. **Chapter Count:** How many chapters/episodes are we making (single episode, multi-episode batch, or combined movie)?
2. **Chapter Size & Format:** How big should each episode be?
   - **Tight Short / Reel (`~60–75s`):** Fast Rank-1 hook + key twists + cliffhanger
   - **Full-Chapter Recap (`~120–220s+`):** Complete chapter depth (watching = reading the full chapter, no filler)
   - **Long-Form Compilation:** Combined multi-chapter feature (`ffmpeg -f concat` with stripped duplicate end cards)

---

## 1. Priority #1 — Rank-1 Storytelling, Hook & Cutaway Pacing
Derived from **`TOP_RANKED_REFERENCE_The_Hero_Comes_Back_After_17_Years.mp4`** (highest priority) + **`Nebula's Civilization`** (Style 1 conversational delivery), adapted for pure manhwa visuals:

1. **0–3s Zero-Warmup Opening Hook (MANDATORY):**
   - **Episode 1 / Standalone Short:** Open at `0.0s` with an immediate high-stakes `"Imagine..."` or mid-crisis hook + frame-0 SFX (`slam`/`riser`/`roar`) + motion.
   - **Episode 2+ (Single Uploads):** Do **NOT** start with slow lore or recap setup (*"Everyone told him..."*). Drop straight into the chapter's sharpest danger, shock, or weird twist at `0.0s` (*"Sejun woke up stranded in a pitch-black cave with zero exits."*) with immediate SFX and bold `2–4` word hook captions.
   - **Combined Long-Form Compilation (`Ch 1–10+`):** Use the `"Imagine..."` hook **once at `0:00` only** and bridge chapters seamlessly.
2. **Every 12–20s — Commentary & Twist Beats (Replacing Human Cutaways with Reaction/Context Panels):**
   - Where a talking-head video would cut to a human presenter (setup/who-is-he, mid-story twist, boss/challenger intro, final punchline), **keep the exact same commentary energy, deictic pointing, and pacing**, but display **clean, expressive manhwa character/reaction/lore panels** instead of a human face.
   - Use deictic visual pointing (`"this dude right here"`, `"look at what happens next"`, `"the big thing here is"`).
3. **T - 20s In-Story Follow/Subscribe CTA & Clean Cliffhanger Close (MANDATORY):**
   - Around **`20–25s` before the end**, weave **one unique, chapter-specific Follow/Subscribe line** directly into the story momentum (e.g., *"Tap follow if you'd hire two rabbits in overalls too—because what they pull out next..."*).
   - **Never** pause the reel, **never** use the same CTA wording across episodes, and **never** ask for multiple actions at once. Flow straight into the final `15–20s` payoff/cliffhanger and cut cleanly on the final word (zero outro fat).

---

## 2. Panel Extraction & Cropping Pipeline
Use the tools in `manhuwa-explainer-video-skill-for-antigravity/templates/manhwa-explainer/tools/`:

1. **Extract & Inspect Every Panel (Do Not Skip):**
   - Local `.cbz` (offline Mihon): `python3 tools/extract_cbz.py --cbz "<file.cbz>" --out-raw ./raw --out-sheets ./sheets` (creates `160px`-overlapped strips + `5×2` `sheets/sheet_*.jpg` + pixel-ruler `sheets/ruler_*.jpg`).
   - Web strips: `python3 tools/scrape_strips.py --url "<URL>" --out-raw ./raw --out-sheets ./sheets`.
   - **Visually read every `sheet_*.jpg`** before writing `script.json` so no twist or visual gag is missed.
2. **Scan Bounds Before Cropping:**
   - Run `python3 tools/scan_bounds.py ./raw` to get exact non-white Y-bands before authoring `crops.json`.
3. **Crop Clean, Bubble-Free Plates:**
   - Run `python3 tools/crop_plates.py ./raw crops.json` (uses FFmpeg `lanczos` + `unsharp=5:5:0.75:3:3:0.35`).
   - Use `crop=iw:ih:0:0` or `crop=940:ih-Y:0:Y` for full/tail crops to avoid 1px rounding errors.
   - Keep `"To be continued..."` / title end cards near-square (`aspect > 0.78`, e.g., `940×960`).
   - Preserve top headroom on portraits (`ir > 0.62`) so faces/eyes never clip.
   - Inspect `review/plates_preview.jpg` to verify **zero speech-bubble edges**.

---

## 3. Combined Animation, Framing & Transitions (`src/core/lib.js`, `src/shots.js`, `src/main.js`)

### 3.1 Canvas & Encoding
- **Resolution / FPS:** `1080 × 1920` (9:16), `30 fps` constant
- **Video / Audio:** `libx264`, `yuv420p`, `-crf 18` | `aac 192k`, `48 kHz` stereo
- **Naming:** `[Series]_Ep[N]_[Lang]_[Version]_[YYYYMMDD_HHMM].mp4`

- **Pipeline Mode:** ALWAYS use the **Full AI-Assisted Pipeline** (`5×2` `sheets/`, `plates_preview.jpg` QA, custom `src/shots.js` with `Wd()` word-locked cuts, `review/all.jpg` QA, post-encode QA). Never use Zero-Waste mode.
- **Context & Chapter Log Management:** Produce **1 Episode per Fresh Chat** (or clean `/compact` between episodes) to prevent compaction drift. Always read `<manga-source-dir>/SERIES_CHAPTER_LOG.md` before planning so you never repeat chapters/pages when merging chapters for `> 3 min` long-form episodes, and always update `SERIES_CHAPTER_LOG.md`, `SERIES_CONTEXT.md`, and `BUILD_MANIFEST.md` at completion.

### 3.2 Anti-Blur `drawPlate()` + Tall Full-Bleed vs. Boxed Rule (MANDATORY)
- **Tall / Full-Body / Spacious Panels (`ir <= 0.62` or `forceFull: true`):** Render **full-bleed edge-to-edge (NO rectangular box)**, zoom capped at **`<= 1.07x`**. Never crop a tall full-body scene into a square box that slices off heads/bodies.
- **Small / Tight / Square-ish Crops (`ir > 0.62` or height `< 1400px`, `forceFull: false`):**
  - **NEVER 4× stretch vertically.**
  - Render at sharp `1:1` ink clarity inside a **floating framed viewport** centered around `y ≈ 775` (cleanly above `CAP.y = 1545`) over a darkened blurred ambient copy (`img._amb`: `blur(36px) brightness(0.28) saturate(1.25)`).
  - Frame has a **5px glowing colored rim border (`ember`: `amber` / `cyan` / `redBright` / `gold`)** and drop shadow. Zoom capped within `0.92–1.06x`.

### 3.2b Word-for-Word Spoken Subtitles & `Wd()` Shot Locks (MANDATORY)
- `script.json` `caps` MUST match the **exact spoken words** of `text` 1-to-1 (only adding `*gold`, `~cyan`, `^redBright` tags) so `captions.js` word-lookup locks every chunk to the exact millisecond spoken.
- Lock shot cuts in `src/shots.js` with **`Wd(word, line)`** from `core/timing.js` so every visual beat switches on the exact spoken word.

### 3.3 Shot Choreography (`mkPlate`) & Transitions
- **Camera Drift:** Use `eio` (ease-in-out) for `z0 -> z1` (`<= 1.07x`), `px0 -> px1`, `py0 -> py1`.
- **On-Screen VFX:** Top/bottom dark cinema vignettes (`#05060A`), `~24` parallax dust motes, `36` animated radial speed lines (`white` or `cyan`, `intensity: 0.35`) on action/impact beats, decaying screen shake, and impact flashes.
- **Transitions (`trans`):** Match to scene mood—**never** repeat generic `whoosh` cuts:
  - `'white'` — Rank-1 flash transition on major twists or challenger entrances
  - `'shutter'` — Camera snaps, tactical cuts, sudden reveals
  - `'crimson'` — Blood, lethal strikes, monster ambushes
  - `'cyan'` — System HUDs, magic, power reveals
  - `'dark'` — Time skips, ominous dread

---

## 4. Official English Voice & Speaking Style (Style 1 — Locked In)
Per [VOICE_PREFERENCES.md](VOICE_PREFERENCES.md), **English (`en-US-AndrewMultilingualNeural`)** is the official default voice:

- **Engine:** `edge-tts` (`$0`, with `WordBoundary` enabled)
- **Voice:** `en-US-AndrewMultilingualNeural`
- **Rate / Pitch:** `rate="+12%"`, `pitch="-1Hz"` (energetic, crisp delivery without rushing)
- **FFmpeg Studio-Mic Mastering (`48 kHz` mono):**
  ```bash
  ffmpeg -y -i raw.mp3 \
    -af "highpass=f=75,lowshelf=g=3:f=140:w=0.7,equalizer=f=3500:width_type=q:width=1.2:g=2,treble=g=1.5:f=6000,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,loudnorm=I=-16:TP=-1.5:LRA=9" \
    -ac 1 -ar 48000 mastered.wav
  ```

---

## 5. Sound Work, SFX & Where to Find Audio Assets (`tools/mix.py`)
- **4-Layer Ducked Mix (`python3 tools/mix.py .`):**
  1. Narration (`-18 dB`)
  2. **Unique vibe-matched score per episode (`-20 dB`, ducked under speech)** — NEVER reuse the previous episode's melody/rhythm; vary tempo, chords, and timbre to match the chapter's mood. Use warm cinematic **felt piano, lush detuned string pads, studio hall reverb, and deep taiko/sub swells**—never fast 8-bit/video-game-sounding sine arpeggios (see [CINEMATIC_BGM_GUIDE.md](CINEMATIC_BGM_GUIDE.md)).
  3. Evolving room/cavern ambience (`-25 dB`)
  4. Context-matched SFX cues
- **Multi-Strip Tall Characters (Only When Needed):** Only stitch adjacent `extract_cbz.py` strips when a key character's body is split across frames AND no other single clean panel can replace it (use sparingly to avoid unnecessary render time).
- **17 Built-In Procedural SFX Cues (`mix.py`):**
  `shutter`, `riser`, `blade`, `zap`, `bloodSlash`, `celloLow`, `stoneGrind`, `nagaBell`, `footsteps`, `swishDeep`, `slam`, `gun`, `roar`, `crunch`, `crack`, `thud`, `heartbeat`
- **Where to Find & Generate Additional Sounds / Music:**
  1. **Repo Sound & Music Folders:** `tomatoman-social-publishing-kb/assets/sfx/` and `tomatoman-social-publishing-kb/assets/bgm/`
  2. **Shared Recorded-Bank Foley (`9` core `earshot` stems):** `/data/user/0/ai.antigem/files/home/.gemini/antigravity-cli/scratch/dungeon-odyssey-manhwa-series/sfx_bank/`
  3. **Generate New Offline Foley (`earshot`):** Use `earshot make "<sound description>" -o sfx.wav` (see `~/.gemini/config/skills/earshot/SKILL.md`), or place custom `.wav` stems in `data/earshot_sfx/`.

---

## 6. Subtitles (`src/core/captions.js`)
- **Font & Placement:** `Inter-Black.otf` (`CAP = { y: 1545, size: 120, maxW: 930 }`), synced 1:1 to `data/words.json`.
- **Word Highlights:** `*word` → `gold` (`#FFD43B`), `~word` → `cyan` (`#4FD1E8`), `^word` → `redBright` (`#FF3344`).

---

## 7. WebView Rendering, QA & Offload (`tools/server_render.mjs`)
1. Run `termux-wake-lock 2>/dev/null` and start `PORT=18775 node tools/server_render.mjs serve` (avoid port `8767`).
2. Open `http://127.0.0.1:18775/index.html?capture=1` (`browser_lock` on), push `OP.cues()` to `/api/cues`, run `python3 tools/mix.py .`.
3. Capture sample frames (`POST /api/sheetframe/:i`) -> `node tools/server_render.mjs sheet 11` -> visually inspect `review/all.jpg` + full-res frames before full capture.
4. Run `OP.renderAll({ q: 0.92, concurrency: 4 })` once and wait for `review/frames_done.flag`.
5. Encode `node tools/server_render.mjs encode [Name]_V[Version]_[YYYYMMDD_HHMM].mp4`, verify streams with `ffprobe`, move verified MP4 to `/sdcard/Download/<project-name>/`, and clean intermediate `renders/`, `data/*.wav`, `data/tts_cache/`.
