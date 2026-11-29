from textual.containers import VerticalScroll
from textual.screen import Screen
from textual.widgets import Footer, Static

from core.experiments import logs, recent, stop_job


def create_screen(context):
    class Jobs(Screen):
        BINDINGS = [("escape", "dismiss", "Back"), ("up", "older(-1)", "Previous"),
                    ("down", "older(1)", "Next"), ("s", "stop", "Stop selected")]

        def compose(self):
            with VerticalScroll():
                yield Static(id="job-list", markup=False)
                yield Static(id="job-log", markup=False)
            yield Footer()

        def on_mount(self):
            self.selected = None
            self.refresh_jobs()
            self.set_interval(1, self.refresh_jobs)

        def refresh_jobs(self):
            self.rows = recent()
            ids = [r["id"] for r in self.rows]
            if self.selected not in ids:
                self.selected = ids[0] if ids else None
            lines = [f"{'>' if r['id'] == self.selected else ' '} {r['id']}  {r['name']}  {r['status']}" for r in self.rows]
            self.query_one("#job-list", Static).update("\n".join(lines) or "No jobs yet. Start one with zexx workflow run NAME.")
            self.query_one("#job-log", Static).update("\n".join(logs(self.selected)) if self.selected else "")

        def action_older(self, step):
            ids = [r["id"] for r in self.rows]
            if self.selected in ids:
                self.selected = ids[max(0, min(len(ids)-1, ids.index(self.selected)+step))]
                self.refresh_jobs()

        def action_stop(self):
            if self.selected:
                stop_job(self.selected)
                self.refresh_jobs()

    return Jobs()
