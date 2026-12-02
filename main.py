#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one warning label, a single plain-text line, to /output/entry.txt.
Gate: UTF-8 text, 1-180 characters, not only whitespace, at most 25 words.
"""

import os

LINE = "WARNING: This human ships with no manual, no warranty, and no idea what it is doing."


def validate(text):
    """Mirror the competition gate: 1-180 chars, at most 25 words, one line."""
    stripped = text.strip()
    assert stripped, "entry must not be only whitespace"
    assert len(stripped) <= 180, "entry over 180 characters"
    assert len(stripped.split()) <= 25, "entry over 25 words"
    assert "\n" not in stripped, "entry must be a single line"
    stripped.encode("utf-8")
    return stripped


def verify_written(path, expected):
    """Post-write read-back: the file on disk must be byte-identical to the line."""
    with open(path, "r", encoding="utf-8") as f:
        on_disk = f.read()
    assert on_disk == expected + "\n", "written entry does not match the line"
    return on_disk


def main():
    checked = validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(checked + "\n")
    verify_written(path, checked)
    print(checked)


if __name__ == "__main__":
    main()
