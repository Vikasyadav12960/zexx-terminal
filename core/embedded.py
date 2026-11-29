"""Load a trusted app's screen in the menu or command-line host."""
from importlib.util import module_from_spec, spec_from_file_location

from textual.app import App
from textual.screen import Screen

from core.app_api import AppContext


def load_screen(app):
    spec = spec_from_file_location(f"zexx_app_{app['id']}", app["entry"])
    if spec is None or spec.loader is None:
        raise ValueError("Expected a Python screen module.")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    screen = module.create_screen(AppContext(app["id"]))
    if not isinstance(screen, Screen):
        raise TypeError("create_screen(context) must return a Textual Screen.")
    return screen


def run_screen(app):
    screen = load_screen(app)

    class Host(App):
        def on_mount(self):
            self.push_screen(screen, lambda _: self.exit())

    Host().run()
    return 0
