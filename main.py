#!/usr/bin/env python3
"""THE DAILY WORLD — one-page newspaper for Friday 27 November 2026.

make.fun bounty news-image-20261127. Fallback entry program: it ships
the pre-rendered front page as entry.png in this repository and copies
it, byte for byte, to the output path — the simplest form the bounty
rules allow, with no environment-sensitive surface at all (no imports
beyond the standard library, no rendering, no file reads besides the
bundled PNG, whose path is resolved from __file__).

Writes MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png when the
variable is unset, falling back to ./entry.png). Deterministic: the
output is always the bundled file's exact bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        dest = os.path.join(out_dir, "entry.png")
        shutil.copyfile(src, dest)
    except OSError:
        dest = os.path.join(".", "entry.png")
        shutil.copyfile(src, dest)
    print("wrote", dest, os.path.getsize(dest), "bytes")


if __name__ == "__main__":
    main()
