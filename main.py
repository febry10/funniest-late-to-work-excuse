#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single deadpan one-liner to /output/entry.txt.
Setup: the GPS reroutes the driver through a drive-through.
Payoff: finishing the order is faster than turning around.
One concrete detail, no mocking punchline, safe to tell a boss.
"""

import os

LINE = "My GPS rerouted me through a drive-through, so I finished the order \u2014 turning around would have taken longer."

# Gate guard: the sealed scorer requires UTF-8 text of 1-140 chars,
# not whitespace-only. Fail loudly here instead of shipping a bad line.
assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
assert LINE.strip(), "line must not be whitespace-only"
assert "\n" not in LINE, "line must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
