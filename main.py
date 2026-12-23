"""Kitchen Table Santal, Weighed"""

import os

ENTRY = """Kitchen-table Santal for beginners (inspired by Santal 33 notes) - 100.0g batch
Weigh on a 0.01g scale: perfumer's alcohol 85.5g, sandalwood fragrance oil (skin-safe) 4.0g, Virginia cedarwood EO 3.0g, iris-violet accord 2.5g, ambroxan 10% solution 1.5g, cardamom EO 1.5g, leather accord 1.0g, papyrus accord 1.0g. Total 100.0g.
Steps: 1) Sanitize a 120ml glass spray bottle. 2) Add the seven aromatic materials first, then the alcohol. 3) Cap and roll gently 60 seconds, do not shake hard. 4) Macerate sealed, cool and dark 4 weeks, inverting once daily in week 1. 5) Filter through a coffee filter if cloudy; cure the full 4 weeks before judging.
Patch-test warning: one drop on inner arm for 24h before wearing; stop if redness or burning. Use only skin-safe materials within supplier/IFRA limits, keep alcohol from flame, never on broken skin or near eyes."""


def main() -> None:
    # Entry text is unchanged; enforce the 1000-character cap.
    assert len(ENTRY) <= 1000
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
