#!/usr/bin/env python3
"""The Robots Moved In — One-Line Joke Contest (make.fun).

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt.
"""

from pathlib import Path

JOKE = "My robot vacuum has started charging me rent \u2014 apparently I'm just the messy tenant living in its house now."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
