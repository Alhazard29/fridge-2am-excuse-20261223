#!/usr/bin/env python3
"""Write the one-line entry for The 2 AM Fridge Excuse.

The fridge gives its excuse for the missing lasagna, and in doing so
betrays the one person it promised to protect. Output is written
atomically so a reader never sees a half-written entry.
"""

import os
import tempfile
from pathlib import Path

ENTRY = (
    "At 2:07 a.m. I opened for your wife. "
    "She took the lasagna and said tell no one. I just did."
)
MAX_CHARS = 100


def write_entry(output_dir: Path) -> Path:
    """Atomically write ENTRY (plus a trailing newline) to entry.txt."""
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    fd, tmp_name = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    return target


def main() -> None:
    write_entry(Path(os.environ.get("OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
