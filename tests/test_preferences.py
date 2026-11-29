import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from core.preferences import load_preferences
from main import main


class PreferenceTests(unittest.TestCase):
    def test_save_theme_and_use_saved_startup(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "prefs.json")
            with patch("core.preferences.settings_path", return_value=path):
                main(["--theme", "amber", "--startup", "cli"])
                self.assertEqual(load_preferences()["theme"], "amber")
                with patch("main.ZexxTerminal.run") as cli:
                    main([])
                    cli.assert_called_once()
                with patch("core.tui.ZexxTerminal.run") as menu:
                    main(["--menu"])
                    menu.assert_called_once()
                path.write_text("bad json")
                self.assertEqual(load_preferences()["theme"], "retro")

    def test_one_cli_exit(self):
        result = subprocess.run([sys.executable, "-m", "main", "--cli"], input="exit\n",
                                capture_output=True, text=True, timeout=10, check=True,
                                encoding="utf8", env={**os.environ, "PYTHONUTF8": "1"})
        self.assertEqual(result.stdout.count("Shutting down ZEXX"), 1)
