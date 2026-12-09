#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one funny excuse for arriving late -- a single sentence under
140 characters -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I got stuck in a revolving door with a man "
    "who kept saying 'after you', and neither of us would leave first."
)


def main() -> None:
    # Gate: the bounty only accepts 1-140 UTF-8 characters, one sentence.
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, f"excuse is {len(text)} chars, must be 1-140"
    assert text.count(".") == 1 and text.endswith("."), "excuse must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
