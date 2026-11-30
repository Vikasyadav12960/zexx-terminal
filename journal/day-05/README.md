# Day 5 · Installable command

Prepared for publication on **27 November 2026**. Roadmap date: 30 November 2026.

With a Python 3.12+ virtual environment active, run `python -m pip install .` from the repository. Then use `zexx` or `zexx --cli` from any folder. In the prompt, type `apps` to list bundled apps and `launch system_info` to run one.

Windows verification: `python -m unittest discover -s tests -v` passed six tests. Built a wheel with `python -m pip wheel . --no-deps`, installed it in a second clean environment, and ran `zexx --help` and `zexx --cli` outside the checkout. The installed CLI listed Snake and System Info, ran System Info successfully, and exited once. The CI workflow now targets Python 3.12. Hosted CI and GitHub publication are pending because the GitHub connection denied the write. Next: live CPU and memory readings for System Monitor.

On November 30, 2026, the 0.2.0 wheel built from `d779cbd` installed into a fresh Linux Python 3.12 environment. Outside the checkout, `zexx --help` succeeded and `zexx --cli` listed eight apps, launched System Info and exited once. Running `python -m unittest discover -s <checkout>/tests -q` against the installation passed all 13 tests. [Ubuntu CI passed and Windows CI failed](https://github.com/Vikasyadav12960/zexx-terminal/actions/runs/46271363881) in the installed-wheel check. Next: diagnose the Windows failure before release.

The Windows failure came from comparing an abbreviated temporary directory name with the full path ZEXX saves. After the test resolved both names to the same path, all 16 tests passed in a clean Windows wheel environment. [The follow-up run passed on Windows and Ubuntu](https://github.com/Vikasyadav12960/zexx-terminal/actions/runs/46363344587).
