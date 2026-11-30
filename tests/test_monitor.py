import unittest
from unittest.mock import patch

from textual.widgets import Static
from apps.tools.system_monitor.app import Monitor


class MonitorTests(unittest.IsolatedAsyncioTestCase):
    async def test_refresh_and_quit(self):
        monitor = Monitor()
        with patch("apps.tools.system_monitor.app.psutil.cpu_percent", return_value=12.5) as cpu:
            async with monitor.run_test() as pilot:
                self.assertIn("12.5%", str(monitor.query_one(Static).content))
                cpu.return_value = 37.5
                await pilot.pause(1.3)
                self.assertIn("37.5%", str(monitor.query_one(Static).content))
                await pilot.press("q")
                self.assertFalse(monitor.is_running)
