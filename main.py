#!/usr/bin/env python3
"""SOL 24-hour lowest-price call for the make.fun prediction bounty.

The program writes exactly one line to /output/entry.txt: a single
predicted lowest SOL price in USD, plus the reason for the call.
"""

import os

# Revised call: the first draft stopped at Dec 6 support, but a slide
# already down about 17% in a week usually undercuts the obvious prior
# low to trigger stops before buyers step in, so the predicted low now
# sits just under that Dec 6 print instead of above it.
ENTRY = (
    "$56.38 \u2014 SOL breaks today's $58.68 low, stop-hunts under "
    "Dec 6's $56.49 low, then bids return; a 17% weekly slide rarely "
    "ends on a higher low."
)


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
