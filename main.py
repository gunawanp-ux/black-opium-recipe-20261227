"""A small-batch DIY perfume recipe inspired by dark coffee and vanilla."""

import os

ENTRY = """Midnight Roast (30 g, inspired-by, not the original formula)
Weigh: perfumer's alcohol 24.00 g; coffee absolute 1.50 g; vanilla absolute 1.20 g; jasmine absolute 0.45 g; orange blossom absolute 0.30 g; pear accord (10% in DPG) 0.60 g; pink pepper oil 0.15 g; patchouli oil 0.60 g; cedarwood oil 0.45 g; distilled water 0.75 g.
Mix: in a clean amber glass bottle, stir patchouli, cedarwood, coffee and vanilla until uniform; add jasmine, orange blossom, pear and pink pepper. Pour in alcohol slowly, swirl, then add water last. Coffee outweighs vanilla, so it stays bitter-dark, never a sweet cafe drink.
Macerate: label with the date, cap, keep dark and cool 3-4 weeks, shake gently daily in week 1. Rest one more week to cure, then decant to a spray bottle, leaving any sediment behind.
Patch test: spray once on the inner elbow, wait 24 hours, and stop if red or itchy. Flammable; keep from eyes, broken skin and children."""
LIMIT = 1000


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    for needle in ("coffee", "vanilla", "jasmine", "orange blossom",
                   "pear", "pink pepper", "patchouli", "cedar",
                   "Macerate", "Patch test"):
        assert needle.lower() in ENTRY.lower(), needle
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} characters)")


if __name__ == "__main__":
    main()
