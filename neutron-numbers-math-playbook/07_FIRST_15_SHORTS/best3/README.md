# Best 3 pilots: production packs and proof-of-concept renders

| Pilot | Pack | PoC scene | PoC render | Gates on the PoC |
|---|---|---|---|---|
| P02 Every Polygon Turns You Exactly Once | `P02_polygon_turns/production_pack.md` | `P02_polygon_turns/scene.py` (`PolygonTurns`) | `poc_540x960.mp4`, 40.2 s | safe zone PASS · no freeze ≥ 2.5 s · 0 decode errors · no drift |
| P05 The Sine Rule Is Hiding in a Circle | `P05_sine_rule/production_pack.md` | `P05_sine_rule/scene.py` (`SineRule`) | `poc_540x960.mp4`, 48.0 s | safe zone PASS · no freeze ≥ 2.5 s · 0 decode errors · no drift |
| P01 Why (a + b)² Isn't a² + b² | `P01_square_of_a_sum/production_pack.md` | `P01_square_of_a_sum/scene.py` (`SquareOfSum`) | `poc_540x960.mp4`, 33.0 s | safe zone PASS · no freeze ≥ 2.5 s · 0 decode errors · no drift |

## What the PoC renders are, and are not

- They **are** silent 540×960, 30 fps proof renders on the storyboard timing, built on `production/manim_components/nn_kit.py`, with every point computed. Each was inspected as a 1 fps contact sheet (`poc_contact_sheet_1fps.png`), and every visual problem found was fixed and re-rendered. The packs record each issue.
- They **are not** finished Shorts. There is no narration, no sound, no 1080×1920 60 fps master and no captions. The `self.at()` targets are storyboard estimates, not word onsets.

The review caught one mathematical-visual error that the script-stage verification could not: P05's first render slid vertex A *through B*, which put a degenerate triangle on screen. That is why protocol `05` requires layer 3 on the render, not just the script.

## Commands

```bash
cd neutron-numbers-math-playbook/07_FIRST_15_SHORTS/best3/<pilot>
manim -r 540,960 --fps 30 --disable_caching scene.py <Scene>          # Manim CE 0.21.0
python3 ../../../../tools/safe_zone_check.py <render.mp4> --bg-image ../../../../assets/backgrounds/midnight_vignette_1080x1920.png --fps 10 --list
ffmpeg -v info -i <render.mp4> -vf "freezedetect=n=0.00003:d=2.5,metadata=mode=print:file=-" -an -f null - 2>/dev/null | grep freeze
```

Fonts: Lexend and Commissioner from `assets/fonts/` (SIL OFL 1.1) must be installed in `~/.fonts`.
