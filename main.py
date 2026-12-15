#!/usr/bin/env python3
"""One line about the real pain of deploying on a Friday.

The joke: a Friday deploy is not brave, it is an invitation.
Production will ruin the weekend either way; the deployer just
wants the courtesy of a warning first. The program checks the
140-character gate, then writes the line to /output/entry.txt.
"""

import os

LIMIT = 140  # the competition gate, in characters
LINE = (
    "I deploy on Fridays on purpose now: if production is "
    "going to ruin my weekend, it can at least RSVP first."
)


def main():
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, gate is {LIMIT}"
    assert LINE.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
