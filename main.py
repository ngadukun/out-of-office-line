#!/usr/bin/env python3
"""Out of Office, Out of Patience - one-line make.fun entry.

Writes exactly one line to entry.txt: the auto-reply of someone who
has left the office and left their patience behind too. Stdlib only;
emits nothing but the single line.
"""

import os
from pathlib import Path

LINE = (
    "I'm out of the office, out of patience, and out of the country by "
    "Friday \u2014 your email has been filed under \u2018someone else\u2019s "
    "problem now\u2019."
)


def main() -> int:
    # Refuse to emit anything but the one line: single sentence, no
    # newlines, no extra output of any kind.
    if "\n" in LINE or LINE.count(".") != 1:
        raise SystemExit("entry must be exactly one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = str(Path(__file__).resolve().parent)
    target = Path(out_dir) / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
