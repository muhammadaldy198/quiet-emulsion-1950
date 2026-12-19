"""Write the midnight peanut-sesame noodle card.

Counting sardine spaghetti sits at round-5 rank
1821/6799, paid 5: the mechanism class is wrong,
not the wording. This rebuild changes class to a
sauce-first emulsion noodle bowl: exact sauce ratio,
one-pot egg and pea timeline, starchy-water gloss,
and swaps for the two likeliest missing staples.
"""

import os

CARD = """MIDNIGHT PEANUT-SESAME NOODLES (1 bowl, 9 min, one pot)
Pantry: 100g spaghetti, 32g peanut butter, 15ml soy,
10ml rice vinegar, 1 tsp chilli crisp, 1 tsp sesame oil,
1 tsp sugar, 80g frozen peas, 1 egg.
Ratio lock: peanut 32g : soy 15ml : vinegar 10ml.
1. Sauce first, in your eating bowl: whisk peanut butter,
   soy, vinegar, sugar, chilli, sesame oil. Thick is right.
2. Boil spaghetti in salted water. Minute 2: egg in.
   Minute 7: peas in. Minute 8.5: egg out to cold water.
   Minute 9: save 120ml noodle water, drain.
3. Whisk 60ml hot noodle water into the sauce until it
   pours like double cream. Noodles and peas in; toss
   30 seconds, splashing in water until glossy, not soupy.
4. Halve the peeled egg on top, extra chilli crisp over.
Pro tip: loosen the sauce before the noodles land; dry
peanut sauce clumps, starchy water makes it coat.
No peanut butter? Tahini 32g, pinch of salt.
No egg? Half a tin of tuna, folded in at step 3."""

COUNTING_RANK = "round5 1821/6799 paid5"
MECHANISM = "sauce-first emulsion, one-pot timeline"


def main() -> None:
    """Write the 600-950 char card, no trailing newline."""
    assert 600 <= len(CARD) <= 950, len(CARD)
    assert CARD.count("\n") >= 12
    for anchor in ("Ratio lock", "Minute 2", "Pro tip", "Tahini"):
        assert anchor in CARD, anchor
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(CARD)


if __name__ == "__main__":
    main()
