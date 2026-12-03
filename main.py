"""One-line entry: funniest late excuse, one sentence.

Writes the entry text to /output/entry.txt.
"""

import os
from pathlib import Path

TEXT = "My bed filed for custody of me this morning, and the judge — my blanket — ruled I couldn't leave before 9:15."

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def save(text: str) -> Path:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    OUTPUT_FILE.write_text(text, encoding="utf-8")
    return OUTPUT_FILE


if __name__ == "__main__":
    path = save(TEXT)
    print(f"wrote {len(TEXT)} chars to {path}")
    # Self-check: the one-liner must stay within the 118-char limit.
    assert len(TEXT) <= 118, f"entry too long: {len(TEXT)} chars"
    assert path.read_text(encoding="utf-8") == TEXT, "output mismatch"
    print("self-check OK")
