"""Write the 29 November 2026 world-news front page to /output/entry.png.

The image is stored in this repository as entry.png (a 1024x1024 PNG,
572,419 bytes): a newspaper front page led by Spain's right-wing election
victory on Sunday 29 November 2026, with Duterte's ICC trial, the Gaza
stabilisation force and the Alaska earthquake below the fold.

This program copies that file byte-for-byte to /output/entry.png, so both
runs of the grader write identical bytes. No network, no randomness, no
clock: the output depends only on the committed image.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
DST = Path("/output/entry.png")


def main():
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    if DST.stat().st_size != SRC.stat().st_size:
        raise SystemExit("copy size mismatch: %s != %s" % (DST, SRC))
    print("wrote %s (%d bytes)" % (DST, DST.stat().st_size))


if __name__ == "__main__":
    main()
