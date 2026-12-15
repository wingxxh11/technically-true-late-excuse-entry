"""Write the one-line technically true late excuse to entry.txt.

The excuse rests on a semantic promise/direction twist: the speaker
kept the promise to leave at 8:30 exactly, and so did the bus --
the statement is true while its implication (leaving on time means
travelling toward work) is false, because the bus went confidently
in the opposite direction with the speaker on it. The line snaps
shut on that final phrase rather than on a timestamp.
"""

import os

# The winning line from the R1 arbitration sheet: semantic
# promise/direction family, digit anchor at 8:30, final phrase
# "with me on it.".
ENTRY = (
    "I left at 8:30 exactly as promised; so did my bus, confidently, "
    "in the opposite direction, with me on it."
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
    assert text == text.strip(), "no leading or trailing white space"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARACTERS, "outside 1-180 gate"
    assert 90 <= len(text.encode("utf-8")) <= 160, "outside 90-160 band"
    assert len(text) == 105, "winning line is pinned at 105 characters"
    assert "?" not in text and "!" not in text, "no ? or ! framing"
    assert text.count(";") == 1, "one semicolon turn only"
    assert text.count(".") == 1, "one closing period only"
    assert "  " not in text, "no double spaces"
    assert text.endswith("with me on it."), "line must snap shut on it"
    for anchor in (
        "8:30",
        "exactly as promised",
        "confidently",
        "opposite direction",
    ):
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
