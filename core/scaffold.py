import json
from pathlib import Path
from tempfile import TemporaryDirectory

from core.app_api import valid_id, workspace


STOPWATCH = '''from time import monotonic
from core.app_api import AppContext


def main():
    context = AppContext.current()
    input("Press Enter to start the stopwatch. ")
    start = monotonic()
    input("Press Enter to stop. ")
    elapsed = round(monotonic() - start, 3)
    print(f"Elapsed: {elapsed:.3f} seconds")
    with (context.data_dir / "laps.txt").open("a", encoding="utf-8") as log:
        print(elapsed, file=log)


if __name__ == "__main__":
    main()
'''


def scaffold(app_id):
    from core.app_discovery import AppDiscovery

    valid_id(app_id)
    if AppDiscovery().find(app_id):
        raise ValueError(f"App already exists: {app_id}")
    root = workspace()
    parent = root / "apps"
    parent.mkdir(parents=True, exist_ok=True)
    destination = parent / app_id
    if destination.exists():
        raise FileExistsError(f"Destination exists: {destination}")
    with TemporaryDirectory(dir=root) as temporary:
        folder = Path(temporary) / app_id
        folder.mkdir()
        manifest = {"id": app_id, "name": app_id.replace("_", " ").replace("-", " ").title(),
                    "category": "tools", "entry": "app.py", "version": "0.1.0", "api": 1}
        (folder / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        (folder / "app.py").write_text(STOPWATCH, encoding="utf-8")
        folder.rename(destination)
    return destination
