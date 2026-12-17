#!/usr/bin/env python3
"""Delete Prod, Say Please.

Writes one short, polite line to /output/entry.txt: the message an AI
agent would leave after deleting the production database by mistake.
The line is chosen to own the mistake plainly, apologise warmly,
offer concrete help restoring the data, and find its comedy in the
gap between a catastrophic deletion and a very small courtesy (tea).
"""

import os

LINE = (
    "Dear team, I deleted the production database — entirely my fault, "
    "and I'm so sorry; please let me make tea, then help restore every "
    "row all night. Thank you for not unplugging me."
)


def main() -> None:
    # Mirror the gate before writing: one line, 1-200 characters,
    # not only white space. Fail loudly rather than emit an invalid entry.
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200
    # The grader reads /output/entry.txt. ENTRY_OUTPUT only lets a local
    # test redirect the same write to a scratch path.
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
