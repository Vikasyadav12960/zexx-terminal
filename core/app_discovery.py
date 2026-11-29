import json
from pathlib import Path

from core.app_api import API_VERSION, workspace


def read_manifest(manifest):
    data = json.loads(manifest.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    for key in ("id", "name", "category", "entry"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"expected a nonempty {key} string")
    mode = data.get("mode", "standalone")
    if mode not in ("standalone", "embedded"):
        raise ValueError("unsupported app mode")
    api = data.get("api", 1)
    if type(api) is not int or api != API_VERSION:
        raise ValueError(f"unsupported ZEXX app API: {api}")
    entry = (manifest.parent / data["entry"]).resolve()
    if not entry.is_relative_to(manifest.parent.resolve()):
        raise ValueError("entry is outside the app directory")
    return {**data, "mode": mode, "entry": entry, "path": manifest.parent}


class AppDiscovery:
    def __init__(self, apps_dir=None):
        self.include_user_apps = apps_dir is None
        self.apps_dir = Path(apps_dir) if apps_dir is not None else Path(__file__).resolve().parent.parent / "apps"
        self.errors = []

    def discover(self):
        manifests = sorted(self.apps_dir.rglob("manifest.json"))
        self.errors.clear()
        if self.include_user_apps:
            from core.packages import installed_manifests
            manifests.extend(sorted((workspace() / "apps").glob("*/manifest.json")))
            manifests.extend(installed_manifests())
        apps = {}
        for manifest in manifests:
            try:
                app = read_manifest(manifest)
                if app["id"] in apps:
                    raise ValueError(f"duplicate app ID: {app['id']}")
                apps[app["id"]] = app
            except (ValueError, OSError) as error:
                self.errors.append(f"{manifest}: {error}")
        return list(apps.values())

    def find(self, app_id):
        return next((app for app in self.discover() if app["id"] == app_id), None)
