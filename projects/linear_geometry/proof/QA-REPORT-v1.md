# QA report: proof v1 (480p)

File: `/mnt/project-files/linear_geometry/renders/lg_preview_v1_480p.mp4`
Local render SHA-256 `8928ee2511b026c44cb3ebffb114c8be5b3cb3dbe5ee3170698d8a44bb32fc77`, 7,616,435
bytes; video stream MD5 `4081c9d75ca1c2de0d112e87247f412d`, audio stream MD5
`833205b21015419002a0f59765d864f9` (equal on the local render and the shared copy).
Full tool output: `qa_preview_output_v1.txt`; stills every 8 s: `contact_sheet_v1.jpg`.

## Automated gates

| Gate | Result |
|---|---|
| Container | 854×480, 30 fps H.264; AAC 48 kHz stereo; 206.300 s |
| Frames decoded vs film clock | 6,189 = 6,189 |
| Per-chapter frames vs clock | 12/12 exact |
| CUE-OVERRUN (late by more than one frame) | none |
| Chapter cuts, whole-frame change vs neighbours | 11/11 ok |
| Chapter cuts, busiest 8×8 block | 11/11 ok |
| Holds ≥ 2.5 s with only the ambient layer moving | 0 |
| Loudness | -15.9 LUFS integrated, true peak -2.0 dBTP, LRA 3.4 LU (voice gain +6.9 dB) |

The "true freezes ≥ 1 s" line in the tool output lists whole-frame stillness at a coarse scale;
the longest (200.0 s, 6.1 s) is the end-screen tail, where only Delta's wave and the ambient
arrows move, as in the earlier films.

## Problems found and fixed during the proof

1. Cue overruns in eight chapters (an earlier animation still running when the next word came);
   run times shortened, and "Move" in S06 pinned to "Move the target" (it had matched "tilted move").
2. A 3.2 s hold at 2:27 after "basis"; it now carries a pulse on "Next," and a grid pulse on
   "system".
3. Standing-set continuity: replacing the turning arrow or the panel icon by rebuilding the whole
   set left the old panel and line behind; `Standing.refresh()` now swaps only the arrows,
   labels and head, and the panel icon is swapped inside its row.
4. Layout: lane text that overflowed (odometer label, "one independent direction", the two term
   cards, the basis card, the recipes/span rows in S09, the teaser note), the general equation
   in S04 crowding Delta, journey arrows colliding with the u and v labels (lift 0.42 → 0.62),
   and the S11 question mark sitting on the PREDICT tag.
5. The first head design read as a target; it is now a filled ink square with a nozzle dot.
