#!/usr/bin/env python3
"""Write the funniest thing a phone would say to /output/entry.txt.

Entry for the make.fun bounty "The Funniest Thing Your Phone Would Say"
($2, https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: the phone speaks in its own
voice, one clear idea (it has watched the owner lie about being "5
minutes away" for 40 minutes), the turn lands on the last words
(autocorrect — the phone's own job — refuses to fix the lie), and it
is short enough to repeat to a friend the same day.
"""

import os
from pathlib import Path

LINE = (
    "I've watched you type 'I'm 5 minutes away' for 40 minutes "
    "\u2014 your lies are the only thing I never autocorrect."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
