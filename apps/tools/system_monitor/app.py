import psutil
from textual.app import App, ComposeResult
from textual.widgets import Static


class Monitor(App):
    BINDINGS = [("q", "quit", "Return")]

    def compose(self) -> ComposeResult:
        yield Static(id="meters")

    def on_mount(self):
        psutil.cpu_percent()
        self.update_meters()
        self.set_interval(1, self.update_meters)

    def update_meters(self):
        mem = psutil.virtual_memory()
        self.query_one(Static).update(
            f"System Monitor   ·   Q to close\nCPU {psutil.cpu_percent():.1f}%\n"
            f"Memory {mem.percent:.1f}%   ({mem.used / 2**30:.1f} of {mem.total / 2**30:.1f} GiB)"
        )


if __name__ == "__main__":
    Monitor().run()
