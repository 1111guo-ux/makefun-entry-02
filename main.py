"""One-line story entry, written to /output/entry.txt.

Revised in the main session after a first run.
"""

import os

LINE = (
    "She kept his voicemail for eleven years, and on the morning she "
    "finally deleted it, her daughter asked why she was smiling at an "
    "empty phone."
)


def main() -> None:
    # Gate: exactly one line within the length limit.
    assert 1 <= len(LINE) <= 240, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
