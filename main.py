"""One-Line Memecoin Pitch entry.

FridgePhrase is a fictional coin invented for this contest. Nothing here
launches, funds, or promotes a real token; the program only writes the
single pitch sentence the judge reads.
"""

from pathlib import Path

# The name and the pitch need each other: "FridgePhrase" twists "seed
# phrase", and the pitch cashes that twist in as literal cold storage,
# delivered with a straight face and a bank-grade security claim whose
# entire mechanism is one banana magnet.
PITCH = (
    "FridgePhrase ($COLD): truly cold storage at last—your seed phrase "
    "on the fridge, secured to bank grade by a single banana magnet."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    assert PITCH.strip(), "pitch must not be blank"
    assert len(PITCH) <= 160, f"pitch is {len(PITCH)} characters, over 160"
    assert PITCH.count(".") == 1 and PITCH.endswith("."), "one sentence only"

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PITCH, encoding="utf-8")
    print(f"wrote {len(PITCH)} characters to {output}")


if __name__ == "__main__":
    main()
