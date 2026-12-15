# TomatoMan Cinematic BGM Guide (Zero-Game / Zero-Chiptune Audio)

> **Why this matters:** Fast, dry `sin()` arpeggio plucks (e.g., 120 BPM 8th-note loops) sound like 8-bit video game music. Real manhwa explainers need **warm, organic cinematic scoring** that supports the narrator without distracting.

---

## 1. Core Synthesis Building Blocks (`tools/mix.py`)

Use these three Python (`numpy` + `scipy`) building blocks for every new episode score, varying the chord progressions and tempo per episode:

### A. Warm Multi-Tap Studio Hall Reverb (`reverb`)
Eliminates dry "computer beep" harshness by blending 4 soft early-reflection/hall taps:
```python
def reverb(sig: np.ndarray) -> np.ndarray:
    out = sig.copy()
    for delay_s, decay in ((0.031, 0.28), (0.067, 0.20), (0.113, 0.14), (0.179, 0.09)):
        d = int(delay_s * SR)
        if d < len(sig):
            out[d:] += sig[:-d] * decay
    return out
```

### B. Soft Felt Piano (`felt_piano`)
Gentle `18ms` attack, warm low harmonics (`2f`, `3f` decaying quickly), low-passed at `1750 Hz`:
```python
def felt_piano(f: float, d: float = 1.6) -> np.ndarray:
    t = tt(d)
    tone = (
        np.sin(2 * np.pi * f * t) * 0.65
        + np.sin(2 * np.pi * f * 2.0 * t) * 0.22 * np.exp(-t * 3.5)
        + np.sin(2 * np.pi * f * 3.0 * t) * 0.07 * np.exp(-t * 6.0)
    )
    return lp(tone, 1750) * env(len(t), 0.018, 3.2)
```

### C. Lush Detuned String / Synth Pad (`warm_pad`)
Three detuned voices per chord tone (`f`, `1.003f`, `0.997f`) with a smooth `sin^0.55` swell, low-passed at `1500 Hz`:
```python
def warm_pad(freqs, seg_len: int) -> np.ndarray:
    t = np.arange(seg_len) / SR
    pad = np.zeros(seg_len)
    for f in freqs:
        pad += np.sin(2 * np.pi * f * t) * 0.14
        pad += np.sin(2 * np.pi * (f * 1.003) * t) * 0.08
        pad += np.sin(2 * np.pi * (f * 0.997) * t) * 0.08
    swell = np.sin(np.pi * np.linspace(0, 1, seg_len)) ** 0.55
    return lp(pad * swell, 1500)
```

---

## 2. Multi-Act Scoring Blueprint
1. **Suspense / Setup Act:** Minor 9th / Maj7 `warm_pad` (`Am9 -> Fmaj7 -> Dm9 -> Em7`) + sparse `felt_piano` arpeggiated notes (`0.45s` apart, never rapid 8th-note game loops).
2. **Danger / Monster Act:** Low `55 Hz` + `82.4 Hz` filtered sub swell (`lp(..., 900)`) + deep organic taiko drum hits (`68 Hz -> 38 Hz` pitch drop every `~1.1s`).
3. **Heartwarming / Victory Act:** Bright Major / Maj7 `warm_pad` (`G -> D -> Em7 -> Cmaj7`) + gentle `felt_piano` octave accents.
4. **Master Chain:** Always pass the full BGM bus through `reverb(lp(x, 2600))` and mix at `-20 dB` ducked (`-56%` gain reduction) under the `-18 dB` voiceover.
