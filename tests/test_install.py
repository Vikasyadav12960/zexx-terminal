import tempfile
import unittest
from contextlib import chdir
from pathlib import Path

from core.app_discovery import AppDiscovery
from core.launcher import AppLauncher


class InstallTests(unittest.TestCase):
    def test_bundled_apps_launch_outside_the_project(self):
        with tempfile.TemporaryDirectory() as folder, chdir(folder):
            apps = {app["id"]: app for app in AppDiscovery().discover()}
            self.assertIn("snake", apps)
            self.assertEqual(AppLauncher().launch(apps["system_info"]), 0)

    def test_missing_entry(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(FileNotFoundError):
                AppLauncher().launch({"entry": Path(folder, "missing.py")})
