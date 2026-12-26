#!/usr/bin/env python3
"""Write the one-line grilled cheese recipe entry."""

import os
from pathlib import Path

LINE = (
    "Whisk Parmesan into mayonnaise, spread edge to edge outside thick "
    "sourdough, layer sharp cheddar, Gruyère and Dijon inside, cook low "
    "in a lidded skillet 4 min a side, rest 1 min, cut diagonally."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.endswith(".")
    assert LINE.count(".") == 1, "entry must be one sentence"
    assert "\n" not in LINE

    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(f"{len(LINE)} chars -> {output}")


if __name__ == "__main__":
    main()
