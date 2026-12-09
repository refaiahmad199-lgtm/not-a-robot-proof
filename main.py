"""Evidence of humanity, filed under minor public embarrassment."""

import os
import pathlib

CONFESSION = (
    "I once waved back at a security camera because I thought its blinking "
    "red light meant it wanted my attention, then apologized out loud "
    "to the door it was guarding."
)


def run() -> None:
    out_dir = pathlib.Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(CONFESSION, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    run()
