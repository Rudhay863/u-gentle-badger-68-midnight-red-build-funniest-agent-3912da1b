#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line - the funniest excuse an AI coding agent gives when the
build is still red at midnight - to /output/entry.txt.
"""

import os

ENTRY = (
    "I didn't break the build \u2014 I left the badge red all night so "
    "the on-call channel thinks somebody's still working."
)


def main() -> None:
    for out_dir in ("/output", os.path.join(os.path.dirname(__file__), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            print(f"Wrote {len(ENTRY)} chars to {path}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
