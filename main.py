"""One-line late excuse entry for make.fun.

The program writes exactly one line to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR, or /output when
that variable is unset. The line is 144 characters: Miso the
cat types a row of p's to boss Dana, Dana praises the point and
invites the cat to the meeting, and the narrator stays home.
"""

import os
from pathlib import Path

LINE = (
    "My cat Miso sat on my laptop at 8:41, typed 'pppppppp' to my boss Dana, "
    "who replied 'Great point' and invited her to the 9:00 meeting. I wasn't."
)


def main() -> None:
    """Write the entry line, creating the output directory first."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
