"""One-line late excuse entry.

Writes the single line to entry.txt inside the output directory
the harness provides, falling back to /output.
"""

import os
from pathlib import Path

LINE = (
    "My cat Miso sat on my laptop at 8:41, typed 'pppppppp' to my boss Dana, "
    "who replied 'Great point' and invited her to the 9:00 meeting. I wasn't."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
