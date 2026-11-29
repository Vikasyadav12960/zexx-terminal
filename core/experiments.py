"""Persistent workspaces and background experiment runs."""
import json
import os
import sqlite3
import subprocess
import sys
from contextlib import closing, contextmanager
from pathlib import Path
from threading import Thread
from time import time
from uuid import uuid4

import psutil

from core.app_api import valid_id, workspace


@contextmanager
def database():
    root = workspace()
    root.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(root / "experiments.sqlite", timeout=10)) as db, db:
        db.row_factory = sqlite3.Row
        db.execute("CREATE TABLE IF NOT EXISTS spaces (name TEXT PRIMARY KEY, spec TEXT NOT NULL)")
        db.execute("""CREATE TABLE IF NOT EXISTS runs (
            id TEXT PRIMARY KEY, name TEXT, spec TEXT, status TEXT, created REAL,
            pid INTEGER, birth REAL, result TEXT)""")
        db.execute("CREATE TABLE IF NOT EXISTS logs (run TEXT, line TEXT)")
        yield db


def save_space(name, project, model, board, seed, episodes):
    valid_id(name)
    project = Path(project).expanduser().resolve()
    if not project.is_dir():
        raise ValueError("Choose an existing project directory.")
    if not 2 <= board <= 12 or not 1 <= episodes <= 100000:
        raise ValueError("Board size must be 2–12 and episodes 1–100000.")
    spec = dict(project=str(project), model=model, board=board, seed=seed, episodes=episodes)
    with database() as db:
        db.execute("INSERT OR REPLACE INTO spaces VALUES (?,?)", (name, json.dumps(spec)))
    return spec


def load_space(name):
    with database() as db:
        row = db.execute("SELECT spec FROM spaces WHERE name=?", (name,)).fetchone()
        if not row:
            raise ValueError(f"Unknown workspace: {name}")
        runs = db.execute("SELECT id FROM runs WHERE name=? ORDER BY created DESC", (name,))
        return {**json.loads(row[0]), "runs": [r[0] for r in runs]}


def start_job(name):
    spec = load_space(name)
    spec.pop("runs")
    run = uuid4().hex[:16]
    with database() as db:
        db.execute("INSERT INTO runs VALUES (?,?,?,'queued',?,NULL,NULL,NULL)",
                   (run, name, json.dumps(spec), time()))
    env = os.environ.copy()
    env["ZEXX_APP_HOME"] = str(workspace().resolve())
    env["PYTHONPATH"] = os.pathsep.join(filter(None, (str(Path(__file__).resolve().parents[1]), env.get("PYTHONPATH"))))
    try:
        child = subprocess.Popen([sys.executable, "-m", "core.grid_workflow", run], cwd=Path(__file__).resolve().parents[1],
                         env=env, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, start_new_session=os.name != "nt",
                         creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        Thread(target=child.wait, daemon=True).start()
    except OSError as exc:
        finish(run, "failed", str(exc))
        raise
    return run


def get_run(run):
    with database() as db:
        row = db.execute("SELECT * FROM runs WHERE id=?", (run,)).fetchone()
        if row is None:
            raise ValueError(f"Unknown run: {run}")
        return dict(row)


def recent():
    with database() as db:
        rows = db.execute("SELECT id,name,status,pid,birth,created FROM runs ORDER BY created DESC LIMIT 20").fetchall()
        for row in rows:
            if row["status"] not in ("queued", "running", "stopping"):
                continue
            if row["pid"]:
                try:
                    if psutil.Process(row["pid"]).create_time() == row["birth"]:
                        continue
                except psutil.NoSuchProcess:
                    pass
            elif time() - row["created"] < 60:
                continue
            db.execute("UPDATE runs SET status='interrupted' WHERE id=? AND status=? AND pid IS ?",
                       (row["id"], row["status"], row["pid"]))
        return [dict(r) for r in db.execute("SELECT id,name,status FROM runs ORDER BY created DESC LIMIT 20")]


def stop_job(run):
    get_run(run)
    with database() as db:
        db.execute("UPDATE runs SET status='stopping' WHERE id=? AND status IN ('queued','running')", (run,))
        return db.execute("SELECT status FROM runs WHERE id=?", (run,)).fetchone()[0]


def log(run, line):
    with database() as db:
        db.execute("INSERT INTO logs VALUES (?,?)", (run, line))


def logs(run):
    get_run(run)
    with database() as db:
        return [r[0] for r in db.execute("SELECT line FROM logs WHERE run=? ORDER BY rowid", (run,))]


def finish(run, status, line, result=None):
    with database() as db:
        if db.execute("SELECT status FROM runs WHERE id=?", (run,)).fetchone()[0] == "stopping":
            status, line, result = "stopped", "Stopped by user.", None
        db.execute("UPDATE runs SET status=?, result=? WHERE id=?",
                   (status, json.dumps(result) if result is not None else None, run))
        db.execute("INSERT INTO logs VALUES (?,?)", (run, line))


def result_for(run):
    row = get_run(run)
    if row["status"] != "completed":
        raise ValueError(f"Run {run} is {row['status']}.")
    return json.loads(row["result"])
