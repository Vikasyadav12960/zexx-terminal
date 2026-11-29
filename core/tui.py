import json
from core.preferences import settings_path

from textual.app import App, ComposeResult, SuspendNotSupported
from textual.containers import Vertical, Horizontal
from textual.widgets import Header, Footer, Static, ListView, ListItem, Label, Input
from textual.binding import Binding

from core.app_discovery import AppDiscovery
from core.launcher import AppLauncher
from core.preferences import load_preferences, save_preferences


class ZexxTerminal(App):
    TITLE = "ZEXX TERMINAL"
    SUB_TITLE = "v0.2"

    CSS = """
    Screen {
        background: #050505;
        color: #00ff66;
    }

    Header {
        background: #001a0a;
        color: #00ff66;
    }

    Footer {
        background: #001a0a;
        color: #00ff66;
    }

    #main {
        height: 1fr;
        padding: 1;
    }

    #title {
        height: 3;
        content-align: center middle;
        border: double #00ff66;
        color: #00ff66;
        text-style: bold;
    }

    #apps {
        width: 1fr;
        height: 1fr;
        margin-top: 1;
        border: round #00ff66;
        padding: 1;
    }

    #terminal {
        height: 5;
        margin-top: 1;
        border: round #00ff66;
        padding: 1;
    }

    ListView {
        background: #050505;
    }

    ListItem {
        height: 3;
        border-bottom: solid #003311;
        padding: 0 1;
    }

    ListItem:hover {
        background: #003311;
    }

    ListItem.-selected {
        background: #004d1a;
        color: #ffffff;
        text-style: bold;
    }

    .app-name {
        color: #00ff66;
        text-style: bold;
    }

    Screen.amber, Screen.amber .app-name, Screen.amber #title {
        color: #ffbf45;
    }
    Screen.amber #apps, Screen.amber #terminal {
        border: round #ba862a;
    }

    .app-category {
        color: #888888;
    }
    """

    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("slash", "search", "Search"),
        Binding("f", "favorite", "Pin"),
        Binding("r", "refresh", "Refresh"),
    ]

    def __init__(self):
        super().__init__()

        self.discovery = AppDiscovery()
        self.launcher = AppLauncher()

        self.apps = []
        self.catalog = []
        self.favorites = set(load_preferences()['favorites'])

    def compose(self) -> ComposeResult:
        yield Header()

        with Vertical(id="main"):

            yield Static(
                "╔══════════════════════════════════════════════════════╗\n"
                "║                    Z E X X                           ║\n"
                "║                 TERMINAL v0.2                        ║\n"
                "╚══════════════════════════════════════════════════════╝",
                id="title",
            )

            yield Static(
                "  APPLICATIONS",
                id="apps-header",
            )

            yield Static(id="dashboard", markup=False)
            yield Input(placeholder="Search by name, ID or category", id="search")
            yield ListView(id="apps")

            yield Static(
                "zexx > READY\n"
                "ENTER  Launch    R  Refresh    Q  Quit",
                id="terminal",
                markup=False,
            )

        yield Footer()

    async def on_mount(self):
        self.screen.set_class(load_preferences()["theme"] == "amber", "amber")
        await self.action_refresh()
        self.query_one(ListView).focus()

    def update_dashboard(self):
        directory = settings_path().parent
        try:
            projects = json.loads((directory / "projects.json").read_text(encoding="utf8"))
            project = str(projects[0]) if isinstance(projects, list) and projects else "None yet"
        except (OSError, ValueError):
            project = "None yet"
        try:
            run = (directory / "recent-run.txt").read_text(encoding="utf8")
        except OSError:
            run = "None yet"
        names = [app["name"] for app in self.catalog if app["id"] in self.favorites]
        self.query_one("#dashboard", Static).update(
            f"Favorites: {', '.join(names) or 'None yet'}\n"
            f"Project Launcher: {project}\nFly Sudoku Viewer: {run}"
        )

    def action_search(self):
        if len(self.screen_stack) == 1:
            self.query_one(Input).focus()

    async def action_refresh(self):
        if len(self.screen_stack) > 1:
            return
        self.catalog = self.discovery.discover()
        await self.render_library()
        if self.discovery.errors:
            self.notify("\n".join(self.discovery.errors), title="Manifest errors", severity="warning")

    async def render_library(self):
        listing = self.query_one(ListView)
        query = self.query_one(Input).value.strip().casefold()
        selected = self.apps[listing.index]["id"] if listing.index is not None and listing.index < len(self.apps) else None
        self.apps = sorted(
            (app for app in self.catalog if any(query in app[k].casefold() for k in ("name", "id", "category"))),
            key=lambda app: (app["id"] not in self.favorites, app["name"].casefold()),
        )
        await listing.clear()
        for app in self.apps:
            pin = "★ " if app["id"] in self.favorites else ""
            await listing.append(ListItem(Label(f"{pin}[{app['category']}]  {app['name']}  ({app['id']})", markup=False)))
        if self.apps:
            listing.index = next((i for i, app in enumerate(self.apps) if app["id"] == selected), 0)
        self.update_dashboard()
        self.query_one("#terminal", Static).update(f"{len(self.apps)} matching apps")

    async def on_input_changed(self, event: Input.Changed):
        if event.input.id == "search" and len(self.screen_stack) == 1:
            await self.render_library()

    def on_input_submitted(self, event: Input.Submitted):
        if event.input.id == "search" and len(self.screen_stack) == 1:
            self.query_one(ListView).focus()

    async def action_favorite(self):
        if len(self.screen_stack) > 1:
            return
        listing = self.query_one(ListView)
        if listing.has_focus and listing.index is not None:
            updated = self.favorites ^ {self.apps[listing.index]["id"]}
            try:
                save_preferences(favorites=sorted(updated))
            except OSError as error:
                self.notify(str(error), title="Could not save favorites", severity="error")
                return
            self.favorites = updated
            await self.render_library()

    def on_list_view_selected(self, event: ListView.Selected):
        if event.list_view.id == "apps" and len(self.screen_stack) == 1:
            self.action_launch_selected()

    def action_launch_selected(self) -> None:
        if not self.apps:
            return

        app_list = self.query_one("#apps", ListView)

        if app_list.index is None:
            return

        index = app_list.index

        if index >= len(self.apps):
            return

        app = self.apps[index]

        terminal = self.query_one("#terminal", Static)

        if app.get("mode") == "embedded":
            from core.embedded import load_screen
            try:
                self.push_screen(load_screen(app), lambda _: app_list.focus())
            except Exception as error:
                terminal.update(f"Could not open {app['name']}: {error}")
            return
        try:
            with self.suspend():
                try:
                    code = self.launcher.launch(app)
                    status = f"{app['name']} exited with code {code}."
                except OSError as error:
                    status = f"Could not launch {app['name']}: {error}"
                except KeyboardInterrupt:
                    status = f"{app['name']} interrupted."
                print(status)
                try:
                    input("Press Enter to return to ZEXX...")
                except (EOFError, KeyboardInterrupt):
                    pass
        except SuspendNotSupported:
            status = "Opening an app requires a local terminal."
        terminal.update(status)
        self.update_dashboard()
        app_list.focus()


if __name__ == "__main__":
    ZexxTerminal().run()
