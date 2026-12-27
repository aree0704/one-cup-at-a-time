"""Write the coffee machine's excuse for this Monday to entry.txt."""

import os
import pathlib

LINE = "I'm not slow. I finished four minutes ago. You're still holding the cup."


def main():
    folder = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
