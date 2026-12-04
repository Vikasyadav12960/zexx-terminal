# Day 9 · Fly Sudoku results viewer

Prepared for publication on **27 November 2026**. Roadmap date: 4 December 2026.

Open Fly Sudoku Viewer and enter a Flight Lab JSON export. It displays completed Sudoku rounds, mode, moves and outcome. Enter reopens the latest export.

Tested a file written by FlySudoku's own Brain.save with a sample round. Board replay remains blocked: its current default-branch format saves policies and round summaries but omits board states and moves. A 9×9 replay needs a recorded grid and move sequence. Next: dashboard.

## Verification on 4 December 2026

A seeded Fly Sudoku training round (seed 9, FlySudoku revision 5d6b0f2) produced a 25-move win. Opening its JSON export in Fly Sudoku Viewer showed one training round, 25 moves and a win. Pressing Enter at the path prompt reopened the same result.

After installing the project, run `python -m unittest discover -s tests -v` from the repository root. All 16 tests passed on Linux. The export contains a round summary but omits the individual moves needed for board replay. The next roadmap item is the personal dashboard.
