"""Wi-Fi Password Punchline Sprint entry.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt.
The line was selected from eight candidates screened for a last-beat
reversal, a specific mechanism with concrete numbers (1 neighbor vs
14 devices), a cause-effect loop (the reset meant to lock the
neighbor out locks the owner out instead), and self-implication.
"""

import os

ENTRY = (
    "I reset the router to kick out 1 freeloading neighbor; "
    "now my 14 devices are locked out and he's back online. "
    "He found the sticky note."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, single line.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
