#!/usr/bin/env python3
"""Half-Harnessed and Out Cold: one wordless picture, no captions.

A round reindeer has nodded off in the snow on Christmas Eve, cheek
squashed on a wrapped gift, Santa hat slipped sideways, snore bubbles
drifting from his red nose. His bell collar and belly strap are
buckled, but the last harness strap trails unbuckled through the snow
and the sleigh trace lies coiled and unattached, so the loaded,
lantern-lit sleigh can only wait behind him. An alarm clock and an
uneaten carrot sit ignored nearby. The program copies the shipped
1024x1024 PNG to the harness output path using only the standard
library, verifying the PNG signature on the way.
"""
import os
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
CHUNK = 65536


def find_picture():
    """Locate entry.png beside this file, else in the working directory."""
    beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    if os.path.isfile(beside):
        return beside
    local = os.path.join(os.getcwd(), "entry.png")
    if os.path.isfile(local):
        return local
    raise FileNotFoundError("entry.png not found beside main.py or in cwd")


def copy_picture(source, target):
    """Stream the picture to target, checking it really is a PNG."""
    written = 0
    with open(source, "rb") as src, open(target, "wb") as dst:
        head = src.read(len(PNG_MAGIC))
        if head != PNG_MAGIC:
            raise ValueError("entry.png does not start with a PNG signature")
        dst.write(head)
        written += len(head)
        while True:
            block = src.read(CHUNK)
            if not block:
                break
            dst.write(block)
            written += len(block)
    return written


def main():
    source = find_picture()
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.png")
    total = copy_picture(source, target)
    if total == 0 or total > 1048576:
        raise ValueError(f"unexpected picture size: {total} bytes")
    print(f"Half-Harnessed and Out Cold -> {target} ({total} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
