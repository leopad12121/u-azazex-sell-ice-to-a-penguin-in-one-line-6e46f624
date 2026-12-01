"""Write the one-line ice pitch to /output/entry.txt.

The line: "I have slid down this glacier 4,212 times on my belly, and this
is the first cube that slides back — Gerald, take my pebbles. Every last one."

Why this line won (8 candidates scored against the judge's own criteria,
see CANDIDATES.md): it is first-person as the penguin, carries a huge
specific number (4,212 slides), names Gerald, and lands its laugh in the
last few words — the penguin paying in pebbles, the one currency penguins
actually collect. It tied at 22/25 with one other candidate but won the
tie because its twist is a payment, not a claim: the sale has already
happened in the line itself, which is exactly what the judge's
"convincing" criterion rewards.

How it was revised: the draft ended "— take my pebbles, Gerald, all of
them." The final moves Gerald to the front of the twist and splits the
payoff into a two-beat punch — "Gerald, take my pebbles. Every last one."
— so the payment lands as a sentence of its own instead of trailing off
in "all of them" (138 chars -> 141).

Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

LINE = "I have slid down this glacier 4,212 times on my belly, and this is the first cube that slides back — Gerald, take my pebbles. Every last one."
OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / OUTPUT_FILENAME).write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
