import os
import subprocess
import sys
from pathlib import Path


class AppLauncher:
    def launch(self, app):
        entry = app["entry"]
        if not entry.is_file():
            raise FileNotFoundError(f"App entry not found: {entry}")
        if app.get("mode") == "embedded":
            from core.embedded import run_screen
            return run_screen(app)
        env = os.environ.copy()
        env["ZEXX_APP_ID"] = app["id"]
        root = str(Path(__file__).resolve().parent.parent)
        env["PYTHONPATH"] = os.pathsep.join(filter(None, (root, env.get("PYTHONPATH"))))
        return subprocess.run([sys.executable, str(entry)], env=env, check=False).returncode

    def launch_by_id(self, registry, app_id):
        app = registry.get(app_id)
        if app is None:
            raise ValueError(f"App not found: {app_id}")
        self.launch(app)
