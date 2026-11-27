# Day 5 · Installable command

Prepared for publication on **27 November 2026**. Roadmap date: 30 November 2026.

With a Python 3.12+ virtual environment active, run `python -m pip install .` from the repository. Then use `zexx` or `zexx --cli` from any folder. In the prompt, type `apps` to list bundled apps and `launch system_info` to run one.

Windows verification: `python -m unittest discover -s tests -v` passed six tests. Built a wheel with `python -m pip wheel . --no-deps`, installed it in a second clean environment, and ran `zexx --help` and `zexx --cli` outside the checkout. The installed CLI listed Snake and System Info, ran System Info successfully, and exited once. The CI workflow now targets Python 3.12. Hosted CI and GitHub publication are pending because the GitHub connection denied the write. Next: live CPU and memory readings for System Monitor.
