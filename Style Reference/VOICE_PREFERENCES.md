# TomatoMan Voice & Speaking-Style Preferences

## 1. Official Default Voice & Speaking Style — English (Style 1: Hype Friend / Creator Review)
All new TomatoMan English videos, Reels, and Shorts use **Style 1 (`en-US-AndrewMultilingualNeural`)** by default (Hindi voiceover retired as of 2026-12-12):

- **Engine:** `edge-tts` (`$0`, free Python package)
- **Voice:** `en-US-AndrewMultilingualNeural`
- **Rate:** `"+12%"`
- **Pitch:** `"-1Hz"`
- **Audio Mastering Chain (FFmpeg `48 kHz`):**
  ```bash
  ffmpeg -y -i raw.mp3 \
    -af "highpass=f=75,lowshelf=g=3:f=140:w=0.7,equalizer=f=3500:width_type=q:width=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,loudnorm=I=-16:TP=-1.5:LRA=9" \
    -ac 1 -ar 48000 mastered.wav
  ```

### Speaking Style Rules (How to Write Scripts for Style 1)
Modeled after *Nebula's Civilization* (`Style1_Nebula_HypeFriend_Andrew`):
1. **0–3s `"Imagine..."` / Direct 2nd-Person Hook:** Jump straight into a high-stakes premise using `"you"` with zero intro filler (*"Imagine being born on the deadliest floor of a dungeon, and everybody on the surface thinks you're a Level Zero nobody."*).
2. **Deictic Visual Pointing:** Point directly at the character or panel on screen (*"this dude right here"*, *"the main goal here is..."*, *"the big thing here is..."*).
3. **Friend-to-Friend Tone:** Sound like an excited creator recommending a banger series to a friend, not a stiff textbook narrator or generic AI trailer.
4. **Tight Cadence:** Keep pauses short (`~0.15–0.25s`), alternate 15–22 word setups with crisp 5–10 word punches, and close with a genuine personal recommendation (*"if you're into [genre], I highly recommend you check this one out"*).

### Quick Python Generation Snippet
```python
import asyncio, subprocess
import edge_tts

async def make_english_voice(text: str, out_wav: str):
    raw_mp3 = "/tmp/raw_voice.mp3"
    comm = edge_tts.Communicate(text, "en-US-AndrewMultilingualNeural", rate="+12%", pitch="-1Hz")
    await comm.save(raw_mp3)
    subprocess.run([
        "ffmpeg", "-y", "-i", raw_mp3,
        "-af", "highpass=f=75,lowshelf=g=3:f=140:w=0.7,equalizer=f=3500:width_type=q:width=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,loudnorm=I=-16:TP=-1.5:LRA=9",
        "-ac", "1", "-ar", "48000", out_wav
    ], check=True)
```

---

## 2. Retired Hindi / Hinglish Notes
- Hindi voiceover (`hi-IN-MadhurNeural`) is retired for new TomatoMan productions in favor of the English Style 1 setup above.
