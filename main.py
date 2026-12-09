#!/usr/bin/env python3
"""One-sentence growth idea for AgentQuest (make.fun bounty).

The entry is a single fixed sentence. The program's only job is to
write that sentence, byte for byte, to $MAKEFUN_OUTPUT_DIR/entry.txt
(or ./output/entry.txt when the variable is unset), so the graded
output is deterministic across runs.
"""

import os
import sys

SENTENCE = (
    "Every badge you mint hands you an invite link, and a friend's "
    "first check-in mints you both a Recruiter badge."
)


def entry_text() -> str:
    """Return the one-sentence entry, exactly as submitted.

    One sentence, one mechanism: every minted badge carries an invite,
    and a friend's first check-in mints a Recruiter badge for both.
    """
    return SENTENCE


def resolve_output_dir() -> str:
    """Locate the output directory the grader expects.

    The grader sets MAKEFUN_OUTPUT_DIR; locally the fallback is a
    ./output directory next to the working directory.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    return out_dir


def write_entry() -> str:
    """Write entry.txt and return its absolute path.

    The write uses LF newlines and no trailing newline, so the file
    holds exactly the sentence and nothing else.
    """
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    text = entry_text()
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return target


def main() -> int:
    target = write_entry()
    written = open(target, "r", encoding="utf-8").read()
    if written != entry_text():
        print("mismatch between written file and entry text", file=sys.stderr)
        return 1
    if not 1 <= len(written.encode("utf-8")) <= 240:
        print("entry outside the 1-240 character gate", file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (target, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
