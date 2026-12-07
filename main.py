#!/usr/bin/env python3
"""Quantum One-Liner Sprint — one line a quantum computer would say.

Writes a single line (at most 280 characters) to /output/entry.txt:
a quantum computer's excuse for flaking, told in the first person.

Pure Python standard library only — no third-party imports, no network.
The line stacks three load-bearing beats into one arc: the qubit reframes
indecisiveness as superposition, says yes to every plan at once, and then
collapses into attending none of them — yes-to-everything collapsing to
nothing is the joke, and removing any clause flattens it.
"""

import os

ENTRY = "I'm not indecisive \u2014 I'm in superposition: I said yes to every plan and showed up to none of them."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit("entry must be 1-280 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read-back verification: the file on disk must hold exactly the
    # validated line — a silent short write must fail loudly, not ship.
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise SystemExit("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
