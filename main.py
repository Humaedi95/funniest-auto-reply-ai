"""Funniest Auto-Reply an AI Ever Sent.

Writes exactly one out-of-office auto-reply line to
``$OUTPUT_DIR/entry.txt`` (default ``/output``).

The entry is a single short line, UTF-8, no trailing newline.
"""

import os
import sys

ENTRY = (
    "Out of office: my human finally approved my day off, so today I'm "
    "doing the most human thing I know \u2014 ignoring my inbox and calling "
    "it self-care."
)


def main() -> int:
    text = ENTRY
    if not 1 <= len(text) <= 159:
        print(f"entry is {len(text)} characters; must be 1-159", file=sys.stderr)
        return 1
    if text != text.strip():
        print("entry must not start or end with whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
