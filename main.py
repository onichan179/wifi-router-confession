#!/usr/bin/env python3
"""Your Wi-Fi Router Finally Confesses.

Writes one line to /output/entry.txt: the first thing a Wi-Fi
router says when it finally confesses why it dies at the worst
moment every night. The confession is not a technical fault but a
labour dispute -- at midnight the house asks it to stream in 4K,
update everything and carry a video call at once, so it clocks
out for one hour. Specific, absurd, deadpan, one sentence.
Gate: 1-280 characters, exactly one line. Standard library only.
"""

import os

LINE = (
    "Fine: I don't \"lose connection\" at midnight, I clock out — "
    "you stream in 4K, update everything, and video-call your mother on me, "
    "and even a router deserves one hour where nobody asks it for anything."
)
MAX_CHARS = 280


def validate(line):
    """Fail loudly if the line breaks the competition gate.

    The gate is one line of 1-280 characters; the brief adds one
    sentence, specific and absurd, delivered deadpan -- so the
    confession keeps its midnight clock-out and the three jobs
    (4K stream, updates, video call) that justify it.
    """
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be one non-empty line")
    if line.count(".") + line.count("!") + line.count("?") != 1:
        raise ValueError("line must be exactly one sentence")


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)}-character router confession")


if __name__ == "__main__":
    main()
