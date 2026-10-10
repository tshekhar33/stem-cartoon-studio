#!/usr/bin/env python3
"""Audio for the vertical Short: the hook's own bed and SFX stems (audio/bed.wav, audio/sfx.wav from make_audio.py),
cut to the Short's length with a fade, and the narration silenced after "how many times?" (h10), then the same
voice-first mix at -14 LUFS (Shorts playback level) with a -2.0 dBTP pre-AAC target. Writes audio/short_mix.wav."""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from voice_mix import mix, read_wav, write_wav, SR
AUD = HERE.parent / "audio"
T = json.load(open(AUD / "timing.json"))
h10 = next(s for s in T["sentences"] if s["id"] == "h10")
VOICE_END = h10["end"] + 0.28                 # 43.62 s: before h11 ("By the end...") starts at 43.80 s
SHORT_END = 45.2
N = int(round(SHORT_END * SR))

v, _ = read_wav(AUD / "narration_v1.wav")
voice = np.zeros(N, np.float32); voice[:min(N, len(v))] = v[:N, 0]
i0 = int(VOICE_END * SR); fade = int(0.03 * SR)
voice[i0 - fade:i0] *= np.linspace(1, 0, fade); voice[i0:] = 0
with wave.open(str(AUD / "short_voice.wav"), "wb") as w_:
    w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((np.clip(voice, -1, 1) * 32767).astype("<i2").tobytes())
for stem in ("bed", "sfx"):
    x, _ = read_wav(AUD / f"{stem}.wav"); x = x[:N].copy()
    fo = int(0.7 * SR); x[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.5
    write_wav(AUD / f"short_{stem}.wav", x[:, 0], x[:, 1])
mix(AUD / "short_voice.wav", AUD / "short_bed.wav", AUD / "short_sfx.wav", AUD / "short_mix_raw.wav", AUD / "short_mix.wav",
    n=N, target_lufs=-14.0, target_tp=-2.0)
