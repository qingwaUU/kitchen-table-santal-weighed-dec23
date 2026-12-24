"""Kitchen Table Santal, Weighed — att2."""

import os

ENTRY = """Kitchen-Table Santal — beginner 100.0g, inspired by Santal 33
Need: 0.01g scale, glass bottle, pipettes.
Weigh skin-safe: perfumer's alcohol 85.0g; sandalwood accord 5.0g (creamy core); iris accord 2.0g (powder); ambroxan 10% solution 2.0g; cedarwood oil 1.6g; leather accord 1.5g; papyrus accord 1.4g; violet accord 0.8g; cardamom oil 0.7g. Aromatics 15.0g + alcohol = 100.0g.
Make: tare bottle. Add sandalwood, cedar, papyrus, leather, ambroxan; swirl. Add iris, violet; swirl. Cardamom last, so its top note survives. Alcohol in two halves, swirling between; cap, roll 1 minute, never shake.
Cure: label date/formula. Macerate sealed, cool, dark 4 weeks; invert daily week 1, then weekly. Judge on blotter days 7/14/28, not bottle. Cloudy? Filter after week 4, rest 48h. Harsh early is normal — don't "fix" before day 28.
Patch-test warning: spray inner elbow, wait 24h before wider use; stop, wash off if red/itchy/burning. Obey supplier/IFRA limits; alcohol away from flame, eyes, broken skin."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    print(ENTRY)
    print(f"Characters: {len(ENTRY)}")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as file:
            file.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
