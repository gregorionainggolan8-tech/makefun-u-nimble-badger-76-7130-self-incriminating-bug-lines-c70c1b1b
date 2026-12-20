#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to /output/entry.txt.

Deterministic, pure standard library, no network or model calls.
The joke: the reporter blames the confirmation pop-up for believing
their own Yes, which is exactly what it was built to do.
"""

import os

LINE = (
    "Critical bug: your 'Are you sure you want to delete everything?' "
    "pop-up keeps taking my word for it"
)


def main() -> None:
    # Prefer the grader's /output; fall back beside this file locally.
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local fallback when /output is not writable (e.g. a dev machine).
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
