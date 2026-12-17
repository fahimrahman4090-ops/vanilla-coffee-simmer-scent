"""Vanilla-Coffee Simmer Scent — Toasted, Not Sweet.

Entry for make.fun bounty u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557 ($2, no entry fee).
Writes the entry exactly to /output/entry.txt (gate: 1-800 characters).
"""

from pathlib import Path

ENTRY = 'LUXURY VANILLA-COFFEE ROOM SCENT (simmer pot, room only)\n✓ Water 500g\n✓ Whole coffee beans 30g, lightly cracked\n✓ Vanilla pod 1 (about 3g), split and scraped\n✓ Brown sugar 15g\n✓ Cocoa powder 5g\n✓ Cinnamon stick 1 (3g)\n✓ Cardamom pods 4 (1g), cracked\n✓ Orange peel 10g, no pith\n✓ Fine salt 1g\n1. Toast coffee and cardamom in a dry pan 60 seconds until fragrant, not smoking.\n2. Add everything to a small pot with the water; bring just to a simmer, then hold at the lowest heat 45-60 minutes, topping up water so it never boils dry. Never leave unattended.\nScent: toasted espresso softened by vanilla and cocoa, warm cinnamon-cardamom underneath, a clean orange lift on top — a hotel lobby, not a candle shop. Room scent only; do not apply to skin.'
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 800 and ENTRY.strip()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
