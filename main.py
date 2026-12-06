#!/usr/bin/env python3
"""Ship the pre-rendered front page as the entry.

frontpage.py draws entry.png and stores it in this repository; this
entrypoint only copies that file into the output directory, using the
standard library alone. Both runs therefore write identical bytes,
with no network and no Pillow needed at run time.
"""
import os
import shutil
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    source = root / "entry.png"
    if not source.is_file():
        raise SystemExit("entry.png is missing; run frontpage.py first")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
