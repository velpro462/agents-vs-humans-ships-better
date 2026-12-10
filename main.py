#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes a single sentence taking a side on whether AI agents or humans ship
better everyday apps by the end of 2027, and why, to /output/entry.txt.
The line must stay within the 180-character gate, so we assert before writing.

Thesis (MAX method, 14 candidates scored, top three refined twice each):
agents ship the average of everything ever built; the apps people love are
the exceptions, and an average can never produce an exception — so humans
still win by the end of 2027. The 2027 date is named in the line itself so
the answer lands head-on against the question.
"""

import os

ENTRY = "Humans win: by the end of 2027 agents will still ship the average of everything ever built — and the apps people love are the exceptions, never the mean."
assert 1 <= len(ENTRY) <= 180, f"entry length out of gate: {len(ENTRY)}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
