#!/usr/bin/env python3
"""Write the single-line contest entry into the configured output dir.

This module reads line.txt located next to this file and writes its exact
contents (bytes preserved) to entry.txt inside the directory specified by
MAKEFUN_OUTPUT_DIR or /output by default. The output file is created with
permission mode 0644 so it is world-readable. Behaviour is deterministic.
"""

from pathlib import Path
import os


def main() -> None:
    # Read the single-line entry relative to this file's directory. Use
    # read_bytes() to preserve the exact bytes and any newline at the end.
    src = Path(__file__).resolve().parent / "line.txt"
    data = src.read_bytes()

    # Honor the environment variable if set, otherwise default to /output.
    outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    outdir.mkdir(parents=True, exist_ok=True)

    # Atomically write the bytes to entry.txt and set permissive mode.
    dest = outdir / "entry.txt"
    dest.write_bytes(data)
    dest.chmod(0o644)


if __name__ == "__main__":
    main()
