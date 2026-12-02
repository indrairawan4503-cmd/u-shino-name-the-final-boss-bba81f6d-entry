#!/usr/bin/env python3
"""Name the Final Boss — variant C (abstract menace / the unnameable).

Writes the final boss name to /output/entry.txt first, then mirrors the
same bytes to entry.txt at the repo root (guarded: a read-only repo must
never crash the run). Deterministic, no network, no secrets.
"""

import os

ENTRY = "The Unmaking"


def main() -> None:
    data = (ENTRY + "\n").encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)

    try:
        repo_root = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(repo_root, "entry.txt"), "wb") as f:
            f.write(data)
    except OSError:
        pass


if __name__ == "__main__":
    main()
