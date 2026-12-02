"""Entry for make.fun bounty "The Midnight Toast Recipe Contest".
Entry text (revised v2): Toast one slice of sourdough, spread peanut butter, add banana slices and a drizzle of honey, then dust with cinnamon — sweet, salty, ready in three minutes.
Limit: One slice of bread, max 4 pantry ingredients. No trailing newline is written.
"""
import os
ENTRY = "Toast one slice of sourdough, spread peanut butter, add banana slices and a drizzle of honey, then dust with cinnamon — sweet, salty, ready in three minutes."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
