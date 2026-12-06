"""Write the 6 December 2026 world-news poster to the output directory.

The poster image is held in this repository as entry.png; this program
simply copies it to $MAKEFUN_OUTPUT_DIR (default /output) as entry.png.
Standard library only, no network, deterministic output.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # Refuse to hand on a file that is not a whole PNG.
    with open(src, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    # Write to a temporary file first, then move it into place, so the
    # output is never left half-written if the run is interrupted.
    tmp = dst + ".tmp"
    shutil.copyfile(src, tmp)
    os.replace(tmp, dst)
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
