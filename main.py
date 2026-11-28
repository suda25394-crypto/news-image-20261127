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
    if not SOURCE.is_file() or SOURCE.stat().st_size == 0:
        raise SystemExit(f"missing or empty source image: {SOURCE}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(output_dir, 0o755)
    destination = output_dir / "entry.png"
    shutil.copyfile(SOURCE, destination)
    if destination.stat().st_size != SOURCE.stat().st_size:
        raise SystemExit("copied image size mismatch")
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
