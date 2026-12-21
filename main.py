# SPDX-License-Identifier: MIT
"""Write one dad-text reply to /output/entry.txt."""

from pathlib import Path

TEXT = (
    "No, you can't borrow my truck. Last time it came back covered "
    "in glitter, a quarter-tank lighter, and your story started "
    "with 'technically.' - Dad"
)


def main() -> None:
    # Gate: UTF-8 text, 1-160 characters, not only whitespace.
    assert TEXT.strip()
    assert 1 <= len(TEXT) <= 160
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
