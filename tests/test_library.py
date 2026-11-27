import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from textual.widgets import Input, ListView
from core.app_discovery import AppDiscovery
from core.tui import ZexxTerminal


class LibraryTests(unittest.IsolatedAsyncioTestCase):
    async def test_search_pin_and_launch_filtered_app(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path_patch = patch("core.preferences.settings_path", return_value=Path(folder.name, "settings.json"))
        path_patch.start()
        self.addCleanup(path_patch.stop)
        menu = ZexxTerminal()
        async with menu.run_test() as pilot:
            await pilot.press("slash", "u", "t", "i", "enter")
            self.assertEqual([a["id"] for a in menu.apps], ["system_info"])
            self.assertTrue(menu.query_one(ListView).has_focus)
            await pilot.press("f")
            self.assertIn("system_info", ZexxTerminal().favorites)
            with patch.object(menu, "action_launch_selected") as launch:
                await pilot.press("enter")
                launch.assert_called_once()
            menu.query_one(Input).value = "no-match"
            await pilot.pause()
            self.assertEqual(menu.apps, [])

    def test_bad_manifest_diagnostic(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "manifest.json").write_text("{}")
            discovery = AppDiscovery(folder)
            self.assertEqual(discovery.discover(), [])
            self.assertIn("manifest.json", discovery.errors[0])
