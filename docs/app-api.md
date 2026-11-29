# Writing a ZEXX app

Run `zexx new stopwatch` and edit the two files in the printed directory. Use `zexx launch stopwatch` to try it. An open menu picks up the new app when you press **R**.

## Manifest

| Field | Meaning |
| --- | --- |
| `id` | Stable app identity. For new apps use up to 48 lowercase letters, digits, hyphens or underscores, starting with a letter. |
| `name`, `category` | Strings displayed and searched by the launcher. |
| `entry` | Python script inside the app directory. Managed packages use `app.py`. |
| `api` | Integer API version, currently `1`. Older manifests default to 1. |
| `mode` | `standalone` runs in a child Python process. `embedded` opens a Textual screen in the launcher. The default is standalone. |
| `version` | Managed packages require three decimal components, for example `1.2.0`. |

## Settings, files and errors

Standalone apps obtain their context from the launcher. Embedded apps receive it in `create_screen(context)`. Each app ID owns a data directory. Keep user files there so they survive package replacement and removal.

```python
from core.app_api import AppContext

def main():
    context = AppContext.current()
    try:
        settings = context.load_settings()
        settings["runs"] = settings.get("runs", 0) + 1
        context.save_settings(settings)
        with (context.data_dir / "history.txt").open("a", encoding="utf-8") as log:
            print(f"Run {settings['runs']}", file=log)
    except (OSError, ValueError) as error:
        context.report_error(error)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

Settings are a JSON object. Loading returns an empty dictionary on first use. Saving replaces the entire object atomically. Error reports include the app ID and go to standard error.

## Embedded screens

Export `create_screen(context)` from the entry module and return a Textual `Screen`. Bind Escape to `dismiss` to return. The bundled **Workspace Paths** app is a working example. Code in an embedded app runs in the launcher process.

## Distributing an app

Give users a folder containing `manifest.json` and `app.py`. Packages run Python with the user's permissions. Review the source before installing. The catalog ships with ZEXX and works offline.

```powershell
zexx package install .\my-package
zexx package update .\newer-package
zexx package rollback my_app
zexx package remove my_app
```

Update keeps the previous version for one rollback. A failed validation leaves the active version in place. Removal unregisters the app and removes its managed code. Installing the same ID again reconnects its saved data.

Set `ZEXX_APP_HOME` to use a separate app workspace for development or tests. The default is your platform's ZEXX user data directory.
