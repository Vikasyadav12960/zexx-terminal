# ZEXX Terminal development journal

This 20-day sprint runs from **26 November through 15 December 2026**. Each daily README records the change, how to try it, test results, blockers, and the next step. Dates follow India Standard Time.

## Daily entries

- [Day 1 · Unified startup](day-01/README.md)

- [Day 2 · App launch and return](day-02/README.md)

- [Day 3 · Searchable app library](day-03/README.md)

- [Day 4 · Saved preferences](day-04/README.md)

- [Day 5 · Installable command](day-05/README.md)

- [Day 6 · Live System Monitor](day-06/README.md)

- [Day 7 · Cipher Lab](day-07/README.md)

- [Day 8 · Project Launcher](day-08/README.md)

- [Day 9 · Fly Sudoku results viewer](day-09/README.md)

- [Day 10 · Personal dashboard](day-10/README.md)

- [Day 11 · Stopwatch starter](day-11/README.md)
- [Day 12 · Public app API](day-12/README.md)
- [Day 13 · Embedded screens](day-13/README.md)
- [Day 14 · Local package management](day-14/README.md)
- [Day 15 · Curated catalog](day-15/README.md)

- [Day 16 · Background jobs](day-16/README.md)
- [Day 17 · Saved workspaces](day-17/README.md)
- [Day 18 · Repeatable grid workflows](day-18/README.md)
- [Day 19 · Optional local AI](day-19/README.md)
- [Day 20 · Release verification](day-20/README.md)

## Starting point · 25 November

ZEXX already has manifest discovery, a subprocess launcher, a Textual menu, a command prompt, System Info, and a Snake game. Source inspection shows that main.py shadows the imported menu class and starts the command prompt twice. The latest pre-sprint commit also shows a failing check. Day 1 starts with the entry point and a review of that check.

## Planned upgrades

| Day | Date | Upgrade | How to check it |
| --- | --- | --- | --- |
| 01 | Nov 26 | Unified startup | Open the menu by default, use the prompt with --cli, and quit once. |
| 02 | Nov 27 | Launch and return | Use System Info, recover from launch errors, and return to the selected item. |
| 03 | Nov 28 | App library | Search, filter by category, pin a favorite, and diagnose a broken manifest. |
| 04 | Nov 29 | Preferences | Restore theme, favorites, and startup settings after a restart. |
| 05 | Nov 30 | Installable command | Install in a clean environment and run zexx outside the repository. |
| 06 | Dec 1 | System Monitor | Read live CPU and memory measurements and return to the menu. |
| 07 | Dec 2 | Cipher Lab | Try known Caesar and Vigenère examples and inspect letter frequencies. |
| 08 | Dec 3 | Project Launcher | Open a saved project folder or run its configured command. |
| 09 | Dec 4 | Fly Sudoku viewer | Replay a real saved run on a 9×9 board. |
| 10 | Dec 5 | Personal dashboard | Open a favorite and resume a recent project or experiment. |
| 11 | Dec 6 | App scaffolding | Generate and discover a stopwatch starter. |
| 12 | Dec 7 | App interface | Use the public contract to build an app with settings, data, and error reporting. |
| 13 | Dec 8 | Embedded apps | Open an embedded Textual screen and a standalone program from one menu. |
| 14 | Dec 9 | Package management | Install, update, roll back, and remove an app while retaining its data. |
| 15 | Dec 10 | Curated catalog | Inspect package source and compatibility and install a catalog entry. |
| 16 | Dec 11 | Background jobs | Use the dashboard during a job, view its logs, and stop it. |
| 17 | Dec 12 | Saved workspaces | Restore a project, selected model, board settings, and results. |
| 18 | Dec 13 | Repeatable workflows | Train, evaluate, save, and replay with visible step outcomes. |
| 19 | Dec 14 | Optional local AI | Ask about experiment results and trace the answer to a source run. |
| 20 | Dec 15 | Final release | Check clean installs and core flows on Windows and Linux. Publish the verified version, setup guide, changelog, and remaining issues. |
