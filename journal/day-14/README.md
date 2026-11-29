# Day 14 · Local package management

Implemented and tested on 29 November 2026. Roadmap date: 9 December 2026.

Use `zexx package install FOLDER` and `zexx package update FOLDER` with a reviewed single-script package. Use `zexx package rollback ID` to restore the previous release or `zexx package remove ID` to uninstall.

Updated a package from 1.0.0 to 1.1.0, rejected invalid updates, restored 1.0.0, and verified a note survived removal and reinstallation. Run `python -m unittest discover -s tests -v` from the repository to repeat the checks.

Next on the roadmap: Curated catalog.
