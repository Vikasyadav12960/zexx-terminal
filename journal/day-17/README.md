# Day 17 · Saved workspaces

Prepared on 29 November 2026. Roadmap date: 12 December 2026.

Save a named experiment with `zexx workspace save demo --project . --board 5 --seed 7 --episodes 500`. Add `--model NAME` to select a local chat model. `zexx workspace open demo` displays the saved configuration and past run IDs. `workflow run demo` uses those settings.

A second Python process reopened a workspace and recovered its project, board and previous run ID. Each run retains its own configuration snapshot.

To repeat the regression checks, run `python -m unittest discover -s tests -v` from the checkout.

Next: Repeatable workflows.
