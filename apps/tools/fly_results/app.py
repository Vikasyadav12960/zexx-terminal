import json
from pathlib import Path
from platformdirs import user_config_path


def rows(path):
    data = json.loads(path.read_text(encoding="utf8"))
    if data["version"] != 1:
        raise ValueError("Expected a version 1 Flight Lab export.")
    result = []
    for record in data["results"]["Sudoku"]:
        moves, won, training = (record[k] for k in ("moves", "won", "training"))
        if type(moves) is not int or moves < 1 or type(won) is not bool or type(training) is not bool:
            raise ValueError("Invalid Sudoku round.")
        result.append(f"{'Training' if training else 'Evaluation'} | {moves} moves | {'Won' if won else 'Lost'}")
    return result


def main():
    recent = user_config_path("ZEXX", appauthor=False) / "recent-run.txt"
    previous = recent.read_text(encoding="utf8") if recent.is_file() else ""
    value = input(f"Flight Lab JSON [{previous}]: ").strip().strip('"') or previous
    if not value:
        return
    try:
        path = Path(value).expanduser().resolve()
        rounds = rows(path)
        recent.parent.mkdir(parents=True, exist_ok=True)
        recent.write_text(str(path), encoding="utf8")
        print("Sudoku round history")
        for i, row in enumerate(rounds, 1):
            print(i, row)
        if not rounds:
            print("No completed Sudoku rounds.")
    except (KeyError, ValueError, TypeError, OSError) as error:
        print(f"Cannot open result: {error}")


if __name__ == "__main__":
    main()
