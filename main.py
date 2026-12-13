"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror — make.fun entry.

Writes one bathroom-mirror note to /output/entry.txt: the note a partner
leaves in the morning after losing the blanket war all night — dry
about the theft, warm about the coffee, specific to one household.
"""

import os

ENTRY = (
    # One line, under the 140-character gate: the theft, the coffee,
    # and the negotiation, in the order a sleepy person reads them.
    "You stole the blanket again, so I made coffee "
    "to negotiate its return."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
