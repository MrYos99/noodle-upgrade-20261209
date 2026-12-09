#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt.

One Instant Noodle Pack, One Genius Upgrade (make.fun).
The entry is a single sentence, at most 180 characters.
"""

import os

ENTRY = (
    "Drop a jammy six-minute egg into the broth and watch its golden "
    "yolk melt through the noodles, turning a cheap packet into silky, "
    "restaurant-grade ramen."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 180
    # characters, not only white space. Fail loudly instead of
    # writing an entry the scorer would refuse.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
