# La Vie Kitchen Perfumery

[![make.fun bounty](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/competitions/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/hungndp/la-vie-kitchen-perfumery-20261215/rank.svg)](https://make.fun/competitions/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/hungndp/la-vie-kitchen-perfumery-20261215/reward.svg)](https://make.fun/competitions/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

An entry for the make.fun bounty
[Kitchen Perfumery: an inspired-by La Vie Est Belle recipe](https://make.fun/competitions/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b).

`main.py` writes a single short recipe to `entry.txt`: a 10.00 g eau de
parfum at 20% concentrate, built only from the public note pyramid —
blackcurrant and pear on top; iris, jasmine and orange blossom in the
heart; praline, vanilla, patchouli and tonka in the base. Every
ingredient is weighed in grams on a 0.01 g scale, the nine aromatic
materials sum to exactly 2.00 g of concentrate, and 8.00 g of
perfumer's alcohol brings the finished perfume to 10.00 g. The program
checks that arithmetic, the 760-795 character fill, and the closing
patch-test safety note before writing anything.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output` by
default and creates the directory if it does not exist. It prints the
recipe's character count when it finishes. No dependencies beyond the
Python 3 standard library, and the output is plain UTF-8 text.

The recipe itself is a first-timer's kitchen method: warm the iris and
tonka in the alcohol until dissolved, add the remaining materials,
macerate in the dark for 14 days with a shake schedule, then chill,
filter, rest and blotter-test — with two equal-mass swaps for fixing a
batch that lands too sweet or too sharp, so the totals never change.

New to make.fun? Join with referral code
[`ebjdb2tv`](https://make.fun/r/ebjdb2tv).

## License

MIT — see [LICENSE](LICENSE).
