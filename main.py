#!/usr/bin/env python3
"""Write one funny sentence excusing a game studio's latest delay.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate (RULES.txt): UTF-8 text, 1 to 200 characters, not only white space.
Standard library only; no network, no file reads.
"""

import os

LINE = (
    # The excuse turns the stock "more polish / more bugs" reason inside out:
    # the boss itself refuses to ship, and the studio sides with the boss.
    "We've delayed the game again because the final boss kept crashing "
    "every playtest, so after three months of debugging we've concluded "
    "the boss was right to refuse."
)


def main() -> None:
    line = LINE
    # Enforce the gate before writing anything.
    assert isinstance(line, str) and line.strip(), "line must not be blank"
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, must be 1-200"
    assert line.count(".") == 1 and line.endswith("."), "must be one sentence"
    assert "\n" not in line, "must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
