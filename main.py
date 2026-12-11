"""Write one line: the funniest excuse for being late.

Reads nothing, needs no network; just writes the entry text to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

# The excuse: dry, specific, and hard to argue with.
# First draft ended at the overtake; the follow-through is the punchline —
# polite to a fault, all the way to the cemetery.
ENTRY = "I got stuck behind a hearse and it felt rude to overtake, so I followed it to the cemetery."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
