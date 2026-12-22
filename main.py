# SPDX-License-Identifier: MIT
import os

# Violet Powder Gold: orchid and violet at 2g each give a
# powdery floral heart over the fruit opening.
# 20g of scent oils in 80g of perfumer's alcohol is 20% eau de parfum.
RECIPE = (
    "Violet Powder Gold, a J'adore-inspired kitchen perfume, 100g "
    "bottle, 4-6 hour wear: 20g scent oils in 80g perfumer's alcohol "
    "(20% eau de parfum). Top: pear 1g, melon 1g, magnolia 1g, peach "
    "1g, mandarin 1g, bergamot 1g. Heart: jasmine 1g, "
    "lily-of-the-valley 1g, tuberose 1g, freesia 1g, rose 1g, orchid "
    "2g, plum 1g, violet 2g. Base: musk 1g, vanilla 1g, cedar 1g, "
    "blackberry 1g. Weigh base oils into a glass bottle, swirl in the "
    "heart, then add the top last keeping fruit bright. Pour in the "
    "alcohol slowly, cap, and shake 30 seconds. Seal cool and dark 28 "
    "days, shaking weekly; paper-test day 7 and 21, chill overnight "
    "and coffee-filter if cloudy. Pear opens soft, magnolia-orchid-"
    "violet powders over jasmine-rose, plum-blackberry warms into "
    "musk-vanilla-cedar. Patch test a spray on your inner forearm, "
    "wait 24 hours, skip broken skin, wash off if it itches or "
    "reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
