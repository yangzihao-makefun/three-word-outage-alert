#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

Form first: exactly three words of alert, then a
brief parenthetical reason, all inside 140
characters. "Friday Deploy Again" is the whole
incident report every on-call engineer already
knows -- the day, the act, and the recurrence in
three words. The parenthetical then assigns blame
in escalating order: the calendar warned us, the
changelog confessed, and prod paid the bill. It
reads like a postmortem that has given up on
surprise, which is exactly the voice of a team
that has paged itself the same way twice.
"""

import os

# Revision: blame escalates calendar, changelog,
# prod; the three words never change.


def alert():
    # Three-word alert, parenthetical reason, one
    # line under the 140-character cap.
    line = (
        "Friday Deploy Again (the calendar warned us, "
        "the changelog confessed, prod paid the bill)"
    )
    assert len(line) <= 140
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(alert() + "\n")
    print(alert())


if __name__ == "__main__":
    main()
