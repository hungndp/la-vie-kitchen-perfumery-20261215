#!/usr/bin/env python3
"""Write a kitchen-perfumery recipe inspired by La Vie Est Belle.

The recipe is built only from the fragrance's public note pyramid:
blackcurrant and pear on top; iris, jasmine and orange blossom in the
heart; praline, vanilla, patchouli and tonka in the base.  Every amount
is given in grams so a first-time maker can weigh it on a 0.01 g scale,
and the concentrate and finished totals reconcile exactly.
"""

import os
from pathlib import Path

# Grams, in the order they appear in the recipe text below.  Keeping the
# numbers here as data lets the program prove its own arithmetic: the
# nine aromatic materials sum to the 2.00 g concentrate, and adding the
# perfumer's alcohol reaches the stated 10.00 g finished perfume.
AROMATIC_GRAMS = (0.10, 0.16, 0.34, 0.24, 0.18, 0.34, 0.36, 0.06, 0.22)
CONCENTRATE_GRAMS = 2.00
ALCOHOL_GRAMS = 8.00
FINISHED_GRAMS = 10.00

RECIPE = (
    "La Vie Est Belle-inspired kitchen perfumery: 10.00g eau de parfum, "
    "20% concentrate.\n"
    "Weigh (0.01g scale): 0.10g blackcurrant bud absolute, 0.16g pear "
    "ester accord, 0.34g iris butter, 0.24g jasmine absolute, 0.18g "
    "orange blossom absolute, 0.34g praline accord (ethyl maltol), "
    "0.36g vanilla absolute, 0.06g patchouli oil, 0.22g tonka "
    "absolute =2.00g concentrate; +8.00g perfumer's alcohol =10.00g.\n"
    "Warm iris/tonka in alcohol till dissolved, add rest, swirl, seal "
    "amber vial. Macerate dark 14 days: shake daily week 1, then "
    "alternate days. Chill 24h, coffee-filter, rest 48h, blotter-test "
    "day 17. Too sweet: swap 0.05g praline for iris; too sharp: swap "
    "0.05g pear for vanilla. Check IFRA/allergen limits; patch-test "
    "diluted perfume on inner elbow 24h before wearing; stop if "
    "irritation occurs."
)


def check_arithmetic() -> None:
    """Fail loudly if the printed recipe ever stops adding up."""
    if round(sum(AROMATIC_GRAMS), 2) != CONCENTRATE_GRAMS:
        raise ValueError("aromatic grams do not sum to the concentrate")
    if CONCENTRATE_GRAMS + ALCOHOL_GRAMS != FINISHED_GRAMS:
        raise ValueError("concentrate plus alcohol is not the finished total")
    if CONCENTRATE_GRAMS / FINISHED_GRAMS != 0.20:
        raise ValueError("concentrate is not 20% of the finished perfume")


def resolve_output_dir() -> Path:
    """Use the harness output directory when set, else /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def check_entry_text() -> None:
    """Guard the 1-800 character limit and the safety-note ending.

    The recipe is deliberately filled close to the limit, and it must
    close with the single patch-test safety note and nothing after it.
    """
    if not 760 <= len(RECIPE) <= 795:
        raise ValueError(f"recipe is {len(RECIPE)} chars, outside 760-795")
    if not RECIPE.endswith("stop if irritation occurs."):
        raise ValueError("recipe must end with the patch-test safety note")


def main() -> None:
    check_arithmetic()
    check_entry_text()
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(len(RECIPE))


if __name__ == "__main__":
    main()
