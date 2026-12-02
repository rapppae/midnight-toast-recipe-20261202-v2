"""The Midnight Toast Recipe Contest — make.fun bounty entry.

Entry (v4, one slice of bread, 3 pantry ingredients: Nutella, banana, sea salt):
Toast one slice of brioche, spread Nutella, top with sliced banana, sprinkle sea salt — warm, gooey, sweet-salty, ready in two minutes.

A short toast recipe starting from a single slice of bread.
"""

import os
from pathlib import Path

ENTRY = "Toast one slice of brioche, spread Nutella, top with sliced banana, sprinkle sea salt — warm, gooey, sweet-salty, ready in two minutes."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
