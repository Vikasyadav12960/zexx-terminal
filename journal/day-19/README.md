# Day 19 · Optional local AI

Prepared on 29 November 2026. Roadmap date: 14 December 2026.

Use `zexx workflow ask ID "Did the agent reach the goal?"`. A run created with a model selected can request a response from the loopback chat service. Every answer includes measured metrics and the source run ID.

Verified model-response parsing, the request payload, unavailable-model handling and run attribution. The installed wheel returned measured metrics without a model. A live model did not respond during verification.

To repeat the regression checks, run `python -m unittest discover -s tests -v` from the checkout.

Next: Release verification.
