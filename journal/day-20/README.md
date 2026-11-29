# Day 20 · Release verification

Prepared on 29 November 2026. Roadmap date: 15 December 2026.

Follow the [first-run guide](../../README.md). Install the wheel into a fresh Python 3.12+ environment or build from source. The 0.2.0 changelog covers the launcher, app packages and experiment tools.

All 13 tests passed on Windows with Python 3.14.6. A fresh environment installed the built wheel and all dependencies from cached distributions. Outside the checkout, System Info launched, the catalog loaded, and a seeded job trained, evaluated, saved and replayed. The CI matrix runs clean-install checks on Windows and Ubuntu with Python 3.12. Local WSL access was denied and the Docker Linux engine was unavailable. Linux verification and the public release remain pending. Move-level Fly Sudoku replay is still limited by the source export; grid workflow replay is complete.

To repeat the regression checks, run `python -m unittest discover -s tests -v` from the checkout.

Next: Review Ubuntu CI and publish the tested release artifacts.
