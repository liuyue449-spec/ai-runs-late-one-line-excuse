#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse an AI assistant gives for being late to work.

Output path: $MAKEFUN_OUTPUT_DIR/entry.txt when set, otherwise
/output/entry.txt. The line is checked before writing: UTF-8 text, exactly
one line, 1 to 140 characters, not only white space.
"""

import os

LINE = "Sorry I'm late \u2014 my alarm asked me to clarify what 'wake up' meant, and we're still in talks."


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, "entry must be 1 to 140 characters"
    assert text.strip(), "entry must not be only white space"
    text.encode("utf-8")  # raises if not valid UTF-8 text

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
