import os

# Reverse-layering: the heavy base goes in first and the bright citrus
# last, so the top notes are not lost while you count the slower drops.
LINES = [
    "Mademoiselle, Backwards (30 ml spray)",
    "Need: 30 ml spray bottle, shot glass, teaspoon, coffee filter.",
    "1. Base first, in the glass: 4 drops patchouli, 2 vetiver,",
    "   3 vanilla, 2 white musk oil. Stir with the spoon handle.",
    "2. Heart: 5 drops May rose, 4 jasmine, 3 lychee oil. Stir.",
    "3. Top last: 6 drops Sicilian orange, 5 bergamot. Swirl once",
    "   only, so the citrus stays bright instead of flashing off.",
    "4. Pour into the bottle, add 25 ml perfumer's alcohol or",
    "   strong vodka plus 1 tsp distilled water. Shake 20 sec.",
    "5. Rest overnight in a dark cupboard, shake, spray a coffee-",
    "   filter strip; sniff at 1 and 10 minutes.",
    "Too sharp? +1 drop vanilla. Too sweet? +1 drop bergamot.",
    "Wear 2 sprays: citrus first, rose-lychee next, warm base last.",
    "Patch-test first; keep off broken skin.",
]


def main() -> None:
    text = "\n".join(LINES) + "\n"
    if not 1 <= len(text) <= 800 or not text.strip():
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the children: /output may be a bind mount, so the
    # directory itself must never be removed.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
