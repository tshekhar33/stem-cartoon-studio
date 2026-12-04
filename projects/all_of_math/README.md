# All of Math Explained in 8 Minutes With One Number (the map-of-maths hub film)

The outlier attempt planned in `series/map_of_maths/OUTLIER-PLAN.md`. **Script drafted, not recorded.**

| File | What it is |
|---|---|
| `script_source.py` | the narration (1,061 words, ten acts = the ten chapters), with visual cue tags and the names spelled for the voice |
| `audio/ELEVENLABS-SCRIPT.md` | what the owner pastes into ElevenLabs (Eleven v3, Dan): one block per act, pause and mood tags, what to listen for |
| `script_timing.md`, `audio/timing.planned.json`, `captions.planned.srt` | the planned timing (Dan reads about 0.185 s a syllable): 7:21 including the 12 s end screen |
| `analysis/RETENTION-PLAN.md` | the 30-second test (`LONGFORM_RULES.md` section 5) and the lint results |
| `research/FACT-CHECK.md` | every factual claim with its source |
| `verify_hub.py` | every number in the package and the script (26 checks) |
| `covers_all.py` | the three thumbnails and the feed checks (`renders/all_of_math_v1/covers/`) |
| `design/hook_draft_v2.txt` | the hook's first draft (the script's hook changes one phrase; see `script_source.py`) |
| `tools/` | `build_script.py` (planned timing), `export_elevenlabs.py`, `check_elevenlabs.py`, copied from `projects/half_is_three/` |

Rebuild and check after any script change:

```
python3 projects/all_of_math/tools/build_script.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/all_of_math/audio/timing.json
python3 courses/calculus_visual_intuition/tools/structure_lint.py projects/all_of_math/audio/timing.json
python3 projects/all_of_math/tools/export_elevenlabs.py && python3 projects/all_of_math/tools/check_elevenlabs.py
python3 projects/all_of_math/verify_hub.py
```

Gates on 4 Dec 2026:
- `hook_lint`: PASS.
- `structure_lint`: WARN, S3 only (148 words a minute against 130–140).
- `check_elevenlabs`: PASS on all 10 blocks.
- `verify_hub`: 26 of 26 PASS.
