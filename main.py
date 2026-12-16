"""Emit the technically true late excuse as a single line.

Mechanism: a revolving door admits the speaker at 8:53, jams on a
suitcase, and eleven minutes later releases them on the starting
side. Every clause could literally happen, the two timestamps price
the delay, and the closing phrase turns arrival effort into zero
net progress.
"""

import os

EXCUSE = (
    "The revolving door took me in at 8:53, jammed on a suitcase, "
    "and released me at 9:04 on the same side I started."
)

CHARACTER_CAP = 180
BAND_LOW = 90
BAND_HIGH = 160


def validate(text):
    """Guard the sealed gate plus the measured one-liner band."""
    if not text or text != text.strip():
        raise ValueError("excuse must be non-empty without padding")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must occupy exactly one line")
    if len(text) > CHARACTER_CAP:
        raise ValueError("excuse exceeds the character cap")
    byte_count = len(text.encode("utf-8"))
    if not BAND_LOW <= byte_count <= BAND_HIGH:
        raise ValueError("excuse sits outside the measured byte band")
    if len(text) != 112:
        raise ValueError("excuse length drifted from the duel winner")
    if "?" in text or "!" in text:
        raise ValueError("question or exclamation framing is banned")
    if text.count(",") != 2 or text.count(".") != 1:
        raise ValueError("punctuation beats drifted from the winner")
    if "  " in text:
        raise ValueError("double spaces are not allowed")
    required = (
        "revolving door",
        "8:53",
        "jammed on a suitcase",
        "9:04",
        "same side I started.",
    )
    for fragment in required:
        if fragment not in text:
            raise ValueError("missing mechanism fragment: " + fragment)
    if not text.endswith("same side I started."):
        raise ValueError("excuse must snap shut on the return phrase")


def destination():
    """Resolve the output file, honouring the grader override."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def delay_minutes(text):
    """Return the priced delay between the two clock anchors."""
    start = 8 * 60 + 53
    finish = 9 * 60 + 4
    if "8:53" not in text or "9:04" not in text:
        raise ValueError("clock anchors missing for delay pricing")
    return finish - start


def run():
    validate(EXCUSE)
    if delay_minutes(EXCUSE) != 11:
        raise ValueError("delay arithmetic no longer prices eleven minutes")
    target = destination()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(EXCUSE + "\n")


if __name__ == "__main__":
    run()
