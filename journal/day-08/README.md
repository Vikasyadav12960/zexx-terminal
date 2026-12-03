# Day 8 · Project Launcher

Prepared for publication on **27 November 2026**. Roadmap date: 3 December 2026.

Open Project Launcher, enter a folder once, then choose its saved number on later visits. Enter selects the latest project. Open the folder or type a local development command.

Checked folder persistence and command dispatch with the saved working directory in a temporary project. Next: Fly Sudoku results.

Verified early on November 30, 2026, on Windows. The regression test passed with `python -m unittest discover -s tests -p test_projects.py -v`.

On December 3, 2026, the Project Launcher regression test passed on Linux and Windows. Two separate Linux launches ran pwd in the same saved folder containing a space. The second launch reopened it by pressing Enter. Both hosted wheel checks passed at 9d30938.
