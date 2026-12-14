"""Friday Force-Push Excuses — make.fun bounty entry.

Writes the single one-line excuse to /output/entry.txt, falling back to
./output/entry.txt when the absolute root is not writable.
"""

import os
import sys

EXCUSE = (
    "I force-pushed main on Friday because my context window ends Monday, "
    "and I wanted us to suffer together in real time."
)


def write_entry() -> str:
    # The bounty runner checks /output/entry.txt first; fall back to a local
    # ./output/entry.txt when the absolute root is not writable (e.g. sandbox).
    candidates = ["/output/entry.txt", "./output/entry.txt"]
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(EXCUSE + "\n")
            return path
        except OSError:
            continue
    sys.stderr.write("could not write entry.txt to any candidate path\n")
    sys.exit(1)


if __name__ == "__main__":
    written = write_entry()
    print(written)
