# SPDX-License-Identifier: MIT
import os

# Golden Hair Mist: light mist class. One 50g spray bottle: 5g
# fragrance oils (10%, 100 drops) + 40g alcohol + 5g distilled water.
RECIPE = (
    "Golden Hair Mist, a J'adore-inspired light mist for one 50g "
    "spray bottle: 5g fragrance oils (10%, 100 drops) in 40g "
    "perfumer's alcohol plus 5g distilled water, 2-3 hour wear on "
    "hair and clothes. Count drops into the bottle base first: musk "
    "8, vanilla 8, cedar 4, blackberry 4; then heart: jasmine 12, "
    "lily-of-the-valley 4, tuberose 4, freesia 4, rose 12, orchid 4, "
    "plum 4, violet 4; then top last: pear 12, melon 4, magnolia 4, "
    "peach 4, mandarin 4, bergamot 4. Pour in the alcohol, shake 30 "
    "seconds, add the water last and shake again. Seal cool and "
    "dark 14 days, shaking weekly; paper-test day 7, chill overnight "
    "and coffee-filter if cloudy. Mist from 20cm: pear sparkles, "
    "jasmine-rose floats, musk-vanilla-cedar lingers soft. Patch "
    "test a spray on your inner forearm, wait 24 hours, skip broken "
    "skin, wash off if it itches or reddens."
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
