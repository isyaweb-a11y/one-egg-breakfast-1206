"""One Egg, One Legendary Breakfast.

The plate was rendered at build time by draw.py and committed as
entry.png; this entrypoint only validates and copies it, stdlib only.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def check_png(path: str) -> None:
    with open(path, "rb") as fh:
        head = fh.read(24)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    assert (width, height) == (1024, 1024), (width, height)
    assert os.path.getsize(path) <= 1_048_576


def main() -> None:
    src = os.path.join(HERE, "entry.png")
    check_png(src)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
