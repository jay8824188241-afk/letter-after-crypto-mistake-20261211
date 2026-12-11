#!/usr/bin/env python3
"""Write a short letter to a friend after a first crypto mistake."""

import sys
from pathlib import Path

# The letter is kept as separate beats so its turn stays visible:
# recognition, one lesson, then a steadier close.
BEATS = (
    "Hey,\n\n"
    "I know that hollow feeling: refreshing the screen, redoing the "
    "maths, wishing the last hour could be undone. I have sat there "
    "too, ashamed of how fast hope became a tap I could not take back.",
    "Here is the one thing it taught me: before you buy, while you are "
    "still calm, name the loss you could truly shrug off. If losing it "
    "would follow you to bed, it is too much, whatever the chart says. "
    "Small enough to survive is not cowardice; it is how you stay long "
    "enough to learn.",
    "This does not make you foolish, or behind. It makes you someone "
    "who has paid for a real lesson. Rest tonight. Come back slower, "
    "not smaller in spirit.\n\n"
    "I am in your corner.",
)

CAP = 700


def compose() -> str:
    letter = "\n\n".join(BEATS) + "\n"
    if not letter.strip():
        raise ValueError("letter must not be blank")
    if len(letter) > CAP:
        raise ValueError(f"letter is {len(letter)} characters; cap is {CAP}")
    return letter


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(compose(), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
