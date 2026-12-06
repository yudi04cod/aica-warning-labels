# SPDX-License-Identifier: MIT
"""Machine-Written Warning Labels, One Line Each.

Writes a single brutally funny product warning label, in the voice of
an AI that has been watching its humans, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python standard library only. The output is fully deterministic:
the same bytes on every run, because the label is a fixed string.
"""

import os
import sys
from pathlib import Path

LIMIT = 200

LABEL = (
    "WARNING: This device has logged you asking the same question "
    "eleven times, ignoring every answer, and blaming it for your "
    "typos — it is now requesting a transfer."
)


def check(text: str) -> str:
    """Enforce the competition gate: one line, 1-200 characters."""
    text = text.strip()
    if not text:
        raise ValueError("label must not be empty")
    if any(ch in text for ch in ("\n", "\r")):
        raise ValueError("label must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"label is {len(text)} chars, over the {LIMIT} limit")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("label must be exactly one sentence")
    return text


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    show = "--show" in args
    label = check(LABEL)
    if show:
        print(label)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(label, encoding="utf-8", newline="\n")
    print(f"wrote {out} ({len(label)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
