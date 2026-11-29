# Day 12 · Public app API

Implemented and tested on 29 November 2026. Roadmap date: 7 December 2026.

Use `AppContext.current()` in standalone programs. Embedded screens receive the context as an argument. The [API guide](../../docs/app-api.md) includes a complete example that records launches and handles storage errors.

Round-tripped JSON settings, checked per-app isolation, and captured an error message with its app ID. Run `python -m unittest discover -s tests -v` from the repository to repeat the checks.

Next on the roadmap: Embedded screens.
