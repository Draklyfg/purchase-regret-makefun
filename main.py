"""Write the three-line purchase-regret entry to the output folder."""

import os
from pathlib import Path


# Final wording: the rule has to answer the price, not just follow it.
receipt_lines = [
    "I paid $389.99 for a countertop nugget-ice maker whose cloudy pellets tasted faintly of freezer.",
    "I told myself I would become the friend with perfect drinks; I hosted twice, refilled its tank mid-party, and apologized for the grinding both times.",
    "Now anything over $100 must justify its counter space in writing for 30 days — $389.99 bought a $4 bag of ice with a power cord.",
]


def drop_entry() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text("\n".join(receipt_lines), encoding="utf-8")


if __name__ == "__main__":
    drop_entry()
