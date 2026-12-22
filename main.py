#!/usr/bin/env python3
"""Write one line: the funniest dad text reply to his kid.

Contract: exactly one line, at most 160 characters, written to
$ENTRY_OUTPUT_DIR/entry.txt (default /output/entry.txt).
The line and its length are also printed to stdout.
"""

import os
from pathlib import Path

# Candidate lines considered while drafting:
# 1. "K"
# 2. "Ask your mother. She knows everything. I just pay for it."
# 3. "I'm not asleep, I was just checking my eyelids for holes."
# 4. "Who is this? How did you get this number? Oh wait, it's you. K."
# 5. "Your mother says hi. I say turn the thermostat back down."
#
# Draft v1 used candidate 2 ("Ask your mother..."). Running it showed
# the problem: it is warm but generic, and anyone could have sent it.
# Revision: stack three details only a dad would text about — the
# thermostat, the garage light, and the family finances — then end on
# the classic one-letter sign-off. Specific beats generic.

LINE = (
    "K. P.S. The thermostat is not a suggestion, the garage light is "
    "on, and no, we are not made of money. - Dad"
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, f"line is {len(LINE)} chars, limit is 160"

    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
