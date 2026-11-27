import subprocess
import sys


class AppLauncher:
    def launch(self, app):
        entry = app["entry"]

        if not entry.is_file():
            raise FileNotFoundError(f"App entry not found: {entry}")

        return subprocess.run(
            [sys.executable, str(entry)],
            check=False
        ).returncode

    def launch_by_id(self, registry, app_id):
        app = registry.get(app_id)

        if app is None:
            raise ValueError(f"App not found: {app_id}")

        self.launch(app)