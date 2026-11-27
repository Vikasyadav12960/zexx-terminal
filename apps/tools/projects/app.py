import json
import os
import shutil
import subprocess
from pathlib import Path
from platformdirs import user_config_path


def main():
    store = user_config_path("ZEXX", appauthor=False) / "projects.json"
    try:
        paths = json.loads(store.read_text(encoding="utf8"))
        if not isinstance(paths, list):
            paths = []
    except (OSError, ValueError):
        paths = []
    for index, path in enumerate(paths, 1):
        print(index, path)
    value = input("Folder path or saved number (Enter reopens latest): ").strip().strip('"')
    if not value and not paths:
        return
    if not value or value.isdecimal():
        index = int(value or "1") - 1
        if not 0 <= index < len(paths):
            print("Unknown project.")
            return
        value = paths[index]
    folder = Path(value).expanduser().resolve()
    if not folder.is_dir():
        print("Folder unavailable.")
        return
    paths = [str(folder)] + [p for p in paths if p != str(folder)]
    store.parent.mkdir(parents=True, exist_ok=True)
    store.write_text(json.dumps(paths), encoding="utf8")
    command = input("Local command (Enter opens folder): ").strip()
    if command:
        subprocess.run(command, cwd=folder, shell=True)
    elif os.name == "nt":
        os.startfile(folder)
    else:
        opener = shutil.which("open") or shutil.which("xdg-open")
        if opener:
            subprocess.Popen([opener, str(folder)])
        else:
            print(folder)


if __name__ == "__main__":
    main()
