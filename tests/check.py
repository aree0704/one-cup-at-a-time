"""Run main.py twice into fresh folders and check what it wrote."""

import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent


def run_once(work):
    out = pathlib.Path(tempfile.mkdtemp(prefix="run-", dir=work))
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(out))
    subprocess.run(
        [sys.executable, "-P", "-s", str(ROOT / "main.py")],
        env=env, check=True, timeout=10,
    )
    return (out / "entry.txt").read_bytes()


def main():
    work = ROOT / ".work"
    work.mkdir(exist_ok=True)
    first, second = run_once(work), run_once(work)
    assert first == second, "two runs wrote different bytes"
    text = first.decode("utf-8")
    assert text.strip(), "the line is blank"
    assert len(text) <= 160, f"{len(text)} characters is too long"
    assert len(text.splitlines()) == 1, "more than one line"
    assert text == text.strip(), "space or line break at an end"
    print(f"ok: {len(text)} characters: {text}")


if __name__ == "__main__":
    main()
