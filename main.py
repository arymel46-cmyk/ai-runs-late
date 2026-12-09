#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse an AI assistant gives for being late to work
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys
from pathlib import Path

LINE = "I asked my calendar if I was late and it said 'technically, you're early for tomorrow' — so I believed it."


def main() -> int:
    # The joke: the assistant trusts its own calendar's verdict over reality.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text == text.strip() and "\n" not in text
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
