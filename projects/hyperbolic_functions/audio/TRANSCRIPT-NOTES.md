# Transcript notes for the hyperbolic functions narration

**Source file:** `narration_v1.mp3`. It is the owner's upload from 3 Nov 2026, `ElevenLabs_2026-11-03T20_08_24_Liam_…_v4.mp3`, and is git-ignored like every MP3 here.

| Property | Value |
|---|---|
| Duration | 500.77 s |
| Format | 44.1 kHz mono, 128 kb/s |
| Loudness | integrated −26.4 LUFS, loudness range 3.4 LU, true peak −2.1 dBFS |
| Content | voice only: no music bed, no tags read aloud |

## How the transcript was made

No text came with the audio, so the transcript was reconstructed in four steps (the same method as the Newton film):

1. **Free recognition.** Offline pocketsphinx (en-us) decoded the audio phrase by phrase, between 122 detected pauses.
2. **Content-word reconstruction.** The recognition is noisy, but the maths fixes most words:
   - "either the power of negative ads" = "e to the power of negative x";
   - "hyperbolic go sign" = "hyperbolic cosine";
   - "privacy herbal" = "pi of the circle";
   - "oilers" = "Euler's".
3. **Constrained decoding** of unclear phrases. A JSGF grammar of alternatives picks the best fit, and a phoneme decode checks where needed.
4. **Forced alignment** of the final text (`tools/align_anchor.py`):
   - all 98 sentences aligned in `forced` mode;
   - 1,247 of 1,540 tokens anchored (81 %);
   - 0 non-monotonic steps (`alignment_report.txt`).

## Words decided by constrained or phoneme decoding

| Id | Used | Evidence |
|---|---|---|
| h1 | "and all of us usually get introduced to them" | the grammar chose it over "and honestly we usually get introduced" |
| h4 | "why we call this function hyperbolic cosine? And what's it got to do with the cosine we already know?" | the grammar chose "why we call" (no "do") and "what's it got to do"; the first wording failed forced alignment |
| e15 | "These **aren't** made-up names" | phonemes `IY Z AA N M EY D` |
| s1 | "here's a **cool fact**" | the grammar chose it over "here's a bonus" and "here's a quick one" |
| a1 | "**Now,** satisfying, but…" | the grammar chose it over "Neat and" and "Nice and" |
| a9 | "theta over two pi **of the circle**" | the grammar chose it |

## Words still uncertain

These affect captions, not timing or meaning.

| Id | Used in the transcript | Alternative heard |
|---|---|---|
| e7 | "A trick I actually like very much. **Watch it.**" | Phonemes end `W AH T IH D`. The grammar preferred "wanted"; "want it" or "what it" are also possible. |
| c3 | "The odd **part** will be…" | "part" may be absent ("The odd will be…") |
| g9 | "we already have **the** shortcut" | "a shortcut" |
| a19 | "give me an area a: that fixes a point" | "…an area a, and that fixes…" |

**Script text.** If you still have the text you gave ElevenLabs, send it. The captions will then be corrected word for word, and nothing else needs to change.
