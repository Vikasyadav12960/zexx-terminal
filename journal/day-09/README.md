# Day 9 · Fly Sudoku results viewer

Prepared for publication on **27 November 2026**. Roadmap date: 4 December 2026.

Open Fly Sudoku Viewer and enter a Flight Lab JSON export. It displays completed Sudoku rounds, mode, moves and outcome. Enter reopens the latest export.

Tested a file written by FlySudoku's own Brain.save with a sample round. Board replay remains blocked: its current default-branch format saves policies and round summaries but omits board states and moves. A 9×9 replay needs a recorded grid and move sequence. Next: dashboard.
