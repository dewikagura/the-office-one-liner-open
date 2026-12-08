#!/usr/bin/env python3
"""The Office One-Liner Open — one office joke, written to /output/entry.txt.

Deterministic, stdlib only, no network. The entry is a single fixed text:
one specific office ritual (badge access / tailgating in), one named detail
(Tuesday, March), and the twist landing in the last clause.
"""

import os

ENTRY = (
    "My badge stopped opening the door on Tuesday, so I've been tailgating "
    "in behind the delivery guy every morning. Security finally pulled me "
    "aside \u2014 to ask why I left in March without handing it back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
