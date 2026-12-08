#!/usr/bin/env python3
"""Entry for make.fun: One Sentence to Grow AgentQuest.

Writes the single growth-idea sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; deterministic output.
"""

import os
import sys

SENTENCE = (
    "Miss a check-in and your streak survives only if you mint that day's "
    "badge before midnight, turning every missed day into a mint."
)

MAX_CHARS = 200


def build_entry() -> str:
    """Return the entry as exactly one line plus a single trailing newline."""
    if "\n" in SENTENCE:
        raise ValueError("entry must be a single line")
    if len(SENTENCE) > MAX_CHARS:
        raise ValueError(f"entry is {len(SENTENCE)} chars, over the {MAX_CHARS} cap")
    return SENTENCE + "\n"


def report_written(target: str) -> None:
    """Print the written sentence and its length for the build log."""
    print(f"wrote {target}: {len(SENTENCE)} chars")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(build_entry())
    # Verify what landed on disk is exactly the entry, byte for byte.
    with open(target, "rb") as fh:
        on_disk = fh.read()
    if on_disk != build_entry().encode("utf-8"):
        print("entry.txt on disk does not match the entry", file=sys.stderr)
        return 1
    report_written(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
