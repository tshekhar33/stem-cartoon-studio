# Music and sound provenance: Walk a Circle in This City and π Comes Out as 4

Every sound in the mix other than the narration is generated from code in `tools/make_audio.py`, sample by sample,
from sine waves and filtered random noise. No third-party recording, sample, loop, preset, stock track or AI music
service is used. Nothing is copied from any existing piece of music.

| Element | How it is made |
|---|---|
| Music bed: pad | detuned sine partials on the chord tones, low-pass filtered (`pad_tone`) |
| Music bed: arpeggio | plucked sines with two harmonics and an exponential decay, eighth notes over the chord tones (`pluck`) |
| Music bed: bass | a sine on each chord's root, two notes a bar (`bass`) |
| Music bed: kick and shaker | a pitch-swept sine thump; high-passed noise bursts (`kick`, `shaker`) |
| Pause motifs | three or four plucked chord tones, rising, an octave up, in the long pauses after the hook (`motif_times`) |
| Chapter riser and hit | band-passed noise sweeping upwards; sine bells and a low thud (`riser`, `bell`, `thud`) |
| End | two outro bars after the last question, then one resolving C chord (pad, bass, two bells) that fades out before the film ends |
| Effects | sine pops, noise ticks (one per block counted), glides (the slide down to 3.14159 and back), chimes, footsteps, whooshes, a ratchet (the map's turn and the shapes turning), a whirr (the warehouse robot), a strike (the crossed-out 3.14 and the staircase trick), the soft rain of 2,000 ticks (Gołąb's rules) (`pop`, `tick`, `glide`, `chime`, `step_sfx`, `whoosh`, `swish`, `ratchet`, `whirr`, `strike`, `shimmer`) |

The harmony is common chord progressions (A minor, F, C, G; C, G, A minor, F; F, G, A minor, C; D minor, A minor,
E, A minor; C, A minor, F, G; then F, C, G, A minor and F, G, C) at 96 BPM. Chord progressions and tempos are not
protected by copyright; the melody line is a fixed arpeggio pattern over those chords, written for this series.

**The narration** is the owner's ElevenLabs recording; its use is governed by the owner's ElevenLabs plan and terms,
not by this file.

**If YouTube's Content ID ever claims the music:** it cannot match a registered recording, because none was used; a
claim would be a false positive. Dispute it as original work and cite this file and `tools/make_audio.py` (the
generator), which rebuild the exact audio: `.venv/bin/python projects/pi_city/tools/make_audio.py`.
