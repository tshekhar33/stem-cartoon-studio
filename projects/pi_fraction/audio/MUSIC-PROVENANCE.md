# Music and sound provenance: This Fraction Fakes π to 6 Decimal Places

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
| End | two outro bars after the pitch for the next film, then one resolving C chord (pad, bass, two bells) that fades out before the film ends |
| Effects | sine pops, noise ticks, glides, chimes, footsteps, whooshes and a strike as in the earlier films; new for this film: the fraction machine's gears (a low whirr under the pawl's clicks, `gears`), a fraction rolling into the window (a rising flutter of ticks and a soft landing, `roll_in`), the jam (a grinding stop, a clack and a falling buzz, `jam_snd`), the 292-piece comb (a dense run of rising ticks), one whoosh per level of the square's dive and a falling whoosh for the pull back out (`pop`, `tick`, `glide`, `chime`, `step_sfx`, `whoosh`, `swish`, `ratchet`, `whirr`, `strike`, `shimmer`, `flip_snd`, `clack`) |

The harmony is common chord progressions (A minor, F, C, G; C, G, A minor, F; F, G, A minor, C; F, C, G, A minor;
A minor, F, C, G; C, A minor, F, G; D minor, A minor, E, A minor; then F, C, G, A minor and F, G, C) at 96 BPM.
Chord progressions and tempos are not protected by copyright; the melody line is a fixed arpeggio pattern over those
chords, written for this series.

**The narration** is the owner's ElevenLabs recording; its use is governed by the owner's ElevenLabs plan and terms,
not by this file.

**If YouTube's Content ID ever claims the music:** it cannot match a registered recording, because none was used; a
claim would be a false positive. Dispute it as original work and cite this file and `tools/make_audio.py` (the
generator), which rebuild the exact audio: `.venv/bin/python projects/pi_fraction/tools/make_audio.py`.
