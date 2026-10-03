# stem-cartoon-studio

Manim cartoon studio for STEM explanations. Read `AGENTS.md` and `RIGOROUS_STEM_VIDEO_SYSTEM.md` before production work.

## Layout

- `src/characters/` reusable characters (`DeltaCharacter`)
- `src/components/` reusable animation components (`FunctionRoad`)
- `projects/<name>/` one folder per video: `scene.py`, script, storyboard, QA notes, `audio/`
- `renders/` finished masters

## Preview

```sh
pip install -r requirements.txt   # also needs Cairo, Pango, LaTeX and FFmpeg
cd projects/derivative_30s
manim -ql --fps 30 scene.py DerivativeCartoon
```
