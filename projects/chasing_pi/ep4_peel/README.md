# Chasing π, Episode 4: "Peel a circle open, and it becomes a triangle."

| | |
|---|---|
| Master | `../../../renders/chasing_pi_ep4_v1_1080x1920_60fps.mp4` (61.9 s; 1080×1920, 60 fps) |
| Voice | ElevenLabs `FSZ4QLofSALZxepAyq63`; **one generation** (817 characters). The take ran 59.8 s, so three pauses were lengthened in the edit (after "just a point", the triangle and "πr²") to 60.9 s, plus a 1.0 s end card; no new characters |
| Status | Built and checked. **Not posted.** `PACKAGING.md`, `FACT-CHECK.md`, QA in `output/qa.json` |

## First 3 seconds
- **Frame 0:** "peel a circle open: it becomes a triangle", with 12 rings already opening.
- **About 1.1 s:** they are straight strips.
- **About 2.0 s:** they are stacked into a triangle, with a reveal sound.

## Beats
| Time | Beat |
|---|---|
| 0–2.5 s | Hook: the rings peel and stack into a triangle |
| 2.7–7.0 s | Recap: the edge = π × width |
| 7.3–11.0 s | The inside: a filled disc, then rings "like an onion" |
| 11.2–14.5 s | Cut from the edge to the centre; every ring peels flat (length kept) |
| 14.8–22.8 s | Straight strips stack; the outer one is the whole way around; the centre is just a point |
| 23.6–30.4 s | A triangle: base 2πr (brace), height r (brace) |
| 30.9–38.1 s | ½ × base × height → ½ × 2πr × r → πr² (the disc reappears, labelled πr²) |
| 39.0–51.3 s | "your turn!": pizza, radius 10 cm; 3-2-1; π × 10² ≈ 314 cm² |
| 51.8–61.9 s | Edges and areas; next: into 3D, a cone inside a can; "follow for part 5" |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration | 61.900 s (≥ 61 s gate) |
| Decode | 0 errors |
| Loudness | −15.0 LUFS, true peak −3.8 dBFS |
| Borders | PASS on all four edges |
| Safe zone (text) | Text-only proof: PASS. The "≈ 314 cm²" headline was shortened so it clears the top band as it leaves |
| Static holds / drift | none ≥ 2.5 s / 0 (proof v1 had two late cues, including "= πr²" keyed to the first "is" of the line; fixed) |
| Layer 3 | 1 fps contact sheet of the master reviewed |
| Captions | Burned in (2πr, πr², 10 cm, 314 cm²); `captions.srt` |

Not checked: the ElevenLabs take has not been listened to by a human.
