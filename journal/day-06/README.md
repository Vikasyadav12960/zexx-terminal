# Day 6 · Live System Monitor

Prepared for publication on **27 November 2026**. Roadmap date: 1 December 2026.

Open System Monitor for CPU and memory readings refreshed every second. Q closes the monitor, then Enter returns to the launcher.

Textual run_test verified two successive CPU readings across the timer interval and Q to close. Next: Cipher Lab.

Verified early on November 30, 2026, on Windows. The regression test passed with `python -m unittest discover -s tests -p test_monitor.py -v`.
