"""Save the Burnt Rice: exactly three short rescue steps.

The angle: skim edge-inward in shallow spoonfuls and sacrifice a pale
buffer layer above the scorch, vent the smoky steam before it can rain
back as condensate, then let a bread cap under a towel drink the last
of the burnt smell. No stirring, no scraping, no added water, so the
saved grains stay fluffy and separate.
"""

from os import makedirs

ENTRY = (
    "1. Off heat, don't stir: skim top rice edge-inward in shallow "
    "spoonfuls to a wide bowl, leaving scorched bottom and pale buffer.\n"
    "2. Fork-fluff wide, uncovered, 2 minutes; smoky steam escapes, "
    "not rains back.\n"
    "3. Cap with bread under a towel 5 minutes to drink burnt smell; serve."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    steps = ENTRY.split("\n")
    assert [step[:2] for step in steps] == ["1.", "2.", "3."], steps
    makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
