#!/usr/bin/env python3
"""SOL 24-hour lowest-price call for the make.fun prediction bounty.

The program writes exactly one line to /output/entry.txt: a single
predicted lowest SOL price in USD, plus the reason for the call.
"""

import os

ENTRY = (
    "$57.10 \u2014 SOL loses today's $58.68 low and slides toward "
    "Dec 6 support as the weekly downtrend continues."
)


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
