"""Write the one-line entry for One Line, One Whole Story to /output/entry.txt."""

import os

# Deterministic one-line program: no network, no randomness.
from pathlib import Path

SENTENCE = 'She kept his voicemail for eleven years, and on the morning she finally deleted it, her daughter asked why she was smiling at an empty phone.'


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
