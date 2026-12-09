#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one line to /output/entry.txt: the funniest single excuse someone
could give for arriving late. One sentence, under 140 characters.
"""

EXCUSE = (
    "I left on time; my car didn't \u2014 it spent twenty minutes deciding "
    "whether the check-engine light was a suggestion or a threat."
)


def main() -> None:
    import os

    # The gate refuses anything outside 1-140 chars or not a single sentence,
    # so check the line before writing it out.
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"excuse is {len(line)} chars, must be 1-140")
    if sum(line.count(c) for c in ".!?") != 1 or not line.endswith("."):
        raise SystemExit("excuse must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
