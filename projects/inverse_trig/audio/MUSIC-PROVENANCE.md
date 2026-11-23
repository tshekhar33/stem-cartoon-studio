# Music and sound provenance: The Visual Proof That Makes Inverse Trig Obvious

Every sound in the mix other than the narration is generated from code in `tools/make_audio.py`, sample by sample,
from sine waves and filtered random noise. No third-party recording, sample, loop, preset, stock track or AI music
service is used. Nothing is copied from any existing piece of music.

| Element | How it is made |
|---|---|
| Music bed: pad | detuned sine partials on the chord tones, low-pass filtered (`pad_tone`) |
| Music bed: arpeggio | plucked sines with two harmonics and an exponential decay, eighth notes over the chord tones (`pluck`) |
| Music bed: bass | a sine on each chord's root, two notes a bar (`bass`) |
| Music bed: kick and shaker | a pitch-swept sine thump; high-passed noise bursts (`kick`, `shaker`) |
| Interlude riser and hit | band-passed noise sweeping upwards; sine bells and a low thud (`riser`, `bell`, `thud`) |
| Effects | sine pops, noise ticks, glides, chimes, footsteps, whooshes, a tape ratchet, chalk (`pop`, `tick`, `glide`, `chime`, `whoosh`, `shimmer`, `clunk`, `step_sfx`, `zip_snd`, `chalk`, `glass`) |

The harmony is common chord progressions (A minor, F, C, G; F, G, A minor, E minor; D minor, A minor, E, A minor;
F, G, C, A minor; D minor, A minor, F, E; C, G, A minor, F) at 96 BPM. Chord progressions and tempos are not protected by copyright; the melody line is a fixed
arpeggio pattern over those chords, written for this film.

**The narration** is the owner's ElevenLabs recording; its use is
governed by the owner's ElevenLabs plan and terms, not by this file.

**If YouTube's Content ID ever claims the music:** it cannot match a registered recording, because none was used; a
claim would be a false positive. Dispute it as original work and cite this file and `tools/make_audio.py` (the
generator), which rebuild the exact audio: `.venv/bin/python projects/inverse_trig/tools/make_audio.py`.
