# Voiceover analysis

## Recording facts

- Source: `public/audio/voiceover_elevenlabs_adam_v1.mp3`, the owner's ElevenLabs render (voice "Adam") of `script_v3.txt`; byte-identical to the upload (SHA-256 `ddf8cb6b9f16271a472cd57261046d99b613bca9957d4a04e7c729b47236e2c6`)
- Duration: 314.044 s (5:14.0); last word ends at 314.03 s
- Format: MP3, 128 kbps
- Sample rate/channels: 44.1 kHz, mono
- Integrated loudness: −22.5 LUFS
- True peak: −1.0 dBTP (LRA 4.1 LU)
- Delivery character: brisk, even, confident; 880 words at 168 words a minute overall. Pauses are short: every gap between words is under 0.62 s except 1.22 s before "And passengers pile up" (3:20).

## Core thesis

A radian angle is a distance along the unit circle, so walking at speed one turns the angle at
one radian per second. That single fact gives both sin x ≈ x and d/dx sin x = cos x; in degrees
every rule carries the passenger π/180, which is the 57 the calculator showed at the start.

## Mathematical or scientific spine

1. Calculator: sin(0.01) in RAD ≈ 0.01; in DEG the result is 57.3 times smaller.
2. On a radius-one circle the walked distance is the angle (θ = s); 1 rad ≈ 57.3°, a turn is 2π.
3. For a tiny step the rim is nearly straight, so height (sine) ≈ distance (angle).
4. At speed one, the slope of sine is the upward part of the velocity; the velocity triangle is the radius triangle turned a quarter turn, so that upward part is cos θ. Checks at 0°, 90°, 180°.
5. In degrees each step is 2π/360 = 1/57.3 of a radius, so d/dx sin(x°) = (π/180)·cos(x°).
6. The passenger compounds: four derivatives give (π/180)⁴ < 10⁻⁷.
7. Physics (the pendulum's small-angle step) needs radians; degrees suit static angles.
8. Synthesis on one circle; only the radian has passenger 1; e^{iθ} walks at speed one.

## Rhetorical structure

| Time | Function | Narration move | Viewer uncertainty |
|---|---|---|---|
| 0:00–0:06 | Hook | One calculator setting breaks a memorised rule | Which setting? Which rule? |
| 0:06–0:20 | Action and guess | Try sin(0.01) in RAD, then DEG; guess before pressing equals | Same answer? |
| 0:20–0:22 | First result | "Fifty-seven times smaller." | Why 57? |
| 0:23–0:43 | Stakes and promise | 57 decides sin′ = cos; 7 of 10 students; physics; never memorise again | Where does 57 come from? |
| 0:43–0:50 | Question | sin x ≈ x in radians; why would a unit care? | — |
| 0:50–1:31 | Payoff 1 | The radian is a distance; height and distance coincide for a small step | Is that all? |
| 1:32–1:52 | Turn | Degrees make 0.01 a count; why cosine everywhere? | Why exactly cosine? |
| 1:53–2:35 | Payoff 2 | Velocity triangle; checks at 0 and 90° | Does it really work? |
| 2:35–2:54 | Anchor and test | Memory line; prediction at 180° | What is the slope at 180°? |
| 2:54–3:20 | Payoff 3, callback | Counting in degrees gives cos/57: "There is the fifty-seven from the start" | Does the passenger matter? |
| 3:20–3:34 | Escalation | Passengers pile up: below 10⁻⁷ after four slopes | Does any of this matter outside class? |
| 3:34–4:12 | Real world | Pendulum, 10° numbers, where degrees still belong | — |
| 4:12–4:50 | Synthesis | Everything on one circle | — |
| 4:50–5:14 | Thesis and bridge | Only the radian has passenger 1; e^{iθ}; the i^i video | (open loop to the next video) |

## Pause and emphasis map

| Time | Type | Production use |
|---|---|---|
| 0:05.6 (0.53 s) | Pause after the hook line | Cut to the calculator action |
| 0:19.6 (0.60 s) | Question pause, "same answer?" | Hold the "?" on the calculator display; reveal on "Fifty-seven" |
| 0:20.2 | Emphasis, "Fifty-seven times smaller." | DEG bar drops to 1/57.3 of the RAD bar |
| 0:42.8 (0.61 s) | Paragraph pause | S02 → S03 cut |
| 2:41.2 (0.56 s) | Pause before "Quick test." | Ring at 180° appears on "one hundred eighty degrees" |
| 2:46 | Question, "what is the slope of sine? Picture the walker." | "= ?" held until "minus one" |
| 3:20.2 (1.22 s) | Longest pause | S08 → S09 cut |
| 3:12 | Callback, "There is the fifty-seven from the start." | Calculator values recalled with ÷57.3 |
| 4:12 (0.49 s) | Paragraph pause | S10 → S11 cut |

All eleven chapter cuts sit at the midpoint of a paragraph-ending silence.

## Transcript corrections

The timings come from forced alignment against the locked script (`tools/align_voiceover.py`),
so there is no free transcription to correct. Alignment needed:

| Item | Handling |
|---|---|
| "2025" | aligned as the spoken words "twenty twenty five" |
| cosine, memorise, memorises, pendulum's, radian, radians, radius's, velocity's | pronunciations added to the decoder dictionary |
| Hyphenated tokens ("fifty-seven", "three-hundred-sixtieth") | one script token spans its spoken words |

All 880 script tokens aligned in order with none left over.

## Audio treatment

- Cleanup: none; the recording is clean and used as delivered.
- Mix target: −16 LUFS integrated, true peak ≤ −1.5 dBTP. Measured on the proof: −15.9 LUFS, −2.0 dBTP, LRA 3.8 LU.
- Method: duplicate mono to both channels at unity, +3.8 dB static gain, look-ahead limiter at 192 kHz (5 ms attack, latency compensated so sync is unchanged), AAC-LC 192 kbps 48 kHz stereo. The limiter reduces 1.6% of 10 ms speech windows by more than 1 dB, 0.2% by more than 3 dB, at most 5.1 dB.
- Tail handling: 0.5 s of silence after the last word. No music or effects.
