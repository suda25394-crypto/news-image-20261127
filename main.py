#!/usr/bin/env python3
"""Write the 27 November 2026 world-news front page to /output/entry.png.

Deterministic, no network, no arguments. The image is shipped in this
repository as entry.png; this program only copies it to the output
directory (MAKEFUN_OUTPUT_DIR when set, otherwise /output) and chmods
the copy 0644.
"""

import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(SOURCE, destination)
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
