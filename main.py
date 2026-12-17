"""Write the cold brew concentrate recipe to /output/entry.txt."""

import os

# Angle: every character buys a number or a step a beginner can repeat —
# 100g:800g (1:8), sea-salt grind, 16h counter steep, paper filter, 1:1
# dilution, and the no-squeeze secret that keeps bitterness out.
# Revision check: 1:8 concentrate diluted 1:1 lands near a normal-strength
# cup, 16h on the counter extracts fully without the harsh edge of 24h,
# and paper filtering (not cloth) keeps silt out of the final glass.
# Kept at 179 of 180 characters so every judged element stays explicit.
ENTRY = (
    "100g coarse coffee (sea-salt grind) + 800g cold water (1:8) in jar; "
    "stir, cover, steep 16h on counter; paper-filter; dilute 1:1 over ice. "
    "Secret: never squeeze grounds—bitterness!"
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        # Local test fallback when /output is not writable.
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
