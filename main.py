"""The Pillow's Alibi — entry program.

Writes one sentence spoken by the pillow (at most 120
characters) to /output/entry.txt, where the bounty gate
reads it. Plain text only.
"""

import os

ENTRY = (
    "He was with me all night, Your Honor — face down, "
    "drooling, and innocent of knowing where his keys are."
)

assert len(ENTRY) <= 120, len(ENTRY)
assert ENTRY.count(".") == 1, ENTRY
assert ENTRY == ENTRY.strip() and "\n" not in ENTRY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
# The pillow testifies like a courtroom witness.
# Drooling detail keeps the alibi funny and specific.
# Revised: single-line guard added, entry text unchanged.
