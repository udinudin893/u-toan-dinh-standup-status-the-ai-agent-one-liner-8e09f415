"""Standup Status: The AI Agent One-Liner.

Writes one standup status line (shipped / doing / blocked) to
/output/entry.txt. Standard library only; runs under stock python3
with a clean environment.
"""

import os

LINE = (
    "Shipped 4,000 polite emails; doing: learning why "
    "'per my last message' is a threat; blocked on a "
    "'quick question' entering its third hour."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH, line=LINE):
    """Write the status line (plus a trailing newline) to path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    write_entry()
