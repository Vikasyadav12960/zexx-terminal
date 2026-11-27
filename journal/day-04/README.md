# Day 4 · Saved preferences

Prepared for publication on **27 November 2026**. Roadmap date: 29 November 2026.

Set the palette with `python main.py --theme amber` or `--theme retro`. Set the startup interface with `--startup cli` or `--startup menu`. Use `--menu` or `--cli` for a one-time override. Pins survive a restart.

On Windows, `python -m unittest discover -s tests -v` passed four tests. Checks covered corrupt JSON recovery, pinned apps, palette settings, a startup override and a single CLI exit. Next: install from a wheel.
