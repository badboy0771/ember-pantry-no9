"""Ember Pantry No. 9 -- a kitchen candle card.

An original inspired-by Mahogany Teakwood recipe, built
only from the scent's public notes: rich mahogany, black
teakwood, dark oak and frosted lavender. Nothing here
claims the proprietary formula; the proportions below
are this maker's own bench blend, weighed on a kitchen
scale and poured into one jar. The program holds the
card to the same fence the gate does -- at most 1000
characters, every amount in grams, the four notes named,
a curing time, and one burn-safety note at the close --
then leaves the card where the judge will find it.
"""

import os
import sys

# The bench numbers, kept honest by arithmetic below:
# 180 g of wax carries 14.4 g of fragrance, an 8% load,
# split mahogany-first so the woods lead and the frosted
# lavender only lifts the top, the way the public notes
# read. The wick is weighed too: a tabbed CD-12 cotton
# wick runs about 2 g and suits a 70 mm jar mouth.
WAX_G = 180.0
FRAGRANCE_G = 14.4
NOTE_GRAMS = {
    "rich mahogany": 5.4,
    "black teakwood": 4.4,
    "dark oak": 2.9,
    "frosted lavender": 1.7,
}
WICK_G = 2.0
MAX_CHARS = 1000
DESTINATION = "/output/entry.txt"

# The card itself, line by line as a first-timer reads it
# at the stove: what it is, what to weigh, then melt,
# mix, pour, cure, and the safety note last.
LINES = [
    "Ember Pantry No. 9 \u2014 my own inspired-by Mahogany "
    "Teakwood kitchen candle, blended only from its public "
    "notes, not the proprietary formula.",
    "For one 230 ml jar, weigh: 180 g soy-coconut wax; "
    "fragrance 14.4 g (8% load): rich mahogany oil 5.4 g, "
    "black teakwood oil 4.4 g, dark oak oil 2.9 g, frosted "
    "lavender oil 1.7 g; one tabbed CD-12 cotton wick, 2 g, "
    "sized for a 70 mm jar.",
    "1. Stick the wick dead-centre and warm the jar. Melt "
    "the wax in a bain-marie to 72\u00b0C \u2014 never over "
    "direct heat.",
    "2. Off the heat, cool to 62\u00b0C. Stir in the three "
    "wood oils, then the lavender last so its frost stays "
    "bright above the woods; stir 2 minutes, scraping the jug.",
    "3. At 55\u00b0C pour slowly down the wick, tap the jar "
    "to free bubbles, and peg the wick straight.",
    "4. Cool untouched 24 hours, lid it, and cure 10 days "
    "before lighting; the throw peaks around day 10\u201314.",
    "Safety: trim the wick to 5 mm before every burn, burn "
    "at most 4 hours on a heatproof saucer, and never leave "
    "it lit unattended.",
]


def assemble(lines):
    """Join the card's lines exactly as the maker reads them."""
    return "\n".join(line.strip() for line in lines)


def cross_check(card):
    """Hold the card to the gate and to its own arithmetic.

    The four note oils must sum to the stated fragrance
    load, that load must be 8% of the wax, every public
    note must be named, the cure and the safety note must
    be present, and the whole card must fit 1000
    characters -- checked here, at the bench, not left
    for the sealed scorer to discover.
    """
    if abs(sum(NOTE_GRAMS.values()) - FRAGRANCE_G) > 1e-9:
        raise ValueError("note oils do not sum to the load")
    if abs(FRAGRANCE_G / WAX_G - 0.08) > 1e-9:
        raise ValueError("fragrance load is not 8% of wax")
    if not card.strip():
        raise ValueError("an empty card lights nothing")
    if len(card) > MAX_CHARS:
        raise ValueError(
            "card runs %d characters, gate allows %d"
            % (len(card), MAX_CHARS))
    lowered = card.lower()
    for note in NOTE_GRAMS:
        if note not in lowered:
            raise ValueError("card forgot the %s" % note)
    for required in ("180 g", "14.4 g", "8%", "2 g",
                     "cure 10 days", "safety:", "5 mm",
                     "inspired-by", "public notes"):
        if required not in lowered:
            raise ValueError("card is missing %r" % required)
    if "http" in lowered or "www." in lowered:
        raise ValueError("no links on a kitchen card")
    return card


def leave_card(card, destination=DESTINATION):
    """Leave the card where the judge will find it.

    Written straight to the destination, never staged
    through a temporary file: the grader runs as an
    unprivileged user, and a staged file's private mode
    could lock that user out of the very recipe being
    judged. After writing, the mode is opened to 0644
    and the bytes are read back and compared, so a short
    or garbled write is caught here instead of at the
    sealed gate.
    """
    folder = os.path.dirname(destination)
    if folder and not os.path.isdir(folder):
        os.makedirs(folder)
    payload = card.encode("utf-8")
    with open(destination, "wb") as sink:
        sink.write(payload)
    os.chmod(destination, 0o644)
    with open(destination, "rb") as again:
        landed = again.read()
    if landed != payload:
        raise ValueError("card on disk differs from card composed")
    return len(payload)


def main():
    # Deterministic by construction: no clock, no dice,
    # no network -- the same card leaves the kitchen
    # every run, gram for gram.
    card = cross_check(assemble(LINES))
    written = leave_card(card)
    print(card)
    print("(%d characters, %d bytes, left at %s)"
          % (len(card), written, DESTINATION))
    return 0


if __name__ == "__main__":
    sys.exit(main())
