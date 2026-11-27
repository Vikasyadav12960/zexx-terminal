import json
import os
import tempfile
from pathlib import Path

from platformdirs import user_config_path


def settings_path():
    return user_config_path("ZEXX", appauthor=False) / "preferences.json"


def load_preferences():
    defaults = {"theme": "retro", "startup": "menu", "favorites": []}
    try:
        data = json.loads(settings_path().read_text(encoding="utf8"))
    except (FileNotFoundError, ValueError, OSError):
        return defaults
    if isinstance(data, dict):
        if data.get("theme") in ("retro", "amber"):
            defaults["theme"] = data["theme"]
        if data.get("startup") in ("menu", "cli"):
            defaults["startup"] = data["startup"]
        if isinstance(data.get("favorites"), list):
            defaults["favorites"] = [v for v in data["favorites"] if isinstance(v, str)]
    return defaults


def save_preferences(**changes):
    path = settings_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    values = load_preferences()
    values.update(changes)
    fd, temporary = tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf8") as output:
            json.dump(values, output, indent=2)
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)
