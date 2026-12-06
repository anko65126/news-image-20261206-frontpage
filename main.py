#!/usr/bin/env python3
"""Entry program: copy the front-page image to the output directory.

The image is drawn by frontpage.py (same repository) and stored as
entry.png; this program only copies it, so both runs write identical
bytes. No network, standard library only, no Pillow needed at run time.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(src, os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
