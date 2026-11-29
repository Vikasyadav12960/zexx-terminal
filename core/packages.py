"""Local, single-script packages with transactional activation and one rollback."""
import re
import shutil
import sqlite3
from contextlib import closing, contextmanager
from pathlib import Path
from tempfile import mkdtemp

from core.app_api import valid_id, workspace
from core.app_discovery import AppDiscovery, read_manifest


def store_root():
    return workspace() / "packages"


@contextmanager
def transaction():
    root = store_root()
    root.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(root / "registry.sqlite")) as db, db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("CREATE TABLE IF NOT EXISTS apps (id TEXT PRIMARY KEY, active TEXT, previous TEXT)")
        yield db


def installed_manifests():
    if not (store_root() / "registry.sqlite").is_file():
        return []
    with transaction() as db:
        return [store_root() / active / "manifest.json"
                for active, in db.execute("SELECT active FROM apps ORDER BY id")]


def version_tuple(version):
    if not isinstance(version, str) or not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", version):
        raise ValueError("Package version must be MAJOR.MINOR.PATCH.")
    return tuple(map(int, version.split(".")))


def install(source, *, update=False):
    source = Path(source).resolve()
    files = {p.name for p in source.iterdir() if p.name != "__pycache__"}
    if files != {"manifest.json", "app.py"}:
        raise ValueError("Packages contain manifest.json and app.py.")
    root = store_root()
    root.mkdir(parents=True, exist_ok=True)
    snapshot = Path(mkdtemp(prefix="release-", dir=root))
    try:
        for name in files:
            file = source / name
            if file.is_symlink() or not file.is_file():
                raise ValueError(f"Expected a regular file: {name}")
            shutil.copyfile(file, snapshot / name)
        app = read_manifest(snapshot / "manifest.json")
        app_id = valid_id(app["id"])
        if app["entry"] != snapshot / "app.py":
            raise ValueError("Package entry must be app.py.")
        version = version_tuple(app.get("version"))
        compile((snapshot / "app.py").read_bytes(), str(snapshot / "app.py"), "exec")
        existing = AppDiscovery().find(app_id)
        with transaction() as db:
            row = db.execute("SELECT active, previous FROM apps WHERE id=?", (app_id,)).fetchone()
            if update:
                if row is None:
                    raise ValueError(f"Package is not installed: {app_id}")
                current = read_manifest(root / row[0] / "manifest.json")
                if version <= version_tuple(current["version"]):
                    raise ValueError("Update requires a newer version.")
                db.execute("UPDATE apps SET active=?, previous=? WHERE id=?", (snapshot.name, row[0], app_id))
            else:
                if row or existing:
                    raise ValueError(f"App already exists: {app_id}")
                db.execute("INSERT INTO apps VALUES (?, ?, NULL)", (app_id, snapshot.name))
    except BaseException:
        shutil.rmtree(snapshot, ignore_errors=True)
        raise
    if row and row[1]:
        shutil.rmtree(root / row[1], ignore_errors=True)
    return f"{app_id} {app['version']}"


def change_package(action, app_id):
    valid_id(app_id)
    root = store_root()
    with transaction() as db:
        row = db.execute("SELECT active, previous FROM apps WHERE id=?", (app_id,)).fetchone()
        if row is None:
            raise ValueError(f"Package is not installed: {app_id}")
        active, previous = row
        if action == "rollback":
            if previous is None:
                raise ValueError("No previous version is available.")
            db.execute("UPDATE apps SET active=?, previous=NULL WHERE id=?", (previous, app_id))
            discard = [active]
        elif action == "remove":
            db.execute("DELETE FROM apps WHERE id=?", (app_id,))
            discard = [active, previous]
        else:
            raise ValueError(f"Unknown package operation: {action}")
    for name in filter(None, discard):
        shutil.rmtree(root / name, ignore_errors=True)
    return app_id
