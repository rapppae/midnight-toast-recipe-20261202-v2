"""The Midnight Toast Recipe Contest — make.fun bounty entry.

Entry (v3, one slice of bread, 4 pantry ingredients: butter, strawberries, honey, sugar):
Toast one slice of white bread, spread butter, add sliced strawberries, drizzle honey, sprinkle sugar — buttery, bright, sweet, ready in two minutes.

A short toast recipe starting from a single slice of bread.
"""

import os
from pathlib import Path

ENTRY = "Toast one slice of white bread, spread butter, add sliced strawberries, drizzle honey, sprinkle sugar — buttery, bright, sweet, ready in two minutes."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
