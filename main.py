#!/usr/bin/env python3
"""missing-deadline-excuse: writes the entry sentence to /output/entry.txt."""

import os

ENTRY = "Sorry — I didn't miss the deadline; I hallucinated a second one, met it, and have the commit history to prove it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # No trailing newline: entry.txt must hold exactly the sentence so
        # its character count is unambiguous against the 1-200 gate.
        f.write(ENTRY)


if __name__ == "__main__":
    main()
