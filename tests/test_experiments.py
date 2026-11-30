import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from core.experiments import get_run, load_space, logs, recent, result_for, save_space, start_job, stop_job
from core.grid_workflow import replay
from core.run_questions import answer
from core.tui import ZexxTerminal
from core.app_discovery import AppDiscovery
from core.embedded import load_screen


class ExperimentTests(unittest.TestCase):
    def setUp(self):
        self.folder = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(patch.dict(os.environ, {"ZEXX_APP_HOME": str(self.folder / "data")}))

    def wait(self, run):
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            if get_run(run)["status"] not in ("queued", "running", "stopping"):
                return
            time.sleep(0.05)
        self.fail(f"Worker timed out: {logs(run)}")

    def test_repeatable_replay_and_local_model(self):
        save_space("lab", self.folder, "local-test", 4, 7, 300)
        first, second = start_job("lab"), start_job("lab")
        for run in (first, second):
            self.wait(run)
        a, b = result_for(first), result_for(second)
        self.assertEqual(a, b)
        self.assertTrue(a["won"])
        self.assertIn("(3,3)", replay(a))
        self.assertIn("Saved policy", logs(first)[-1])
        self.assertEqual(load_space("lab")["runs"], [second, first])
        with patch("core.run_questions.HTTPConnection") as connection:
            response = connection.return_value.getresponse.return_value
            response.status = 200
            response.read.return_value = b'{"choices":[{"message":{"content":"Reached the goal."}}]}'
            summary = answer(first, "Did it finish?")
            self.assertIn(first, summary)
            self.assertIn("Reached the goal.", summary)
            request = json.loads(connection.return_value.request.call_args.args[2])
            self.assertEqual(request["model"], "local-test")
            self.assertNotIn(str(self.folder), str(request))
            response.status = 503
            self.assertIn("Local model unavailable", answer(first, "Why?"))

    def test_stop_and_workspace_reload(self):
        save_space("long", self.folder, "", 12, 9, 100000)
        run = start_job("long")
        stop_job(run)
        self.wait(run)
        self.assertEqual(get_run(run)["status"], "stopped")
        self.assertEqual(recent()[0]["id"], run)
        with self.assertRaises(ValueError):
            result_for(run)
        root = Path(__file__).resolve().parents[1]
        result = subprocess.check_output([sys.executable, str(root / "main.py"), "workspace", "open", "long"],
                                         cwd=self.folder, text=True)
        spec = json.loads(result)
        self.assertEqual(spec["runs"], [run])
        self.assertEqual(spec["board"], 12)
        self.assertEqual(Path(spec["project"]), self.folder.resolve())


class MonitorTests(unittest.IsolatedAsyncioTestCase):
    async def test_monitor_returns_to_dashboard(self):
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, {"ZEXX_APP_HOME": directory}):
            menu = ZexxTerminal()
            async with menu.run_test() as pilot:
                screen = load_screen(AppDiscovery().find("job_monitor"))
                menu.push_screen(screen)
                await pilot.pause()
                self.assertIn("No jobs yet", str(screen.query_one("#job-list").content))
                await pilot.press("escape")
                self.assertEqual(len(menu.screen_stack), 1)
