"""Public API for ZEXX apps."""
import json
import os
import re
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

from platformdirs import user_data_path

API_VERSION = 1


def workspace():
    override = os.environ.get("ZEXX_APP_HOME")
    return Path(override).expanduser().resolve() if override else user_data_path("ZEXX", appauthor=False)


def valid_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-z][a-z0-9_-]{0,47}", value):
        raise ValueError("Use a lowercase app ID starting with a letter (up to 48 characters).")
    if re.fullmatch(r"con|prn|aux|nul|(?:com|lpt)[1-9]", value):
        raise ValueError("Reserved app ID.")
    return value


@dataclass(frozen=True)
class AppContext:
    app_id: str

    def __post_init__(self):
        valid_id(self.app_id)

    @classmethod
    def current(cls):
        return cls(os.environ["ZEXX_APP_ID"])

    @property
    def data_dir(self):
        folder = workspace() / "data" / self.app_id
        folder.mkdir(parents=True, exist_ok=True)
        return folder

    def load_settings(self):
        try:
            values = json.loads((self.data_dir / "settings.json").read_text(encoding="utf-8"))
        except FileNotFoundError:
            return {}
        if not isinstance(values, dict):
            raise ValueError("Settings must be a JSON object.")
        return values

    def save_settings(self, values):
        if not isinstance(values, dict):
            raise ValueError("Settings must be a JSON object.")
        encoded = json.dumps(values, indent=2, allow_nan=False)
        fd, temporary = tempfile.mkstemp(dir=self.data_dir)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as output:
                output.write(encoded)
            os.replace(temporary, self.data_dir / "settings.json")
        finally:
            Path(temporary).unlink(missing_ok=True)

    def report_error(self, message):
        print(f"[{self.app_id}] {message}", file=sys.stderr)
