#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying — entry.

Writes the laptop's last words to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): a single line of 1-120 characters.

The voice is resigned and sarcastic rather than panicked: the
laptop spends its final percent not on a plea but on an audit —
the charger was in the bag the whole time, the warning was
dismissed all afternoon, and the unsaved document is going down
with the ship. The last word is the battery itself, which is
what a dying laptop would be thinking about.
"""

import os

LINE = (
    "Tell my charger it was in your bag the whole time — "
    "and your unsaved document is coming with me. 1%."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if "  " in LINE:
        raise SystemExit("entry line has a double space: tighten the wording")
    if LINE != LINE.strip():
        raise SystemExit("entry line has leading or trailing whitespace")
    if not 1 <= len(LINE) <= 120:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1..120")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read the output back and prove it would pass the gate: strict
    # UTF-8, exactly one trailing newline, one line of 1-120 chars.
    with open(path, "rb") as f:
        written_bytes = f.read()
    if not written_bytes.endswith(b"\n") or written_bytes.endswith(b"\n\n"):
        raise SystemExit("entry.txt must end with exactly one newline")
    written = written_bytes.decode("utf-8")  # strict: raises on bad bytes
    if written != LINE + "\n":
        raise SystemExit("entry.txt does not match the line")
    if not 1 <= len(written.rstrip("\n")) <= 120 or not written.strip():
        raise SystemExit("entry.txt fails the gate: one line of 1..120 chars")


if __name__ == "__main__":
    main()
