#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single-line excuse for being late to work to /output/entry.txt.

The line is written to be read aloud, straight-faced, to a manager
holding the office door open: it names the lateness up front, stays a
tight single sentence, carries one concrete detail that sells it, and
lands its twist at the very end. The angle is deliberately fresh --
no traffic jam, no alarm clock, no flat tyre.
"""

import os
import sys

# The excuse: one sentence, twist at the tail.
EXCUSE = (
    "Sorry I'm late \u2014 my front door locked me out, changed its "
    "passcode, and emailed the new one to my spam folder."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def main() -> int:
    text = EXCUSE.strip()
    if not text:
        print("error: excuse is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: excuse is {len(text)} characters, over the "
            f"{MAX_CHARS}-character cap",
            file=sys.stderr,
        )
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Newline-terminated, UTF-8, no trailing blank lines.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")

    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
