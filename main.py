#!/usr/bin/env python3
"""Copy the committed newspaper front page to /output/entry.png.

Stdlib only. Running this script twice produces byte-identical output.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "output" / "entry.png"
DST_DIR = Path("/output")
DST = DST_DIR / "entry.png"


def main() -> None:
    if not SRC.is_file():
        raise FileNotFoundError(f"Committed image not found: {SRC}")
    DST_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"Wrote {DST} ({DST.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
