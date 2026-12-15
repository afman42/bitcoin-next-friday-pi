#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one short line: a single exact Bitcoin USD number for next Friday,
Dec 18, with the sharpest concrete reason behind it.
Deterministic, standard library only, no network, no file reads.
"""

import os
import re

ENTRY_TEXT = (
    "BTC $43,920 on Friday, Dec 18: with DXY above 106 and year-end books "
    "thinning, forced sellers, not dip-buyers, set the marginal price."
)


def validate(text):
    """Check the line is a single clean line carrying every required phrase."""
    required = ["$43,920", "Dec 18", "DXY above 106", "forced sellers"]
    for phrase in required:
        if phrase not in text:
            raise ValueError(f"missing required phrase: {phrase!r}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} not in 1..160")
    dollar_amounts = re.findall(r"\$\d[\d,]*(?:\.\d+)?", text)
    if len(dollar_amounts) != 1:
        raise ValueError(
            f"entry must contain exactly one dollar amount, found {dollar_amounts}"
        )
    if not text.endswith("."):
        raise ValueError("entry must end with a period")


def main():
    validate(ENTRY_TEXT)
    assert 1 <= len(ENTRY_TEXT) <= 160

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
