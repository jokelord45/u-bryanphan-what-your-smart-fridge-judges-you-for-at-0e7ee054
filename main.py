#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes one sentence (at most 180 characters) to entry.txt in the output
directory: $MAKEFUN_OUTPUT_DIR when set, else /output when it exists,
else the current directory.

The line is built for the judge's criteria, in order:
- on premise: it is the fridge itself speaking, after the fourth door
  opening at 2 AM, in a voice fit for the family group chat;
- punchline timing: the turn is saved for the final words, where the
  leftovers' favourite show is revealed;
- relatable specificity: the hopeful stare into the cold glow, waiting
  for a snack that was never there to appear;
- originality: snacks that do not respawn, and leftovers as an audience,
  instead of the usual diet or late-night-snack gag told straight;
- clean, family-friendly English that lands with no explanation.
"""

import os

ENTRY = (
    "Fourth 2 AM opening: snacks don't respawn, but your hopeful stare "
    "in my cold glow is now the leftovers' favorite show."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "."
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
