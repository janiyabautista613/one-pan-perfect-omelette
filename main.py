#!/usr/bin/env python3
"""Entry for make.fun bounty u-rainaaprilia-one-pan-one-perfect-omelette-dcc35a93.

One Pan, One Perfect Omelette.

A complete omelette recipe: exact amounts for the eggs, the fillings
and the extras, step-by-step cooking with times and heat, two variation
ideas and three tips for an omelette that stays fluffy and golden and
never turns rubbery.

The hook is restraint: three eggs, cold butter, a spoon of cream, low
heat and barely ninety seconds in the pan. The eggs are pulled off the
heat while the top still shines, so they finish custardy on the plate
instead of overcooking into rubber in the pan.

This program writes that recipe to entry.txt. No network, no
randomness, no timestamps: running it twice writes identical bytes.
"""

import os
from pathlib import Path

RECIPE = (
    "THE ONE-PAN PERFECT OMELETTE: golden outside, custardy inside, ready in 5 minutes.\n"
    "3 large eggs, 1 tbsp cold butter, 1 tbsp double cream (or milk), 15 g grated Gruyere, 1 tbsp chopped chives, salt and black pepper.\n"
    "\n"
    "1. Beat eggs, cream, 1/4 tsp salt and pepper 20 seconds until just mixed.\n"
    "2. Melt butter in an 18-20 cm non-stick pan over medium-low heat, 1 minute, until foaming.\n"
    "3. Pour in eggs. Stir gently with a spatula 20 seconds, scraping the edges in.\n"
    "4. Stop stirring, sprinkle cheese and chives, cook 40 seconds until the top is just set but glossy.\n"
    "5. Tilt pan, fold in thirds, slide onto a warm plate. Rest 30 seconds.\n"
    "\n"
    "VARIATIONS: Mushroom & thyme: fry 50 g sliced mushrooms 3 min first, then add eggs. "
    "Smoked salmon & dill: fill with 30 g salmon and dill instead of cheese.\n"
    "\n"
    "TIPS: 1) Low heat and 90 seconds total keeps it fluffy; high heat makes rubber. "
    "2) Pull it off while the top still shines - it finishes on the plate. "
    "3) Cold butter and cream add steam and richness."
)


def output_dir() -> Path:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    # The gate requires 1 to 1000 characters of non-blank UTF-8 text.
    # Fail loudly here rather than ever submitting an invalid entry.
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
