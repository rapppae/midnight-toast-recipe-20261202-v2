"""Midnight Toast, v5 — a two-minute recipe for one slice.

One slice of brioche, three pantry things: Nutella, banana, sea salt.
Crisp outside, melty inside, sweet-salty all over.
"""

import os
from pathlib import Path

RECIPE = "Toast one thick slice of brioche till golden, spread Nutella, layer on banana slices, dust with sea salt — melty, sweet, salty, ready in two minutes."


def write_entry() -> None:
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
