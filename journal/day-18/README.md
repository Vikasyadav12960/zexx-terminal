# Day 18 · Repeatable grid workflows

Prepared on 29 November 2026. Roadmap date: 13 December 2026.

Use `zexx workflow run demo` twice. Inspect the train, evaluate and save steps with `zexx jobs logs ID`. `zexx workflow replay ID` reads the recorded coordinates from the saved result.

Two seeded training runs produced identical policies and evaluation routes. A clean installation trained for 500 episodes on a 3×3 board and replayed a four-move path to the goal.

To repeat the regression checks, run `python -m unittest discover -s tests -v` from the checkout.

Next: Questions about saved results.
