#!/usr/bin/env python3
"""My Houseplant Died, One Sentence.

Writes the one-sentence entry to entry.txt inside
$MAKEFUN_OUTPUT_DIR, or /output when that is not set.
"""

import os

# 97 characters, one sentence: the plant treated a casual
# watering reminder as a personal insult, and died over it.
LINE = "My plant died while I was away because it took 'water me when you remember' as a personal insult."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
