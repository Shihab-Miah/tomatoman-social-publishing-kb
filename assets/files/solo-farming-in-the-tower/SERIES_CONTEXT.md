# Solo Farming In The Tower — Series Context

- **Source CBZs:** `/storage/emulated/0/emulated/downloads/Aqua Manga (EN)/Solo Farming In The Tower/` (Chapters 1–10 ready; **next up: Chapter 3**).
- **Offload Root:** `/sdcard/Download/solo-farming-in-the-tower/`
- **Production Mode (LOCKED):** Full AI-Assisted Pipeline ONLY (`5×2` `sheets/`, `plates_preview.jpg` QA, `Wd()` word-locked `src/shots.js`, `review/all.jpg` QA, post-encode QA). Never use Zero-Waste mode.
- **Voice & Mastering Standard (LOCKED):** `en-US-AndrewMultilingualNeural` (`rate="+12%"`, `pitch="-1Hz"`, `edge-tts` local Python) + FFmpeg studio-mic EQ (`highpass=f=75,lowshelf=g=3:f=140:w=0.7,equalizer=f=3500:width_type=q:width=1.2:g=2,treble=g=1.5:f=6000,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,loudnorm=I=-16:TP=-1.5:LRA=9`, `48 kHz` mono).
- **Visual & Subtitle Rules (LOCKED):**
  - `caps` in `script.json` MUST match the **exact spoken words** of `text` 1-to-1 (only adding `*gold`, `~cyan`, `^redBright` tags).
  - Shot cuts in `src/shots.js` MUST use **`Wd(word, line)`** for exact spoken-word sync, and real `FX` keys in `tools/mix.py`.
  - **Small/tight crops** (`ir > 0.62`, `forceFull: false`) → glowing boxed viewport. **Tall/full-body/spacious panels** → keep full vertical height and pass **`forceFull: true`** (edge-to-edge, NO box).
- **Episodes Completed:**
  - **Episode 1 (`ep1/`):** Chapter 1 (`01_Solo_Farming_In_The_Tower_Ep1`) — offloaded to `/sdcard/Download/solo-farming-in-the-tower/`
  - **Episode 2 (`ep2_std/` V2.0.0 — Verified Final):** `/sdcard/Download/solo-farming-in-the-tower/Ep02_Standard_Comparison/SoloFarmingInTheTower_Ep02_Standard_V2.0.0_20261213_2050.mp4` (`88.30 s`, `42.65 MB`, `1080×1920`, `30 fps`, `29` word-locked shots, `+12%` voice, upgraded BGM + `FX` cues).
- **Story State at End of Episode 2:** Sejun survived 2+ days in the secret cave, grew giant spicy green onions during the Blue Moon & Black Dragon flyby, deduced he's on an uncharted floor, and gained two rabbit farmhands (one in overalls, one in a straw hat with a watering can).
