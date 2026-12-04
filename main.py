"""One Line Only: The Late-for-Work Excuse Contest.

Writes the single funniest late-for-work excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: UTF-8 text of 1 to 120 characters, not only whitespace.
Deterministic, standard library only.
"""

import os
import sys

EXCUSE = (
    "My dog hid my left shoe and held it hostage until I traded "
    "him breakfast \u2014 that's why I'm late."
)
# The joke: the dog is not an accident, he is a negotiator — the shoe
# is a hostage and breakfast is the ransom. Said straight-faced at the
# office door, it names the lateness and lands on the ransom, not a pun.


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = EXCUSE
    if not (1 <= len(text) <= 120):
        print(f"entry is {len(text)} characters, gate is 1-120", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, "rb") as f:
        data = f.read()
    if data.decode("utf-8") != text:
        print("entry.txt does not match the excuse byte for byte", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
