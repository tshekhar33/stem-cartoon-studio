# Transcript notes for the three-slopes narration

**Source file:** `narration_v1.mp3`, the owner's upload of 4 Nov 2026
(`ElevenLabs_2026-11-01T16_43_57_Liam_…_v4.mp3`), git-ignored like every MP3 here.

| Property | Value |
|---|---|
| Duration | 262.45 s |
| Format | 44.1 kHz mono MP3 |
| Loudness | integrated −26.1 LUFS, loudness range 3.5 LU, true peak −1.2 dBFS |
| Content | voice only |

## How the transcript was made

No text came with the audio. Same method as the hyperbolic film:
1. **Free recognition** (pocketsphinx en-us) phrase by phrase between 80 detected pauses.
2. **Content words rebuilt from the maths:** "co sign" = cosine, "radiant" = radian, "blogger them" = logarithm,
   "super goals" = reciprocals, "flat nose" = flattens.
3. **Constrained decoding** of 47 unclear windows with JSGF grammars of alternative wordings.
4. **Phoneme decode** for the hardest windows.
5. **Forced alignment** (`tools/align_anchor.py`): 79 / 79 sentences `forced`, 627 of 738 tokens anchored (85 %),
   0 non-monotonic steps (`alignment_report.txt`).

## Words decided by constrained or phoneme decoding

| Id | Used | Evidence |
|---|---|---|
| h2 | "come back unchanged, while sine becomes cosine" | grammar, over "when" and "and" |
| s9 | "take the radius arrow, rotated ninety degrees" | grammar, over "rotate it" |
| s11 | "Now look only at the vertical component" | grammar |
| x4 | "Divide each gain by the shared input step" | grammar, over "the same" and "that same" |
| x15 | "Both readouts keep matching as the point climbs" | phonemes `… IH Z AH P OY … K L AY M Z`; grammar over "values", "readings" |
| l7, l10 | "Near position two", "Near position four" | phonemes `N IY R P AH Z IH SH …` |
| c4 | "Sine is at its peak" | grammar, over "sits" |

## Words still uncertain

These affect captions only, not timing or meaning.

| Id | Used in the transcript | Notes |
|---|---|---|
| h3 | "Put them and log; read them at the same height." | Phonemes `K UH B V EH AW M AE N L AO G R EH DH AH`. "and log" is clear; the first word or two are not ("put them", "but even"). |
| c2 | "One." | A 0.4 s word between "same height" and "Can you find their slopes?". Phonemes `L OY N IH`; the recogniser heard "what". |

**Script text.** If you still have the text you gave ElevenLabs, send it. The captions will then be corrected word
for word, and nothing else needs to change.
