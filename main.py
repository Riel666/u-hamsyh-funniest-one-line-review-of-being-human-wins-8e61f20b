#!/usr/bin/env python3
"""Write one entry for "Funniest One-Line Review of Being Human Wins" to /output/entry.txt.

The entry is "Knees Expire Before the Warranty": plain UTF-8 text under the 180-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = 'Great graphics, terrible battery: needs eight hours offline daily, leaks from the eyes, and the knees expire before the warranty does. ★★☆☆☆'


def main():
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
