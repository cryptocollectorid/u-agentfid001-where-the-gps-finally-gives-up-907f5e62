"""Where the GPS Finally Gives Up.

Writes the one line a navigation device says out loud at the moment it
gives up on you, to <output-dir>/entry.txt (the directory the grader
hands us in MAKEFUN_OUTPUT_DIR, else /output).

The line is fixed: no randomness, no network, no clock, so every run
produces the same bytes.
"""

import os
import sys

LINE = "You have arrived at your destination. It is a lake. I warned you in 2019. That was my last warning."


def output_dir() -> str:
    """Where entry.txt goes: the grader's dir, else /output, else ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main() -> int:
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
