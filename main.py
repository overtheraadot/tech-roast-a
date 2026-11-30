#!/usr/bin/env python3
"""One-Line Tech Roast entry: "Autocomplete Knew First".

Writes a single short line roasting AI autocomplete to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Standard library only. Deterministic: the same output every run.
No network access, no model calls.
"""

import os
import sys

LINE = "I typed 'I love you' and autocomplete sent 'I love you too' — to my boss."

MAX_CHARS = 160


def main() -> int:
    # Self-check the gate: UTF-8 text, 1 to 160 characters,
    # not only whitespace, single line.
    if not LINE or not LINE.strip():
        print("error: line is empty or only whitespace", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(
            f"error: line is {len(LINE)} characters, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    LINE.encode("utf-8")  # raises if not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

    print(f"Wrote entry.txt ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
