#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry (v2).

One joke, spoken by a GPS unit to a driver who is completely lost.

The craft: open with the most iconic thing a GPS ever says
("You have arrived at your destination"), then let the machine
admit, in the same calm cheerful register, that it has no idea
where "here" is either — and celebrate the arrival anyway.
The laugh comes from the situation itself: the confident machine
and the lost driver arriving together at nowhere, and the GPS
treating that as a shared success. "Either" does the work:
the driver doesn't know where they are, and neither does the
machine that was supposed to know. "We made it" keeps the
chirpy voice intact instead of breaking character to apologise.
"""

import os

LINE = (
    "You have arrived at your destination. "
    "I have no idea where that is either, but congratulations \u2014 we made it."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
