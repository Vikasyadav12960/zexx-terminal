from pathlib import Path
import json


class AppDiscovery:
    def __init__(self, apps_dir=None):
        self.apps_dir = Path(apps_dir) if apps_dir is not None else Path(__file__).resolve().parent.parent / "apps"
        self.errors = []

    def discover(self):
        apps = []
        self.errors.clear()

        if not self.apps_dir.exists():
            return apps

        for manifest in sorted(self.apps_dir.rglob("manifest.json")):
            try:
                data = json.loads(manifest.read_text(encoding="utf-8"))

                required = {"name", "id", "category", "entry"}
                if not isinstance(data, dict):
                    raise ValueError("expected a JSON object")
                for key in sorted(required):
                    if not isinstance(data.get(key), str) or not data[key].strip():
                        raise ValueError(f"expected a nonempty {key} string")

                apps.append({
                    "name": data["name"],
                    "id": data["id"],
                    "category": data["category"],
                    "entry": manifest.parent / data["entry"],
                    "path": manifest.parent,
                })

            except (ValueError, OSError) as error:
                self.errors.append(f"{manifest}: {error}")

        return apps

    def find(self, app_id):
        for app in self.discover():
            if app["id"] == app_id:
                return app

        return None