#!/usr/bin/env python3
"""make.fun entry: Pitch the 1 kg High-Protein Pizza.

Writes one pitch text to /output/entry.txt (or ./output/entry.txt when
/output is not writable, e.g. during local development). The pitch is a
single deterministic string; running this program twice produces
byte-identical output.
"""

import os
import sys

PITCH = (
    "One kilo of pizza. 157 grams of protein. No compromise. "
    "Mix 230 g Greek yogurt with 200 g flour for a dough that bakes crisp, "
    "not cakey. Spread 140 g rich tomato sauce, scatter 200 g sliced chicken "
    "breast, 150 g torn mozzarella and 30 g parmesan, then crack one egg over "
    "the top. Slide it into a 220\u00b0C oven for 20 minutes and watch the "
    "cheese bubble and blister. Every slice stretches, every bite is real "
    "pizza \u2014 salty, saucy, cheesy \u2014 and the whole kilo leaves you "
    "full, not guilty. Bake it tonight; your gym bag will thank you."
)


def main() -> int:
    out_dir = "/output" if os.path.isdir("/output") or _can_create("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"Wrote {path}: {len(PITCH)} characters")
    return 0


def _can_create(path: str) -> bool:
    try:
        os.makedirs(path, exist_ok=True)
        return True
    except OSError:
        return False


if __name__ == "__main__":
    sys.exit(main())
