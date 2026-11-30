# Day 4 · Saved preferences

Prepared for publication on **27 November 2026**. Roadmap date: 29 November 2026.

Set the palette with `python main.py --theme amber` or `--theme retro`. Set the startup interface with `--startup cli` or `--startup menu`. Use `--menu` or `--cli` for a one-time override. Pins survive a restart.

On Windows, `python -m unittest discover -s tests -v` passed four tests. Checks covered corrupt JSON recovery, pinned apps, palette settings, a startup override and a single CLI exit. Next: install from a wheel.

On November 29, 2026, all six tests passed on Linux with Python 3.12 at `1f252b4` after installing requirements and running `python -m unittest discover -s tests -v`. This covered saved startup and theme, persistent pins, and recovery from malformed preferences.
