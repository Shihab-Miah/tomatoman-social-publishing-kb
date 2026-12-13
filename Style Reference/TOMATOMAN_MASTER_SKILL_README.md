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

1. **Smart Opening Hook Rule (Episode 1 vs. Ep 2+ vs. Long-Form):**
   - **Episode 1 / Standalone Short:** Open with the full `0:00–0:15` zero-warmup 2nd-person `"Imagine..."` premise hook directly over dramatic manhwa panels (*"Imagine waking up..."* / *"Imagine being born on the deadliest floor..."*).
   - **Episode 2+ (Single Uploads):** Do **NOT** repeat the full world-building `"Imagine..."` hook. Use a punchy **3–5s cold-open stakes hook** (*"Last time he claimed the throne—now twenty Horned Rats just breached his core."*) and dive straight into the chapter.
   - **Combined Long-Form Compilation (`Ch 1–10+`):** Use the `"Imagine..."` hook **once at `0:00` only**. Bridge chapters seamlessly with a white-flash/dark transition and subtle chapter badge—never repeat intros mid-movie.
2. **Every 12–20s — Commentary & Twist Beats (Replacing Human Cutaways with Reaction/Context Panels):**
   - Where a talking-head video would cut to a human presenter (setup/who-is-he, mid-story twist, boss/challenger intro, final punchline), **keep the exact same commentary energy, deictic pointing, and pacing**, but display **clean, expressive manhwa character/reaction/lore panels** instead of a human face.
   - Use deictic visual pointing (`"this dude right here"`, `"look at what happens next"`, `"the big thing here is"`).
3. **Escalation & Final Payoff:**
   - Alternate 15–22 word narrative setups with crisp 2–5 word punches (`"Number ten."`, `"Everything changed."`).
   - End on a hard visual payoff or system/cliffhanger card (like `[IMMORTALITY]` at `1:10` in the Rank-1 reference) — **never** add unrequested `"Follow for Part X"` CTAs.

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
- **Context Management:** Produce **1 Episode per Fresh Chat** to prevent 99% context compaction drift, and always update `SERIES_CONTEXT.md` + `BUILD_MANIFEST.md` on disk at completion.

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
  2. Upbeat/cinematic score (`-23 dB`, ducked under speech)
  3. Evolving room/cavern ambience (`-25 dB`)
  4. Context-matched SFX cues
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
