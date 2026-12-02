"""Late Line, Big Laugh — one funny excuse for being late to work.

Writes a single short line to /output/entry.txt.
Standard library only (os). Deterministic: same line every run.
"""

import os

LINE = "I left on time, but my GPS sent me through a parade and I got elected grand marshal."

# Gate checks (mirror the sealed scorer): 1-140 chars, non-blank, <= 20 words.
assert LINE.strip(), "line must not be blank"
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
assert len(LINE.split()) <= 20, f"line is {len(LINE.split())} words, must be <= 20"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
