# TomatoMan Master Manhwa Explainer Skill & Style Blueprint

> **Single Source of Truth for AI Agents:** Load this README alongside `https://github.com/Shihab-Miah/manhuwa-explainer-video-skill-for-antigravity` to produce TomatoMan `1080×1920`, `30 fps` English manhwa explainer videos. **Zero human presenters and zero AI/cartoon characters** — 100% authentic, bubble-free manhwa panels driven by Rank-1 storytelling, Style-1 English narration, anti-blur glowing viewports, and 4-layer contextual audio.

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
3. **Escalation & Final Payoff (`~60–75s` for Shorts/Reels, or full chapter depth):**
   - Alternate 15–22 word narrative setups with crisp 2–5 word punches (`"Number ten."`, `"Everything changed."`).
   - End on a hard visual payoff or system/cliffhanger card (like `[IMMORTALITY]` at `1:10` in the Rank-1 reference) — **never** add unrequested `"Follow for Part X"` CTAs.

---

## 2. Combined Reference Animation, Transitions & Anti-Blur Engine (`src/core/lib.js`)

Combines the sharpest visual mechanics from all 4 reference reels with our anti-blur compositor:

### 2.1 Canvas & Encoding
- **Resolution / FPS:** `1080 × 1920` (9:16), `30 fps` constant
- **Video / Audio:** `libx264`, `yuv420p`, `-crf 18` | `aac 192k`, `48 kHz` stereo
- **Naming:** `[Series]_Ep[N]_[Lang]_[Version]_[YYYYMMDD_HHMM].mp4`

### 2.2 Anti-Blur `drawPlate()` + Glowing Border Rule (MANDATORY)
- **Tall Strips (`ir = w / h <= 0.78`):** Full-bleed cover-fit, zoom strictly capped at **`<= 1.07x`**.
- **Short / Wide Cropped Panels (`ir > 0.78` or height `< 1400px`):**
  - **NEVER 4× stretch vertically.**
  - Render at sharp `1:1` ink clarity inside a **floating framed viewport** centered around `y ≈ 775` (cleanly above `CAP.y = 1545`) over a darkened blurred ambient copy (`img._amb`: `blur(36px) brightness(0.28) saturate(1.25)`).
  - Frame has a **5px glowing colored rim border (`ember` / `cyan` / `redBright` / `gold`)** and drop shadow. Zoom capped within `0.92–1.06x`.
- **Cropping:** Run `tools/scan_bounds.py` first; crop with FFmpeg `lanczos` + `unsharp=5:5:0.75:3:3:0.35`. Preserve top headroom on portraits (`ir > 0.62`).

### 2.3 Transitions & On-Screen VFX (`src/shots.js`, `src/main.js`)
- **Rank-1 White Flash (`0:52` style):** Crisp `'white'` flash transition on major twists or challenger entrances.
- **Context-Matched Cuts:** `'shutter'`, `'crimson'`, `'cyan'`, `'dark'` — never repeat generic `whoosh` transitions.
- **Split-Panel & Impact Choreography:** `36` radial speed lines (`white` or `cyan`), decaying screen shake, `24` parallax dust motes, and top/bottom dark cinema vignettes.

---

## 3. Official English Voice & Speaking Style (Style 1 — Locked In)
Per [VOICE_PREFERENCES.md](VOICE_PREFERENCES.md), **English (`en-US-AndrewMultilingualNeural`)** is the official default voice:

- **Engine:** `edge-tts` (`$0`, with `WordBoundary` enabled)
- **Voice:** `en-US-AndrewMultilingualNeural`
- **Rate / Pitch:** `rate="+9%"`, `pitch="-1Hz"`
- **FFmpeg Studio-Mic Mastering (`48 kHz` mono):**
  ```bash
  ffmpeg -y -i raw.mp3 \
    -af "highpass=f=75,lowshelf=g=3:f=140:w=0.7,equalizer=f=3500:width_type=q:width=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,loudnorm=I=-16:TP=-1.5:LRA=9" \
    -ac 1 -ar 48000 mastered.wav
  ```

---

## 4. Subtitles & 4-Layer Audio Mix
- **Subtitles (`src/core/captions.js`):** `Inter-Black.otf` (`CAP = { y: 1545, size: 120, maxW: 930 }`), word/clause-synced to `words.json` with inline color highlights: `*gold` (`#FFD43B`), `~cyan` (`#4FD1E8`), `^redBright` (`#FF3344`).
- **4-Layer Audio (`tools/mix.py`):**
  1. Narration (`-18 dB`)
  2. Upbeat/cinematic music bed (`-23 dB`, ducked under speech)
  3. Evolving room/cavern ambience (`-25 dB`)
  4. 17 contextual SFX cues + `earshot` foley stems (`sfx_bank/`)

---

## 5. Production & QA Checklist
1. Extract & visually read all `5×2` contact sheets before writing `script.json`.
2. Write script in **Style 1** (2nd-person hook, deictic pointing, Rank-1 commentary beats over manhwa panels, tight `~0.15–0.25s` pauses).
3. Synthesize & master audio first (`tts.py` + studio-mic EQ), then build `src/shots.js` synced to `L(i)` / `Wd()`.
4. Inspect `review/all.jpg` + full-res sample frames (verify zero speech bubbles, zero stretched blur, glowing borders intact, captions clear at `y = 1545`).
5. Render via `OP.renderAll({ q: 0.92, concurrency: 4 })`, encode `libx264 -crf 18`, verify with `ffprobe`, and offload final MP4 to `/sdcard/Download/<project-name>/`.
