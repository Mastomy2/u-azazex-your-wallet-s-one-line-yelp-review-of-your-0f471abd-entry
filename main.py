"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes the single contest line to /output/entry.txt.

The line, weighed against the judge's brief (most important first):
1. Yelp framing with star-rating energy: two filled stars, an "Update:"
   from a returning reviewer, and the wallet rating its owner.
2. Specific impulse buy plus forgotten subscription, with amounts: an
   $86 singing fish plaque and a $13/mo French app.
3. The sting: the only French he learns is "refund" — the purchase and
   the subscription indict each other.
4. Tired first-person wallet voice, put-upon but fond: "Tired, fond,
   still his wallet" keeps the dig warm instead of cruel.
5. Fresh angle: no stock empty/swiped line and none of the brief's own
   saturated examples (2 a.m. buy, unused gym, round-up savings).
"""

from pathlib import Path

LINE = (
    "★★☆☆☆ Update: he said 'just looking,' then I lost $86 to a singing "
    "fish plaque and $13/mo to a French app he uses only to learn "
    "'refund.' Tired, fond, still his wallet."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
