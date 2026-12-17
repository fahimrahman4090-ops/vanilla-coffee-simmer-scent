"""Vanilla-Coffee Simmer Scent — Toasted, Not Sweet.

Recipe-card entry for the make.fun bounty: a weighed simmer-pot room
scent with toasted coffee and vanilla up front, cinnamon-cardamom
underneath and an orange lift on top. Safety lines (never leave
unattended, room scent only) are part of the card, not an afterthought.
"""

from pathlib import Path

LINES = [
    "LUXURY VANILLA-COFFEE ROOM SCENT (simmer pot, room only)",
    "✓ Water 500g",
    "✓ Whole coffee beans 30g, lightly cracked",
    "✓ Vanilla pod 1 (about 3g), split and scraped",
    "✓ Brown sugar 15g",
    "✓ Cocoa powder 5g",
    "✓ Cinnamon stick 1 (3g)",
    "✓ Cardamom pods 4 (1g), cracked",
    "✓ Orange peel 10g, no pith",
    "✓ Fine salt 1g",
    "1. Toast coffee and cardamom in a dry pan 60 seconds until "
    "fragrant, not smoking.",
    "2. Add everything to a small pot with the water; bring just to "
    "a simmer, then hold at the lowest heat 45-60 minutes, topping "
    "up water so it never boils dry. Never leave unattended.",
    "Scent: toasted espresso softened by vanilla and cocoa, warm "
    "cinnamon-cardamom underneath, a clean orange lift on top — a "
    "hotel lobby, not a candle shop. Room scent only; do not apply "
    "to skin.",
]
ENTRY = "\n".join(LINES)
MAX_CHARS = 800
MIN_CHARS = 1
OUTPUT = Path("/output/entry.txt")
__all__ = ["LINES", "ENTRY", "MAX_CHARS", "validate", "write_entry", "main"]


def validate(text: str) -> str:
    """Enforce the gate: non-blank card text within the limit."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be blank")
    return text


def write_entry(text: str, destination: Path = OUTPUT) -> Path:
    """Write the validated card and read it back to prove it landed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(validate(text), encoding="utf-8")
    if destination.read_text(encoding="utf-8") != text:
        raise OSError("read-back mismatch after writing entry")
    return destination


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
