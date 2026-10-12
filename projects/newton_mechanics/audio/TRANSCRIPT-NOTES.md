# Transcript notes for the recorded narration

**Source file:** `narration_upload_1.mp3`
- the user's `narration_mix_final_1.mp3`, git-ignored like every MP3 here;
- 442.06 s, 48 kHz stereo, 320 kb/s;
- integrated −14.0 LUFS, true peak −1.5 dBFS.

## What the file contains

- **Voice:** the narration of a ~7-minute script by the user, "Why doesn't the Moon hit us?". It is shorter than, and different from, the 22-minute draft in `../script_long_draft.py`.
- **A soft music bed, already mixed in.** In the pauses it sits about 23 dB below the voice (about −43 dB RMS). It is a chord pad with energy at 100–450 Hz; the chords move through D, A and B minor over the film.
- **A music-only outro** from about 430 s to 442 s.

Because the bed is already in the file, the film adds **no second music bed**, only sound effects ducked under the voice (see `../tools/make_audio.py`).

## How the transcript was made

No text came with the audio, so the transcript was reconstructed in four steps:

1. **Free recognition** with offline pocketsphinx (en-us), phrase by phrase, between pauses.
2. **Content-word reconstruction.** The recognition is noisy ("courage down" = "curves down", "new in guess" = "Newton guessed"). Content words were rebuilt from it plus the physics. The numbers come out consistent: 5, 20, 45 and 80 cm at 0.1 s flashes; 8 km → 5 m of curvature; 1.4 mm.
3. **Constrained decoding** (JSGF alternatives) on unclear phrases, plus a phoneme-level decode where needed.
4. **Forced alignment** of the final text. All 83 sentences aligned in `forced` mode, with 808 of 980 tokens anchored (82 %) and 0 non-monotonic steps (`alignment_report.txt`).

## Words still uncertain

These are function words only. They affect captions, not timing or meaning.

| Id | Used in the transcript | Alternative heard |
|---|---|---|
| h2 | "Let's start smaller. Two balls, **A and B**, at the edge of a table." | "A and B" may be absent: the grammar test slightly preferred it without, while the phoneme decode supports it |
| h8 | "**And that** one fact is the whole answer to the Moon." | "All that" / "Hold that" |
| h11 | "**No.** One point four millimetres. **It's** done that …" | "Now" or nothing; "It has done that" |
| s5 | "Flash for flash, **it is at** exactly the same height." | "it's at" |
| n3 | "… from Earth's centre **than you are**." | "than the wall" |
| n14 | "**And that** doesn't mean the Moon gets closer." | "All that" / "But that" |
| e1 | "**And are** orbits a separate chapter from falling?" | "So, are orbits …" |

If you still have the script text you recorded from, send it. The captions will then be corrected word for word, and nothing else needs to change.
