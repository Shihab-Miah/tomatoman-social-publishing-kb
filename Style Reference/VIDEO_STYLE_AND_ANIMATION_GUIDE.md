# TomatoMan Video Style & Animation Guide

> **Agent Onboarding:** Load this document alongside `https://github.com/Shihab-Miah/manhuwa-explainer-video-skill-for-antigravity` (`main` and `dungeon-odyssey` branches) to reproduce the exact visual quality, animation choreography, Hinglish audio, and subtitle styling used across TomatoMan manhwa explainer videos.

---

## 1. Canvas, Encoding & Naming Standards

| Parameter | Specification | Notes |
|---|---|---|
| **Resolution** | `1080 × 1920` (9:16 vertical) | Fixed canvas size (`W = 1080, H = 1920`) |
| **Frame Rate** | `30 fps` | Constant frame rate (`FPS = 30`) |
| **Video Codec** | H.264 (`libx264`), `yuv420p`, `-crf 18` | High clarity, universal playback |
| **Audio Codec** | AAC `192k`, `48 kHz`, stereo | 4-layer ducked master mix |
| **Duration** | Natural chapter depth (`~120s–220s+`) | **Never** force an arbitrary 60s cap; cover every key story beat |
| **Ending Rule** | End on chapter cliffhanger / final beat | **Never** add "Follow for Part X" CTAs unless explicitly requested |
| **File Naming** | `[Series]_Ep[N]_[Lang]_[Version]_[YYYYMMDD_HHMM].mp4` | Semantic version + build timestamp |

---

## 2. Visual Aesthetic & Anti-Blur Engine (`src/core/lib.js`)

### 2.1 Genre-Matched Artwork
- **Dark Manhwa / Action Explainers:** Always use clean, bubble-free cropped artwork directly from the official comic panels. **Never** use cartoon doodles or stick-figure vectors on dark manhwa.
- **Cropping & Sharpening:** Scan non-white vertical artwork bands (`tools/scan_bounds.py`) first, then crop with FFmpeg `lanczos` scaling and `unsharp=5:5:0.75:3:3:0.35`.

### 2.2 Core Color Palette (`C`)
```javascript
export const C = {
  obsidian:  '#05060A', // Canvas base & chapter openings
  ink:       '#07080D', // Dark frames & UI panels
  white:     '#FFFFFF', // Highlights & speed lines
  gold:      '#FFD43B', // Badges, key moments (*gold caption highlight)
  amber:     '#FFB830', // Default ember & rim glow
  redBright: '#FF3344', // Danger, blood, slams (^redBright caption highlight)
  crimson:   '#9E1220', // Deep red transitions & dividers
  cyan:      '#4FD1E8', // System UI, magic, power reveals (~cyan caption highlight)
};
```

### 2.3 Anti-Blur Framing (`drawPlate()`)
Never vertically over-stretch wide or short subpanels (`< 1400px` height or `ir = width / height > 0.78`) to fill `1080×1920`:

| Plate Aspect Ratio (`ir = w / h`) | Framing Behavior |
|---|---|
| **Tall strips** (`ir <= 0.78`) | Full-bleed cover-fit; zoom capped at **`<= 1.07x`**. |
| **Wide / short plates** (`ir > 0.78`) | **Framed Manga Viewport:** Crisp `1:1` ink clarity inside a floating viewport (centered around `y ≈ 775`, above `CAP.y = 1545`) with a 5px glowing rim (`ember`) and drop shadow over a darkened blurred ambient copy (`img._amb`: `blur(36px) brightness(0.28) saturate(1.25)`). Zoom capped within `0.92–1.06x`. |
| **Portrait headroom** (`ir > 0.62`) | Preserve top headroom so characters' heads/eyes are never cropped out. |

---

## 3. Animation, Choreography & Transitions (`src/shots.js`, `src/main.js`)

