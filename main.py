#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist.

Writes the bundled 1024x1024 picture to entry.png in the output
directory. The guard dog, in a tiny security cap, proudly holds
the step stool steady while a raccoon empties the cookie jar.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).with_name("picture.jpg")
    size = source.stat().st_size
    assert 0 < size <= 1048576, size
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out / "entry.png")


if __name__ == "__main__":
    main()
