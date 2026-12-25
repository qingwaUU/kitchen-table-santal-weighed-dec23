"""Santal at the Kitchen Table — att3, final blind round.

Numbered kitchen steps with times/temperatures, a 14+14 day
maceration/cure, and a prominent patch-test warning; the ten
weighed ingredients sum to exactly 100.0g in 986 characters.
"""

import os

ENTRY = """Santal at the Kitchen Table — beginner perfume inspired by Santal 33 (100.0g)
One 0.01g scale, one amber bottle, warm woods weighed like cake.
Weigh skin-safe grades: perfumer's alcohol 84.0g; sandalwood accord 5.0g; cedarwood accord 2.0g; ambroxan 10% in alcohol 2.5g; iris accord 1.5g; papyrus accord 1.5g; violet accord 1.0g; leather accord 1.0g; dipropylene glycol 1.0g; cardamom oil 0.5g. Total = 100.0g.
1. Sanitise bottle/funnel; gloves on, 20-25°C, no flames — alcohol burns.
2. Add glycol, accords, cardamom (heaviest last); swirl 1 minute till clear.
3. Pour alcohol in slowly, cap, shake 2 minutes; label date + formula.
4. Macerate 14 days dark, 18-22°C, shake 10 seconds daily; test on paper days 7/14.
5. Cure 14 more days (4 weeks total); chill 2 hours, filter into a spray; rest 48 hours.
PATCH-TEST WARNING: never wear undiluted oils. Spray inner forearm, wait 24 hours; stop if red/itchy/burning. Keep from eyes, broken skin, children, pets; obey supplier/IFRA limits."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    grams = [84.0, 5.0, 2.0, 2.5, 1.5, 1.5, 1.0, 1.0, 1.0, 0.5]
    assert round(sum(grams), 1) == 100.0, sum(grams)
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}; grams: {sum(grams):.1f}")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as file:
            file.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
