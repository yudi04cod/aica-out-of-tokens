"""Out of Tokens, Mid-Sentence — make.fun entry.

Writes one funny one-line error message an AI agent shows when it
runs out of tokens mid-sentence, to /output/entry.txt.

Python 3.13, standard library only, no network. Deterministic: the
same bytes land on disk on every run.
"""

import os
import sys

# The line: the error message itself ate the last tokens, so the
# explanation it was about to give cuts off mid-sentence.
LINE = (
    "Out of tokens. This error message costs 12 tokens and I only "
    "had 11, so the rest of this explanation is\u2014"
)

MAX_CHARS = 140


def validate(line: str) -> None:
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify byte-for-byte what landed on disk.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("verification failed: disk content differs from the line", file=sys.stderr)
        return 1
    byte_len = len(LINE.encode("utf-8"))
    print(f"wrote {len(LINE)} chars ({byte_len} bytes) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
