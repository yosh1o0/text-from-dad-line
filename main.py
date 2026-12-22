"""A dad's one-line text reply to his kid, written to entry.txt."""

import os
from pathlib import Path

# Candidate lines considered:
# - "Ok."
# - "Your mother says hi. Also the wifi password is still the dog's birthday, don't tell your sister."
# - "I'm not yelling, I'm texting in caps so the thermostat hears me."
# - "Call when you can. No rush. Also your car inspection expired in March."
# Critique: 'Ok.' is familiar but empty; the wifi line is stale; the caps/thermostat gag does not read on the page. The inspection line has real dad surveillance energy, so the revision keeps the terse opener, swaps in unsolicited car advice plus a blunt relationship verdict, and signs off like a dad.
LINE = "Ok. Also, that oil light is not a suggestion, and neither was my advice about that guy. - Dad"


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
