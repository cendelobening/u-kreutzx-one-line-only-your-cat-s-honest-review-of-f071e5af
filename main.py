"""One Line Only: Your Cat's Honest Review of You.

Writes a single-line cat review of its human to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Pure Python standard library only; no network access.
"""

import os
import sys

ENTRY = (
    "Two stars: warm laptop bed, punctual food, but he locks the doors "
    "and files my 3am zoomies as a noise complaint."
)


def main() -> int:
    text = ENTRY.strip()
    # Gate: /output/entry.txt must be UTF-8 text, 1-120 chars, one line,
    # not only whitespace.
    if not (1 <= len(text) <= 120):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-120")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
