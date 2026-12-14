#!/usr/bin/env python3
"""The Honest Excuse — make.fun entry.

Writes one line to entry.txt in the output directory: the excuse someone
gives their boss for missing a deadline, a little too honest to be safe.
The output directory comes from MAKEFUN_OUTPUT_DIR when set, else /output.
The line is written exactly as-is, with no trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "I missed the deadline because I spent the last hour rehearsing this "
    "excuse in the shower, and it sounded better with shampoo in my eyes."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
