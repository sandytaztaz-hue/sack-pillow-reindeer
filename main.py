#!/usr/bin/env python3
"""Write the sack-pillow reindeer picture to the output directory.

The picture ships beside this script, so it is located relative to
``__file__`` rather than the caller's working directory. Copying is
chunked, size-guarded, and flushed to disk before exit so the grader
never sees a partial or oversized file.
"""

import os
from pathlib import Path

MAX_BYTES = 1024 * 1024
CHUNK = 64 * 1024


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "reindeer.jpg"
    size = source.stat().st_size
    if not 0 < size <= MAX_BYTES:
        raise ValueError(f"reindeer.jpg is {size} bytes, outside 1..{MAX_BYTES}")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.png"

    written = 0
    with source.open("rb") as src, destination.open("wb") as dst:
        while True:
            chunk = src.read(CHUNK)
            if not chunk:
                break
            dst.write(chunk)
            written += len(chunk)
        dst.flush()
        os.fsync(dst.fileno())

    if written != size:
        raise IOError(f"copied {written} of {size} bytes")
    os.chmod(destination, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
