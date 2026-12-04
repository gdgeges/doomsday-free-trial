"""The End Is Nigh: Funniest Doomsday Prediction — make.fun hand-in program.

Writes one doomsday prediction to /output/entry.txt: the world ends on
December 31, 2026, because Earth's free trial expires and nobody
remembered to renew the subscription. The date is the renewal deadline,
so the day and the reason are one idea, and the joke lands in the last
clause — the apocalypse as an admin failure nobody bothered to prevent.
The text is fixed, so every run produces the same file.
"""

import os
from pathlib import Path

# The line, chosen by arena: 10 candidates drafted, scored pairwise
# against the judge brief (joke lands > day-reason fit > invention >
# tightness). The free-trial line won: the funniest cause of death is
# the most mundane one (a lapsed subscription), December 31 is the
# renewal deadline so date and reason are one idea, no other candidate
# paired a calendar deadline with its own cause this tightly, and the
# laugh arrives in the last clause. 117 characters, inside the 1-200 gate.
LINE = (
    "The world ends on December 31, 2026, when Earth's free trial "
    "expires and nobody remembered to renew the subscription."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
