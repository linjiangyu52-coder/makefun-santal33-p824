"""Kitchen-table Santal 33-inspired perfume recipe (100 g batch).

Writes the entry text to /output/entry.txt.
"""

import os

RECIPE = """Kitchen-Table Santal 33 - 100 g, ~15% oils

Weigh on a 0.1 g scale into a clean glass bottle:
- Perfumer's alcohol (190-proof ethanol): 85.4 g
- Sandalwood oil: 4.5 g
- Ambroxan crystals: 3.0 g
- Cedarwood oil: 2.5 g
- Iris accord: 1.5 g
- Cardamom oil: 1.2 g
- Papyrus (cypriol) oil: 1.2 g
- Leather accord: 0.4 g
- Violet leaf absolute: 0.3 g
Tip: leather and violet pre-diluted to 10% (4 g and 3 g, alcohol
79.7 g) are far easier to weigh.

Swirl ambroxan into the alcohol until dissolved (slow; patience beats
heat), then add each oil, swirling between additions. Cap, date-label,
macerate 4 weeks in a cool dark cupboard, shaking daily in week one.
Chill overnight and coffee-filter into a spray bottle if hazy. Creamy
sandalwood over dry cedar-papyrus, cardamom sparkle, powdery
iris-violet, soft leather-ambrox trail.

Safety: patch-test first - one spray inside the elbow, wait 24 hours,
skip if red or itchy. Keep from eyes, broken skin, children and
flame; obey supplier usage limits.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert len(text) <= 1000, f"entry text is {len(text)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
