#!/usr/bin/env python3
"""Emit a three-step rescue for rice with a scorched base.

The sequence is deliberate: release trapped steam before touching the
rice, separate the clean top layer from the crust, then restore surface
moisture with a short covered re-steam.
"""

from pathlib import Path

STEPS = [
    "1. Off heat, lid ajar 2 min: steam vents burnt smell. Don't stir/scrape - char mixes in.",
    "2. Spoon top 2/3 to clean bowl, stop 2cm above crust; bread/onion on top 5 min absorbs odor.",
    "3. Sprinkle 30ml water, cover, lowest heat 3 min to re-steam; rest 5 min, fluff. Tip: serve now.",
]


def rescue_text() -> str:
    """Join the three steps in judge order, one per line."""
    return "\n".join(STEPS)


def write_entry(destination: Path = Path("/output/entry.txt")) -> Path:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(rescue_text(), encoding="utf-8", newline="\n")
    return destination


if __name__ == "__main__":
    write_entry()
