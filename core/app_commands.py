import sqlite3
from pathlib import Path

from core.app_api import API_VERSION
from core.app_discovery import read_manifest
from core.packages import change_package, install
from core.scaffold import scaffold

CATALOG = {"quick_notes": Path(__file__).parent / "catalog" / "quick_notes"}


def configure(parser):
    commands = parser.add_subparsers(dest="command")
    from core import experiment_commands
    experiment_commands.configure(commands)
    commands.add_parser("new", help="create a discoverable stopwatch starter").add_argument("id")
    commands.add_parser("launch", help="run an app by ID").add_argument("id")
    package = commands.add_parser("package", help="manage trusted local apps")
    actions = package.add_subparsers(dest="operation", required=True)
    for name in ("install", "update"):
        actions.add_parser(name).add_argument("folder", type=Path)
    for name in ("rollback", "remove"):
        actions.add_parser(name).add_argument("id")
    catalog = commands.add_parser("catalog", help="browse bundled optional apps")
    actions = catalog.add_subparsers(dest="operation", required=True)
    actions.add_parser("list")
    for name in ("show", "install"):
        actions.add_parser(name).add_argument("id", choices=sorted(CATALOG))


def execute(args, parser):
    try:
        if args.command in ("workspace", "workflow", "jobs"):
            from core.experiment_commands import execute as experiment
            print(experiment(args))
            return
        if args.command == "launch":
            from core.app_discovery import AppDiscovery
            from core.launcher import AppLauncher
            app = AppDiscovery().find(args.id)
            if app is None:
                raise ValueError(f"App not found: {args.id}")
            code = AppLauncher().launch(app)
            if code:
                parser.exit(code)
            return
        if args.command == "new":
            result = scaffold(args.id)
        elif args.command == "package":
            if args.operation in ("install", "update"):
                result = install(args.folder, update=args.operation == "update")
            else:
                result = change_package(args.operation, args.id)
        elif args.operation == "list":
            result = "\n".join(f"{key}  {read_manifest(path / 'manifest.json')['name']}"
                               for key, path in CATALOG.items())
        elif args.operation == "show":
            folder = CATALOG[args.id]
            app = read_manifest(folder / "manifest.json")
            result = (f"{app['name']} {app['version']} | compatible with ZEXX API {API_VERSION}\n"
                      f"Bundled source: {folder}\n\n" + app["entry"].read_text(encoding="utf-8"))
        else:
            result = install(CATALOG[args.id])
        print(result)
    except (OSError, ValueError, SyntaxError, sqlite3.Error) as error:
        parser.exit(1, f"ZEXX: {error}\n")
