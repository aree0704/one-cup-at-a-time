"""Write the coffee machine's excuse for this Monday to entry.txt."""

import os
import pathlib

LINE = (
    "I can't grind yet. "
    "You put the beans in the toaster and told it good morning."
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
    if not line.isprintable():
        raise SystemExit("the line holds a control character")
    if "@" in line or "://" in line or "www." in line.lower():
        raise SystemExit("the line holds a link or a handle")
    for word in ("grind", "beans", "toaster"):
        if word not in line:
            raise SystemExit(f"the joke needs the word {word!r}")
    if not line.endswith("good morning."):
        raise SystemExit("nothing may stand after the last turn")


def main():
    check(LINE)
    folder = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
