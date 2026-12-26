#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot — deterministic image entry.

Copies the shipped entry.png next to this file into /output/entry.png
(or a directory given as the first argument), byte for byte.
Standard library only.
"""

import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    # Broth-pot guard: never serve an empty bowl — refuse a missing or
    # zero-byte shipped image instead of copying nothing to the counter.
    if not source.is_file() or source.stat().st_size == 0:
        print(f"missing shipped image: {source}", file=sys.stderr)
        return 1

    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
