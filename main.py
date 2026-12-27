#!/usr/bin/env python3
"""Behind the Baking Soda: the fridge's one-line complaint about its owner.

The joke is built in three beats: the hoarded evidence, the midnight denial,
and the deadpan callback that closes the case. It writes exactly one
deterministic line (well under the 280-character gate) to entry.txt in the
output directory, using only the standard library.
"""

import os
import shutil

LINE = (
    "You hoard 47 sauce packets, half a lemon, and loose batteries in me, "
    "then stand in my light at midnight whispering 'there's nothing to eat,' "
    "like I'm hiding a roast chicken behind the baking soda. "
    "I checked: it's just more sauce packets."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents; the output directory itself may be a mount point.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
