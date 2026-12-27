"""Write the coffee machine's excuse for this Monday to entry.txt."""

import os
import pathlib

LINE = (
    "You told everyone not to talk to you on Mondays until you've had your coffee. "
    "I'm dripping slowly by popular demand."
)
LIMIT = 160


def check(line):
    """Stop with an error unless this is one line the gate accepts."""
    if not line.strip():
        raise SystemExit("the line is blank")
    if len(line.splitlines()) != 1:
        raise SystemExit("the entry must be a single line")
    if len(line) > LIMIT:
        raise SystemExit(f"{len(line)} characters, the limit is {LIMIT}")


def main():
    check(LINE)
    folder = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
