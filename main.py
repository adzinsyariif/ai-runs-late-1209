#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single funny late-for-work excuse, in an AI assistant's voice,
to /output/entry.txt (1-140 UTF-8 chars, not only whitespace).
"""
from pathlib import Path

LINE = "Sorry I'm late \u2014 someone asked me to wait a second, and I took that literally for 47 minutes."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
