#!/usr/bin/env python3
"""Copy the pre-rendered entry.png to /output/entry.png.

Stdlib only: the grading environment has no PIL, so the picture is
rendered ahead of time by render.py and committed beside this file.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit(f"entry.png not found beside main.py: {src}")
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
