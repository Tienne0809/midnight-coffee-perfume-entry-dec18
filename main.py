"""Midnight Coffee Bloom: an original Black Opium-inspired recipe."""

import os

RECIPE = """MIDNIGHT COFFEE BLOOM - Black Opium-inspired perfume, 30 g
Weigh (0.01-0.1 g scale) into a glass jar, base first:
Base: vanilla absolute 0.90 g (3%), patchouli oil 0.45 g (1.5%), cedarwood oil 0.45 g (1.5%).
Heart: black coffee absolute 0.90 g (3%), jasmine absolute 0.60 g (2%), orange blossom absolute 0.60 g (2%).
Top: pear accord 0.45 g (1.5%), pink pepper oil 0.15 g (0.5%).
Fragrance 4.50 g (15%) + perfumer's alcohol 25.50 g = 30.00 g total.
Mix: stir base, add heart, then top, swirling 1 minute per layer; add alcohol slowly, swirl until clear. Seal in dark glass; macerate cool/dark 14-21 days, shaking gently daily in week 1. Rest 48 h, coffee-filter into a spray bottle, cure 3 more days.
Safety: check each oil's supplier/IFRA limit; lower any ingredient above its limit, topping up with alcohol. Patch test inside the elbow, wait 24 h; skip use if redness/itching appears. Keep from flame, eyes, broken skin. Coffee-vanilla leads, white flowers lift, pear/pink pepper sparkle first."""


def main() -> None:
    print(RECIPE)
    for path in ("/output/entry.txt", "entry.txt"):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(RECIPE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
