import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from textual.widgets import Input, ListView
from core.app_api import AppContext
from core.app_commands import CATALOG
from core.app_discovery import AppDiscovery
from core.packages import change_package, install
from core.scaffold import scaffold
from core.tui import ZexxTerminal

ROOT = Path(__file__).resolve().parents[1]


class AppPlatformTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.temp = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(patch.dict(os.environ, {"ZEXX_APP_HOME": str(self.temp / "workspace")}))
        self.enterContext(patch("core.preferences.settings_path", return_value=self.temp / "prefs.json"))

    def cli(self, *args, stdin=""):
        return subprocess.run([sys.executable, str(ROOT / "main.py"), *args], cwd=self.temp,
                              input=stdin, capture_output=True, text=True, timeout=15, check=True).stdout

    def test_scaffold_launch_and_lap(self):
        self.cli("new", "stopwatch")
        self.assertIsNotNone(AppDiscovery().find("stopwatch"))
        output = self.cli("launch", "stopwatch", stdin="\n\n")
        self.assertIn("Elapsed:", output)
        self.assertGreaterEqual(float((AppContext("stopwatch").data_dir / "laps.txt").read_text()), 0)
        with self.assertRaises(ValueError):
            scaffold("stopwatch")

    def test_app_api(self):
        context = AppContext("my_app")
        self.assertEqual(context.load_settings(), {})
        context.save_settings({"sound": False})
        self.assertEqual(AppContext("my_app").load_settings(), {"sound": False})
        self.assertEqual(AppContext("another").load_settings(), {})
        with redirect_stderr(StringIO()) as errors:
            context.report_error("file missing")
        self.assertIn("[my_app] file missing", errors.getvalue())
        with self.assertRaises(ValueError):
            AppContext("../escape")

    async def test_embedded_menu_returns_to_selection(self):
        menu = ZexxTerminal()
        async with menu.run_test() as pilot:
            menu.query_one(Input).value = "workspace_info"
            await pilot.pause()
            menu.query_one(ListView).focus()
            await pilot.press("enter")
            self.assertEqual(type(menu.screen).__name__, "WorkspaceScreen")
            await pilot.press("escape")
            self.assertTrue(menu.query_one(ListView).has_focus)
            self.assertEqual(menu.apps[menu.query_one(ListView).index]["id"], "workspace_info")

    def test_catalog_and_package_lifecycle(self):
        self.assertIn("quick_notes", self.cli("catalog", "list"))
        self.assertIn("def main()", self.cli("catalog", "show", "quick_notes"))
        self.cli("catalog", "install", "quick_notes")
        self.cli("launch", "quick_notes", stdin="keep this note\n")
        source = Path(shutil.copytree(CATALOG["quick_notes"], self.temp / "new version"))
        manifest = source / "manifest.json"
        data = json.loads(manifest.read_text())
        data["version"] = "1.1.0"
        manifest.write_text(json.dumps(data))
        self.cli("package", "update", str(source))
        self.assertEqual(AppDiscovery().find("quick_notes")["version"], "1.1.0")
        with self.assertRaises(ValueError):
            install(source, update=True)
        data["api"] = 99
        manifest.write_text(json.dumps(data))
        with self.assertRaises(ValueError):
            install(source, update=True)
        self.cli("package", "rollback", "quick_notes")
        self.assertEqual(AppDiscovery().find("quick_notes")["version"], "1.0.0")
        with self.assertRaises(ValueError):
            change_package("rollback", "quick_notes")
        self.cli("package", "remove", "quick_notes")
        self.assertIsNone(AppDiscovery().find("quick_notes"))
        self.cli("catalog", "install", "quick_notes")
        self.assertIn("keep this note", self.cli("launch", "quick_notes", stdin="\n"))
