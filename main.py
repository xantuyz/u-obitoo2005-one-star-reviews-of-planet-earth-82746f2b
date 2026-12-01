#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

Writes a single one-star review of Planet Earth to entry.txt.
Python 3.13, standard library only. Fully deterministic: no network,
no randomness, no clock, no input. The review line is fixed in this
file and is checked against the bounty gate (1-159 characters, one
line, not only whitespace) before anything is written.

The output directory is chosen in this order:
  1. the first command-line argument, if given,
  2. the MAKEFUN_OUTPUT_DIR environment variable, if set,
  3. /output.

After writing, entry.txt is explicitly chmodded to 0o644 so the
grading server can read it (an earlier entry failed server grading
because the file was left at mode 0600).
"""

import os
import sys
from pathlib import Path

REVIEW = "One star. Earth is 71% water and I still have to pay for a bottle of it."

MAX_CHARS = 159


def resolve_output_dir() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def main() -> Path:
    line = REVIEW
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")

    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    main()
