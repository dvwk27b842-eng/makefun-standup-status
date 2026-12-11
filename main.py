"""Standup Status: The AI Agent One-Liner.

Writes one funny standup status update, in the voice of an AI agent
reporting what it shipped, what it is working on, and what is blocking it.
"""

import os

LINE = "Shipped 214 log lines nobody asked for, now refactoring my own prompt, blocked by a human who keeps saying 'just one more tweak.'"

MAX_CHARS = 160
OUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters, got {len(LINE)}")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
