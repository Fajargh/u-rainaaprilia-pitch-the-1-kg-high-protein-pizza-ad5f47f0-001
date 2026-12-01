"""Pitch the 1 kg High-Protein Pizza -- make.fun entry.

Running this program writes one short pitch to /output/entry.txt.
The pitch makes the case for a 1 kg high-protein pizza: what goes in it,
how a whole kilo still lands a high protein count, and why it is worth
baking. The gate requires 1-600 UTF-8 characters of non-whitespace text.
"""

import os

PITCH = (
    "One kilo of pizza, 120 grams of protein, zero compromise. "
    "The dough is 250 g flour kneaded with 200 g Greek yogurt — soft, "
    "chewy, no yeast and no waiting. Then 120 g tomato sauce, 150 g "
    "mozzarella melted into a golden stretch, and 150 g garlicky chicken "
    "breast, finished with peppers and oregano. Fifteen minutes in a home "
    "oven at 220 °C, and a quarter of it — a proper dinner — carries 30 g "
    "of protein. This is not diet food dressed as pizza. It is pizza: "
    "crisp crust, bubbling cheese, proper toppings, that happens to "
    "out-protein your gym shake. Judge, this is the one you bake tonight."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the pitch to /output/entry.txt and echo it."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)
    print("[%d chars -> %s]" % (len(PITCH), OUTPUT_PATH))


if __name__ == "__main__":
    main()
