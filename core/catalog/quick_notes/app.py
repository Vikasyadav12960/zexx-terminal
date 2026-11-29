from core.app_api import AppContext


def main():
    context = AppContext.current()
    notes = context.data_dir / "notes.txt"
    try:
        if notes.exists():
            print(notes.read_text(encoding="utf-8"), end="")
        note = input("Add a note (Enter to close): ").strip()
        if note:
            with notes.open("a", encoding="utf-8") as output:
                print(note, file=output)
    except OSError as error:
        context.report_error(error)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
