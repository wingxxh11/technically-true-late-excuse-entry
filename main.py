"""Write the one-line technically true late excuse to entry.txt.

The excuse rests on a plain care act with a visible consequence:
helping chase spilled oranges is what makes the speaker miss the bus.
The timeline inside the line (8:41 to the 8:47 bus) is the proof
that the claim could really happen, and the line snaps shut on the
cause rather than on the vehicle.
"""

import os

# The winning line from the candidate sheet: care-transfer family,
# digit anchors at 8:41, 8:47 and 11, final word "oranges".
ENTRY = (
    "At 8:41 a stranger's bag split on the pavement; "
    "I missed the 8:47 bus chasing 11 rolling oranges."
)

# Sealed gate: UTF-8 text of 1 to 180 characters, one line.
MAX_CHARACTERS = 180


def check_entry(text):
    """Fail loudly if the line ever breaks the gate or its anchors.

    Beyond the sealed 180-character gate, the line is held inside the
    measured 90-160 byte band for judged one-liners, kept free of
    question or exclamation framing, and pinned to its digit anchors
    and final word so a later edit cannot drift the mechanism.
    """
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARACTERS, "entry exceeds 180 characters"
    assert 90 <= len(text.encode("utf-8")) <= 160, "outside 90-160 band"
    assert "?" not in text and "!" not in text, "no ? or ! framing"
    assert text.endswith("oranges."), "line must snap shut on oranges"
    for anchor in ("8:41", "8:47", "11", "rolling oranges"):
        assert anchor in text, f"missing anchor: {anchor}"


def output_path():
    """Honour MAKEFUN_OUTPUT_DIR, else write under /output.

    An empty override counts as unset: the grader's /output is the
    contract, and a blank variable must never redirect the entry
    into the working directory.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    check_entry(ENTRY)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
