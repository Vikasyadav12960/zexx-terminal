# ZEXX Terminal 0.2.0

ZEXX is a keyboard-driven launcher for small Python apps. Open it when you want to check your system, play Snake, or get back to a project without hunting for its folder.

Version 0.2.0 adds saved workspaces, background training jobs, and replayable grid experiments to the launcher. Start with System Info below, or jump to [Run a small experiment](#run-a-small-experiment) to train an agent and inspect its route.

## Release progress

| Milestone | What you can try |
| --- | --- |
| [Installable command](journal/day-05/README.md) | Install the wheel and run `zexx` from outside the project folder. |
| [Live System Monitor](journal/day-06/README.md) | Watch CPU and memory readings refresh in the menu. |
| [Cipher Lab](journal/day-07/README.md) | Encode and decode text with Caesar or Vigenère. |

The Windows and Ubuntu jobs passed the clean wheel installation check and all 16 tests. Each job launched System Info from outside the checkout, installed Quick Notes, and started a grid workflow. [View the verification run](https://github.com/Vikasyadav12960/zexx-terminal/actions/runs/46363685486).

## First time opening the project?

In VS Code, choose **File → Open Folder** and select the `zexx-terminal` folder. You should see `main.py` and `pyproject.toml` side by side. Choose **Terminal → New Terminal**. On Windows, use PowerShell for the commands below.

You'll need Python 3.12 or newer. Run `py -3 --version` to check. If the launcher is missing, install Python 3.12 or newer with the Windows Python launcher, then reopen the terminal.

**1. Set up ZEXX once.** Run these commands from the project folder. The first creates a private Python environment in `.venv`. The second installs ZEXX and its dependencies there. The editable install picks up your Python source changes as you work.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .
```

**2. Open the menu.** Run this now and use the same command next time you open the project.

```powershell
.\.venv\Scripts\zexx.exe --menu
```

**3. Try System Info.** Press **/**, type `system_info`, and press **Enter** to focus the result. Press **Enter** again to launch it. You'll see your operating system and CPU count. Press **Enter** at the return prompt to go back to the same selection. Press **F** to pin it for next time, or **Q** to quit.

On macOS or Linux, run the equivalent commands from the project folder with Python 3.12 or newer:

```sh
python3 -m venv .venv
./.venv/bin/python -m pip install -e .
./.venv/bin/zexx --menu
```

## What to open next

| If you want to… | Open this app |
| --- | --- |
| Watch CPU and memory use change live | **System Monitor**. Press **Q** to close it. |
| Encode a message and decode it again | **Cipher Lab**. Try a Caesar shift, then decode with the same shift. |
| Get back to a folder you work in | **Project Launcher**. Enter its path once, then pick it from the saved list. |
| Review a Fly Sudoku training run | **Fly Sudoku Viewer**. Give it a Flight Lab JSON export to see the results by round. |
| Find where ZEXX stores apps and data | **Workspace Paths**. Press **Esc** to return to the menu. |

Use the arrow keys to move through the menu. Press **R** after adding an app to refresh the list. If the results still look filtered, press **/** and clear the search text.

## Make your first app

Quit the menu and run these in PowerShell. The first command prints the folder containing your new stopwatch. Open its `app.py` in VS Code if you want to change how it works.

```powershell
.\.venv\Scripts\zexx.exe new stopwatch
.\.venv\Scripts\zexx.exe launch stopwatch
```

Press **Enter** to start timing, then **Enter** again to save a lap. Create the starter once. Use the launch command whenever you want to run it again.

## Install Quick Notes

Quick Notes comes in the offline catalog. Read its source, install it once, then launch it to save a note. Open it again to read what you wrote.

```powershell
.\.venv\Scripts\zexx.exe catalog show quick_notes
.\.venv\Scripts\zexx.exe catalog install quick_notes
.\.venv\Scripts\zexx.exe launch quick_notes
```

## Run a small experiment

From the project folder in PowerShell, save a workspace and start a grid-navigation run. The agent learns to move from the top left to the bottom right of an empty board. Each workspace remembers its project folder, board size, training episodes, seed, optional chat model, and run IDs.

```powershell
$zexx = ".\.venv\Scripts\zexx.exe"
& $zexx workspace save demo --project . --board 5 --episodes 500 --seed 7
$run = & $zexx workflow run demo
& $zexx --menu
```

Open **Background Jobs** in the menu. Select a run with the arrow keys to read its log. Press **S** to request a stop during training or **Esc** to return to the launcher. The worker continues when you leave the menu. After it finishes, try these in PowerShell.

```powershell
& $zexx jobs logs $run
& $zexx workflow replay $run
& $zexx workflow ask $run "Did the agent reach the goal?"
```

Replay prints the actual route as zero-based row and column coordinates. Run `workspace open demo` next time to recover the settings and run IDs. Start another run with `workflow run demo` to repeat the experiment. Editing a workspace affects future runs. Earlier runs keep their original settings and results.

The question command always reports the run ID and measured outcome. For a conversational answer, start a local service that supports OpenAI-compatible chat completions on `127.0.0.1:11434`. Add `--model YOUR_INSTALLED_MODEL` to the workspace save command **before** starting a run. Only the question and recorded grid metrics go to the service. If it is offline, you still get the measured result.

## Working on ZEXX

Use `.\.venv\Scripts\zexx.exe --cli` for the text prompt. Type `apps` to see app IDs, `launch system_info` to open an app, and `exit` to leave. To save a preference, run `.\.venv\Scripts\zexx.exe --theme amber` or `.\.venv\Scripts\zexx.exe --startup cli` from PowerShell.

After editing code, run the tests from the project folder:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The [app author guide](docs/app-api.md) covers settings, embedded screens, and package rollback. The [development journal](journal/README.md) records what shipped each sprint day and how it was tested.

## Try an installed wheel in a clean workspace

In PowerShell, set `$env:ZEXX_APP_HOME` to an empty directory you own before launching ZEXX. Installed app packages and their workspace data go there. Menu preferences use the operating system’s user configuration directory. Run `zexx launch system_info` using the executable in your virtual environment to check that the installed wheel can find its bundled apps outside the source checkout. Remove the environment override to return to your usual workspace.
