#!/usr/bin/env python3
"""Ship grandma's one-line text.

Reads the message kept beside this script, checks her warm
address and gentle mischief survive in a single line, then
copies it to the output folder for the family chat.
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TEXT = ROOT / "entry.txt"
DEST = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
LIMIT = 120
MUST_SAY = ("No emergency", "darling", "Grandma",
            "rewrites history")


def check(text):
    """Collect every way the text could miss the brief."""
    faults = []
    if not text.strip():
        faults.append("text is empty")
    if len(text) > LIMIT:
        faults.append(f"text runs {len(text)} chars, limit {LIMIT}")
    for phrase in MUST_SAY:
        if phrase not in text:
            faults.append(f"missing beat: {phrase}")
    faults.extend(second_look(text))
    return faults


def second_look(text):
    """Polish pass: reassure first, ask second, joke last."""
    faults = []
    if text.find("No emergency") > text.find("call Grandma"):
        faults.append("reassure before asking for the call")
    if "\n" in text.strip():
        faults.append("grandma sends one line at a time")
    if not text.rstrip().endswith("rewrites history."):
        faults.append("end on Grandpa rewriting history")
    if "beat Grandpa at cards" not in text:
        faults.append("keep the card-game victory")
    return faults


def run():
    text = TEXT.read_text(encoding="utf-8")
    faults = check(text)
    if faults:
        raise SystemExit("text refused: " + "; ".join(faults))
    DEST.mkdir(parents=True, exist_ok=True)
    target = DEST / "entry.txt"
    target.write_text(text, encoding="utf-8")
    if target.read_bytes() != TEXT.read_bytes():
        raise SystemExit("copy differs from the text on disk")
    print(f"grandma ready: {len(text)} chars at {target}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
