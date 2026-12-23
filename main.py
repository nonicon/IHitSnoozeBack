#!/usr/bin/env python3
"""Write the one-line elevator excuse to the output directory.

The entry is one first-person line spoken by a particular elevator with a
specific grudge: the passenger from floor 7 who treats its alarm button
like a snooze bar at 6:40 every morning. The punchline lands in the back
half of the line, as the competition brief asks.
"""

import os
import shutil

LINE = (
    "I stopped between 6 and 7 because the man from 7 mashes my alarm "
    "button like a snooze bar at 6:40 every morning, and today I hit "
    "snooze back."
)


def main() -> None:
    """Clear the output directory's contents and write entry.txt."""
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    # Clean only the contents, never the directory itself: in the grader
    # the output directory is a mount point and cannot be removed.
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
