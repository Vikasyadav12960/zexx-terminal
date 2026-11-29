from textual.binding import Binding
from textual.screen import Screen
from textual.widgets import Footer, Header, Static

from core.app_api import workspace


def create_screen(context):
    class WorkspaceScreen(Screen):
        BINDINGS = [Binding("escape", "dismiss", "Back")]

        def compose(self):
            yield Header()
            yield Static(f"App workspace\n{workspace()}\n\nApp data\n{context.data_dir}", markup=False)
            yield Footer()

    return WorkspaceScreen()