### 3.1 Per-Shot Motion (`mkPlate`)
Every shot uses `eio` (ease-in-out) camera drift with subtle motion so no frame sits static:
- **Zoom drift (`z0` → `z1`):** Subtle `1.00–1.07x` push-in or pull-out.
- **Pan (`px0/px1`, `py0/py1`):** Directional pan following character gaze, sword swings, or vertical reveals.
- **Atmosphere & VFX:**
  - **Vignette:** Top gradient (`0 → 380px`, `rgba(5,6,10,0.72)` → transparent) + bottom gradient (`1280px → 1920px`, transparent → `rgba(5,6,10,0.96)`).
  - **Dust motes:** ~`22–24` floating white/amber parallax particles.
  - **Speed lines:** `36` animated radial lines (`white` or `cyan`, `intensity: 0.35`) on action, slash, slam, or shock beats.
  - **Screen shake & flash:** Short decaying shake + subtle impact flash on heavy hits or sudden twists.

### 3.2 Context-Matched Transitions
**Never** repeat generic `whoosh` cuts. Match visual `trans` to the scene mood:
- `'shutter'` — Camera snaps, sudden reveals, tactical cuts
- `'crimson'` — Blood, lethal strikes, monster ambushes
- `'cyan'` — System HUDs, magic, blue-eyed powerups
- `'dark'` — Scene/time skips, ominous dread
- `'white'` — Flashbacks, blinding impacts, shock twists

---

## 4. Narration, Subtitles & 4-Layer Audio

### 4.1 Conversational Hinglish Voiceover (`tools/tts.py`)
- **Voice:** `hi-IN-MadhurNeural` (`edge-tts`), `rate: "+7%"`, `pitch: "+2Hz"`, `WordBoundary` enabled, SHA-1 line caching in `data/tts_cache/`.
- **Tone:** Modern urban conversational Hinglish — everyday Hindi verbs/connectives in Devanagari paired with natural English nouns/verbs in Latin script (never stiff Sanskritized Hindi). Use commas `,` instead of `...` ellipses.

### 4.2 Multi-Color Clause-Synced English Subtitles (`src/core/captions.js`)
- **Font & Placement:** `Inter-Black.otf` (`CAP = { y: 1545, size: 120, maxW: 930 }`), high-contrast white with thick dark outline/shadow, synced 1:1 to spoken Hindi sentence timestamps (`words.json`).
- **Word Highlights:** Inline markers color key words:
  - `*word` → `gold` (`#FFD43B`)
  - `~word` → `cyan` (`#4FD1E8`)
  - `^word` → `redBright` (`#FF3344`)

### 4.3 4-Layer Ducked Audio Mix (`tools/mix.py`)
1. **Narration:** Normalized to `-18 dB`
2. **Score / Music:** Ducked to `-23 dB` under speech
3. **Evolving Ambience:** Room/cavern/tension beds at `-25 dB`
4. **Contextual SFX:** 17 procedural cues (`shutter`, `riser`, `blade`, `zap`, `bloodSlash`, `celloLow`, `stoneGrind`, `nagaBell`, `footsteps`, `swishDeep`, `slam`, `gun`, `roar`, `crunch`, `crack`, `thud`, `heartbeat`) + shared `earshot` foley stems (`sfx_bank/`).

---

## 5. Production & QA Checklist

1. **Inspect All Panels First:** Extract `.cbz` or web strips into `5×2` contact sheets and visually read every sheet before scripting.
2. **Audio First:** Run `tts.py` and verify `data/words.txt` + `narration.wav` pacing before building `src/shots.js`.
3. **Visual QA Gate:** Push cues, generate `review/all.jpg` (`node tools/server_render.mjs sheet 11`), and inspect both the contact sheet and full-res sample frames for bubble edges, blur, or caption overlap.
4. **Autonomous Render:** Run `OP.renderAll({ q: 0.92, concurrency: 4 })` in WebView (with `termux-wake-lock` active), encode with `server_render.mjs encode`, and verify with `ffprobe`.
5. **Offload:** Move verified final `.mp4` exports to `/sdcard/Download/<project-name>/` and clean intermediate `renders/`, `data/*.wav`, and `data/tts_cache/`.
