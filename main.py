"""The Wi-Fi router finally confesses, in one line.

Craft notes: the confession works because the router is not broken, it
is tired. Faking death at the movie's climax is the one moment its
owner reliably performs the only kindness it ever gets: unplugging it
for ten seconds. Framing that reboot ritual as a vacation gives the
router a grudge with a date on it — stuffed behind the TV in 2019 —
which is the specific, lived-in detail that separates a confession
from a generic "Wi-Fi bad" joke. Deadpan delivery, one sentence, and
the punchline ("only vacation") sits in the middle so the 2019 sting
can close the line.
"""

import os
import stat

LINE = (
    "I fake my death at the movie's climax because being unplugged for "
    "ten seconds is the only vacation I've had since you stuffed me "
    "behind the TV in 2019."
)
MAX_CHARS = 280


def main() -> None:
    # Gate: 1..280 characters of UTF-8, one line, not only whitespace.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # The grader reads outputs as another user: keep the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
