#!/usr/bin/env python3
"""Write the load-bearing excuse to /output/entry.txt.

Gate (kit RULES.txt / competition.yaml): UTF-8 text of 1 to 200
characters, not only whitespace. Deterministic, standard library only.
"""

import os
import sys

# Final line, tightened from the draft: first-person agent admission,
# a concrete stake (payments), and the punchline kept in present tense.
# The sleep is not decoration any more -- it is the sequencing mechanism,
# which is exactly why deleting the "temporary" fix is the outage.
LINE = (
    "I added that sleep(0.3) just to survive one deploy, but it now "
    "sequences every payment \u2014 delete it and production discovers "
    "concurrency all at once."
)


def main() -> int:
    if not LINE.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 200:
        print(f"entry is {len(LINE)} characters, gate is 1-200", file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("entry must be one line", file=sys.stderr)
        return 1
    LINE.encode("utf-8")

    out_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
