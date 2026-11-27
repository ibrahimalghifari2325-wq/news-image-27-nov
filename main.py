#!/usr/bin/env python3
"""Copy the entry image to the output directory.

The program runs with no network: the image is shipped in this
repository and this program only copies it to /output/entry.png.
The copy is byte-exact, so repeated runs write identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_NAME = "entry.png"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # shutil.copyfile copies bytes only: no timestamps or metadata leak
    # into the output, so every run writes exactly the same file.
    shutil.copyfile(SRC, os.path.join(out_dir, OUT_NAME))


if __name__ == "__main__":
    main()
