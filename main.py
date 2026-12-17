"""Luxury Vanilla Coffee Room Scent entry.

Writes the room-scent recipe text to the make.fun output directory.
"""

ENTRY = """VANILLA-COFFEE LIBRARY SIMMER (one room, 2 hours)
Kitchen only: 500ml water, 30g whole coffee beans, 2 split vanilla pods (or 10ml extract), 15g brown sugar, 8g cinnamon stick, 2g cloves, 20g orange peel, 1g salt.
1. Dry bloom: crack beans, toast in a dry pan 60 seconds until they smell like a café door opening.
2. Add the rest; hold at a bare simmer, about 85°C, small bubbles, never boiling.
3. Lowest heat 90-120 minutes, topping up 100ml hot water every 30 minutes.
Scent: espresso crema and toasted sugar, then vanilla custard, cinnamon, and a clean orange lift, like a hotel library serving affogato.
Room scent only, never on skin; keep attended, off before bed. Strain, chill, re-simmer tomorrow: day two runs deeper."""

import os


def main() -> None:
    # Gate: 1-800 chars.
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
