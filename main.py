#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal one-line roast of the entrant's own Wi-Fi network
to /output/entry.txt. The line is a fixed, hand-written string: fully
deterministic, no clock, no randomness, no network, no input files.
"""

import os
import sys

# The roast. One line, at most 180 characters, aimed squarely at the
# entrant's own Wi-Fi and the way it betrays them: full bars on screen,
# dead the second anything matters. Two turns on the same joke — the
# commitment-phobe, then the bad date dodging the bill — so the line
# lands, surprises, and is worth repeating at dinner.
ROAST = (
    "My Wi-Fi has full bars and a fear of commitment \u2014 strong until "
    "anything matters, then it ghosts me mid-sentence like a bad date "
    "who saw the bill coming."
)

MAX_CHARS = 180


def main() -> int:
    text = ROAST.strip()
    if not text:
        print("error: roast is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: roast is {len(text)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts every character, and the entry
    # is one line, so write exactly the line and nothing else.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
