# ZEXX Terminal

[20-day development journal and roadmap](journal/README.md)

> A modular retro-inspired terminal environment built with Python.

![Python](https://img.shields.io/badge/Python-3.12+-blue)
![Textual](https://img.shields.io/badge/Textual-8.2.8-purple)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active%20Development-orange)

---

## Running ZEXX

Run `python main.py` for the menu or `python main.py --cli` for the command prompt. Type `exit` to leave the prompt.

Select an app with the arrow keys and press **Enter**. Read its output and exit status, then press **Enter** to return to the same item.

Press **/** to search by name, ID or category. Enter moves focus to the results. Press **F** on a result to pin or unpin it. Refresh with **R** to see manifest errors.

Set the palette with `python main.py --theme amber` or `--theme retro`. Set the startup interface with `--startup cli` or `--startup menu`. Use `--menu` or `--cli` for a one-time override. Pins survive a restart.

With a Python 3.12+ virtual environment active, run `python -m pip install .` from the repository. Then use `zexx` or `zexx --cli` from any folder. In the prompt, type `apps` to list bundled apps and `launch system_info` to run one.

Open System Monitor for CPU and memory readings refreshed every second. Q closes the monitor, then Enter returns to the launcher.

Open Cipher Lab, enter a message, then try Caesar shifts or Vigenère keywords. Choose decode to reverse a cipher. The app counts ASCII letters and preserves case and punctuation.

Open Project Launcher, enter a folder once, then choose its saved number on later visits. Enter selects the latest project. Open the folder or type a local development command.

Open Fly Sudoku Viewer and enter a Flight Lab JSON export. It displays completed Sudoku rounds, mode, moves and outcome. Enter reopens the latest export.

The home screen shows pinned apps, your latest project, and the latest Flight Lab export. Open Project Launcher or Fly Sudoku Viewer and press Enter at the path prompt to resume.

## Build and install apps

Run `zexx new stopwatch` to generate a working starter, then `zexx launch stopwatch` to time your first lap. Open **Workspace Paths** from the menu to locate saved app data. Escape returns to your selection.

Browse optional apps with `zexx catalog list`. Inspect the source with `zexx catalog show quick_notes`, install it with `zexx catalog install quick_notes`, and open it with `zexx launch quick_notes`. The [app author guide](docs/app-api.md) covers settings, embedded screens, package updates, rollback, and removal.

## 🖥️ Overview

**ZEXX Terminal** is a modular terminal environment inspired by classic DOS systems, CRT interfaces, and retro computer terminals.

The project is being built as a lightweight platform where applications can be discovered, registered, and launched automatically through a simple folder-and-manifest architecture.

The long-term goal is to turn ZEXX into a small extensible terminal ecosystem containing utilities, games, tools, themes, and eventually AI-powered features.

---

## 🚧 Current Status

ZEXX is currently in **early core development**.

The current version has moved beyond the initial project foundation and now includes:

- Application discovery
- Manifest-based application definitions
- Application registry
- Application launcher
- Textual-based terminal UI
- Keyboard-based application selection
- Application launching from the TUI
- System information utility
- Basic command architecture
- GitHub Actions CI foundation
- Retro-inspired bordered interface

The current focus is improving the core experience, performance, reliability, and preparing the project for the eventual **v1.0.0 stable release**.

---

## ✨ Current Features

### 🔎 Application Discovery

ZEXX automatically searches the `apps/` directory for application manifests.

Each application can define:

```text
name
id
category
entry
