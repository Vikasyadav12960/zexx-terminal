# Day 16 · Background jobs

Prepared on 29 November 2026. Roadmap date: 11 December 2026.

Start a run with `zexx workflow run demo` after saving a workspace. Open **Background Jobs** from the launcher to see its state and logs. Use S to stop the selected run and Esc to return. The CLI equivalents are `jobs list`, `jobs logs ID` and `jobs stop ID`.

The Windows tests started separate Python workers, requested cancellation, checked the stopped state and returned from the embedded monitor to the dashboard.

To repeat the regression checks, run `python -m unittest discover -s tests -v` from the checkout.

Next: Saved workspaces.
