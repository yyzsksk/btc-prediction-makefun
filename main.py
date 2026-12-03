#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow -- make.fun entry.

Writes one short Bitcoin price forecast to entry.txt in the output
directory. The forecast is for the close of December 6, 2026 -- the
day after entries close -- as the competition states it.

The call: $50,900. Dec 3 crashed 13% to $50,853 on the NSA
post-quantum warning and $1B+ in long liquidations, breaking the
$59-60.5k range, and the bounce to $53,792 faded fast; two more
heavy sessions should drift back to retest the low. The call is
wrong if $55,000 is reclaimed.

Fully deterministic: no network access, no randomness, no clock
reads -- the same bytes come out on every run. The output dir comes
from MAKEFUN_OUTPUT_DIR (the grader sandbox exposes it that way),
with /output as the fallback.
"""

import os

TARGET_DATE = "Dec 6, 2026"
PRICE = "$50,900"
FALSIFIER = "$55,000"

ENTRY = (
    f"Bitcoin close, {TARGET_DATE}: {PRICE}. "
    "Dec 3 crashed 13% to $50,853 on the NSA post-quantum warning "
    "and $1B+ in long liquidations, breaking the $59-60.5k range; "
    "the bounce to $53,792 faded. "
    "Expect two more sessions drifting back to retest the low; "
    f"wrong if {FALSIFIER} is reclaimed."
)

# The sealed gate takes 1-280 characters of UTF-8 text.
assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
