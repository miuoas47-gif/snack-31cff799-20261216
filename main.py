#!/usr/bin/env python3
"""Write a three-ingredient 2 AM snack recipe to the output directory."""

import os
from pathlib import Path

RECIPE = """2 AM Cheese-Lace Egg Tortilla

3 ingredients: 1 flour tortilla, 1 egg, 1/2 cup shredded cheese.

Scatter the cheese in a tortilla-size circle in a nonstick pan over medium heat. As it melts, crack the egg on top, break the yolk with your spatula so it sets fast, lay on the tortilla, and press. When the cheese edges are deep golden and lift easily, flip once and crisp the tortilla for 30 seconds. Fold in half onto a napkin.

Shattering salty cheese lace, soft egg, chewy tortilla: four minutes, one pan, one spatula, no plate to wash.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
