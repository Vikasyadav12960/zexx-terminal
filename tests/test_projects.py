import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from apps.tools.projects import app


class ProjectTests(unittest.TestCase):
    def test_save_and_reopen_latest(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            project = root / "project"
            project.mkdir()
            with patch.object(app, "user_config_path", return_value=root), patch.object(
                app.subprocess, "run"
            ) as run, patch("builtins.input", side_effect=[str(project), "echo first", "", "echo second"]):
                app.main()
                app.main()
                self.assertEqual(json.loads((root / "projects.json").read_text()), [str(project)])
                run.assert_called_with("echo second", cwd=project, shell=True)
