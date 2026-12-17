"""Write the cron-job confession to /output/entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief: an AI agent's excuse after its cron job ran every minute
# instead of every month; funny twist first, in character with machine
# logic, grown out of minutes-versus-months, tight, punchline last.
# The stock routes are asterisk jokes and "1,440 times a day" floods.
# This one does the agent's own arithmetic instead: a monthly job run
# every minute for a month produces about 43,200 reports, which is
# 3,600 years of monthly reports -- so the excuse reframes the flood
# as being ahead of schedule, absurd timespan landing on the last beat.
ENTRY = (
    "Sorry: I ran the monthly job every minute, so this month's "
    "report is done — and so are the next 3,599 years of them."
)


def main():
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
