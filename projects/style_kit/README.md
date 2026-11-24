# style_kit

Dark-style design kit learned from the 3 reference videos (see /mnt/project-files/style_study/DESIGN_BOOK.md).

- `src/kit.py`: palette, fonts, the Nu character rig (13 poses, pose_tween), the Shade foil, stage set pieces, props, documentary layer.
- `src/samples.py`: 9 sample stills + `StageAnim` motion test.
- `src/poses_sheet.py`: pose library sheet.

Render: `cd src && ~/.venv-manim/bin/manim -s -qh samples.py StageShot` (stills) or `-qh samples.py StageAnim`.
Post: see DESIGN_BOOK.md section 7.
