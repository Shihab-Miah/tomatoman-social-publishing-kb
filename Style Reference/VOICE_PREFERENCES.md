# TomatoMan Voice & Audio Preferences

## 1. Approved English Voice (Demo 1 — Slightly Faster)
When switching any TomatoMan video, Reel, or Short to **English**, use this exact setup:

- **Engine:** `edge-tts` (`$0`, free Python package)
- **Voice:** `en-US-AndrewMultilingualNeural`
- **Rate:** `"+9%"` *(Demo 1 used `+6%`; bumped slightly faster per user preference)*
- **Pitch:** `"-1Hz"`
- **Audio Mastering Chain (FFmpeg `48 kHz`):**
  ```bash
  ffmpeg -y -i raw.mp3 \
    -af "highpass=f=75,lowshelf=g=3:f=140:w=0.7,equalizer=f=3500:width_type=q:width=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,loudnorm=I=-16:TP=-1.5:LRA=9" \
    -ac 1 -ar 48000 mastered.wav
  ```

### Quick Python Generation Snippet
```python
import asyncio, subprocess
import edge_tts

async def make_english_voice(text: str, out_wav: str):
    raw_mp3 = "/tmp/raw_voice.mp3"
    comm = edge_tts.Communicate(text, "en-US-AndrewMultilingualNeural", rate="+9%", pitch="-1Hz")
    await comm.save(raw_mp3)
    subprocess.run([
        "ffmpeg", "-y", "-i", raw_mp3,
        "-af", "highpass=f=75,lowshelf=g=3:f=140:w=0.7,equalizer=f=3500:width_type=q:width=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,loudnorm=I=-16:TP=-1.5:LRA=9",
        "-ac", "1", "-ar", "48000", out_wav
    ], check=True)
```

---

## 2. Hinglish / Hindi Voice Notes
- **Current Baseline:** `hi-IN-MadhurNeural` (`rate="+7%"`, `pitch="+2Hz"`).
- **Status:** Testing warmer/less-AI-sounding Hinglish alternatives (`en-US-AndrewMultilingualNeural`, `hi-IN-MadhurNeural` with lower pitch + studio-mic EQ, and `en-IN-PrabhatNeural`).
