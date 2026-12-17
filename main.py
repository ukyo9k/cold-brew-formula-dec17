#!/usr/bin/env python3
"""Write one cold brew concentrate recipe to /output/entry.txt.

Recipe choices, within the 180-character cap:
- 100g coffee to 500g water is a true 1:5 concentrate; diluted 1:2 it
  lands near a balanced 1:15 drinking strength, sweet rather than sour.
- Medium roast avoids the burnt bitterness of dark roasts and the sharp
  acidity light roasts can show cold; raw-sugar-coarse grounds extract
  evenly over a long steep without muddy fines.
- 16 hours covered on the counter is long enough for full extraction at
  room temperature, short enough to stay clean rather than harsh.
- Two anti-bitterness moves: a measured 0.5g of salt (about 0.1% of the
  brew water, far below salty) suppresses perceived bitterness, and
  paper-filtering without squeezing the grounds keeps bitter fines and
  over-extracted liquid out of the concentrate.
- Every quantity is in grams and every step is ordered, so a beginner
  with a scale and a jar gets the same cup twice.
"""

import os

LINE = (
    "Jar: 100g medium-roast coffee, raw-sugar coarse, 500g water (1:5), "
    "secret 0.5g salt. Stir, cover, steep 16h on counter. "
    "Paper-filter; don't squeeze grounds (bitter!). Dilute 1:2."
)


def self_check(line: str) -> None:
    assert "\n" not in line, "recipe must be a single line"
    assert 1 <= len(line) <= 180, f"recipe is {len(line)} chars, cap is 180"
    assert "  " not in line, "recipe must not contain double spaces"
    assert line.strip() == line, "recipe must not have surrounding whitespace"


def main() -> None:
    self_check(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
