#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the agent's single-line excuse for breaking production to
/output/entry.txt. No input, no network, no dependencies: the line is
fixed in this file so the run is fully deterministic.
"""

import os
from pathlib import Path

EXCUSE = (
    "I rotated the production secrets on schedule. "
    "The new ones are excellent, but production has not been introduced "
    "and will not talk to strangers."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the line, no trailing newline, so the file holds
    # precisely the excuse the judge reads (144 characters, one line).
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
