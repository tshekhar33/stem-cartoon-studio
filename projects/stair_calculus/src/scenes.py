"""All chapters of the stair-calculus film (render with tools/render_chapters.sh).

The chapters live in part files; manim only lists scene classes defined in the file it renders,
so the imported chapter classes are re-homed into this module."""
import inspect

from chapter import NAMES
import part1
import part2
import part3

for _mod in (part1, part2, part3):
    for _n, _c in inspect.getmembers(_mod, inspect.isclass):
        if _n in NAMES:
            _c.__module__ = __name__
            globals()[_n] = _c
